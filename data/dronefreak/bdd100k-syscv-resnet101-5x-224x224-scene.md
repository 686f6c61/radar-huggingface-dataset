# dronefreak/bdd100k-syscv-resnet101-5x-224x224-scene

## Resumen

Este checkpoint es un clasificador de imágenes ResNet-101 entrenado para la tarea de *scene tagging* (etiquetado de escena) sobre el conjunto de datos BDD100K. Lo desarrolla el laboratorio SysCV de la ETH Zurich como parte de su zoo de modelos públicos para BDD100K, y esta ficha es un espejo (mirror) publicado por el usuario dronefreak que recupera los pesos originales desde la Wayback Machine, ya que el servidor de descargas de SysCV (`dl.cv.ethz.ch`) está inactivo. El modelo asigna a cada fotograma de conducción una única etiqueta de escena entre siete clases: túnel, residencial, aparcamiento, indefinido, calle urbana, gasolinera y autopista.

Se trata de un modelo puramente de visión por computador, no de un modelo de lenguaje: no genera texto ni mantiene conversaciones. Su relevancia radica en que permite clasificar el contexto de conducción en pipelines de percepción para vehículos autónomos, con un coste computacional muy bajo (0,007 s por imagen en una RTX 4070 SUPER) y una precisión Top-1 del 77,47 % en validación. La arquitectura es una ResNet-101 clásica con cabeza lineal de clasificación, con 42.619.847 parámetros y entrada de 224x224 píxeles.

El espejo incluye un entorno fijado (PyTorch 2.0.1, mmcv-full 1.7.2, mmcls 0.25.0), un script `infer.py` para imagen, carpeta, vídeo o webcam, y verificación de que los pesos coinciden con los originales (MD5 `d1394dd08dce4c7aac0665bd32e3d0d9`). Es un recurso útil para reproducir resultados académicos y para integrar etiquetado de escena en sistemas de conducción autónoma sin depender de infraestructura caída.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-101 (CNN, Deep Residual Learning) con LinearClsHead |
| Parametros totales | 42.619.847 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 224x224 px) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y .pth; sin versiones GGUF/ONNX publicadas) |
| Idiomas soportados | no aplica (modelo de visión; etiquetas de escena en inglés) |
| Licencia | BDD100K (uso educativo, investigación y sin ánimo de lucro); config de SysCV bajo Apache-2.0 |
| Formato de pesos | safetensors, .pth (PyTorch), config.json, original_config.py |

## Arquitectura y entrenamiento

La arquitectura es una ResNet-101 estándar con una cabeza lineal de clasificación (`LinearClsHead` de mmcls) que produce siete logits, uno por clase de escena. La entrada se normaliza con la media y desviación típica de ImageNet y se procesa con un recorte central de 224x224 píxeles tras escalar el lado corto a 256 (una imagen de 1280x720 queda en 455x256 antes del recorte). No se especifica inicialización del backbone en la configuración original.

El entrenamiento se realizó sobre las 70.000 imágenes de entrenamiento de BDD100K durante 60 épocas (esquema "5x"), con SGD (lr 0,1, momentum 0,9, weight decay 0,0001), decaimiento en las épocas 30 y 45, batch de 128 (4 GPUs x 32) y aumentación mediante recortes aleatorios redimensionados a 224x224 y volteos horizontales. No se reporta uso de RLHF/DPO ni de datos adicionales; es un entrenamiento supervisado de clasificación puro. La innovación destacable es la recuperación y verificación del checkpoint original: los pesos se comparan contra las predicciones y el MD5 de SysCV, garantizando equivalencia numérica (puntuaciones de clase dentro de 1e-06 en GPU y 5e-07 en CPU).

## Capacidades

- Clasificación de escena de conducción en siete clases: túnel, residencial, aparcamiento, indefinido, calle urbana, gasolinera y autopista.
- Procesamiento de imagen individual, carpetas de imágenes, archivos de vídeo y flujo de webcam mediante `infer.py`.
- Salida JSON con la etiqueta y todas las puntuaciones de clase por imagen o fotograma (`--json out.json`).
- Inferencia en GPU (CUDA 11.8) y en CPU (requisitos separados en `env/`).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües, de generación de texto, código, matemáticas, visión general, audio ni modo de razonamiento.
- No dispone de etiquetas think ni de decodificación especulativa.

## Casos de uso

- Etiquetado automático de escenas en datasets de conducción: el modelo clasifica cada fotograma de BDD100K o de un dataset propio en una de las siete categorías, útil para filtrar y organizar grandes volúmenes de vídeo antes de tareas de etiquetado manual.
- Contexto para planificación en vehículos autónomos: integrar la etiqueta de escena (por ejemplo, "autopista" frente a "calle urbana") como señal auxiliar en el módulo de planificación, ya que la inferencia a 0,007 s/imagen en una RTX 4070 SUPER permite ejecutarla en tiempo real.
- Filtrado previo en pipelines de percepción: descartar o priorizar fotogramas según la escena (por ejemplo, centrar la detección de peatones en "calle urbana" y no en "autopista") para reducir cómputo en etapas posteriores.
- Análisis de flotas y telemetría: procesar vídeos de cámaras de vehículos para generar estadísticas de distribución de escenas por ruta, hora o región, aprovechando la velocidad de 0,05 s/imagen en 8 hilos de CPU.
- Validación de sistemas de conducción: usar el clasificador como referencia base (baseline) en pruebas de regresión de modelos de percepción más complejos, dado que su precisión está verificada contra las predicciones oficiales de SysCV.
- Demostraciones y docencia: el script `infer.py` con soporte de webcam y vídeo facilita demostraciones en vivo de clasificación de escenas sin infraestructura adicional, con un entorno reproducible fijado por versiones.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (model-index y model card de SysCV), sobre BDD100K. Precisión, recall y F1 son medias macro sobre las 7 clases (incluida `undefined`), en porcentaje:

| Split | Top-1 accuracy | Precision | Recall | F1 |
|---|---|---|---|---|
| val | 77,47 | 50,68 | 45,34 | 46,90 |
| test | 77,14 | 47,22 | 42,81 | 44,47 |

No se han publicado en la información disponible otros benchmarks (MMLU, HumanEval, GSM8K, etc.), que no aplican a este modelo de visión.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 42,6 M de parámetros en FP32 el modelo ocupa aproximadamente 170 MB de pesos, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA 11.8; verificado en una RTX 4070 SUPER (0,007 s/imagen incluyendo decodificación JPEG).
- Cabe en GPU consumer: sí, en cualquier modelo con al menos 2 GB de VRAM; también funciona en CPU (0,05 s/imagen con 8 hilos).
- Opciones de despliegue: entorno PyTorch + mmcls 0.25.0 + mmcv-full 1.7.2 con el script `infer.py` incluido; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión de este tipo).
- Latencia y throughput: 0,007 s/imagen en RTX 4070 SUPER (unos 140 imágenes/s) y 0,05 s/imagen en CPU de 8 hilos (unas 20 imágenes/s).

## Comparativa con modelos similares

No se dispone en la información proporcionada de resultados de otros modelos de scene tagging sobre BDD100K para establecer una comparación cuantitativa fiable. Como referencia cualitativa de la misma categoría:

| Modelo | Parametros | Contexto/entrada | Top-1 (BDD100K val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (ResNet-101, 5x, 224) | 42,6 M | 224x224 px | 77,47 | BDD100K (no comercial) | Hugging Face (espejo) |
| Otros modelos del zoo SysCV (otras arquitecturas) | no disponible | no disponible | no disponible | BDD100K | servidor original caído |
| Clasificadores ImageNet genéricos (p. ej. ResNet-101) | ~44,5 M | 224x224 px | no aplica (no entrenados en BDD100K) | variable | amplia |

## Limitaciones y advertencias

- Licencia BDD100K: uso educativo, de investigación y sin ánimo de lucro; el uso comercial requiere revisar los términos y probablemente una licencia aparte.
- Una sola etiqueta por imagen: no detecta escenas mixtas ni proporciona localización espacial de la escena.
- Métricas macro bajas (precision 50,68, recall 45,34 en val): el rendimiento es desigual entre clases, con clases minoritarias probablemente peor representadas; la clase `undefined` puede absorber casos ambiguos.
- Riesgo de error en condiciones de iluminación o clima poco representados en el conjunto de entrenamiento (aunque BDD100K incluye escenas nocturnas y diversas).
- Sesgos geográficos y de dominio: entrenado con datos de conducción de BDD100K, por lo que puede generalizar mal a países, tipos de vía o señalización distintos.
- Dependencia de un espejo no oficial: los pesos se recuperaron de la Wayback Machine; aunque la verificación MD5 y numérica es sólida, el mantenimiento del repositorio depende del autor del espejo.
- Entorno antiguo y fijado (PyTorch 2.0.1, mmcv-full 1.7.2, Python 3.10): puede requerir contenedores o entornos aislados en producción.
- No es un modelo generativo: no produce texto, por lo que no aplican riesgos de alucinación lingüística, pero sí errores de clasificación silenciosos si no se monitorizan las puntuaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-syscv-resnet101-5x-224x224-scene
- Repositorio SysCV BDD100K models (tagging): https://github.com/SysCV/bdd100k-models/tree/main/tagging
- Configuración original de SysCV: https://github.com/SysCV/bdd100k-models/blob/0935a8a3eb4c7442efdce2a8ce4b93fbe585be15/tagging/configs/scene/resnet101_5x_224x224_scene_tag_bdd100k.py
- Paper de la arquitectura (Deep Residual Learning for Image Recognition): https://arxiv.org/abs/1512.03385
- Paper de BDD100K (CVPR 2020): https://arxiv.org/abs/1805.04687
- Licencia del modelo: https://huggingface.co/dronefreak/bdd100k-syscv-resnet101-5x-224x224-scene/blob/main/LICENSE.txt
- Dataset BDD100K en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
