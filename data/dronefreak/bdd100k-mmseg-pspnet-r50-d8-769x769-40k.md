# dronefreak/bdd100k-mmseg-pspnet-r50-d8-769x769-40k

## Resumen

El modelo `dronefreak/bdd100k-mmseg-pspnet-r50-d8-769x769-40k` es un checkpoint de segmentación semántica para escenas de conducción, entrenado sobre el conjunto de datos BDD100K y publicado originalmente por el grupo de Berkeley en 2021. Se trata de un espejo del checkpoint oficial de Berkeley, acompañado de sus predicciones de validación, los ficheros de puntuaciones, un entorno de dependencias fijado y un script `infer.py` para ejecutar inferencia sobre imágenes, vídeo o webcam. El autor del espejo no ha entrenado el modelo: lo ha reproducido, verificado y empaquetado para que sea utilizable de forma reproducible.

La arquitectura es PSPNet (Pyramid Scene Parsing Network, CVPR 2017) con un backbone ResNet-50-D8, es decir, un transformer convolucional clásico de segmentación semántica con módulo de pooling piramidal. El modelo segmenta 19 clases de escenas de tráfico (carretera, acera, coche, peatón, bicicleta, señal de tráfico, etc.) y predice sobre imágenes de 1280x720 mediante ventana deslizante con recortes de 769x769 y paso 513.

Su relevancia actual es la de un baseline reproducible y bien documentado para segmentación de escenas de conducción: no compite con los modelos de segmentación modernos (SAM, Mask2Former, SegFormer), pero ofrece un punto de referencia con licencia de investigación, verificación numérica detallada y un entorno que funciona con versiones antiguas de PyTorch y MMSegmentation. El repositorio ocupa 0,6 GB y el checkpoint contiene 49.034.374 parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PSPNet con backbone ResNet-50-D8 (Pyramid Scene Parsing Network, CVPR 2017) |
| Parametros totales | 49.034.374 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión); entrada de 1280x720 con ventana deslizante de recortes 769x769 y paso 513 |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precisión completa; el README no documenta cuantizaciones) |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | bdd100k (uso educativo, de investigación y sin ánimo de lucro) |
| Formato de pesos | safetensors (`model.safetensors`, mismos tensores que el `.pth` original) |

## Arquitectura y entrenamiento

PSPNet es una red totalmente convolucional que combina un backbone ResNet-50 con un módulo de pooling piramidal (Pyramid Pooling Module) que agrega contexto a múltiples escalas mediante pooling adaptativo global y por regiones, concatenando las representaciones resultantes antes de la cabeza de clasificación por píxel. El sufijo D8 indica que las capas del backbone usan stride 8 en lugar de 16 o 32, lo que preserva mayor resolución espacial en los mapas de características. El backbone se inicializa desde `open-mmlab://resnet50_v1c`.

El entrenamiento se realizó sobre el split `sem_seg train` de BDD100K (7.000 imágenes) durante 40.000 iteraciones con SGD (lr 0.01, momentum 0.9, weight decay 0.0005, scheduler polinómico), 2 imágenes por GPU. El preprocesado reescala las imágenes a 1281x721 con ratio aleatorio entre 0.5 y 2.0, aplica recortes de 769x769 y volteos horizontales. El checkpoint fue guardado el 18 de junio de 2021 con mmseg 0.14.1+2603216. No se documenta el uso de RLHF, DPO ni técnicas de alineación, algo esperable en un modelo de visión supervisado.

## Capacidades

- Segmentación semántica densa de 19 clases de escenas de conducción: road, sidewalk, building, wall, fence, pole, traffic light, traffic sign, vegetation, terrain, sky, person, rider, car, truck, bus, train, motorcycle y bicycle.
- Inferencia sobre imágenes individuales, carpetas de imágenes, ficheros de vídeo y webcam (modo `0 --show`).
- Salida de mapas de clase en PNG con identificadores 0-18 (opción `--masks`), en el orden definido en `config.json`.
- Procesamiento por ventana deslizante sobre entradas de 1280x720, lo que permite cubrir la imagen completa con recortes de 769x769 y paso 513.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es exclusivamente un modelo de visión.
- No dispone de modo thinking, visión multimodal ni audio.

## Casos de uso

- Segmentación de escenas de conducción en investigación: el modelo permite generar mapas densos de clase sobre imágenes de BDD100K y comparar contra el baseline oficial de Berkeley, con la ventaja de que el espejo incluye las predicciones originales y las puntuaciones para auditoría.
- Preetiquetado de datasets de tráfico: dado su coste de inferencia bajo (0,120 s/imagen en una RTX 4070 SUPER), puede usarse para generar máscaras iniciales que luego se revisan manualmente, reduciendo el esfuerzo de anotación en proyectos de percepción.
- Análisis de vídeo de tráfico: `infer.py` acepta ficheros de vídeo, de modo que el modelo puede procesar secuencias completas y producir mapas de clase por fotograma para estudiar la evolución de la escena (por ejemplo, ocupación de carril o presencia de peatones).
- Docencia y formación en visión por computador: al ser un PSPNet clásico con entorno fijado (torch 2.0.1, mmcv-full 1.7.2, mmsegmentation 0.30.0, Python 3.10), sirve como ejemplo reproducible de pipeline de segmentación semántica con MMSegmentation.
- Validación de pipelines de segmentación propios: el espejo permite comparar la salida de un modelo nuevo contra un baseline estable y verificado (mIoU 61,94 en validación según la verificación del autor), útil en pruebas de regresión.
- Demostraciones en vivo: el modo webcam (`python infer.py 0 --show`) permite mostrar la segmentación en tiempo real sobre una cámara, adecuado para prototipos y presentaciones.
- Análisis de condiciones diurnas y nocturnas: el banner de demostración del repositorio incluye clips de día y de noche, lo que refleja que el modelo se ha probado en ambos regímenes de iluminación.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo sobre BDD100K (19 clases), según el `model-index` y la model card:

| Metrica | Valor |
|---|---|
| mIoU validación (reportado por Berkeley) | 61,69 |
| mIoU test (reportado por Berkeley) | 54,95 |
| mIoU validación (predicciones de Berkeley recomputadas por el autor del espejo) | 61,80 |
| mIoU validación (esta copia, GPU) | 61,94 |

Notas del autor: la validación de BDD100K tiene 1.000 imágenes y el test 2.000. Las filas recomputadas usan una única matriz de confusión sobre las 1.000 imágenes de validación del release `sem_seg` de 2018. El autor señala que las puntuaciones de Berkeley listan los valores por clase en el orden estándar bajo nombres de clase barajados (por ejemplo, el valor bajo `bicycle` corresponde al IoU de `car`). La verificación de pesos reporta 0 mapas de clase idénticos píxel a píxel a las predicciones de Berkeley, con un 0,28 % de píxeles diferentes en GPU y un 0,29 % en CPU, causa desconocida según el autor. No se han publicado otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 49 millones de parámetros y entradas de 769x769, el modelo cabe holgadamente en GPUs de consumo. El autor reporta ejecución en una RTX 4070 SUPER (12 GB) sin problemas.
- GPU recomendadas: RTX 4070 SUPER (medida reportada por el autor), y por tamaño cualquier GPU consumer moderna con al menos 8 GB de VRAM; también funciona en CPU (3,67 s/imagen con 8 hilos).
- Cabe en GPU consumer: sí, el modelo es pequeño (0,6 GB de repositorio) y no requiere GPUs de datacenter.
- Opciones de despliegue: MMSegmentation 0.30.0 con mmcv-full 1.7.2 y PyTorch 2.0.1 (entorno fijado en `env/requirements-cu118.txt` para GPU NVIDIA y `env/requirements-cpu.txt` para CPU); el script `infer.py` cubre imagen, carpeta, vídeo y webcam. No se documentan opciones de despliegue con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 0,120 s/imagen en RTX 4070 SUPER incluyendo decodificación JPEG; 3,67 s/imagen en CPU con 8 hilos.

## Comparativa con modelos similares

No se dispone en la información proporcionada de resultados de benchmarks de modelos alternativos sobre BDD100K, por lo que la comparación numérica no está disponible. A modo cualitativo, los modelos de la misma categoría serían otros checkpoints de segmentación semántica de escenas de conducción (por ejemplo, variantes DeepLabv3+ o SegFormer entrenadas sobre BDD100K), pero no se aportan sus métricas ni especificaciones en esta ficha para no inventar datos.

| Modelo | Parametros | Contexto/entrada | mIoU BDD100K val | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PSPNet R50-D8 (este modelo) | 49.034.374 | 1280x720 con ventana deslizante | 61,69 (reportado) / 61,94 (verificado) | bdd100k (investigación) | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia restrictiva: la licencia BDD100K permite uso educativo, de investigación y sin ánimo de lucro; el uso comercial requiere autorización adicional y no está cubierto por esta licencia.
- Modelo de visión sin capacidades de lenguaje: no procesa texto, no soporta tool calling ni agentes, y no debe presentarse como un modelo de propósito general.
- Dominio limitado: entrenado exclusivamente sobre BDD100K (escenas de conducción diurnas y nocturnas en entornos urbanos y de carretera); su rendimiento fuera de ese dominio (interiores, imágenes aéreas, otros países) no está documentado.
- Riesgo de degradación en condiciones no vistas: el autor no reporta métricas desagregadas por condición meteorológica, iluminación u hora del día, por lo que no se puede cuantificar su robustez en lluvia, nieve o deslumbramiento.
- Discrepancias numéricas no explicadas: la verificación del espejo encuentra un 0,28 % de píxeles distintos respecto a las predicciones de Berkeley y los ficheros de puntuaciones originales tienen nombres de clase barajados; conviene no tomar las cifras por clase como referencia fiable sin recomputarlas.
- Falsos negativos en clases minoritarias: con 7.000 imágenes de entrenamiento y 19 clases, las clases poco frecuentes (train, rider, motorcycle) tienden a tener IoU bajo; el autor no publica el desglose por clase.
- Sin cuantizaciones documentadas: no se ofrecen versiones GGUF, ONNX ni int8, lo que limita el despliegue en entornos sin PyTorch o con requisitos de memoria muy ajustados.
- Entorno antiguo: las dependencias fijadas (torch 2.0.1, mmcv-full 1.7.2, mmsegmentation 0.30.0, Python 3.10) pueden entrar en conflicto con stacks modernos y requerir un entorno virtual aislado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-mmseg-pspnet-r50-d8-769x769-40k
- Dataset asociado: https://huggingface.co/datasets/dronefreak/BDD100K-Semantic-Segmentation
- Licencia del modelo: https://huggingface.co/dronefreak/bdd100k-mmseg-pspnet-r50-d8-769x769-40k/blob/main/LICENSE.txt
- Paper de PSPNet (CVPR 2017): https://arxiv.org/abs/1612.01105
- Paper de BDD100K (CVPR 2020): https://arxiv.org/abs/1805.04687 (referencia de la cita incluida en la model card)
- Checkpoint original de Berkeley: http://128.32.162.150/bdd100k/models/mmseg/
