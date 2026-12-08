# dronefreak/bdd100k-syscv-dla60-5x-224x224-weather

## Resumen

El modelo `bdd100k-syscv-dla60-5x-224x224-weather` es un clasificador de imágenes especializado en el etiquetado meteorológico de escenas de conducción. Lo publica el usuario de Hugging Face `dronefreak` como espejo de los pesos originales del zoo de modelos de SysCV (ETH Zurich) para BDD100K, cuyo host `dl.cv.ethz.ch` está fuera de servicio. Resuelve una tarea acotada pero crítica en pipelines de conducción autónoma: asignar a cada fotograma una de siete etiquetas de tiempo atmosférico (rainy, snowy, clear, overcast, undefined, partly cloudy, foggy).

La arquitectura es DLA-60 (Deep Layer Aggregation, CVPR 2018) con una cabeza de clasificación `ClsHead`, implementada sobre MMClassification 0.25.0. El modelo tiene 21.359.927 parámetros y un tamaño de repositorio de 0,2 GB, lo que lo sitúa en la categoría de clasificadores ligeros aptos para inferencia en tiempo real. Trabaja con recortes de 224x224 píxeles obtenidos a partir de imágenes redimensionadas a 256 en el lado corto.

Su relevancia actual es doble: por un lado, preserva un checkpoint que ya no es descargable desde la fuente original; por otro, ofrece una verificación reproducible (GPU y CPU) contra las predicciones y los MD5 de SysCV, con coincidencia exacta de etiquetas en las 10.000 imágenes de validación. No es un modelo generativo ni multimodal: es un clasificador de visión por computador para una única etiqueta por imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DLA-60 (Deep Layer Aggregation) con ClsHead de MMClassification |
| Parametros totales | 21.359.927 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 224x224) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y `.pth`; no se documentan variantes GGUF/ONNX) |
| Idiomas soportados | no aplica (clasificación de imágenes; etiquetas en inglés) |
| Licencia | BDD100K (`license: other`, uso educativo, investigación y sin ánimo de lucro) |
| Formato de pesos | safetensors (y `.pth` original); configuración en `config.py` / `original_config.py` |

## Arquitectura y entrenamiento

DLA-60 es una red convolucional con agregación profunda de capas: combina conexiones jerárquicas e iterativas para fusionar características a distintas escalas, lo que le permite capturar tanto texturas finas (lluvia, nieve) como contexto global (cielo despejado frente a cubierto). Sobre el backbone se monta una `ClsHead` de MMClassification que produce siete logits, uno por clase meteorológica.

El entrenamiento se realizó sobre las 70.000 imágenes de entrenamiento de BDD100K durante 60 épocas (programa 5x), con SGD (lr 0,1, momentum 0,9, weight decay 0,0001), decaimiento en las épocas 30 y 45, batch de 128 (4 GPUs x 32 imágenes), recortes aleatorios redimensionados a 224x224 y volteos horizontales. La configuración de SysCV no fija inicialización de backbone. En inferencia, el lado corto se lleva a 256 (1280x720 pasa a 455x256), se recorta el centro a 224x224 y se normaliza con media y desviación típica de ImageNet. No se documenta RLHF, DPO ni decodificación especulativa: es un clasificador supervisado convencional.

## Capacidades

- Clasificación de imágenes en siete clases meteorológicas: rainy, snowy, clear, overcast, undefined, partly cloudy, foggy.
- Procesamiento de imágenes sueltas, carpetas de imágenes, vídeos y flujo de webcam mediante `infer.py`.
- Salida de la etiqueta ganadora y de todas las puntuaciones por clase con la opción `--json`.
- Inferencia rápida: 0,005 s/imagen en una RTX 4070 SUPER (incluyendo decodificación JPEG) y 0,03 s/imagen con 8 hilos de CPU.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto.
- No es multimodal: no procesa audio ni texto; solo imágenes RGB.
- Cobertura multilingüe no aplica; las etiquetas de salida están en inglés.

## Casos de uso

- Etiquetado automático de datasets de conducción: se puede pasar el modelo sobre un directorio completo de imágenes para generar etiquetas meteorológicas y puntuaciones, útil para enriquecer o auditar conjuntos propios con la taxonomía de BDD100K.
- Filtrado de clips por condiciones adversas: en un pipeline de vídeo, procesar fotograma a fotograma con `infer.py` permite seleccionar segmentos con lluvia, nieve o niebla para entrenar modelos específicos de percepción en mal tiempo.
- Enrutamiento condicional en sistemas ADAS: usar la etiqueta meteorológica como señal de contexto para activar módulos de detección o segmentación entrenados para condiciones concretas, con latencia de milisegundos por fotograma.
- Control de calidad de anotaciones: comparar las predicciones del modelo con las etiquetas humanas de un dataset para detectar discrepancias y priorizar revisiones manuales.
- Monitorización en tiempo real desde webcam o cámara de vehículo: el modo `python infer.py 0 --show` permite validar el comportamiento del clasificador en directo antes de integrarlo en un sistema mayor.
- Reproducción de investigación: sirve como referencia para replicar los resultados de SysCV en BDD100K tagging, ya que incluye predicciones y puntuaciones de validación archivadas y verificación de MD5.
- Docencia y experimentación con MMClassification: al estar empaquetado con un entorno fijado (torch 2.0.1, mmcv-full 1.7.2, mmcls 0.25.0, Python 3.10), es un punto de partida reproducible para prácticas de visión por computador.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (procedentes de los ficheros de puntuaciones de SysCV; precisión, exhaustividad y F1 son medias macro sobre las 7 clases, incluida `undefined`):

| Split | Top-1 accuracy (%) | Precision (%) | Recall (%) | F1 (%) |
|---|---|---|---|---|
| val | 79,99 | 63,72 | 59,28 | 61,06 |
| test | 79,65 | 73,70 | 59,49 | 62,27 |

Verificación reportada: en GPU (CUDA 11.8, RTX 4070 SUPER, TF32 desactivado) sobre las 10.000 imágenes de validación, las etiquetas coinciden con las predicciones de SysCV en todas las imágenes y las puntuaciones difieren como máximo 8e-06; en CPU, sobre 20 imágenes, coinciden con diferencias máximas de 2e-06. El MD5 de los pesos (`3ee5163237751e42b26aae24c8cc3d05`) coincide con el fichero MD5 de SysCV. No se han publicado en la información disponible resultados comparativos con otros modelos en la misma tabla.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 21,4 M de parámetros en fp32 el modelo ocupa aproximadamente 85 MB de pesos, por lo que cabe holgadamente en cualquier GPU con 2 GB o más.
- GPU recomendadas: RTX 4070 SUPER (medición reportada de 0,005 s/imagen), así como A100, H100, RTX 4090 o RTX 3060; el cuello de botella será la decodificación de vídeo, no el modelo.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: `infer.py` incluido en el repositorio con entornos `requirements-cu118.txt` y `requirements-cpu.txt`; al ser MMClassification, también puede servirse con las herramientas de MMDeploy o exportarse a ONNX (no documentado en la model card).
- Latencia y throughput: 0,005 s/imagen en RTX 4070 SUPER (unos 200 img/s en teoría, incluyendo decodificación JPEG) y 0,03 s/imagen con 8 hilos de CPU (unas 33 img/s).

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DLA-60 weather (este modelo) | 21,4 M | Clasificación meteorológica (7 clases) | 224x224 | BDD100K (uso no comercial) | Hugging Face, espejo verificado |
| Otros clasificadores del zoo SysCV BDD100K tagging | no disponible | Etiquetado (weather, scene, timeofday) | no disponible | BDD100K / Apache-2.0 (código) | Fuente original offline; espejos no verificados |
| ResNet-50 (ImageNet) | ~25,6 M | Clasificación genérica (1000 clases) | 224x224 | BSD-3 / MIT según implementación | Amplia disponibilidad |
| CLIP ViT-B/32 zero-shot | ~88 M (visual) | Clasificación texto-imagen | 224x224 | MIT (pesos OpenAI) | Hugging Face |

No se dispone de una comparación numérica directa publicada entre este checkpoint y alternativas de etiquetado meteorológico en BDD100K dentro de la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se entrena solo con BDD100K (escenas de conducción diurnas y nocturnas de ciertas regiones), por lo que puede generalizar mal a otras geografías, cámaras o condiciones de iluminación no representadas.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea; la clase `undefined` y el bajo recall macro (59,28 % en validación) indican confusión entre clases, especialmente en condiciones ambiguas.
- Limitaciones de contexto e idioma: no procesa texto ni audio; la entrada debe ser una imagen RGB redimensionada según la receta (lado corto 256, recorte central 224x224). Desviarse de ese preprocesado degrada los resultados.
- Restricciones de licencia: la licencia BDD100K limita el uso a fines educativos, de investigación y sin ánimo de lucro; el uso comercial requiere revisar los términos del dataset original. El código de SysCV es Apache-2.0, pero los pesos heredan la licencia del dataset.
- Caveats para producción: el repositorio fija versiones antiguas (torch 2.0.1, mmcv-full 1.7.2, mmcls 0.25.0, Python 3.10); la integración en stacks modernos puede requerir contenedores o entornos aislados. Además, el modelo es un espejo no oficial: la fuente primaria (SysCV) está caída y la trazabilidad depende de la captura de Wayback Machine del 29 de enero de 2025.
- El modelo solo predice una etiqueta meteorológica por imagen; no detecta objetos, no segmenta y no estima profundidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-syscv-dla60-5x-224x224-weather
- Repositorio de modelos de SysCV (tagging): https://github.com/SysCV/bdd100k-models/tree/main/tagging
- Configuración original de SysCV: https://github.com/SysCV/bdd100k-models/blob/0935a8a3eb4c7442efdce2a8ce4b93fbe585be15/tagging/configs/weather/dla60_5x_224x224_weather_tag_bdd100k.py
- Paper de DLA (Deep Layer Aggregation, CVPR 2018): https://arxiv.org/abs/1707.06484
- Paper de BDD100K (CVPR 2020): https://arxiv.org/abs/1707.06484 (referencia cruzada en la model card; el arXiv de BDD100K es 1805.04687)
- Licencia BDD100K: https://huggingface.co/dronefreak/bdd100k-syscv-dla60-5x-224x224-weather/blob/main/LICENSE.txt
