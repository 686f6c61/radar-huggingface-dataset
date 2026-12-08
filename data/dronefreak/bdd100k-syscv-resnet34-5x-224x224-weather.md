# dronefreak/bdd100k-syscv-resnet34-5x-224x224-weather

## Resumen

El modelo `dronefreak/bdd100k-syscv-resnet34-5x-224x224-weather` es un clasificador de imágenes basado en ResNet-34 que asigna a cada fotograma de escena de conducción una única etiqueta meteorológica entre siete posibles: rainy, snowy, clear, overcast, undefined, partly cloudy y foggy. Lo desarrolla el usuario dronefreak como espejo (mirror) del modelo original del zoo de modelos BDD100K de SysCV (ETH Zurich), cuyos pesos dejaron de estar disponibles al caer el host `dl.cv.ethz.ch`; los pesos se recuperaron de una captura de Wayback Machine del 29 de enero de 2025 y se verificaron contra los checksums MD5 originales.

El modelo resuelve una tarea acotada pero crítica en pipelines de conducción autónoma y análisis de vídeo: el etiquetado automático de condiciones meteorológicas por fotograma, que condiciona la selección de datos, la validación de percepción y la estratificación de métricas. No es un modelo generativo ni un LLM: es un clasificador convolucional clásico de 21,3 millones de parámetros, con entrada de 224x224 píxeles y salida de 7 clases, entrenado sobre el split de entrenamiento de BDD100K (70.000 imágenes).

Su relevancia actual es doble: por un lado, preserva un checkpoint que ya no se puede descargar de su origen y lo publica con un entorno fijado (PyTorch 2.0.1, mmcv-full 1.7.2, mmcls 0.25.0, Python 3.10) y un script de inferencia reproducible; por otro, ofrece una verificación exhaustiva sobre las 10.000 imágenes de validación que reproduce exactamente las predicciones de SysCV. La licencia BDD100K restringe el uso a fines educativos, de investigación y sin ánimo de lucro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-34 (CNN con conexiones residuales) + LinearClsHead, librería mmcls |
| Parametros totales | 21.305.287 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 224x224 píxeles) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors de precisión completa; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no aplica (clasificación visual; las etiquetas de clase están en inglés) |
| Licencia | BDD100K (uso educativo, investigación y sin ánimo de lucro); la config de SysCV es Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, mismos tensores que el `.pth` original); carga con `torch.load(weights_only=True)` |

## Arquitectura y entrenamiento

El modelo es una red neuronal convolucional ResNet-34 según el paper *Deep Residual Learning for Image Recognition* (CVPR 2016), con una cabeza de clasificación lineal (`LinearClsHead`) de 7 salidas. La entrada se procesa redimensionando el lado corto a 256 píxeles (una imagen 1280x720 pasa a 455x256) y aplicando un recorte central de 224x224, con normalización RGB según media y desviación estándar de ImageNet. El backbone no tiene inicialización preentrenada declarada en la configuración.

El entrenamiento se realizó sobre el split de entrenamiento de BDD100K (70.000 imágenes) durante 60 épocas (programa "5x"), con SGD de lr 0.1, momentum 0.9, weight decay 0.0001, batch de 128 (4 GPU x 32 imágenes), decaimiento del learning rate en las épocas 30 y 45, y aumento de datos consistente en recortes aleatorios redimensionados a 224x224 y volteos horizontales. No se documenta RLHF, DPO ni ninguna innovación de decodificación; es un clasificador supervisado convencional. La verificación publicada confirma que los pesos cargan de forma estricta en la configuración de SysCV y que las puntuaciones por clase coinciden con las predicciones originales con un margen de 1e-06.

## Capacidades

- Clasificación de imágenes de escenas de conducción en 7 clases meteorológicas (rainy, snowy, clear, overcast, undefined, partly cloudy, foggy).
- Etiquetado por fotograma de vídeo: el script `infer.py` acepta imágenes sueltas, carpetas de imágenes, archivos de vídeo y webcam.
- Salida de la etiqueta ganadora y de todas las puntuaciones por clase en JSON (`--json out.json`).
- Inferencia en GPU (CUDA 11.8) y en CPU con entornos de requisitos separados.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto.
- No tiene capacidades multilingües ni de visión general: está especializado en un único dominio visual y una única taxonomía de etiquetas.

## Casos de uso

- Etiquetado automático de datasets de conducción: clasificar por meteorología grandes volúmenes de fotogramas antes de entrenar modelos de percepción, con 0,005 s por imagen en una RTX 4070 SUPER (incluida la decodificación JPEG).
- Estratificación de métricas de validación: separar los resultados de un detector o segmentador por condición meteorológica para detectar degradación en lluvia o nieve.
- Filtrado y curado de datos: seleccionar únicamente fotogramas despejados o únicamente nocturnos con niebla para construir subconjuntos de entrenamiento controlados.
- Análisis de vídeo de flotas o dashcams: procesar archivos de vídeo completos con `infer.py` y generar una traza temporal de condiciones meteorológicas por clip.
- Monitorización en tiempo real con webcam: usar el modo `python infer.py 0 --show` para etiquetar en directo la escena captada por una cámara, útil en prototipos de sistemas embebidos de vehículo.
- Reproducción de experimentos académicos: al replicar exactamente las predicciones de SysCV sobre las 10.000 imágenes de validación, sirve como línea base fiable en comparativas de tagging sobre BDD100K.
- Preprocesado en pipelines de MLOps: integrar el clasificador como etapa previa que enruta imágenes a modelos especializados según la condición meteorológica detectada.

## Benchmarks y rendimiento

Resultados declarados por el autor (procedentes de los ficheros de puntuaciones de SysCV; precisión, recall y F1 son medias macro sobre las 7 clases, incluida `undefined`):

| Split | Top-1 accuracy (%) | Precision (%) | Recall (%) | F1 (%) |
|---|---|---|---|---|
| val | 81,61 | 72,52 | 63,19 | 65,39 |
| test | 81,06 | 70,96 | 63,27 | 65,86 |

El autor indica que la métrica de validación no está verificada de forma independiente en el model-index, pero sí documenta una comprobación propia: sobre las 10.000 imágenes de validación en una RTX 4070 SUPER (CUDA 11.8, TF32 desactivado) obtiene la misma etiqueta que las predicciones de SysCV para todas las imágenes, con puntuaciones por clase dentro de 1e-06, y un 81,61 % de top-1. En CPU, sobre 20 imágenes de validación, obtiene las mismas etiquetas con la misma tolerancia.

## Requisitos de hardware

- VRAM estimada: muy baja; el modelo tiene 21,3 millones de parámetros (unos 85 MB en fp32) y el repositorio completo ocupa 0,2 GB.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA 11.8; el autor reporta 0,005 s por imagen en una RTX 4070 SUPER, incluida la decodificación JPEG.
- Cabe holgadamente en GPU de consumo: RTX 4090, RTX 4070 SUPER, RTX 3060 y similares; también en CPU.
- CPU: 0,02 s por imagen con 8 hilos.
- Despliegue: el repositorio incluye un entorno fijado con `uv` (`env/requirements-cu118.txt` para GPU y `env/requirements-cpu.txt` para CPU) y el script `infer.py`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Throughput aproximado: unas 200 imágenes por segundo en RTX 4070 SUPER y unas 50 imágenes por segundo en CPU de 8 hilos, según los tiempos por imagen reportados.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Tarea | Top-1 (BDD100K val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (ResNet-34, 5x, 224x224) | ResNet-34 + LinearClsHead | 21,3 M | Weather tagging (7 clases) | 81,61 % | BDD100K (no comercial) | Hugging Face (espejo verificado) |
| Otros modelos del zoo SysCV BDD100K | ResNet y variantes de tagging | no disponible | Tagging (weather, scene, timeofday) | no disponible en la información proporcionada | Apache-2.0 (config) / BDD100K (datos) | El host original `dl.cv.ethz.ch` está caído |
| Clasificadores ImageNet genéricos (p. ej. ResNet-34 torchvision) | ResNet-34 | 21,8 M | Clasificación ImageNet (1000 clases) | no aplica a BDD100K | BSD-3-Clause | Ampliamente disponible |

No se dispone de resultados comparables de otros modelos de tagging meteorológico sobre BDD100K en la información proporcionada, por lo que la comparación cuantitativa con alternativas de la misma tarea queda como no disponible.

## Limitaciones y advertencias

- Licencia BDD100K: uso educativo, de investigación y sin ánimo de lucro; el uso comercial no está permitido sin autorización adicional.
- Modelo de dominio muy estrecho: solo clasifica meteorología en escenas de conducción; no es un clasificador de imágenes general ni un modelo de lenguaje.
- Una única etiqueta por imagen entre 7 clases, con una clase `undefined` que absorbe casos ambiguos; el recall macro (63,19 % en validación) es notablemente inferior a la accuracy, lo que indica confusión entre clases minoritarias.
- Riesgo de degradación fuera de la distribución de BDD100K (otras geografías, cámaras, resoluciones o condiciones extremas no representadas en el dataset).
- El backbone no declara inicialización preentrenada en la configuración, lo que puede limitar la generalización frente a variantes con transferencia desde ImageNet.
- Dependencia de un entorno antiguo y fijado (PyTorch 2.0.1, mmcv-full 1.7.2, mmcls 0.25.0, Python 3.10); la integración con stacks modernos requiere adaptación.
- Los pesos originales solo están disponibles a través de este espejo y de una captura de Wayback Machine; la procedencia depende de la verificación MD5 documentada por el autor.
- No se documentan sesgos demográficos ni geográficos específicos más allá de los inherentes al dataset BDD100K.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-syscv-resnet34-5x-224x224-weather
- Repositorio del zoo de modelos BDD100K de SysCV (ETH Zurich): https://github.com/SysCV/bdd100k-models/tree/main/tagging
- Configuración original de SysCV: https://github.com/SysCV/bdd100k-models/blob/0935a8a3eb4c7442efdce2a8ce4b93fbe585be15/tagging/configs/weather/resnet34_5x_224x224_weather_tag_bdd100k.py
- Licencia BDD100K: https://huggingface.co/dronefreak/bdd100k-syscv-resnet34-5x-224x224-weather/blob/main/LICENSE.txt
- Paper del backbone (ResNet, CVPR 2016): https://arxiv.org/abs/1512.03385
- Dataset BDD100K en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
