# dronefreak/bdd100k-syscv-vgg13-5x-224x224-weather

## Resumen

El modelo `dronefreak/bdd100k-syscv-vgg13-5x-224x224-weather` es un clasificador de imágenes basado en VGG-13, entrenado para asignar una etiqueta meteorológica a cada fotograma de escenas de conducción del dataset BDD100K. Lo publica el usuario dronefreak como espejo (mirror) de los pesos originales del zoo de modelos de SysCV (ETH Zurich), cuyo servidor `dl.cv.ethz.ch` está fuera de línea; los pesos se recuperaron de una captura de Wayback Machine del 30 de enero de 2025. Resuelve una tarea acotada y concreta: el etiquetado automático de condiciones meteorológicas (rainy, snowy, clear, overcast, partly cloudy, foggy, undefined) en imágenes de tráfico, un paso habitual de preprocesado en pipelines de conducción autónoma y análisis de escenas.

Arquitectura convolucional clásica (VGG-13 con ClsHead), 128.979.527 parámetros, entrada de 224x224 píxeles y 7 clases de salida. No es un modelo generativo ni un LLM: no tiene contexto textual, tool calling ni capacidades multimodales más allá de la clasificación de imagen. Su interés actual es la reproducibilidad: el autor verifica que las etiquetas coinciden con las predicciones oficiales de SysCV en las 10.000 imágenes de validación, con diferencias de puntuación inferiores a 2e-06, y ofrece un entorno fijado (torch 2.0.1, mmcv-full 1.7.2, mmcls 0.25.0) junto con un script `infer.py` para imágenes, vídeo y webcam.

La relevancia práctica es doble: por un lado, conserva un checkpoint que de otro modo se habría perdido; por otro, proporciona una línea base ligera y rápida (0,006 s/imagen en RTX 4070 SUPER) para tareas de etiquetado meteorológico dentro de pipelines de visión para automoción. La licencia BDD100K restringe el uso a fines educativos, de investigación y sin ánimo de lucro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VGG-13 (red convolucional) con ClsHead, framework mmcls |
| Parametros totales | 128.979.527 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 224x224 px) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión original; no se documentan variantes GGUF/ONNX) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | BDD100K (educational, research and not-for-profit use); la configuración de SysCV es Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`), equivalente al `.pth` original; config en `config.json` y `original_config.py` |
| Clases de salida | 7: rainy, snowy, clear, overcast, partly cloudy, foggy, undefined |
| Resolución de entrada | lado corto a 256, recorte central 224x224, RGB, media y desviación típica de ImageNet |
| Dataset de entrenamiento | BDD100K train (70k imágenes) |
| Repo | 1,0 GB; 51 descargas; 0 likes |

## Arquitectura y entrenamiento

VGG-13 es una red convolucional profunda con 13 capas con pesos (10 convolucionales y 3 totalmente conectadas), presentada en el paper "Very Deep Convolutional Networks for Large-Scale Image Recognition" (ICLR 2015). En esta implementación se usa como backbone de clasificación con una ClsHead de mmcls que proyecta la representación final a las 7 clases meteorológicas. La configuración de SysCV no fija un backbone preentrenado (`Backbone init: none set in the config`), por lo que el entrenamiento parte de inicialización aleatoria sobre BDD100K.

El entrenamiento se realizó sobre las 70.000 imágenes de entrenamiento de BDD100K durante 60 épocas (el sufijo `5x` indica 5 veces el calendario base de 12 épocas), con SGD (lr 0,01, momentum 0,9, weight decay 0,0001), decaimiento de la tasa de aprendizaje en las épocas 30 y 45, batch de 128 (4 GPUs x 32 imágenes) y aumentación consistente en recortes aleatorios redimensionados a 224x224 y volteos horizontales. No se documenta RLHF, DPO ni técnicas de decodificación especulativa, algo esperable en un clasificador convolucional. La innovación destacable es de ingeniería: la recuperación del checkpoint desde Wayback Machine, la verificación bit a bit frente a las predicciones oficiales de SysCV y el empaquetado con un entorno reproducible.

## Capacidades

- Clasificación de imagen en 7 clases meteorológicas: rainy, snowy, clear, overcast, partly cloudy, foggy y undefined.
- Asignación de una única etiqueta por imagen o fotograma (top-1), con salida de puntuaciones para todas las clases mediante `--json`.
- Procesamiento de imágenes individuales, carpetas de imágenes, archivos de vídeo y webcam en directo a través de `infer.py`.
- Integración con el ecosistema mmcls/mmcv, lo que permite reutilizar el checkpoint en pipelines de MMClassification.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni uso como agente.
- No tiene capacidades multilingües (no procesa texto).
- No dispone de modo thinking, visión general, audio ni otras modalidades.

## Casos de uso

- Etiquetado automático de datasets de conducción: dado un conjunto de imágenes de tráfico sin anotar, el modelo asigna la condición meteorológica a cada fotograma, lo que permite filtrar y estratificar datos para entrenar o evaluar otros modelos (detección de objetos, segmentación) por condición climática.
- Preprocesado en pipelines de conducción autónoma: la etiqueta meteorológica puede condicionar la selección de modelos o umbrales aguas abajo (por ejemplo, activar un detector entrenado específicamente para lluvia o nieve) gracias a su latencia de 0,006 s/imagen en GPU.
- Análisis de vídeo de tráfico y flotas: `infer.py` procesa archivos de vídeo y webcam, de modo que se puede etiquetar la meteorología fotograma a fotograma en grabaciones de dashcam para estudios de siniestralidad o auditoría de flotas.
- Curado y control de calidad de datasets: al comparar las etiquetas predichas con las anotaciones existentes se detectan imágenes mal etiquetadas o casos ambiguos (clase `undefined`), mejorando la calidad de los conjuntos de datos.
- Línea base para investigación en clasificación de escenas: con 128,98 M de parámetros y una accuracy top-1 de 80,84 en validación, sirve como referencia reproducible frente a la que comparar arquitecturas más modernas (ViT, ConvNeXt) en la misma tarea.
- Docencia y reproducción de experimentos: el entorno fijado y la verificación documentada permiten reproducir exactamente los resultados de SysCV en máquinas con GPU consumer, útil en cursos de visión por computador.
- Sistemas embebidos o de bajo coste con CPU: a 0,07 s/imagen en 8 hilos de CPU, es viable en despliegues sin GPU para procesamiento por lotes no crítico en tiempo real.

## Benchmarks y rendimiento

Resultados declarados por el autor (procedentes de los ficheros de puntuación de SysCV; accuracy en %, precisión, recall y F1 son medias macro sobre las 7 clases, incluida `undefined`):

| Split | Top-1 accuracy | Precision | Recall | F1 |
|---|---|---|---|---|
| val | 80,84 | 64,37 | 61,25 | 62,54 |
| test | 80,71 | 64,25 | 60,26 | 61,90 |

El autor reporta además verificación en las 10.000 imágenes de validación: mismas etiquetas que las predicciones de SysCV para todas las imágenes y puntuaciones de clase dentro de 2e-06 en GPU (RTX 4070 SUPER, CUDA 11.8, TF32 desactivado) y 5e-07 en CPU sobre 20 imágenes. El MD5 de los pesos (`f0e054eaaa251fdf46bafead3f73bcf3`) coincide con el archivo MD5 de SysCV. No se han publicado en la información disponible resultados de benchmarks comparativos con otros modelos en la misma tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 128,98 M de parámetros en FP32, el peso de los pesos ronda los 0,5 GB, por lo que la VRAM necesaria es modesta (por debajo de 2 GB incluyendo activaciones de un batch pequeño).
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA 11.8; el autor valida con una RTX 4070 SUPER. Para lotes grandes o entrenamiento, A100 o H100 son adecuadas pero sobredimensionadas para inferencia.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna (RTX 3060 en adelante) e incluso en GPUs con 4 GB de VRAM.
- Opciones de despliegue: entorno mmcls/mmcv fijado por el autor (`env/requirements-cu118.txt` o `env/requirements-cpu.txt`), con `infer.py` para imagen, carpeta, vídeo y webcam. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador convolucional de este tipo.
- Latencia y throughput: 0,006 s/imagen en RTX 4070 SUPER (incluyendo decodificación JPEG) y 0,07 s/imagen en 8 hilos de CPU. El throughput en GPU equivale a aproximadamente 166 imágenes por segundo en esa tarjeta.

## Comparativa con modelos similares

No se dispone en la información proporcionada de resultados de otros modelos de etiquetado meteorológico sobre BDD100K con los que comparar de forma rigurosa. Como referencia cualitativa de la categoría:

| Modelo | Parámetros | Tarea | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (VGG-13, 5x) | 128,98 M | Clasificación meteorológica (7 clases) | 224x224 px | BDD100K (no comercial) | Hugging Face (espejo) |
| Otros modelos del zoo SysCV BDD100K | no disponible | Etiquetado de escenas (weather, scene, timeofday) | 224x224 px | BDD100K / Apache-2.0 según configuración | Repositorio GitHub de SysCV |
| Clasificadores ImageNet genéricos (p. ej. VGG-13 preentrenado) | ~133 M | Clasificación de 1000 clases genéricas | 224x224 px | variable según checkpoint | Amplia |

La comparación cuantitativa con alternativas específicas de meteorología en BDD100K no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: BDD100K permite uso educativo, de investigación y sin ánimo de lucro; el uso comercial requiere revisar los términos del `LICENSE.txt` y probablemente no está permitido sin acuerdo adicional.
- Modelo de una sola etiqueta: asigna una única condición meteorológica por imagen; no detecta condiciones mixtas ni cambios dentro del fotograma.
- Clase `undefined`: las métricas macro (precisión 64,37, recall 61,25, F1 62,54 en validación) son notablemente inferiores a la accuracy top-1 (80,84), lo que indica desequilibrio entre clases y dificultad para las clases minoritarias.
- Riesgo de error en condiciones ambiguas o nocturnas: al ser un clasificador convolucional entrenado con recortes de 224x224, puede confundir condiciones visualmente similares (overcast frente a partly cloudy, o lluvia fina frente a niebla) y degradarse con poca iluminación.
- Sin capacidades generativas ni de razonamiento: no debe usarse para tareas de texto, agentes o tool calling; su ámbito es exclusivamente la clasificación de imagen.
- Dependencia de un entorno antiguo: requiere Python 3.10, torch 2.0.1, mmcv-full 1.7.2 y mmcls 0.25.0, lo que puede complicar la integración en stacks modernos.
- Origen del checkpoint: los pesos provienen de una captura de Wayback Machine; aunque el autor verifica el MD5 y la equivalencia de predicciones, conviene auditar el archivo antes de usarlo en producción.
- Sin información sobre sesgos demográficos o geográficos más allá de los propios de BDD100K (dataset de conducción predominantemente estadounidense).
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de etiquetas incorrectas con alta confianza en imágenes fuera de distribución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-syscv-vgg13-5x-224x224-weather
- Licencia BDD100K: https://huggingface.co/dronefreak/bdd100k-syscv-vgg13-5x-224x224-weather/blob/main/LICENSE.txt
- Repositorio SysCV BDD100K models (tagging): https://github.com/SysCV/bdd100k-models/tree/main/tagging
- Configuración original de SysCV: https://github.com/SysCV/bdd100k-models/blob/0935a8a3eb4c7442efdce2a8ce4b93fbe585be15/tagging/configs/weather/vgg13_5x_224x224_weather_tag_bdd100k.py
- Paper de VGG (arXiv): https://arxiv.org/abs/1409.1556
- Dataset BDD100K en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
