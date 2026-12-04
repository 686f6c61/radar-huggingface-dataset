# dronefreak/bdd100k-mmseg-emanet-r50-d8-769x769-40k

## Resumen

EMANet con backbone ResNet-50-D8 es un modelo de segmentación semántica de imágenes desarrollado originalmente por Berkeley para el conjunto de datos BDD100K, un benchmark de conducción autónoma con escenas heterogéneas. El autor del repositorio, dronefreak, ha publicado una réplica verificada del checkpoint original de 2021, junto con las predicciones de validación, el entorno fijado y un script de inferencia (`infer.py`). El modelo resuelve la tarea de asignar una etiqueta semántica a cada píxel de una imagen de conducción, en un esquema de 19 clases (carretera, acera, coche, peatón, etc.).

La arquitectura emplea el método EMANet (Expectation-Maximization Attention Networks), presentado en ICCV 2019, que sustituye la atención convencional por un mecanismo de atención basado en el algoritmo EM para reducir el coste computacional y de memoria. El modelo tiene 42.439.558 parámetros y trabaja con recortes de 769x769 píxeles sobre entradas de 1280x720 mediante ventana deslizante con paso 513.

La relevancia actual de esta ficha es doble: por un lado, ofrece un punto de referencia reproducible para investigación en segmentación de escenas de conducción; por otro, documenta con rigor las discrepancias entre las predicciones originales de Berkeley y las recalculadas, lo que resulta útil para quien necesite validar pipelines de mmsegmentation sobre BDD100K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EMANet (Expectation-Maximization Attention) con backbone ResNet-50-D8 |
| Parametros totales | 42.439.558 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 1280x720, recortes 769x769) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF/ONNX publicadas) |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | bdd100k (uso educativo, investigación y sin ánimo de lucro) |
| Formato de pesos | safetensors (mismos tensores que el `.pth` original) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura EMANet propuesta por Li et al. en ICCV 2019. El backbone es una ResNet-50-D8 (dilatación en el stage 4, factor 8), inicializada desde `open-mmlab://resnet50_v1c`. Sobre el backbone se aplica el módulo de atención EM, que estima un conjunto reducido de bases mediante iteraciones del algoritmo Expectation-Maximization y proyecta las características sobre ellas, lo que reduce el coste de la atención tradicional. La cabeza de segmentación produce 19 clases semánticas.

El entrenamiento se realizó sobre el split `sem_seg train` de BDD100K (7.000 imágenes) durante 40.000 iteraciones, con SGD (learning rate 0.01, momentum 0.9, weight decay 0.0005, scheduler polinómico), 2 imágenes por GPU, reescalado a 1281x721 con ratio 0.5-2.0, recortes de 769x769 y volteos horizontales. El checkpoint fue guardado el 18 de junio de 2021 con mmsegmentation 0.14.1+2603216. No se documenta uso de RLHF, DPO ni técnicas de alineación, al tratarse de un modelo de visión supervisado.

## Capacidades

- Segmentación semántica densa de imágenes de conducción en 19 clases (carretera, acera, edificio, valla, vegetación, cielo, coche, camión, autobús, tren, motocicleta, bicicleta, peatón, ciclista, semáforo, señal de tráfico, terreno, etc.).
- Procesamiento de imágenes sueltas, carpetas de imágenes y vídeos mediante `infer.py`.
- Inferencia en webcam en tiempo real (modo `--show`).
- Generación opcional de máscaras PNG con identificadores de clase (0-18) mediante `--masks`.
- Ejecución en GPU (CUDA 11.8) y en CPU.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües; es un modelo puramente visual.

## Casos de uso

- Investigación en segmentación semántica de escenas de conducción: sirve como baseline reproducible sobre BDD100K val con mIoU 61,04 reportado y 61,15 recalculado, útil para comparar nuevas propuestas de atención o backbones.
- Validación de pipelines de mmsegmentation: el repositorio fija torch 2.0.1, mmcv-full 1.7.2 y mmsegmentation 0.30.0, lo que permite reproducir el entorno exacto y detectar regresiones en versiones posteriores.
- Auditoría de checkpoints públicos: las predicciones originales de Berkeley se incluyen en `original/`, lo que permite contrastar discrepancias (0,45% de píxeles distintos en GPU) y estudiar su origen.
- Prototipado de sistemas ADAS: con 0,110 s/imagen en una RTX 4070 SUPER, el modelo puede integrarse en un bucle de percepción para etiquetar carretera, peatones y vehículos en imágenes de 1280x720.
- Análisis offline de vídeos de conducción: el script admite ficheros de vídeo, lo que facilita la generación de mapas de clases para revisión posterior o anotación asistida.
- Docencia y demostraciones: la licencia BDD100K permite uso educativo, y el modo webcam con superposición al 50% resulta adecuado para mostrar en clase cómo funciona la segmentación semántica en tiempo real.
- Generación de pseudoeiquetas para datasets propios de conducción: las máscaras PNG de clase 0-18 pueden servir como inicialización para entrenamientos posteriores, siempre dentro de los términos de la licencia BDD100K.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (model-index y model card):

| Modelo / ejecución | mIoU val | mIoU test |
|---|---|---|
| Berkeley, reportado | 61,04 | 54,46 |
| Predicciones de Berkeley recalculadas aquí | 61,14 | no disponible |
| Esta copia (GPU) | 61,15 | no disponible |
| SysCV zoo, misma configuración (ejecución distinta) | 62,05 | 54,52 |

Notas del autor: las filas recalculadas usan las 1.000 imágenes de validación del release `sem_seg` de 2018 con una única matriz de confusión sobre todas las imágenes; las predicciones propias de Berkeley dan un valor distinto al de su fichero de scores, causa desconocida. Los ficheros de scores de Berkeley listan valores por clase en orden estándar bajo nombres de clase desordenados (por ejemplo, el valor bajo `bicycle` es el IoU de coche, verificado contra el ground truth).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 42,4 M de parámetros y recortes de 769x769, el consumo es moderado y cabe holgadamente en GPUs de 8 GB o más.
- GPU recomendadas: RTX 4070 SUPER (medida por el autor: 0,110 s/imagen incluyendo decodificación JPEG), A100, H100 para lotes grandes.
- Cabe en GPU de consumo: sí; el autor valida en RTX 4070 SUPER y el modelo es compatible con cualquier GPU NVIDIA con CUDA 11.8.
- Opciones de despliegue: mmsegmentation 0.30.0 con mmcv-full 1.7.2 y torch 2.0.1 (GPU CUDA 11.8 o CPU); script `infer.py` incluido para imagen, carpeta, vídeo y webcam.
- Latencia y throughput: 0,110 s/imagen en RTX 4070 SUPER (TF32 desactivado) y 3,95 s/imagen en CPU con 8 hilos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | mIoU val BDD100K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EMANet R50-D8 (este) | 42,4 M | 1280x720, recortes 769x769 | 61,04 (reportado) / 61,15 (recalculado) | BDD100K (no comercial) | Hugging Face, réplica verificada |
| EMANet R50-D8 (SysCV zoo) | misma configuración | misma | 62,05 | BDD100K | Zoo de SysCV, pesos originales perdidos según el autor |
| Otros modelos de segmentación sobre BDD100K | no disponible en la información proporcionada | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos adicionales sobre otras arquitecturas (DeepLabV3+, SegFormer, etc.) en la información proporcionada.

## Limitaciones y advertencias

- Licencia BDD100K: uso exclusivamente educativo, de investigación y sin ánimo de lucro; no se permite uso comercial sin autorización adicional.
- El modelo está entrenado solo con las 7.000 imágenes del split `sem_seg train` de BDD100K; su generalización a otras ciudades, países o condiciones meteorológicas no está garantizada.
- Se detectaron discrepancias entre las predicciones recalculadas y las de Berkeley: 0,45% de píxeles distintos en GPU y 0,51% en CPU, con 0 mapas de clase idénticos píxel a píxel; la causa es desconocida según el autor.
- Los ficheros de scores originales de Berkeley presentan nombres de clase desordenados respecto a los valores, lo que puede inducir a error si se consumen sin verificar.
- Riesgo de sesgo: BDD100K está capturado principalmente en entornos urbanos de EE. UU.; el rendimiento puede degradarse en escenas rurales, nocturnas extremas o con climatología adversa.
- Al ser un modelo de segmentación, no genera texto ni razona; no debe evaluarse con métricas de lenguaje.
- El checkpoint no publica MD5 oficial por parte de Berkeley; el autor proporciona uno propio (`8e2ea35d6c520e6c7a1126171bfe2d58`) que conviene verificar tras la descarga.
- Para producción en vehículo real se requiere validación adicional de latencia, robustez y cumplimiento normativo; las cifras de velocidad son de un único equipo (RTX 4070 SUPER).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-mmseg-emanet-r50-d8-769x769-40k
- Licencia BDD100K: https://huggingface.co/dronefreak/bdd100k-mmseg-emanet-r50-d8-769x769-40k/blob/main/LICENSE.txt
- Paper EMANet (ICCV 2019): https://arxiv.org/abs/1907.13426
- Paper BDD100K (CVPR 2020): https://arxiv.org/abs/1907.13426 (referencia de cita incluida en la model card; el enlace al paper de BDD100K no se proporciona de forma explícita)
- Dataset en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K-Semantic-Segmentation
- Checkpoint original de Berkeley: http://128.32.162.150/bdd100k/models/mmseg/ (según la model card)
- Repositorio mmsegmentation: no disponible en la información proporcionada
