# balllvin/LFM3-Omni-2B-Abliterated-Arete-ONNX-WebGPU

## Resumen

LFM3-Omni-2B-Abliterated-Arete-ONNX-WebGPU es una conversión a ONNX Runtime WebGPU de una variante "abliterada" del modelo multimodal LFM3-Omni de 2B parámetros, publicada por el usuario balllvin. El modelo original pertenece a la familia LFM3 (Liquid Foundation Model 3) de Liquid AI, orientada a inferencia eficiente en dispositivos con recursos limitados, y en esta variante se ha combinado con un ajuste fino sobre el dataset NousResearch/arete-data-pairs para modificar el comportamiento de rechazo del modelo base.

La relevancia de esta ficha radica en su formato: el repositorio distribuye pesos cuantizados en ONNX con precisión q4f16, listos para ejecutarse en el navegador mediante ONNX Runtime Web y la API WebGPU. Esto permite desplegar un modelo imagen-texto-a-texto de 2B parámetros del lado del cliente sin servidor, algo poco habitual en la categoría.

El repositorio es de acceso restringido (gated) y su licencia efectiva es lfm1.0, por lo que cualquier uso comercial debe revisarse contra los términos del modelo base original antes de adoptarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia LFM3 Omni); detalles internos no disponibles |
| Parametros totales | 2B (según el nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q4f16 (ONNX); el modelo base referenciado usa NVFP4 en MLX |
| Idiomas soportados | inglés (tag "en"); no se detallan más idiomas |
| Licencia | lfm1.0 (etiquetada también como license:other) |
| Formato de pesos | ONNX (onnxruntime, onnxruntime-web) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base LFM3-Omni más allá de su naturaleza multimodal y su pipeline image-text-to-text. El nombre indica una variante Omni de 2B parámetros de la familia LFM3, presumiblemente construida sobre un transformer con módulo de visión, pero no se publican en la información proporcionada ni el número de capas, ni el tipo de atención, ni la composición del dataset original.

Sobre el proceso de ajuste, los tags indican que esta versión deriva de balllvin/LFM3-Omni-2B-Abliterated-Arete-NVFP4-MLX, que a su vez se ha entrenado sobre NousResearch/arete-data-pairs. El término "abliterated" hace referencia a una técnica de modificación de pesos que reduce la tendencia del modelo a rechazar peticiones, y "Arete" apunta al dataset de pares utilizado en ese ajuste. No se especifican número de tokens de entrenamiento, método (SFT, DPO, RLHF) ni hiperparámetros. La conversión final a ONNX q4f16 para WebGPU es un paso de empaquetado, no de entrenamiento.

## Capacidades

- Generación de texto a partir de entradas de imagen y texto (pipeline image-text-to-text).
- Comprensión de imágenes y descripción de contenido visual.
- Conversación multiturno en inglés.
- Ejecución en navegador mediante ONNX Runtime Web y WebGPU.
- Comportamiento "abliterated": menor tasa de rechazos que el modelo base, según la nomenclatura del repositorio.
- Soporte de tool calling, agentes, razonamiento matemático avanzado o modo thinking: no disponible en la información proporcionada.
- Capacidades de audio: no disponible.

## Casos de uso

- Asistentes de accesibilidad en el navegador: el modelo puede describir imágenes subidas por el usuario directamente en el cliente mediante WebGPU, sin enviar datos a un servidor, lo que resulta adecuado para aplicaciones de lectura de pantalla o descripción de contenido visual en tiempo real.
- Moderación y etiquetado de imágenes en el edge: al ejecutarse en ONNX Runtime Web, permite clasificar o describir imágenes en el propio dispositivo, útil en formularios web o aplicaciones de subida de contenido con requisitos de privacidad.
- Demos interactivas sin backend: su tamaño de 1,6 GB en el repositorio y la cuantización q4f16 lo hacen viable para prototipos de visión-lenguaje que se despliegan como página estática, reduciendo costes de infraestructura.
- Análisis de capturas de pantalla en herramientas web: el modelo puede recibir una captura y generar texto explicativo, aplicable a extensiones de navegador o herramientas de soporte que ayudan a interpretar interfaces.
- Procesamiento de documentos escaneados en el cliente: para aplicaciones que necesitan extraer descripciones o resúmenes de imágenes de documentos sin salir del navegador, siempre que el contexto y la calidad de la cuantización sean suficientes.
- Investigación sobre alineación y comportamiento de rechazo: al ser una variante abliterated, es útil para estudiar cómo la modificación de pesos afecta a la tasa de rechazos y a la calidad de las respuestas, comparándola con el modelo base.
- Evaluación de inferencia WebGPU: sirve como banco de pruebas para medir latencia y throughput de modelos multimodales de 2B en GPUs de consumo a través de WebGPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 1,6 GB en cuantización q4f16; se estima un consumo en torno a 2-3 GB de memoria de GPU durante la ejecución, aunque no se proporciona una cifra oficial.
- GPU recomendadas: no disponible. Al ejecutarse vía WebGPU, depende del navegador y del soporte WebGPU del sistema; GPUs de consumo compatibles con WebGPU (por ejemplo, series RTX 30/40 en escritorio) son el escenario natural.
- Cabe en GPU de consumo: sí, previsiblemente en GPUs con al menos 4 GB de VRAM y soporte WebGPU, aunque no se confirma en la documentación.
- Opciones de despliegue: ONNX Runtime Web (navegador) y onnxruntime en general; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-Omni-2B-Abliterated-Arete-ONNX-WebGPU | 2B | no disponible | ONNX q4f16 (WebGPU) | lfm1.0 | Gated en Hugging Face |
| LFM3-Omni-2B-Abliterated-Arete-NVFP4-MLX (modelo base) | 2B | no disponible | MLX NVFP4 | lfm1.0 | No disponible en la información |
| Modelos VLM de 2B de otros proveedores | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas; la información proporcionada no incluye benchmarks ni especificaciones de modelos comparables.

## Limitaciones y advertencias

- El repositorio es de acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos.
- La licencia lfm1.0 (y la etiqueta license:other) impone condiciones que deben revisarse antes de cualquier uso comercial; no se garantiza uso comercial libre.
- Al ser una variante "abliterated", el modelo puede producir contenido que el modelo base rechazaría; esto incrementa el riesgo de respuestas inapropiadas o inseguras en producción.
- La cuantización q4f16 introduce pérdida de precisión frente al modelo en punto flotante, con posible degradación en tareas de razonamiento visual fino.
- El soporte de idiomas se limita al inglés según los tags; el rendimiento en castellano no está documentado.
- No se publican datos de sesgos, tasas de alucinación ni evaluaciones de seguridad.
- La ejecución depende de WebGPU y de ONNX Runtime Web, con compatibilidad variable según navegador y sistema operativo; no se documentan requisitos mínimos verificados.
- El modelo tiene muy pocas descargas y likes, y fue creado y actualizado en fechas recientes; no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/balllvin/LFM3-Omni-2B-Abliterated-Arete-ONNX-WebGPU
- Modelo base referenciado: balllvin/LFM3-Omni-2B-Abliterated-Arete-NVFP4-MLX (no se proporciona URL directa en la información)
- Dataset de ajuste: NousResearch/arete-data-pairs (no se proporciona URL directa en la información)
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
