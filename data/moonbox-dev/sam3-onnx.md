# moonbox-dev/sam3-ONNX

## Resumen

SAM 3 ONNX es una conversión a formato ONNX del modelo SAM 3 (Segment Anything Model 3) de Meta, orientada a inferencia en dispositivo mediante ONNX Runtime con soporte para CPU, CUDA y DirectML. El modelo original, facebook/sam3, es un modelo de segmentación de imágenes "promptable" y de vocabulario abierto: dado un texto, una caja de ejemplo o puntos, devuelve máscaras de los objetos correspondientes. Esta conversión la publica el usuario moonbox-dev bajo el paraguas de Moonbox y mantiene los grafos separados por componente (codificador de visión, codificador de texto, detector, decodificadores de punto y caja, codificador de geometría).

El interés principal de esta ficha es que permite ejecutar SAM 3 sin PyTorch, con un runtime ligero y portable, y con pesos en fp16 que reducen el peso del repositorio a unos 1,8 GB. La model card documenta que la calidad de las máscaras se mantiene muy cerca del modelo original en PyTorch: el peor IoU por máscara es 0,986 en detección y 0,989 en el decodificador SAM, con medias de 0,9995 y 0,999 respectivamente. El coste es de aproximadamente 0,76 s por foto en CUDA.

La conversión cubre únicamente las rutas de imagen única (texto, cajas de ejemplo y puntos/caja estilo SAM 1/2). No incluye el modelo de vídeo de SAM 3 ni el seguimiento de puntos a través de vídeo. La licencia es la SAM License de Meta, no una licencia open source estándar, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con codificador ViT (32 capas, 1024 de ancho) y decodificadores de máscara tipo SAM; grafos ONNX separados por componente |
| Parametros totales | no disponible (el repositorio pesa 1,8 GB en fp16; el codificador de visión ocupa 941,2 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión); entrada de imagen fija de 1008 x 1008 píxeles |
| Tipos de cuantizacion | fp16 (única precisión publicada); los grafos de cabezas se ejecutan en fp32 según la model card |
| Idiomas soportados | no disponible (el codificador de texto procesa prompts en lenguaje natural, pero no se detalla cobertura lingüística) |
| Licencia | SAM License (license: other, license_name: sam-license) |
| Formato de pesos | ONNX (grafos .onnx más ficheros .onnx.data), con pipeline.py en Python y tokenizer.json |

## Arquitectura y entrenamiento

La conversión replica la arquitectura de SAM 3 para imagen: un codificador de visión ViT de 32 capas y 1024 de ancho que produce mapas de características FPN a tres escalas (288x288, 144x144 y 72x72) y las características para el decodificador SAM; un codificador de texto que transforma los tokens del prompt en características de 256 dimensiones; un detector que combina características visuales y de texto; un codificador de geometría que procesa cajas de ejemplo (positivas o negativas); y decodificadores de punto y de caja que generan las máscaras finales. El codificador de visión se ejecuta una sola vez por imagen y alimenta tanto al detector como al decodificador SAM.

No se dispone de información sobre los datos de entrenamiento, el número de tokens o el proceso de alineación (RLHF/DPO) en la información proporcionada; esos detalles corresponden al modelo original facebook/sam3 y no se reproducen en esta conversión. La innovación técnica destacable de esta versión es la separación en siete grafos ONNX con un pipeline en numpy que reproduce el comportamiento de Sam3Processor y Sam3TrackerProcessor de transformers, incluyendo dos correcciones respecto a transformers 5.23 para igualar el comportamiento de Meta.

## Capacidades

- Segmentación de imágenes con prompt de texto: dado un concepto ("yellow school bus"), devuelve todas las instancias con puntuación, caja y máscara.
- Segmentación con cajas de ejemplo: devuelve objetos similares al ejemplar marcado, con soporte de cajas positivas y negativas, con o sin texto.
- Segmentación con puntos o caja para un único objeto, al estilo SAM 1/2: tres máscaras candidatas para un punto y una para una caja.
- Segmentación de vocabulario abierto: no limitada a clases predefinidas, gracias al codificador de texto.
- Ejecución en ONNX Runtime con backends CPU, CUDA y DirectML.
- No incluye capacidades de vídeo: ni detección por fotograma, ni asociación, ni memoria, ni seguimiento de puntos en vídeo.
- No es un modelo generativo de texto ni un modelo de lenguaje; no soporta tool calling ni razonamiento multi-step.

## Casos de uso

- Edición fotográfica asistida: el usuario escribe el nombre de un objeto y el modelo devuelve la máscara para recortarlo o sustituir el fondo, aprovechando la segmentación por texto y el IoU cercano al modelo original.
- Anotación automática de datasets: generar máscaras iniciales para imágenes de entrenamiento usando cajas de ejemplo o prompts de texto, reduciendo el trabajo manual de etiquetado.
- Análisis de imágenes en aplicaciones de escritorio: al ejecutarse con DirectML o CPU vía ONNX Runtime, puede integrarse en herramientas nativas de Windows sin dependencia de PyTorch ni de CUDA.
- Segmentación interactiva en herramientas de diseño: el usuario hace clic en un punto o dibuja una caja y obtiene tres máscaras candidatas para elegir, con el flujo clásico de SAM 1/2.
- Procesamiento por lotes en servidores con CUDA: el pipeline permite segmentar fotografías a razón de aproximadamente 0,76 s por imagen, adecuado para tareas de moderación visual o catalogación.
- Investigación en visión por computador: servir como referencia ONNX para comparar implementaciones o para desplegar SAM 3 en entornos donde PyTorch no está disponible.
- Integración en pipelines de visión con requisitos de portabilidad: al ser grafos ONNX con hashes sha256 publicados, facilita la verificación de integridad y el despliegue reproducible.

## Benchmarks y rendimiento

La model card compara cada build contra el modelo original en PyTorch, midiendo el IoU de cada máscara predicha con la del original sobre las mismas imágenes y prompts.

| Build | Peor IoU detección | Peor IoU decodificador SAM | Media IoU detección | Media IoU decodificador SAM | Diferencia de scores | Tiempo por foto |
|---|---|---|---|---|---|---|
| fp16 (ViT fp16 / math fp32, texto fp16, cabezas fp32) | 0,986 | 0,989 | 0,9995 | 0,999 | 0,026 | 0,76 s (CUDA) |
| Grafos float32 (referencia en la misma tabla) | 0,990 | 0,991 | no disponible | no disponible | 0,016 | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a un modelo de segmentación.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio completo en fp16 ocupa 1,8 GB, por lo que la inferencia requiere al menos ese orden de magnitud de memoria, más los buffers intermedios de los mapas de características (hasta 288x288x256).
- GPU recomendadas: no se especifican modelos concretos; la model card cita CUDA y DirectML como backends probados, además de CPU.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; el tamaño de pesos en fp16 (menos de 2 GB) sugiere que podría caber en GPUs de consumo con suficiente VRAM, pero no se aportan datos de prueba.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, DirectML) con el pipeline.py incluido; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia: aproximadamente 0,76 s por foto en CUDA según la model card; no se aportan datos de throughput ni de latencia en CPU o DirectML.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / entrada | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| SAM 3 ONNX (este) | Segmentación promptable ONNX | no disponible (repo 1,8 GB fp16) | Imagen 1008x1008 | SAM License | ONNX | Sin vídeo; fp16; 0,76 s/foto en CUDA |
| facebook/sam3 | Segmentación promptable original | no disponible | Imagen (y vídeo en el original) | SAM License | PyTorch | Referencia de calidad; incluye rutas de vídeo |
| SAM 2 | Segmentación promptable con vídeo | no disponible | Imagen y vídeo | Apache 2.0 (versiones previas) | PyTorch | No confirmado en la información disponible para comparación directa |
| SAM 1 | Segmentación promptable | no disponible | Imagen | Apache 2.0 | PyTorch | Solo puntos y cajas, sin texto |

No se dispone de datos suficientes en la información proporcionada para comparar parámetros, contexto o rendimiento con alternativas de forma rigurosa; los datos de SAM 1, SAM 2 y del SAM 3 original no se detallan en la model card consultada.

## Limitaciones y advertencias

- No incluye soporte de vídeo: ni el modelo de vídeo de SAM 3 ni el seguimiento de puntos entre fotogramas están convertidos.
- Solo se publica precisión fp16; no hay builds int8 ni otras cuantizaciones.
- La licencia es la SAM License de Meta, no una licencia open source estándar; es necesario revisar sus términos antes de un uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción ni validación independiente.
- La model card advierte de dos divergencias corregidas respecto a transformers 5.23 para replicar el comportamiento de Meta; cualquier actualización de transformers podría requerir revisión del pipeline.
- No se documentan sesgos, tasas de alucinación ni cobertura lingüística del codificador de texto.
- El rendimiento medido (0,76 s/foto) corresponde a CUDA; no hay datos de latencia en CPU o DirectML, lo que limita la planificación en esos backends.
- La entrada es fija a 1008x1008 píxeles; imágenes de otras resoluciones requieren el preprocesado incluido en pipeline.py.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/moonbox-dev/sam3-ONNX
- Modelo base: https://huggingface.co/facebook/sam3
- Licencia (referenciada en el repo): LICENSE dentro del repositorio
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
