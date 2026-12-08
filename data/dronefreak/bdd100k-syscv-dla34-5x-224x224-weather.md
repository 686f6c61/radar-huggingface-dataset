# dronefreak/bdd100k-syscv-dla34-5x-224x224-weather

## Resumen

DLA-34 Weather Tagging es un clasificador de imágenes especializado en etiquetado meteorológico de escenas de conducción, entrenado sobre el dataset BDD100K. Lo desarrolla el grupo SysCV de ETH Zurich como parte de su model zoo de referencia para BDD100K, y esta réplica concreta la publica el usuario dronefreak en Hugging Face ante la caída del host original de SysCV (`dl.cv.ethz.ch`), recuperando los pesos desde la Wayback Machine. Asigna a cada fotograma una única etiqueta entre siete clases: rainy, snowy, clear, overcast, undefined, partly cloudy y foggy.

El modelo emplea la arquitectura Deep Layer Aggregation (DLA-34) con una cabeza de clasificación ClsHead, con 15,29 millones de parámetros y una entrada de 224x224 píxeles (recorte central tras redimensionar el lado corto a 256). No es un modelo de lenguaje: es un clasificador de visión puro, implementado sobre mmcls 0.25.0 y entrenado durante 60 épocas sobre las 70.000 imágenes del split de entrenamiento de BDD100K.

Su relevancia es práctica: cubre una tarea auxiliar habitual en pipelines de conducción autónoma (el "weather tagging" del benchmark BDD100K), es muy ligero (repo de 0,1 GB) y rápido (0,005 s/imagen en una RTX 4070 SUPER), y la réplica incluye verificación estricta contra las predicciones originales de SysCV. Resulta útil como componente de preprocesado o etiquetado automático de datasets de escenas de tráfico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DLA-34 (Deep Layer Aggregation, CVPR 2018) con ClsHead |
| Parámetros totales | 15.290.679 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 224x224 px) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | BDD100K (uso educativo, investigación y sin ánimo de lucro); código de SysCV Apache-2.0 |
| Formato de pesos | safetensors (equivalente al `.pth` original) |

## Arquitectura y entrenamiento

DLA-34 es una red convolucional que agrega semántica y resolución de forma jerárquica mediante bloques de agregación profunda e iterativa, en lugar de una simple concatenación de niveles como en FPN. Sobre el backbone se monta una cabeza de clasificación ClsHead de mmcls que produce una distribución sobre las siete clases meteorológicas. El modelo no fija inicialización de backbone en la configuración original.

El entrenamiento usa las 70.000 imágenes del split train de BDD100K durante 60 épocas (programa 5x), con SGD (lr 0,1, momentum 0,9, weight decay 0,0001), decaimiento de learning rate en las épocas 30 y 45, batch de 128 (4 GPUs x 32) y aumentación de datos basada en recortes aleatorios redimensionados a 224x224 y volteos horizontales. En inferencia se redimensiona el lado corto a 256 (1280x720 pasa a 455x256) y se aplica un recorte central de 224x224, con normalización ImageNet en RGB. No se documenta RLHF ni ajuste por preferencias, al no tratarse de un modelo generativo.

## Capacidades

- Clasificación de imágenes en siete clases meteorológicas: rainy, snowy, clear, overcast, undefined, partly cloudy y foggy.
- Procesamiento de imágenes sueltas, carpetas de imágenes, vídeos y flujo de webcam mediante el script `infer.py` incluido.
- Salida de la etiqueta predicha y de las puntuaciones de todas las clases por imagen o fotograma (opción `--json`).
- Etiquetado automático de datasets de escenas de conducción a gran escala.
- Funciona en GPU (CUDA 11.8) y en CPU (verificado con 20 imágenes de validación).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un clasificador de visión cerrado.

## Casos de uso

- Etiquetado automático de datasets de conducción: el modelo asigna una etiqueta meteorológica a cada imagen de un corpus de tráfico, lo que permite preanotar grandes volúmenes y reducir el trabajo manual de revisión.
- Preprocesado condicional en pipelines de percepción: la etiqueta de clima puede enrutar cada fotograma hacia modelos de detección o segmentación especializados (por ejemplo, un detector entrenado para lluvia o nieve), mejorando la robustez del sistema completo.
- Monitorización de flotas y cámaras de tráfico: procesar flujos de vídeo de cámaras en carretera para generar estadísticas de condiciones meteorológicas por franja horaria o ubicación, con 0,005 s/imagen en una RTX 4070 SUPER.
- Filtrado y curación de datasets: seleccionar subconjuntos equilibrados por clima (por ejemplo, extraer todas las imágenes con nieve o niebla) para entrenar o evaluar otros modelos.
- Validación de réplicas y reproducibilidad: al incluir MD5 de pesos, predicciones de validación archivadas y verificación estricta contra SysCV, sirve como referencia para comprobar la integridad de pipelines de inferencia en mmcls.
- Análisis de escenas nocturnas y diurnas: el demo incluido muestra el etiquetado sobre clips de día y de noche, útil para estudiar el comportamiento del clasificador en condiciones de iluminación adversas.
- Componente en sistemas de vehículo autónomo a bordo: su tamaño reducido (15,29 M de parámetros) y su latencia (0,02 s/imagen en 8 hilos de CPU) permiten integrarlo incluso en entornos con recursos limitados.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (procedentes de los ficheros de puntuaciones de SysCV; precisión, recall y F1 son medias macro sobre las 7 clases, incluida `undefined`):

| Split | Top-1 accuracy | Precisión | Recall | F1 |
|---|---|---|---|---|
| val | 81,35 | 79,46 | 62,67 | 65,09 |
| test | 81,24 | 75,21 | 63,12 | 66,00 |

El autor indica que la métrica de validación está verificada contra las predicciones de SysCV para las 10.000 imágenes del split, con puntuaciones de clase dentro de 2e-06 y accuracy idéntica del 81,35%. No se han publicado en la información disponible resultados comparativos con otros modelos en la misma tabla.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, en torno a 0,5-1 GB con batch pequeño, dado el tamaño de 15,29 M de parámetros y la entrada de 224x224.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA 11.8; verificado en una RTX 4070 SUPER. Una A100 o H100 no aportan ventaja significativa por el reducido coste computacional.
- Cabe en cualquier GPU de consumo actual, incluidas GTX 1650, RTX 3050, RTX 4060 y superiores; también funciona en CPU.
- Opciones de despliegue: el repo incluye `infer.py` con entorno fijado (torch 2.0.1, mmcv-full 1.7.2, mmcls 0.25.0, Python 3.10) y requirements para CUDA 11.8 o CPU; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un clasificador de visión).
- Latencia y throughput: 0,005 s/imagen en RTX 4070 SUPER (incluida decodificación JPEG) y 0,02 s/imagen en 8 hilos de CPU, según el autor.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de otros modelos de etiquetado meteorológico sobre BDD100K con los que comparar parámetros, contexto o rendimiento. La model card solo referencia el model zoo de SysCV, que agrupa variantes de la misma tarea; no se detallan sus cifras. Por tanto, la comparativa cuantitativa se considera no disponible.

## Limitaciones y advertencias

- Licencia BDD100K: uso educativo, de investigación y sin ánimo de lucro; el uso comercial requiere revisar los términos del dataset original y del código de SysCV (Apache-2.0).
- Es un clasificador cerrado de siete clases; no genera texto ni razona, por lo que no debe presentarse como un modelo de lenguaje.
- El rendimiento puede degradarse en condiciones visuales alejadas de la distribución de BDD100K (cámaras no automovilísticas, ángulos inusuales, imágenes sintéticas).
- El recall macro es relativamente bajo (62,67% en validación), lo que indica que algunas clases, probablemente las minoritarias como foggy o undefined, se detectan con dificultad.
- Riesgo de etiquetas erróneas en escenas ambiguas (por ejemplo, transiciones entre lluvia y niebla) y dependencia de la calidad y resolución de la imagen de entrada.
- Los pesos originales proceden de la Wayback Machine al estar caído el host de SysCV; la réplica incluye verificación por MD5, pero conviene comprobar la integridad en despliegues propios.
- No se documentan sesgos geográficos o demográficos específicos más allá de los inherentes al dataset BDD100K (escenas de conducción de determinadas regiones).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-syscv-dla34-5x-224x224-weather
- Configuración original de SysCV: https://github.com/SysCV/bdd100k-models/blob/0935a8a3eb4c7442efdce2a8ce4b93fbe585be15/tagging/configs/weather/dla34_5x_224x224_weather_tag_bdd100k.py
- Model zoo de SysCV (tagging): https://github.com/SysCV/bdd100k-models/tree/main/tagging
- Paper de DLA (Deep Layer Aggregation, CVPR 2018): https://arxiv.org/abs/1707.06484
- Dataset BDD100K en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
- Licencia: https://huggingface.co/dronefreak/bdd100k-syscv-dla34-5x-224x224-weather/blob/main/LICENSE.txt
