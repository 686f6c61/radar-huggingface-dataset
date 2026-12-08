# kaopanboonyuen/KaoOCR-General-1.0b

## Resumen

KaoOCR-General-1.0b es un motor de reconocimiento óptico de caracteres (OCR) para tailandés e inglés desarrollado por el GSB AI Lab del Government Savings Bank de Tailandia. Se distribuye como modelo ONNX optimizado para ejecución en CPU, sin necesidad de GPU ni de infraestructura de servicio compleja. Forma parte de la familia KaoOCR, que se divide en dos ramas: *General* (texto plano, CPU) y *Ledger* (Markdown y tablas, GPU).

El modelo implementa un pipeline clásico de dos etapas: un detector de líneas de texto y un reconocedor CTC de aproximadamente 0,6 millones de parámetros que procesa cada recorte de línea. La versión 1.0b es un fine-tune de KaoOCR-General-1.0a, que a su vez partía de un reconocedor CTC preentrenado y fue ajustado con mezcla de pesos (WiSE-FT) orientada a escritura manuscrita. El resultado se devuelve en orden de lectura, con opción de salida en texto plano o JSON con coordenadas.

La relevancia de esta ficha radica en su perfil de despliegue: un OCR ligero, con licencia Apache 2.0, que corre en CPU y cubre un par de idiomas poco representados en herramientas comerciales. No obstante, la propia model card advierte que 1.0b rinde ligeramente por debajo de 1.0a (−0,4 puntos en NLS) y que 1.0c es la opción recomendada para la mayoría de usos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline OCR: detector de líneas + reconocedor CTC (line recogniser) |
| Parametros totales | Aproximadamente 0,6 M en el reconocedor CTC (el detector no se especifica) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen a texto, no de contexto textual) |
| Tipos de cuantizacion | No disponible (se distribuye en formato ONNX) |
| Idiomas soportados | Tailandés (th), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (runtime ONNX Runtime, `CPUExecutionProvider`) |

## Arquitectura y entrenamiento

La arquitectura sigue un esquema en cadena: la página o foto se pasa por un detector de texto que localiza las líneas, cada línea se recorta y se procesa con un reconocedor CTC pequeño (alrededor de 0,6 M de parámetros), y finalmente las salidas se reordenan en orden de lectura. El sistema gestiona orientación, corrección de inclinación (deskew) y orden de lectura de forma automática, y puede devolver texto plano o un JSON con líneas y cajas delimitadoras.

El entrenamiento de 1.0b consiste en un fine-tune sobre los pesos de KaoOCR-General-1.0a, que era un modelo ajustado para escritura manuscrita mediante mezcla de pesos (WiSE-FT). El paquete `runtime/` y los ficheros de licencia se heredan sin cambios de la versión anterior. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO; estos datos no están disponibles.

## Capacidades

- Reconocimiento de texto impreso y manuscrito en tailandés e inglés.
- Detección automática de líneas de texto y devolución en orden de lectura.
- Manejo de orientación y corrección de inclinación de la página.
- Salida en texto plano o JSON estructurado con líneas y cajas delimitadoras.
- Ejecución en CPU mediante ONNX Runtime, sin GPU.
- Procesamiento por lotes: la model card sugiere usar N procesos con 1 hilo cada uno en lugar de 1 proceso con N hilos.
- Entrada flexible: ruta de fichero, bytes, array de NumPy o imagen PIL.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un OCR, no un LLM generativo).
- No genera Markdown ni interpreta tablas; para ello existe la rama KaoOCR-Ledger.

## Casos de uso

- Digitalización de documentos bancarios en tailandés: el modelo puede leer líneas de texto de escaneos y fotos en CPU, lo que permite desplegarlo en servidores sin GPU dentro de infraestructuras de banca o administración pública.
- Extracción de texto en entornos con hardware limitado: al ejecutarse con ONNX Runtime en CPU y con un reconocedor de ~0,6 M de parámetros, es adecuado para dispositivos de borde o contenedores ligeros donde no cabe un OCR basado en transformers grandes.
- Procesamiento por lotes de archivos escaneados: la CLI permite pasar una carpeta completa (`python inference.py scans/ -o out/`) y generar un `.txt` por página, útil para pipelines de digitalización masiva.
- Integración en aplicaciones Python: la clase `LineOCR` acepta rutas, bytes, arrays de NumPy o imágenes PIL, lo que facilita incorporar el OCR en servicios web o scripts de preprocesamiento.
- Reconocimiento de formularios y notas manuscritas en tailandés: aunque la escritura manuscrita sigue siendo más difícil que la impresa, el modelo fue ajustado específicamente para ella (WiSE-FT) y puede asistir en la transcripción de notas.
- Obtención de coordenadas para postprocesado: la salida JSON con líneas y cajas permite alinear el texto reconocido con regiones de la imagen, útil para anotación, auditoría o extracción de campos por posición.
- Preservación de documentos históricos o administrativos tailandeses: al cubrir tailandés e inglés y funcionar sin conexión, encaja en proyectos de archivo que no pueden enviar documentos a servicios en la nube.

## Benchmarks y rendimiento

Los resultados publicados en la model card corresponden a ThaiOCRBench (escala 0–100, mayor es mejor; NLS = 1 − distancia de edición normalizada). No se trata de un leaderboard oficial, sino de una ejecución propia del GSB AI Lab.

| Modelo | OCR (NLS) | vs referencia |
|---|---:|---:|
| KaoOCR-General-1.0c | 39,8 | +2,5 |
| KaoOCR-General-1.0a | 39,2 | +1,9 |
| **KaoOCR-General-1.0b** | **38,8** | **+1,5** |
| OpenThai2.1-OCR-Text (referencia) | 37,3 | n/a |

Las tareas de parsing (Markdown, tablas) aparecen como `n/a` de forma deliberada, ya que General es solo OCR y no escribe Markdown. No se han publicado resultados de latencia o throughput en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB; el modelo está diseñado para ejecutarse en CPU con `CPUExecutionProvider` de ONNX Runtime.
- GPU recomendadas: no aplica; no requiere GPU. La rama Ledger (Markdown y tablas) es la orientada a GPU.
- Cabe en cualquier CPU de consumo; el cuello de botella es el detector y el reconocedor, no la memoria.
- Opciones de despliegue: ONNX Runtime (proveedor CPU), scripts `inference.py` incluidos en el repositorio y la clase `LineOCR` del paquete `runtime/`.
- Paralelización: la model card recomienda, para trabajos por lotes, N procesos con 1 hilo cada uno en lugar de 1 proceso con N hilos.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| KaoOCR-General-1.0b | OCR CPU (ONNX) | th, en | ~0,6 M (reconocedor) | No aplica | Apache 2.0 | Hugging Face |
| KaoOCR-General-1.0a | OCR CPU (ONNX) | th, en | ~0,6 M (reconocedor) | No aplica | Apache 2.0 | Hugging Face |
| KaoOCR-General-1.0c | OCR CPU (ONNX) | th, en | ~0,6 M (reconocedor) | No aplica | Apache 2.0 | Hugging Face |
| OpenThai2.1-OCR-Text | OCR (referencia del benchmark) | th, en | No disponible | No aplica | No disponible | No disponible |

Dentro de la propia familia, 1.0c obtiene 39,8 en NLS frente a 38,8 de 1.0b, por lo que es la opción recomendada por el autor para la mayoría de usos. No se dispone de datos de otros modelos comparables fuera de la referencia OpenThai2.1-OCR-Text.

## Limitaciones y advertencias

- Solo OCR: no genera tablas ni Markdown; para esas tareas hay que usar KaoOCR-Ledger.
- La escritura manuscrita sigue siendo mucho más difícil que la impresa para un modelo de este tamaño.
- Si el detector falla una línea, el reconocedor nunca la ve; los errores de detección se propagan.
- 1.0b rinde −0,4 puntos por debajo de 1.0a en NLS, aunque se mantiene por encima de la referencia; el autor recomienda 1.0c para la mayoría de usos.
- Los benchmarks proceden de una ejecución propia del GSB AI Lab, no de un leaderboard oficial; conviene validar con documentos propios.
- Cobertura limitada a tailandés e inglés; no se documentan otros idiomas.
- Es una versión experimental de laboratorio según la propia model card.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los ficheros de licencia incluidos y las dependencias del repositorio.
- No se documentan sesgos específicos ni tasas de alucinación; al ser un modelo discriminativo de OCR, el riesgo principal es la transcripción errónea, no la generación inventada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kaopanboonyuen/KaoOCR-General-1.0b
- Modelo base (1.0a): https://huggingface.co/kaopanboonyuen/KaoOCR-General-1.0a
- Versión 1.0c (General): https://huggingface.co/kaopanboonyuen/KaoOCR-General-1.0c
- Rama Ledger 1.0b: https://huggingface.co/kaopanboonyuen/KaoOCR-Ledger-1.0b
- Rama Ledger 1.0a: https://huggingface.co/kaopanboonyuen/KaoOCR-Ledger-1.0a
- Rama Ledger 1.0c: https://huggingface.co/kaopanboonyuen/KaoOCR-Ledger-1.0c
