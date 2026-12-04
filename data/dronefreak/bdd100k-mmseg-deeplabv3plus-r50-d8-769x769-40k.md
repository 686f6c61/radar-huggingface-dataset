# dronefreak/bdd100k-mmseg-deeplabv3plus-r50-d8-769x769-40k

## Resumen

Este repositorio no contiene un modelo de lenguaje, sino un checkpoint de segmentación semántica de imágenes para escenas de conducción: DeepLabV3+ con backbone ResNet-50-D8, entrenado sobre el conjunto de datos BDD100K (19 clases) por el grupo de Berkeley en 2021. El autor del repositorio, dronefreak, lo publica como espejo (mirror) del checkpoint original alojado en los servidores de Berkeley, junto con las predicciones y puntuaciones de validación originales, un entorno de dependencias fijado y un script de inferencia.

El modelo resuelve la tarea de asignar una etiqueta de clase a cada píxel de una imagen de tráfico (calzada, acera, vehículo, peatón, señal, vegetación, cielo, etc.), lo que lo hace útil para percepción en conducción autónoma, análisis de escenas urbanas y anotación asistida de datasets. Su relevancia actual es la de un baseline reproducible y verificado: el autor comprueba la carga estricta de pesos, recalcula el mIoU sobre las predicciones originales y documenta discrepancias menores con las puntuaciones publicadas.

La arquitectura es DeepLabV3+ (encoder-decoder con convoluciones atrous separables), con 43.666.358 parámetros totales y pesos en formato safetensors. No es un modelo generativo ni tiene ventana de contexto textual; opera sobre imágenes RGB de 1280 x 720 con ventana deslizante y recortes de 769 x 769. El repositorio ocupa 0,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepLabV3+ con backbone ResNet-50-D8 (encoder-decoder, convoluciones atrous separables) |
| Parametros totales | 43.666.358 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 1280 x 720, recortes 769 x 769 con stride 513) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF/ONNX publicadas) |
| Idiomas soportados | no aplica (modelo de visión, sin capacidades lingüísticas) |
| Licencia | bdd100k (uso educativo, investigación y sin ánimo de lucro) |
| Formato de pesos | safetensors (mismos tensores que el `.pth` original) |

## Arquitectura y entrenamiento

DeepLabV3+ combina un encoder con convoluciones dilatadas (atrous) para capturar contexto multiescala y un decoder ligero que refina los bordes de la segmentación. El backbone es ResNet-50 con variante D8 (dilatación en el último stage), inicializado desde `open-mmlab://resnet50_v1c`. La cabeza produce 19 clases de segmentación semántica propias de BDD100K.

El entrenamiento se realizó sobre el split `sem_seg train` de BDD100K (7.000 imágenes) durante 40.000 iteraciones, con SGD (lr 0,01, momentum 0,9, weight decay 0,0005), política de learning rate poly, 2 imágenes por GPU, reescalado a 1281 x 721 (ratio 0,5-2,0), recortes de 769 x 769 y volteos horizontales. El checkpoint fue guardado el 18 de junio de 2021 con mmseg 0.14.1+2603216. No se documenta RLHF, DPO ni técnicas de alineación, por tratarse de un modelo discriminativo de visión. El autor verifica la carga estricta de pesos en la configuración almacenada y confirma que clases y paleta coinciden con el original.

## Capacidades

- Segmentación semántica densa de imágenes de escenas de conducción en 19 clases (calzada, acera, edificio, muro, valla, poste, semáforo, señal de tráfico, vegetación, terreno, cielo, persona, vehículo, etc.).
- Procesamiento de imágenes sueltas, carpetas de imágenes, vídeo y webcam mediante `infer.py`.
- Generación opcional de máscaras PNG con identificadores de clase (0-18) mediante la opción `--masks`.
- Inferencia en GPU (CUDA 11.8) y en CPU, con entornos de dependencias separados.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de razonamiento (thinking), visión generativa, audio ni generación de texto.

## Casos de uso

- Percepción para conducción autónoma: el modelo etiqueta píxel a píxel calzada, vehículos, peatones y señalización sobre fotogramas de 1280 x 720, lo que permite alimentar módulos de planificación de trayectoria y detección de obstáculos en prototipos de investigación.
- Anotación asistida de datasets: dado que reproduce el baseline de Berkeley con mIoU 62,32 en validación, puede generar preanotaciones que reduzcan el coste de etiquetado manual de nuevas imágenes de tráfico, con revisión humana posterior.
- Análisis de escenas urbanas a escala: procesar carpetas completas de imágenes o vídeo para cuantificar la proporción de superficie de calzada, acera y vegetación en estudios de movilidad o planificación urbana.
- Monitorización de vídeo de tráfico: el script admite archivos de vídeo y webcam, de modo que puede integrarse en prototipos de análisis en tiempo real de ocupación de carriles o detección de peatones en cruces.
- Baseline reproducible para investigación: el repositorio fija versiones (torch 2.0.1, mmcv-full 1.7.2, mmsegmentation 0.30.0, Python 3.10) y documenta la verificación de pesos, lo que facilita comparar nuevos métodos de segmentación contra un resultado conocido.
- Docencia y formación en visión por computador: sirve como ejemplo completo de pipeline mmsegmentation con configuración, pesos, script de inferencia y métricas de validación recalculadas.
- Validación de pipelines de despliegue: con 0,136 s/imagen en una RTX 4070 SUPER y 4,55 s/imagen en 8 hilos de CPU, permite estimar requisitos de latencia antes de invertir en infraestructura mayor.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo en la model card (mIoU en %, sobre 19 clases; validación con 1.000 imágenes, test con 2.000):

| Configuracion | mIoU val | mIoU test |
|---|---|---|
| Berkeley, reportado | 62,32 | 55,75 |
| Predicciones de validación de Berkeley, recalculadas por el autor | 62,44 | no disponible |
| Esta copia (GPU) | 62,44 | no disponible |
| SysCV zoo, misma configuración (ejecución distinta) | 61,22 | 55,61 |

El autor advierte de que las filas recalculadas usan una única matriz de confusión sobre las 1.000 máscaras de validación del release `sem_seg` de 2018, y que las puntuaciones de Berkeley difieren ligeramente de sus propias predicciones por causa desconocida. También señala que los ficheros de puntuaciones de Berkeley listan valores por clase bajo nombres de clase desordenados (por ejemplo, el valor bajo `bicycle` corresponde al IoU de coche). No se han publicado otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 43,7 millones de parámetros en fp32 el modelo ocupa aproximadamente 175 MB de pesos, por lo que la memoria necesaria la determina sobre todo el tamaño de los recortes de entrada (769 x 769) y el batch.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA 11.8; el autor reporta 0,136 s/imagen en una RTX 4070 SUPER (incluyendo decodificación JPEG).
- Cabe en GPU de consumo: sí, el checkpoint se ha ejecutado en una RTX 4070 SUPER; por tamaño de pesos es viable en GPUs consumer con suficiente VRAM para los tensores de activación.
- Opciones de despliegue: mmsegmentation 0.30.0 con mmcv-full 1.7.2 y torch 2.0.1 (entornos CUDA 11.8 o CPU incluidos); script `infer.py` para imagen, carpeta, vídeo o webcam.
- Latencia y throughput: 0,136 s/imagen en RTX 4070 SUPER (TF32 desactivado) y 4,55 s/imagen en 8 hilos de CPU, según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | mIoU val BDD100K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (DeepLabV3+ R50-D8, 40k iter) | 43,7 M | 1280 x 720, recortes 769 x 769 | 62,32 (reportado) / 62,44 (recalculado) | bdd100k (solo investigación) | Hugging Face (espejo verificado) |
| SysCV zoo, misma configuración (ejecución distinta) | no disponible | misma configuración | 61,22 | no disponible | zoo de SysCV (pesos originales perdidos según la model card) |
| Otros modelos de segmentación semántica para BDD100K | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos de otros modelos comparables (por ejemplo, arquitecturas transformer de segmentación) para ampliar la comparativa.

## Limitaciones y advertencias

- Licencia BDD100K: uso exclusivamente educativo, de investigación y sin ánimo de lucro; el uso comercial requiere consultar los términos del fichero `LICENSE.txt` del repositorio.
- El modelo está entrenado solo con 7.000 imágenes de entrenamiento de BDD100K y 40.000 iteraciones; su precisión fuera de la distribución de escenas de conducción (interiores, imágenes aéreas, otros países) no está garantizada.
- Solo cubre 19 clases predefinidas; objetos no contemplados se asignarán a alguna de esas clases, generando errores sistemáticos.
- Riesgo de degradación en condiciones adversas (noche, lluvia, deslumbramiento); la model card muestra un ejemplo nocturno, pero no se publican métricas desagregadas por condición.
- Discrepancias documentadas: 0,32% de píxeles difieren de las predicciones de Berkeley en GPU y 0,36% en CPU, con 0 mapas de clase idénticos píxel a píxel; la causa es desconocida.
- Las puntuaciones por clase de Berkeley están desordenadas en sus ficheros originales; no deben usarse directamente sin verificar el orden.
- No es un modelo generativo: no admite prompts, tool calling, agentes ni conversación; cualquier expectativa de ese tipo es inaplicable.
- El repositorio incluye predicciones y puntuaciones originales sin modificar; el autor advierte que revisó los vídeos de demostración fotograma a fotograma para evitar matrículas legibles y rostros identificables, pero el despliegue propio debe cumplir la normativa de protección de datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-mmseg-deeplabv3plus-r50-d8-769x769-40k
- Licencia BDD100K del repositorio: https://huggingface.co/dronefreak/bdd100k-mmseg-deeplabv3plus-r50-d8-769x769-40k/blob/main/LICENSE.txt
- Dataset BDD100K-Semantic-Segmentation en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K-Semantic-Segmentation
- Paper del método (DeepLabV3+, ECCV 2018): https://arxiv.org/abs/1802.02611
- Checkpoint original de Berkeley (referenciado en la model card): http://128.32.162.150/bdd100k/models/mmseg/
- Repositorio de mmsegmentation: https://github.com/open-mmlab/mmsegmentation
- Paper de BDD100K (CVPR 2020): https://arxiv.org/abs/1805.04687
