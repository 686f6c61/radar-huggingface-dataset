# dronefreak/bdd100k-mmseg-deeplabv3-r50-d8-769x769-40k

## Resumen

DeepLabV3 con backbone ResNet-50-D8 es un modelo de segmentación semántica entrenado sobre BDD100K, el conjunto de escenas de conducción de Berkeley. Este repositorio concreto es un espejo verificado del checkpoint publicado por Berkeley en 2021, entrenado durante 40.000 iteraciones con recortes de 769x769 píxeles. No es un modelo de lenguaje: es un modelo de visión por computador que asigna a cada píxel de una imagen una de 19 clases de escena viaria (carretera, acera, coche, peatón, señal de tráfico, etc.).

El modelo resuelve el problema de segmentación semántica densa en entornos de conducción autónoma, donde es necesario distinguir con precisión la superficie transitable, los obstáculos y los actores de la vía. Su relevancia actual es doble: por un lado, sirve como referencia reproducible para evaluar pipelines de segmentación sobre BDD100K; por otro, el espejo incluye predicciones de validación originales de Berkeley, una configuración de entorno fijada y un script de inferencia listo para usar, lo que elimina las fricciones habituales de reproducibilidad en checkpoints antiguos.

El checkpoint tiene 68.172.934 parámetros y un tamaño de repositorio de 0,8 GB. La arquitectura es DeepLabV3 con convoluciones atrous (dilatadas) y un backbone ResNet-50 con stride de salida 8 (D8), según el artículo "Rethinking Atrous Convolution for Semantic Image Segmentation" (2017). La licencia es la de BDD100K, restringida a uso educativo, de investigación y sin ánimo de lucro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepLabV3 con backbone ResNet-50-D8 (convoluciones atrous, stride de salida 8) |
| Parametros totales | 68.172.934 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 1280x720 con ventana deslizante de recortes 769x769 y stride 513) |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precisión completa) |
| Idiomas soportados | no aplica (modelo de visión; etiquetas de clase en inglés) |
| Licencia | BDD100K (uso educativo, investigación y sin ánimo de lucro) |
| Formato de pesos | safetensors (mismos tensores que el .pth original) |

## Arquitectura y entrenamiento

DeepLabV3 combina un backbone convolucional con un módulo de convoluciones atrous en paralelo a distintas tasas de dilatación, lo que permite capturar contexto multi-escala sin perder resolución espacial. En esta configuración, el backbone es ResNet-50 inicializado desde `open-mmlab://resnet50_v1c` y el stride de salida es 8 (D8), de modo que el mapa de características final conserva una resolución relativamente alta respecto a la entrada. La cabeza de segmentación produce 19 clases de escena viaria.

El entrenamiento se realizó sobre el split `sem_seg train` de BDD100K (7.000 imágenes) durante 40.000 iteraciones con SGD (learning rate 0,01, momentum 0,9, weight decay 0,0005, política poly, 2 imágenes por GPU). El preprocesado incluye reescalado a 1281x721 con ratio aleatorio entre 0,5 y 2,0, recortes de 769x769 y volteos horizontales. En inferencia se usa entrada de 1280x720 con ventana deslizante de recortes 769x769 y stride 513, normalización con media y desviación estándar de ImageNet y entrada RGB. No se documenta RLHF ni ajuste por preferencias, al tratarse de un modelo supervisado de segmentación.

El repositorio incluye la configuración original almacenada en el checkpoint (`original_config.py`), una configuración heredada sin cambios (`config.py`), las predicciones y puntuaciones de validación de Berkeley sin modificar (`original/`) y un `config.json` con el orden de clases. La verificación del espejo reporta carga estricta de pesos en la configuración almacenada, coincidencia de clases y paleta, y un MD5 de pesos `863389cfef43918af62cc6b1d4e9f4f0` (Berkeley no publica uno propio).

## Capacidades

- Segmentación semántica densa de imágenes de escenas de conducción en 19 clases (carretera, acera, edificio, muro, valla, poste, semáforo, señal de tráfico, vegetación, terreno, cielo, persona, vehículo, etc.).
- Procesamiento de imágenes individuales, carpetas de imágenes, vídeo y webcam mediante el script `infer.py` incluido.
- Generación opcional de máscaras PNG con identificadores de clase (0-18) mediante el flag `--masks`.
- Inferencia con ventana deslizante sobre resoluciones de 1280x720, adecuada para fotogramas de vídeo de conducción.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual y supervisado.
- No dispone de modo de razonamiento explícito (thinking mode), visión-lenguaje, audio ni generación de texto.

## Casos de uso

- Segmentación de fotogramas en pipelines de percepción para conducción autónoma: el modelo etiqueta cada píxel de la escena, permitiendo separar superficie transitable, obstáculos y actores de la vía en imágenes de 1280x720 con ventana deslizante.
- Evaluación reproducible de baselines de segmentación sobre BDD100K: al incluir las predicciones de validación de Berkeley y un entorno fijado, sirve para comparar nuevos modelos contra una referencia estable sin depender de checkpoints perdidos.
- Análisis off-line de grabaciones de vídeo: `infer.py` acepta archivos de vídeo y genera mapas de clase por fotograma, útil para auditorías de escenas diurnas y nocturnas.
- Docencia e investigación en visión por computador: la configuración fijada (torch 2.0.1, mmcv-full 1.7.2, mmsegmentation 0.30.0, Python 3.10) facilita reproducir resultados en laboratorio sin conflictos de dependencias.
- Prototipado de sistemas de asistencia a la conducción: la segmentación de peatones, vehículos y señalización permite construir alertas o visualizaciones de apoyo en entornos controlados de investigación.
- Análisis de datos de flotas o datasets propios con estética similar a BDD100K: el modelo puede etiquetar automáticamente imágenes para preanotación, siempre dentro de los límites de la licencia BDD100K.
- Demostraciones interactivas con webcam: el modo `--show` permite visualizar la segmentación en tiempo real sobre una cámara, útil para validar la integración antes de desplegar en un vehículo o banco de pruebas.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (mIoU en porcentaje sobre 19 clases; validación con 1.000 imágenes, test con 2.000):

| Configuración | mIoU val | mIoU test |
|---|---|---|
| Berkeley, reportado | 61,37 | 54,81 |
| Predicciones de validación de Berkeley, recalculadas en este espejo | 61,47 | no disponible |
| Esta copia (GPU) | 61,53 | no disponible |
| SysCV zoo, misma configuración (ejecución distinta) | 61,62 | 55,17 |

Notas de verificación incluidas en la model card: las filas recalculadas usan las 1.000 máscaras de validación del release `sem_seg` de 2018 con una única matriz de confusión sobre todas las imágenes; las predicciones propias de Berkeley dan un valor distinto al de su archivo de puntuaciones y la causa es desconocida. Los archivos de puntuaciones de Berkeley listan valores por clase en el orden estándar (road, sidewalk, ...) bajo nombres de clase desordenados; por ejemplo, el valor bajo `bicycle` corresponde al IoU de coche.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada; con 68,2 millones de parámetros y entrada de 1280x720 con ventana deslizante de recortes 769x769, el consumo es moderado y cabe holgadamente en GPUs de consumo actuales.
- GPU recomendadas: el autor reporta 0,175 s/imagen en una RTX 4070 SUPER (incluyendo decodificación JPEG). GPUs de gama alta como A100 o H100 no se documentan, pero serían compatibles con el entorno CUDA 11.8.
- Cabe en GPU de consumo: sí; el espejo se verificó en una RTX 4070 SUPER con TF32 desactivado.
- Opciones de despliegue: entorno fijado con torch 2.0.1, mmcv-full 1.7.2, mmsegmentation 0.30.0 y Python 3.10, instalable vía `uv pip install -r env/requirements-cu118.txt` (GPU) o `env/requirements-cpu.txt` (CPU). Script `infer.py` para imagen, carpeta, vídeo o webcam.
- Latencia y throughput: 0,175 s/imagen en RTX 4070 SUPER (GPU, CUDA 11.8, TF32 off); 5,53 s/imagen en CPU con 8 hilos.
- Verificación de precisión: en GPU, sobre las 1.000 imágenes de validación, 0 mapas de clase idénticos píxel a píxel a las predicciones de Berkeley y 0,30% de píxeles distintos; en CPU, sobre 20 imágenes, 0 idénticos y 0,29% de píxeles distintos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | mIoU val BDD100K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (DeepLabV3 R50-D8, 769x769, 40k iter) | 68,2 M | imagen 1280x720, ventana deslizante | 61,37 (reportado) / 61,53 (recalculado) | BDD100K (solo investigación) | Hugging Face, espejo verificado |
| SysCV zoo, misma configuración (ejecución distinta) | no disponible | no disponible | 61,62 | no disponible | pesos perdidos según la model card |
| Otras variantes de DeepLabV3 sobre BDD100K | no disponible | no disponible | no disponible | BDD100K | no disponible en la información proporcionada |

No se dispone de datos de benchmarks de alternativas comparables en la información proporcionada; la única comparación documentada es con la ejecución del zoo de SysCV de la misma configuración, cuyos pesos se perdieron.

## Limitaciones y advertencias

- Licencia BDD100K: uso educativo, de investigación y sin ánimo de lucro; el uso comercial no está permitido sin autorización adicional.
- Modelo de segmentación semántica, no de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes; cualquier expectativa de ese tipo es un error de categoría.
- Dominio restringido a escenas de conducción similares a BDD100K; el rendimiento fuera de ese dominio (interiores, imágenes aéreas, otros países con distinta señalización) no está documentado y probablemente degrade.
- Riesgo de confusión entre clases y de errores en condiciones adversas (noche, lluvia, deslumbramiento); la model card no aporta métricas desagregadas por condición.
- El autor reporta discrepancias no explicadas: 0 mapas de clase idénticos a las predicciones de Berkeley con 0,30% de píxeles distintos en GPU (0,29% en CPU), y una diferencia entre el mIoU de las predicciones de Berkeley y su archivo de puntuaciones. La causa es desconocida.
- Los archivos de puntuaciones de Berkeley tienen nombres de clase desordenados respecto al orden estándar; no deben usarse directamente sin verificar el mapeo.
- No se publica MD5 de pesos por parte de Berkeley; el MD5 del espejo (`863389cfef43918af62cc6b1d4e9f4f0`) solo permite verificar la integridad de esta copia.
- El checkpoint se guardó el 22 de junio de 2021 con mmseg 0.14.1+2603216; el entorno actual fijado (mmsegmentation 0.30.0) es posterior y puede introducir diferencias sutiles de inferencia.
- La model card advierte de que las demostraciones se revisaron fotograma a fotograma para evitar matrículas legibles y rostros identificables; en producción deben aplicarse las garantías de privacidad correspondientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-mmseg-deeplabv3-r50-d8-769x769-40k
- Licencia BDD100K del repositorio: https://huggingface.co/dronefreak/bdd100k-mmseg-deeplabv3-r50-d8-769x769-40k/blob/main/LICENSE.txt
- Artículo del método (DeepLabV3): https://arxiv.org/abs/1706.05587
- Artículo de BDD100K (CVPR 2020): no disponible como enlace en la información proporcionada
- Dataset espejo: https://huggingface.co/datasets/dronefreak/BDD100K-Semantic-Segmentation
- Checkpoint original de Berkeley: http://128.32.162.150/bdd100k/models/mmseg/
