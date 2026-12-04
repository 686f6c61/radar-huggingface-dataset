# moonbox-dev/sam3.1-ONNX

## Resumen

SAM 3.1 ONNX es una conversión a formato ONNX de los checkpoints SAM 3.1 de Meta (publicados en marzo de 2026), realizada por moonbox-dev para su uso en dispositivo con ONNX Runtime sobre CPU, CUDA y DirectML. SAM 3.1 es un modelo de segmentación de imágenes promptable y de vocabulario abierto: dado un texto, una caja de ejemplo o puntos, devuelve máscaras de los objetos correspondientes. Esta conversión cubre exclusivamente las rutas de imagen del checkpoint original, no las de vídeo.

El repositorio contiene siete grafos ONNX en precisión fp16 (encoder de visión, encoder de texto, detector, decodificador de cajas, decodificador de puntos, encoder de geometría y clasificador de geometría), junto con un `pipeline.py` en numpy que reproduce el comportamiento de los procesadores de transformers (`Sam3Processor`, `Sam3TrackerProcessor`). El tamaño total del repo es de 1,8 GB, dominado por el encoder de visión (941 MB) y el encoder de texto (707 MB).

La relevancia de esta ficha reside en que ofrece una vía de despliegue de SAM 3.1 sin PyTorch, con soporte para aceleración por GPU y entornos Windows mediante DirectML, lo que facilita la integración en aplicaciones de escritorio y pipelines de segmentación de imágenes. La licencia es la SAM License de Meta, no una licencia de código abierto permisiva.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SAM 3.1 (detector de objetos promptable + cabezal SAM interactivo), convertido a siete grafos ONNX |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; entrada fija de 1008 x 1008 píxeles) |
| Tipos de cuantización | fp16 (única precisión publicada en el repo) |
| Idiomas soportados | no disponible (el encoder de texto procesa prompts en lenguaje natural, pero no se documentan idiomas) |
| Licencia | sam-license (SAM License de Meta; uso comercial sujeto a sus términos) |
| Formato de pesos | ONNX (con ficheros `.onnx.data` externos) y `pipeline.py` en Python |

## Arquitectura y entrenamiento

La arquitectura subyacente es SAM 3.1 de Meta, un modelo de segmentación promptable que combina un detector de objetos de vocabulario abierto con un cabezal SAM interactivo. En esta conversión, el checkpoint `sam3.1_multiplex.pt` se ha mapeado sobre los módulos SAM 3 de transformers: cada peso de SAM 3.1 tiene su contrapartida en SAM 3, salvo un cuarto nivel de cuello que las rutas de imagen no utilizan. Los grafos incluyen un encoder de visión (que produce mapas de características FPN a tres escalas: 288x288, 144x144 y 72x72), un encoder de texto, un detector, decodificadores de cajas y puntos, y módulos de geometría.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens, ni si hubo RLHF o DPO, ya que la model card de esta conversión no los detalla y la ficha se limita a los datos proporcionados. La innovación técnica destacable es la conversión a ONNX Runtime con un pipeline en numpy que replica el comportamiento de los procesadores de transformers, incluyendo dos ajustes donde transformers 5.23 difiere del comportamiento original de Meta. No se ha convertido el tracker Object Multiplex (seguimiento multiobjeto con memoria compartida) ni ninguna otra ruta de vídeo.

## Capacidades

- Segmentación de imágenes promptable mediante texto: dado un concepto ("yellow school bus"), devuelve todas las instancias con puntuación, caja y máscara.
- Segmentación mediante cajas de ejemplo (con o sin texto): devuelve objetos similares a los enmarcados; admite cajas positivas y negativas.
- Segmentación interactiva estilo SAM 1/2 mediante puntos o una caja para un único objeto: tres máscaras candidatas para un punto, una para una caja.
- Segmentación de vocabulario abierto: no limitada a clases predefinidas.
- Generación de máscaras (pipeline `mask-generation`).
- Procesamiento de imágenes con entrada fija de 1008 x 1008 píxeles.
- Ejecución en CPU, CUDA y DirectML mediante ONNX Runtime.
- No incluye capacidades de vídeo, texto generativo, razonamiento, código ni tool calling.

## Casos de uso

- Edición de imágenes asistida: el usuario introduce un prompt de texto y el modelo devuelve la máscara del objeto para recortarlo o reemplazar el fondo; la ruta de texto con puntuaciones permite filtrar instancias por confianza.
- Anotación automática de datasets: con cajas de ejemplo se generan máscaras para objetos similares en lotes de imágenes, acelerando el etiquetado semiautomático en proyectos de visión por computador.
- Segmentación interactiva en aplicaciones de escritorio: la ruta de puntos o caja (estilo SAM 1/2) permite seleccionar un objeto con un clic y obtener su máscara, con despliegue en Windows vía DirectML sin necesidad de PyTorch.
- Análisis de imágenes industriales: detección y segmentación de componentes o defectos mediante prompts de texto o cajas de ejemplo, ejecutando el modelo en CPU o GPU local con ONNX Runtime.
- Procesamiento en el borde (on-device): al no requerir PyTorch y soportar CPU y DirectML, puede integrarse en aplicaciones locales con requisitos de privacidad, manteniendo las imágenes en el dispositivo.
- Integración en pipelines de visión existentes: los grafos ONNX con entradas y salidas documentadas permiten insertar la segmentación en flujos de preprocesado o postprocesado ya basados en ONNX Runtime.
- Investigación en segmentación promptable: sirve como referencia para comparar el comportamiento de SAM 3.1 en formato ONNX frente a la implementación original en PyTorch, con métricas de IoU reportadas por el autor.

## Benchmarks y rendimiento

La model card reporta comparaciones de IoU de las máscaras predichas frente al modelo original en PyTorch, sobre las mismas imágenes y prompts:

| Comparación | Detección (IoU peor máscara) | Decodificador SAM (IoU peor máscara) | Diferencia de puntuaciones | Tiempo |
|---|---|---|---|---|
| Frente al código de Meta (experimental) | 0,982 | 0,987 | dentro de 0,215 (8 flips) | 0,77 s por foto (CUDA) |
| Frente al checkpoint convertido en módulos de transformers | 0,991 | 0,997 | dentro de 0,030 | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, dado que no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo ocupa 1,8 GB en fp16 y el encoder de visión solo pesa 941 MB, por lo que la inferencia completa en fp16 requiere del orden de 2 GB o más de memoria, sin cifra oficial.
- GPU recomendadas: no especificadas por el autor; el modelo soporta CUDA y DirectML, y se ha medido 0,77 s por foto en CUDA.
- Cabe en GPU de consumo: probablemente sí en tarjetas con 4 GB o más de VRAM, aunque no se confirma en la información disponible.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, DirectML) con el `pipeline.py` incluido; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,77 s por foto en CUDA según el benchmark del autor; no hay datos de CPU ni de DirectML.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| SAM 3.1 ONNX (este) | Segmentación promptable (imagen) | 1008 x 1008 | sam-license | ONNX fp16 | Hugging Face (moonbox-dev) |
| facebook/sam3.1 | Segmentación promptable (imagen y vídeo) | no disponible | sam-license | PyTorch | Hugging Face (Meta) |
| SAM 3 (transformers) | Segmentación promptable | no disponible | sam-license | PyTorch | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada, por lo que la comparación se limita a formato, licencia y disponibilidad.

## Limitaciones y advertencias

- No incluye la ruta de vídeo, que es la funcionalidad principal de SAM 3.1; el tracker Object Multiplex no está convertido. Para vídeo debe usarse el código de Meta.
- Solo se publica precisión fp16; no hay versiones int8 ni fp32 en el repositorio.
- La entrada es fija de 1008 x 1008 píxeles, lo que puede requerir redimensionado y afectar a objetos muy pequeños o muy grandes.
- El benchmark frente al código de Meta se marca como experimental y muestra 8 flips de puntuación con diferencias de hasta 0,215, lo que indica posibles discrepancias en casos límite.
- La licencia sam-license no es de código abierto permisiva; el uso comercial está sujeto a los términos de Meta y debe revisarse antes de producción.
- No se documentan sesgos, idiomas soportados ni riesgos de alucinación específicos; al ser un modelo de segmentación, el riesgo principal es la predicción de máscaras incorrectas o incompletas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del funcionamiento.
- El `pipeline.py` en numpy requiere revisión y pruebas propias antes de integrarlo en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/moonbox-dev/sam3.1-ONNX
- Modelo base: https://huggingface.co/facebook/sam3.1
- Licencia: https://huggingface.co/moonbox-dev/sam3.1-ONNX/blob/main/LICENSE
