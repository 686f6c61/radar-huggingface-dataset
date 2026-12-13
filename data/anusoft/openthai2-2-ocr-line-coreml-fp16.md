# anusoft/openthai2.2-ocr-line-coreml-fp16

## Resumen

OpenThai 2.2 OCR line-coreml-fp16 es una conversión del cabezal de reconocimiento (`rec.onnx`) del paquete OCR de iApp Technology, empaquetado como modelo Core ML en precisión FP16 y con forma fija. Lo publica el usuario anusoft y su propósito es ejecutar reconocimiento de líneas de texto impresas en dispositivos Apple (iOS 18+ y macOS 15+) sin depender de los demás componentes del pipeline original. No hay reentrenamiento: es una conversión de formato del modelo base `iapp/OpenThai2.2-OCR-Text-20261127`.

El modelo resuelve una tarea muy acotada: dada una imagen recortada de una línea de texto horizontal, devuelve la secuencia de caracteres mediante decodificación CTC. Está pensado para tailandés e inglés y su interés práctico reside en que permite integrar OCR en aplicaciones nativas de Apple con el runtime Core ML, sin servidores externos ni dependencias de PaddlePaddle en el dispositivo.

Es importante subrayar que se trata de un lector de líneas aislado: omite la detección de página, el dewarping, el modelo juez y la segunda pasada del pipeline original, por lo que no puede reconstruir Markdown ni procesar documentos completos por sí solo. El repositorio figura con 0 GB de tamaño y sin descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de reconocimiento de texto convertida a Core ML ML Program (FP16, forma fija); arquitectura interna del modelo base no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de imagen fija [1,3,48,640] y salida [1,80,530] |
| Tipos de cuantizacion | FP16 (Core ML ML Program) |
| Idiomas soportados | tailandés (th), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.mlpackage` (Core ML), convertible a `.mlmodelc` compilado |

## Arquitectura y entrenamiento

El artefacto es una conversión directa del cabezal de reconocimiento `rec.onnx` del paquete OCR de iApp Technology a un ML Program de Core ML en FP16 con forma fija. No se ha realizado ningún reentrenamiento ni ajuste fino: los pesos provienen íntegramente del modelo base `iapp/OpenThai2.2-OCR-Text-20261127`, y la atribución original de PaddlePaddle e iApp se conserva en el fichero NOTICE del repositorio. La arquitectura interna (número de capas, dimensión de embedding, mecanismo de atención) no se detalla en la información disponible.

El preprocesado es parte integral del contrato del modelo: se redimensiona un recorte de texto horizontal a 48 píxeles de alto, se preserva la relación de aspecto y se rellena por la derecha hasta 640 con ceros normalizados. La entrada es una imagen float32 en formato BGR NCHW `[1,3,48,640]` escalada al rango [-1,1]. La salida es un tensor float32 `[1,80,530]` de probabilidades que debe decodificarse con CTC voraz: colapsar repeticiones, eliminar la clase blank 0, mapear desde el índice 1 a las líneas no vacías de `rec_dict.txt` y añadir una clase de espacio. No se especifican datos de entrenamiento, número de tokens ni uso de RLHF/DPO, ya que la conversión no aporta esa información.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) sobre recortes de líneas de texto impresas horizontales.
- Soporte de tailandés e inglés en la misma pasada de reconocimiento.
- Decodificación CTC voraz con manejo de clase blank y clase de espacio.
- Ejecución local en dispositivo mediante Core ML, sin llamadas a servicios externos.
- Integración nativa en apps iOS 18+ y macOS 15+ a través del runtime de Apple.
- No incluye detección de página, dewarping, modelo juez ni segunda pasada.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No genera Markdown ni reconstruye estructura documental.

## Casos de uso

- Digitalización de tickets y recibos en apps iOS: el modelo reconoce líneas individuales de texto tailandés o inglés una vez que la app ha recortado cada línea, lo que permite extraer importes y conceptos sin enviar imágenes a un servidor.
- Escaneo de documentos con procesado en dispositivo: integrado en una app macOS 15+, se puede usar para leer líneas de formularios y contratos preservando la privacidad del usuario, ya que todo el cómputo ocurre localmente vía Core ML.
- Accesibilidad para personas con discapacidad visual: una app puede capturar texto de carteles o etiquetas y leerlo en voz alta, usando el lector de líneas para el reconocimiento y las APIs de síntesis de voz de Apple para la salida.
- Extracción de datos en logística: lectura de etiquetas de envío y albaranes en inglés o tailandés desde un iPhone o iPad en almacén, con latencia baja al ejecutarse en el Neural Engine.
- Digitalización de menús y carteles turísticos: reconocimiento de líneas en tailandés para traducción posterior, aprovechando que el modelo cubre ambos idiomas y funciona sin conectividad.
- Preprocesado en pipelines de OCR más amplios: al ser un componente aislado, puede encadenarse con un detector de líneas propio (por ejemplo, basado en Vision de Apple) para construir un pipeline completo adaptado a las necesidades de cada proyecto.

## Benchmarks y rendimiento

El autor reporta una comprobación local en un M1 Max con el runner de Swift Core ML, usando 10 frases por idioma renderizadas dos veces con fuentes de macOS:

| Prueba | Errores | Total | Tasa de error |
|---|---|---|---|
| Caracteres tailandeses | 1 | 206 | 0,49 % |
| Palabras en inglés | 2 | 46 | 4,35 % |

Estas cifras corresponden a líneas recortadas sintéticas, no a páginas reales, y el propio autor advierte que deben confirmarse sobre fotografías reales y en el dispositivo objetivo. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Ejecución exclusiva en plataformas Apple con Core ML: iOS 18 o superior y macOS 15 o superior.
- No requiere VRAM dedicada en el sentido de GPU de escritorio; utiliza el Neural Engine, la GPU o la CPU de Apple según la política del runtime.
- Verificado por el autor en un Apple M1 Max; no se especifican otros dispositivos probados.
- El tamaño del repositorio figura como 0,0 GB, por lo que la huella de memoria del modelo es reducida y cabe holgadamente en dispositivos móviles, aunque no se publica la cifra exacta de parámetros.
- Despliegue mediante compilación de `Line.mlpackage` a `.mlmodelc` y carga de la URL compilada con el framework Core ML de Swift.
- No es compatible con vLLM, llama.cpp, Ollama ni TGI, al ser un modelo de visión específico en formato Core ML.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| anusoft/openthai2.2-ocr-line-coreml-fp16 | Lector de líneas OCR | th, en | Core ML FP16 | Apache 2.0 | Conversión sin reentrenamiento; solo reconocimiento |
| iapp/OpenThai2.2-OCR-Text-20261127 | Pipeline OCR completo | th, en | ONNX/PaddlePaddle | no disponible | Modelo base; incluye detección, dewarping y segunda pasada |
| Apple Vision (VNRecognizeTextRequest) | OCR integrado en el sistema | múltiples | API del sistema | Propietaria de Apple | No requiere modelo propio, pero no admite ajuste ni formatos abiertos |

No se dispone de datos de rendimiento comparables entre estas opciones en la información proporcionada.

## Limitaciones y advertencias

- Solo reconoce líneas de texto horizontales ya recortadas; no detecta ni segmenta páginas.
- No puede reconstruir Markdown ni preservar estructura documental.
- Omite el dewarping, el modelo juez y la segunda pasada del pipeline original, lo que puede degradar la precisión en imágenes curvadas o de baja calidad.
- Los benchmarks del autor son sintéticos y sobre un único dispositivo (M1 Max); no hay validación en fotos reales ni en otros hardware.
- Solo cubre tailandés e inglés; otros idiomas no están soportados.
- El preprocesado es estricto (48 px de alto, relleno a 640 con ceros, rango [-1,1], BGR NCHW); cualquier desviación puede producir errores de reconocimiento.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar la atribución de PaddlePaddle e iApp indicada en NOTICE.
- El repositorio no presenta descargas ni validación de la comunidad en el momento de la consulta, por lo que conviene verificar su comportamiento antes de usarlo en producción.
- Riesgo de alucinación de caracteres en recortes ambiguos inherente a la decodificación CTC; no se documentan sesgos específicos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anusoft/openthai2.2-ocr-line-coreml-fp16
- Modelo base: https://huggingface.co/iapp/OpenThai2.2-OCR-Text-20261127
- Directorio del modelo base referenciado en la model card: https://huggingface.co/iapp/OpenThai2.2-OCR-Text-20261127/tree/81237a7e44cee9588ca31bea0f0abdf0653adcb1
