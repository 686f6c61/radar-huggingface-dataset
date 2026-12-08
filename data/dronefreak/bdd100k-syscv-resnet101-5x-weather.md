# dronefreak/bdd100k-syscv-resnet101-5x-weather

## Resumen

El modelo `dronefreak/bdd100k-syscv-resnet101-5x-weather` es un clasificador de imágenes basado en ResNet-101 que asigna una etiqueta meteorológica a cada fotograma de escenas de conducción. Predice una de siete clases: rainy, snowy, clear, overcast, undefined, partly cloudy y foggy. Lo publica el usuario dronefreak como espejo de un checkpoint del zoo de modelos de BDD100K mantenido por SysCV (ETH Zurich), cuyo servidor de descargas original está fuera de servicio; los pesos se recuperaron de una captura de Wayback Machine del 29 de enero de 2025.

El modelo resuelve una tarea concreta y acotada: el etiquetado automático de condiciones meteorológicas en datasets de conducción autónoma. Con 42,6 millones de parámetros y una arquitectura CNN pura (sin transformer ni atención), es un modelo ligero y rápido, pensado para preprocesar o enriquecer grandes volúmenes de imágenes, no para generación de texto ni razonamiento.

Su relevancia actual es práctica: permite reproducir exactamente los resultados reportados por SysCV sobre BDD100K (81,73 % de top-1 en validación) con un entorno fijado (PyTorch 2.0.1, mmcv-full 1.7.2, mmcls 0.25.0) y un script de inferencia incluido. La verificación del autor confirma coincidencia de etiquetas con las predicciones originales para las 10.000 imágenes de validación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-101 (CNN residual, CVPR 2016) con LinearClsHead |
| Parametros totales | 42.619.847 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 640 x 640 px) |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precision completa; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no aplica (clasificacion de imagenes, sin componente de texto) |
| Licencia | bdd100k (uso educativo, investigacion y sin animo de lucro); config de SysCV Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, mismos tensores que el `.pth` original) |

## Arquitectura y entrenamiento

La arquitectura es una ResNet-101 clásica con cabeza de clasificación lineal (`LinearClsHead` de mmcls), sin backbone preentrenado inicializado en la configuración. La entrada es un recorte central de 640 x 640 píxeles de la imagen completa, sin redimensionado, en RGB con media y desviación típica de ImageNet. El modelo produce una etiqueta meteorológica entre siete clases.

El entrenamiento se realizó sobre las 70.000 imágenes de entrenamiento de BDD100K durante 60 épocas (programa 5x), con SGD de lr 0.1, momento 0.9, weight decay 0.0001, decaimiento del learning rate en las épocas 30 y 45, batch de 32 (4 GPU x 8 imágenes), recortes aleatorios de 640 x 640 y volteos horizontales. No se documenta RLHF ni ajuste por preferencias, al tratarse de un clasificador supervisado convencional. La innovación principal no está en la arquitectura sino en la trazabilidad: el autor verifica MD5 de los pesos contra el fichero original de SysCV y comprueba equivalencia numérica de puntuaciones por clase (diferencias inferiores a 1e-06 en GPU y 7e-07 en CPU).

## Capacidades

- Clasificación de imágenes en siete clases meteorológicas: rainy, snowy, clear, overcast, undefined, partly cloudy y foggy.
- Asignación de una única etiqueta por imagen o fotograma, con puntuaciones por clase exportables a JSON (`--json out.json`).
- Procesamiento de imágenes sueltas, carpetas de imágenes, ficheros de vídeo y flujo de webcam (`infer.py image.jpg`, `infer.py drive.mov`, `infer.py 0 --show`).
- Inferencia rápida: 0,015 s por imagen en una RTX 4070 SUPER (incluyendo decodificación JPEG) y 0,35 s por imagen en 8 hilos de CPU.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto: es exclusivamente un clasificador de visión.
- No tiene capacidades multilingües ni de audio.

## Casos de uso

- Etiquetado automático de datasets de conducción: dado un conjunto de imágenes de BDD100K u otro dataset de escenas viales, el modelo asigna la condición meteorológica de cada fotograma para filtrar, estratificar o equilibrar subconjuntos por clima antes de entrenar otros modelos.
- Preprocesado en pipelines de percepción autónoma: la etiqueta meteorológica puede condicionar la selección de modelos o umbrales aguas abajo (por ejemplo, activar detectores específicos para lluvia o nieve) a un coste de 0,015 s por imagen en GPU.
- Análisis de vídeo de flotas o dashcams: con `infer.py drive.mov` se etiqueta cada fotograma de un vídeo, lo que permite resumir las condiciones meteorológicas de un trayecto o detectar tramos con niebla o lluvia.
- Control de calidad de datos de anotación: comparar la etiqueta predicha con la anotación humana de BDD100K para detectar discrepancias o casos dudosos (la clase `undefined` actúa como categoría de descarte).
- Investigación en robustez: servir como referencia reproducible (mismos pesos, mismo entorno fijado) para estudiar el efecto del clima en tareas de detección o segmentación sobre BDD100K.
- Prototipado en tiempo real con webcam: el modo `infer.py 0 --show` permite validar el comportamiento del modelo en directo sobre una cámara, útil para demos o pruebas de integración en sistemas embebidos con GPU.

## Benchmarks y rendimiento

Resultados declarados por el autor (procedentes de los ficheros de puntuación de SysCV). La precisión, el recall y el F1 son medias macro sobre las siete clases, incluida `undefined`.

| Split | Top-1 accuracy | Precision | Recall | F1 |
|---|---|---|---|---|
| val | 81,73 | 65,85 | 63,79 | 64,63 |
| test | 81,22 | 68,30 | 64,60 | 66,25 |

No se han publicado en la información disponible resultados comparativos con otros modelos en MMLU, HumanEval, GSM8K ni benchmarks de texto, al no ser un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 42,6 millones de parámetros en precisión completa (aproximadamente 170 MB de pesos), la huella es muy reducida y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA 11.8; el autor verifica en una RTX 4070 SUPER. No se documentan pruebas en A100 o H100.
- Cabe en GPU consumer: sí, en cualquier modelo con al menos unos pocos GB de VRAM; también funciona en CPU (0,35 s por imagen con 8 hilos).
- Opciones de despliegue: script `infer.py` incluido con entornos fijados (`env/requirements-cu118.txt` para GPU y `env/requirements-cpu.txt` para CPU), sobre PyTorch 2.0.1, mmcv-full 1.7.2 y mmcls 0.25.0. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: 0,015 s por imagen en RTX 4070 SUPER con TF32 desactivado (incluye decodificación JPEG); 0,35 s por imagen en 8 hilos de CPU.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de otros clasificadores meteorológicos de BDD100K (por ejemplo, variantes ResNet-50 o Swin del mismo zoo de SysCV) con métricas comparables verificadas. La comparativa concreta con alternativas queda, por tanto, como no disponible. Como referencia del propio zoo, este checkpoint corresponde a la variante ResNet-101 con programa de entrenamiento 5x y recorte de 640 px, pero no se aportan sus resultados frente a otras variantes.

## Limitaciones y advertencias

- Licencia BDD100K: restringida a uso educativo, de investigación y sin ánimo de lucro; el uso comercial requiere revisar los términos del fichero `LICENSE.txt`.
- El modelo asigna una sola etiqueta por imagen entre siete clases; no detecta condiciones mixtas ni transiciones graduales dentro de un mismo fotograma.
- La clase `undefined` puede absorber imágenes ambiguas, lo que reduce la precisión macro (65,85 % en validación) pese a la alta exactitud top-1.
- Entrenado exclusivamente con BDD100K (escenas de conducción de determinadas regiones y condiciones de captura); el rendimiento fuera de esa distribución no está verificado y puede degradarse.
- Entrada fija de recorte central de 640 x 640 sin redimensionado: objetos o condiciones relevantes en los bordes de la imagen pueden quedar fuera del recorte.
- Riesgo de alucinación en el sentido de etiquetas erróneas con alta confianza; el autor no documenta calibración de probabilidades ni umbrales de rechazo.
- Sesgos conocidos: no se documentan análisis de sesgo por región, hora del día o tipo de cámara.
- Dependencia de un entorno antiguo (PyTorch 2.0.1, mmcv-full 1.7.2, mmcls 0.25.0, Python 3.10), lo que puede complicar la integración en stacks modernos.
- Los pesos proceden de un espejo de Wayback Machine ante la caída del servidor original de SysCV; aunque el autor verifica MD5 y equivalencia numérica, la fuente primaria no está disponible actualmente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-syscv-resnet101-5x-weather
- Config original de SysCV: https://github.com/SysCV/bdd100k-models/blob/0935a8a3eb4c7442efdce2a8ce4b93fbe585be15/tagging/configs/weather/resnet101_5x_weather_tag_bdd100k.py
- Zoo de modelos de etiquetado de BDD100K (SysCV): https://github.com/SysCV/bdd100k-models/tree/main/tagging
- Paper de ResNet (Deep Residual Learning for Image Recognition, CVPR 2016): https://arxiv.org/abs/1512.03385
- Licencia BDD100K: https://huggingface.co/dronefreak/bdd100k-syscv-resnet101-5x-weather/blob/main/LICENSE.txt
- Dataset BDD100K en Hugging Face: https://huggingface.co/dronefreak/BDD100K
