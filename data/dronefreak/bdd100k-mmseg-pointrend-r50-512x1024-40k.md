# dronefreak/bdd100k-mmseg-pointrend-r50-512x1024-40k

## Resumen

Este repositorio no contiene un modelo de lenguaje, sino un checkpoint de segmentación semántica de imágenes para conducción autónoma. Se trata de una implementación de PointRend con backbone ResNet-50 y cabeza Semantic FPN, entrenada sobre el conjunto de datos BDD100K (19 clases) por el grupo de Berkeley en 2021 y espejada aquí junto con sus predicciones de validación, un entorno de dependencias fijado y un script `infer.py`. El checkpoint se guardó el 18 de junio de 2021 con mmsegmentation 0.14.1 tras 40.000 iteraciones.

El modelo resuelve la tarea de asignar una clase semántica a cada píxel de una escena de conducción (calzada, acera, vehículo, peatón, señal de tráfico, etc.), lo que resulta relevante para percepción en vehículos autónomos, análisis de escenas urbanas y pipelines de etiquetado asistido. Su interés práctico radica en que es una réplica verificada de un checkpoint oficial cuyos pesos originales estaban alojados en un servidor de Berkeley de disponibilidad incierta, y en que incluye las predicciones de referencia para reproducibilidad.

El repositorio es pequeño (0,4 GB) y el modelo tiene 28.770.159 parámetros. No es un modelo generativo ni conversacional: no procesa texto ni mantiene diálogo. Su entrada es una imagen RGB y su salida es un mapa de etiquetas por píxel.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PointRend con backbone ResNet-50 y cabeza Semantic FPN (segmentación semántica) |
| Parametros totales | 28.770.159 (dato real de safetensors) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 1280 x 720) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y `.pth`; no se documentan cuantizaciones) |
| Idiomas soportados | no aplica (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | BDD100K (uso educativo, investigación y sin ánimo de lucro) |
| Formato de pesos | safetensors (`model.safetensors`), mismos tensores que el `.pth` original |

## Arquitectura y entrenamiento

PointRend trata la segmentación como un problema de renderizado: parte de una predicción densa de baja resolución (Semantic FPN sobre ResNet-50) y refina adaptativamente en puntos seleccionados de la frontera entre regiones, donde la incertidumbre es mayor. El backbone se inicializa desde `open-mmlab://resnet50_v1c`. La entrada es la imagen completa a 1280 x 720 en RGB con normalización ImageNet.

El entrenamiento usó el split `sem_seg` de BDD100K (7.000 imágenes), 40.000 iteraciones con SGD (lr 0,01, momentum 0,9, weight decay 0,0005, política poly), 2 imágenes por GPU, reescalado a 1280 x 720 con ratio entre 0,5 y 2,0, recortes de 512 x 1024 y volteos. No se documenta RLHF, DPO ni etapas de ajuste posteriores, algo esperable en un modelo discriminativo de visión. El checkpoint se guardó con mmsegmentation 0.14.1+2603216.

## Capacidades

- Segmentación semántica densa de escenas de conducción en 19 clases (orden definido en `config.json`).
- Procesamiento de imágenes sueltas, carpetas de imágenes, vídeo y webcam mediante `infer.py`.
- Generación opcional de máscaras PNG con identificadores de clase (0-18) mediante la opción `--masks`.
- Inferencia en GPU (CUDA 11.8) y en CPU, con entornos de dependencias separados.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de razonamiento, visión generativa, audio ni generación de texto.

## Casos de uso

- Percepción para conducción autónoma: el modelo etiqueta píxeles de calzada, acera, vehículos y peatones en imágenes de 1280 x 720, adecuado como módulo de segmentación en pilas de percepción que operan sobre BDD100K.
- Etiquetado asistido de datos: al producir máscaras por clase, puede preanotar nuevos fotogramas de conducción y reducir el trabajo manual de revisión en pipelines de anotación.
- Análisis de escenas urbanas: permite cuantificar la proporción de superficie de calzada, acera o vegetación en imágenes de ciudad para estudios de movilidad o accesibilidad.
- Evaluación y reproducción de investigación: al incluir las predicciones de validación de Berkeley y un entorno fijado, sirve como referencia para comparar variantes de segmentación con una línea base reproducible.
- Procesamiento de vídeo de dashcam: `infer.py` acepta archivos de vídeo y webcam, de modo que puede integrarse en prototipos de análisis de trayectos grabados.
- Docencia y aprendizaje de mmsegmentation: el repositorio incluye configuración original, pesos y script de inferencia, lo que lo hace útil para estudiar el flujo de trabajo de mmseg en un caso real.
- Validación de despliegues en hardware modesto: con 0,050 s/imagen en una RTX 4070 SUPER, es viable en estaciones de trabajo con GPU de consumo para pruebas de integración.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (mIoU en porcentaje sobre 19 clases; validación con 1.000 imágenes, test con 2.000):

| Modelo / ejecución | mIoU val | mIoU test |
|---|---|---|
| Berkeley, reportado | 59,85 | 53,14 |
| Predicciones de val de Berkeley, recalculadas aquí | 59,98 | no disponible |
| Esta copia (GPU) | 59,98 | no disponible |
| SysCV zoo, misma configuración (ejecución distinta) | 61,80 | 53,61 |

El autor advierte de que las filas recalculadas usan las 1.000 máscaras de validación del release `sem_seg` de 2018 con una única matriz de confusión sobre todas las imágenes, y que las predicciones propias de Berkeley dan un valor distinto al de su fichero de puntuaciones por causa desconocida. También señala que los ficheros de puntuaciones de Berkeley listan valores por clase en el orden estándar bajo nombres de clase desordenados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 28,77 M de parámetros y entradas de 1280 x 720, el consumo es moderado y cabe holgadamente en GPU de consumo.
- GPU recomendadas: el autor valida en una RTX 4070 SUPER (CUDA 11.8, TF32 desactivado); cualquier GPU NVIDIA compatible con CUDA 11.8 debería servir.
- Cabe en GPU de consumo: sí, según la validación del autor en RTX 4070 SUPER.
- Opciones de despliegue: mmsegmentation 0.30.0 con mmcv-full 1.7.2, torch 2.0.1 y Python 3.10 (entornos `requirements-cu118.txt` y `requirements-cpu.txt`); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 0,050 s/imagen en RTX 4070 SUPER incluyendo decodificación JPEG; 1,23 s/imagen en CPU con 8 hilos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | mIoU val (BDD100K) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (PointRend + R50 Semantic FPN) | 28,77 M | imagen 1280 x 720 | 59,85 (reportado) / 59,98 (recalculado) | BDD100K (no comercial) | Hugging Face, con predicciones de val |
| SysCV zoo, misma configuración (ejecución distinta) | no disponible | imagen 1280 x 720 | 61,80 | no disponible | pesos perdidos según el autor |
| Otras alternativas de segmentación semántica sobre BDD100K | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos sobre otros modelos comparables (por ejemplo, variantes DeepLab o SegFormer sobre BDD100K) que permitan una comparación cuantitativa adicional.

## Limitaciones y advertencias

- Licencia BDD100K: restringida a uso educativo, de investigación y sin ánimo de lucro; el uso comercial no está permitido sin autorización.
- Modelo de visión sin capacidades de lenguaje: no debe emplearse para tareas de texto, diálogo ni razonamiento.
- Dominio acotado a escenas de conducción de BDD100K; el rendimiento fuera de ese dominio (otras ciudades, condiciones meteorológicas o sensores) no está documentado.
- Solo 19 clases; las categorías no representadas en BDD100K no se segmentan.
- Riesgo de error en fronteras y objetos pequeños inherente a la segmentación semántica; no se documentan métricas por clase más allá de las advertencias del autor sobre los ficheros de puntuaciones.
- Discrepancias menores de reproducibilidad: 34 píxeles distintos en total sobre 1.000 imágenes en GPU y 5 píxeles en 20 imágenes en CPU, con causa desconocida.
- El autor señala que los ficheros de puntuaciones de Berkeley tienen nombres de clase desordenados, lo que puede inducir a error si se usan sin verificar.
- No se documentan sesgos demográficos ni geográficos más allá de la composición del dataset BDD100K.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/bdd100k-mmseg-pointrend-r50-512x1024-40k
- Licencia: https://huggingface.co/dronefreak/bdd100k-mmseg-pointrend-r50-512x1024-40k/blob/main/LICENSE.txt
- Paper del método (PointRend, CVPR 2020): https://arxiv.org/abs/1912.08193
- Dataset en Hugging Face: dronefreak/BDD100K-Semantic-Segmentation
- Checkpoint original de Berkeley: http://128.32.162.150/bdd100k/models/mmseg/
