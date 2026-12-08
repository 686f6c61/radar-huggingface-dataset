# dronefreak/bdd100k-syscv-vgg16-5x-224x224-weather

## Resumen

El modelo `dronefreak/bdd100k-syscv-vgg16-5x-224x224-weather` es un clasificador de imágenes basado en VGG-16, entrenado para asignar una etiqueta meteorológica a cada fotograma de escenas de conducción del dataset BDD100K. Lo publica el usuario dronefreak como espejo del zoo de modelos de SysCV (ETH Zurich), cuyo host `dl.cv.ethz.ch` está fuera de servicio; los pesos proceden de una captura de Wayback Machine del 29 de enero de 2025 y la configuración y resultados del repositorio GitHub de SysCV. El modelo no es un LLM ni un modelo generativo: es una red convolucional de clasificación de imágenes con 134.289.223 parámetros.

El problema que resuelve es acotado y concreto: dado un fotograma de una escena de tráfico (resolución original 1280x720), devuelve una de siete etiquetas de tiempo atmosférico (`rainy`, `snowy`, `clear`, `overcast`, `undefined`, `partly cloudy`, `foggy`). Es relevante para pipelines de percepción en conducción autónoma que necesitan condicionar el comportamiento del sistema según las condiciones meteorológicas, y como pieza de referencia reproducible de un modelo cuyo alojamiento original ya no está disponible.

La arquitectura es VGG-16 (paper ICLR 2015, arXiv:1409.1556) con una cabeza de clasificación `ClsHead` de mmcls. Se entrenó sobre las 70.000 imágenes del split de entrenamiento de BDD100K durante 60 épocas (configuración "5x"), con entrada de 224x224 y aumentación por recorte aleatorio y volteo horizontal. La ventana de contexto, los idiomas y el soporte de tool calling no aplican a este tipo de modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VGG-16 (red convolucional) con ClsHead de mmcls |
| Parametros totales | 134.289.223 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificacion de imagenes) |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precision completa) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | bdd100k (uso educativo, investigacion y sin animo de lucro); la config de SysCV es Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`), equivalente al `.pth` original; `config.json` y `original_config.py` |

## Arquitectura y entrenamiento

VGG-16 es una red convolucional profunda formada por bloques de convoluciones 3x3 con activaciones ReLU y max-pooling, seguida de capas totalmente conectadas y una cabeza de clasificación. En esta implementación se usa la variante de mmclassification (`mmcls` 0.25.0) con `ClsHead`, que produce puntuaciones para las siete clases meteorológicas. El backbone no tiene inicialización preentrenada declarada en la configuración: se entrena desde cero sobre BDD100K.

El entrenamiento usa el split de entrenamiento de BDD100K (70.000 imágenes) durante 60 épocas, con SGD de tasa de aprendizaje 0,01, momento 0,9, weight decay 0,0001, decaimiento de la tasa en las épocas 30 y 45, y batch de 128 (4 GPUs x 32 imágenes). La aumentación consiste en recortes aleatorios redimensionados a 224x224 y volteos horizontales. En inferencia, el lado corto se lleva a 256 (1280x720 pasa a 455x256) y se aplica un recorte central de 224x224, con normalización media y desviación típica de ImageNet en RGB. El autor verificó que los pesos cargan de forma estricta en la configuración de SysCV y que las predicciones coinciden con las de referencia (misma etiqueta en las 10.000 imágenes de validación, puntuaciones dentro de 2e-06 en GPU y 4e-07 en CPU); el MD5 de los pesos coincide con el archivo de SysCV.

## Capacidades

- Clasificación de imágenes en siete clases meteorológicas: `rainy`, `snowy`, `clear`, `overcast`, `undefined`, `partly cloudy`, `foggy`.
- Procesamiento de imágenes sueltas, carpetas de imágenes, archivos de vídeo y webcam mediante `infer.py`.
- Salida de la etiqueta ganadora y de las puntuaciones de todas las clases por imagen o fotograma (`--json`).
- Funciona tanto en GPU (CUDA 11.8) como en CPU.
- No soporta tool calling, agentes, razonamiento multi-paso, generación de texto, código, matemáticas ni visión general más allá de la clasificación.
- No tiene capacidades multilingües ni modo de razonamiento: no es un modelo de lenguaje.

## Casos de uso

- Etiquetado automático de datasets de conducción: procesar lotes de fotogramas de BDD100K o de grabaciones propias para anotar la condición meteorológica de cada imagen y construir subconjuntos filtrados por tiempo (por ejemplo, todos los fotogramas con lluvia) para entrenar o evaluar otros modelos.
- Enrutado condicional en pipelines de percepción: usar la etiqueta meteorológica como señal para activar o desactivar módulos específicos (detectores entrenados para nieve, ajustes de exposición, umbrales de confianza distintos) en un sistema de asistencia a la conducción.
- Monitorización de flotas y análisis de vídeo a posteriori: clasificar los fotogramas de grabaciones de vehículos para generar estadísticas de exposición a condiciones adversas por ruta o franja horaria.
- Control de calidad de datasets: detectar imágenes mal etiquetadas o con clase `undefined` para revisión manual, aprovechando las puntuaciones por clase que emite `infer.py`.
- Reproducción de investigación: servir como referencia reproducible del zoo de modelos de SysCV cuando el host original no está disponible, útil para comparar implementaciones o validar entornos.
- Prototipado rápido en CPU: con 0,09 s por imagen en 8 hilos de CPU, permite integrar la clasificación meteorológica en scripts o servicios ligeros sin GPU dedicada.
- Demos y visualizaciones: generar banners o vídeos anotados con la etiqueta meteorológica por fotograma, como el que incluye la model card sobre dos clips de validación de BDD100K (día y noche).

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (procedentes de los archivos de puntuaciones de SysCV). Accuracy en %, precisión, recall y F1 son medias macro sobre las 7 clases, incluida `undefined`.

| Split | Top-1 accuracy | Precision | Recall | F1 |
|---|---|---|---|---|
| val | 80,77 | 64,15 | 61,26 | 62,49 |
| test | 80,70 | 63,89 | 60,49 | 61,92 |

Rendimiento de inferencia declarado: 0,007 s por imagen en una RTX 4070 SUPER (incluida la decodificación JPEG) y 0,09 s por imagen en CPU con 8 hilos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 134,3 millones de parámetros en precisión completa (FP32) los pesos ocupan aproximadamente 537 MB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer con 4 GB o más.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA 11.8; el autor verificó en una RTX 4070 SUPER. Para lotes grandes, A100 o H100 no son necesarias pero acelerarían el throughput.
- Cabe en GPU consumer: sí, en cualquier tarjeta con al menos unos pocos GB de VRAM (RTX 3060, RTX 4070, etc.).
- Despliegue: el repositorio incluye `infer.py` y entornos fijados (`env/requirements-cu118.txt` para GPU, `env/requirements-cpu.txt` para CPU) con torch 2.0.1, mmcv-full 1.7.2, mmcls 0.25.0 y Python 3.10. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 0,007 s/imagen en RTX 4070 SUPER y 0,09 s/imagen en CPU de 8 hilos, según el autor.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de otros modelos de etiquetado meteorológico sobre BDD100K para comparar parámetros, contexto, rendimiento o licencia. El zoo de modelos de SysCV incluye otras configuraciones de tagging, pero sus resultados no se detallan aquí.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (VGG-16 weather tagging) | 134.289.223 | no aplica | 80,77 % top-1 en val | bdd100k | Hugging Face (espejo) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia BDD100K: uso educativo, de investigación y sin ánimo de lucro. El uso comercial requiere revisar los términos del archivo `LICENSE.txt`; la configuración de SysCV es Apache-2.0, pero los pesos derivan de un dataset con licencia restrictiva.
- El modelo solo clasifica tiempo atmosférico; no detecta objetos, no segmenta, no genera texto y no razona. Cualquier expectativa de capacidades de un LLM es incorrecta.
- La clase `undefined` forma parte del conjunto de etiquetas y afecta a las métricas macro: la precisión y el recall macro (64,15 y 61,26 en validación) son notablemente inferiores a la accuracy top-1, lo que indica desequilibrio entre clases y confusión en clases minoritarias.
- Riesgo de degradación fuera de distribución: entrenado exclusivamente con BDD100K (escenas de conducción diurnas y nocturnas de un conjunto geográfico limitado); su comportamiento en otras cámaras, países o condiciones extremas no está documentado.
- No hay información sobre sesgos demográficos o geográficos más allá de lo que implica el dataset de origen.
- El host original de los pesos (`dl.cv.ethz.ch`) está caído; la reproducibilidad depende de este espejo y de la captura de Wayback Machine.
- El entorno está fijado a versiones antiguas (torch 2.0.1, mmcv-full 1.7.2, mmcls 0.25.0, Python 3.10), lo que puede complicar la integración en stacks modernos.
- No se han publicado resultados de benchmarks adicionales más allá de los declarados por el autor en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-syscv-vgg16-5x-224x224-weather
- Repositorio de modelos de SysCV (tagging): https://github.com/SysCV/bdd100k-models/tree/main/tagging
- Configuración original de SysCV: https://github.com/SysCV/bdd100k-models/blob/0935a8a3eb4c7442efdce2a8ce4b93fbe585be15/tagging/configs/weather/vgg16_5x_224x224_weather_tag_bdd100k.py
- Paper de VGG: https://arxiv.org/abs/1409.1556
- Licencia BDD100K: https://huggingface.co/dronefreak/bdd100k-syscv-vgg16-5x-224x224-weather/blob/main/LICENSE.txt
- Dataset BDD100K en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
- Demo (vídeo de ejemplo): https://huggingface.co/dronefreak/bdd100k-syscv-vgg16-5x-224x224-weather/resolve/main/assets/demo_banner.mp4
