# dronefreak/bdd100k-syscv-resnet18-5x-224x224-scene

## Resumen

El modelo `dronefreak/bdd100k-syscv-resnet18-5x-224x224-scene` es un clasificador de imágenes basado en ResNet-18 que asigna a cada fotograma de conducción una única etiqueta de escena entre siete posibles: túnel, residencial, aparcamiento, indefinida, calle urbana, gasolinera y autopista. Lo publica el usuario dronefreak como espejo del zoo de modelos de BDD100K mantenido por SysCV (ETH Zurich), cuyo host original `dl.cv.ethz.ch` está fuera de servicio y cuyos pesos se recuperaron desde una captura de Wayback Machine de enero de 2025.

Se trata de un modelo de visión por computador de tamaño reducido, con 11.189.703 parámetros y un peso de repositorio de 0,1 GB, pensado para etiquetado automático de escenas en datasets de conducción autónoma. No es un modelo de lenguaje: no genera texto ni razona, sino que produce una distribución de probabilidad sobre siete clases de escena a partir de un recorte central de 224x224 píxeles.

Su relevancia actual es práctica: permite reproducir exactamente los resultados publicados por SysCV en BDD100K (77,84 % de top-1 en validación) con un entorno fijado y un script de inferencia listo para imagen, vídeo o webcam, algo útil para pipelines de preprocesado, filtrado de datasets y evaluación de sistemas de percepción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 con LinearClsHead (clasificador de una capa) |
| Parametros totales | 11.189.703 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 224x224 píxeles) |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precisión original) |
| Idiomas soportados | no aplica (no procesa texto) |
| Licencia | BDD100K (uso educativo, investigación y sin ánimo de lucro) |
| Formato de pesos | safetensors (equivalente tensor a tensor al `.pth` original) |

## Arquitectura y entrenamiento

La arquitectura es una ResNet-18 estándar (bloques residuales con conexiones de identidad, descrita en el paper CVPR 2016 de He et al.) coronada por una cabeza lineal de clasificación. El modelo se entrenó sobre las 70.000 imágenes del split de entrenamiento de BDD100K durante 60 épocas (configuración "5x"), con SGD de tasa de aprendizaje 0,1, momento 0,9 y decaimiento de peso 0,0001, aplicando reducciones de tasa en las épocas 30 y 45. El lote fue de 128 imágenes repartidas en 4 GPUs (32 por GPU), con recortes aleatorios redimensionados a 224x224 y volteo horizontal como aumentación.

En la configuración original no se especifica inicialización del backbone con pesos preentrenados, por lo que el entrenamiento parte de cero sobre BDD100K. En inferencia, la imagen se redimensiona por el lado corto a 256 píxeles (una imagen 1280x720 pasa a 455x256) y se aplica un recorte central de 224x224, con normalización según media y desviación típica de ImageNet. El modelo se distribuye con la configuración de SysCV fusionada y un `infer.py` que fija las versiones de torch 2.0.1, mmcv-full 1.7.2 y mmcls 0.25.0 sobre Python 3.10. La verificación incluida confirma que los pesos cargan de forma estricta en la configuración de SysCV y que las predicciones coinciden con las del autor original (mismas etiquetas en las 10.000 imágenes de validación, puntuaciones con diferencia inferior a 2e-06 en GPU y 4e-07 en CPU).

## Capacidades

- Clasificación de escena de conducción en siete clases: túnel, residencial, aparcamiento, indefinida, calle urbana, gasolinera y autopista.
- Procesamiento de imágenes individuales, carpetas de imágenes, archivos de vídeo y flujo de webcam mediante el script `infer.py`.
- Salida de la etiqueta predicha y de las puntuaciones de todas las clases, exportable a JSON con `--json`.
- Etiquetado por fotograma en secuencias de vídeo, lo que permite análisis temporal de escenas.
- Inferencia rápida: 0,005 s por imagen en una RTX 4070 SUPER (incluyendo decodificación JPEG) y 0,01 s por imagen con 8 hilos de CPU.
- Ejecución en GPU (entorno CUDA 11.8) o en CPU (entorno específico), con pesos cargados mediante `torch.load(weights_only=True)`.
- No soporta tool calling, agentes, razonamiento multi-paso, generación de texto ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Etiquetado automático de datasets de conducción: el modelo asigna una etiqueta de escena a cada imagen de un corpus como BDD100K o grabaciones propias, lo que permite filtrar y estratificar por tipo de entorno (urbano, autopista, túnel) antes de entrenar otros modelos.
- Preprocesado en pipelines de percepción: al clasificar la escena por fotograma a 0,005 s por imagen en GPU, puede actuar como etapa previa que active o desactive módulos especializados según el entorno detectado.
- Análisis de vídeo de flotas o dashcams: procesando fotogramas de un vídeo con `infer.py drive.mov` se obtiene la evolución de la escena a lo largo del trayecto, útil para auditoría de rutas o segmentación de grabaciones.
- Validación y reproducción de resultados de investigación: al coincidir exactamente con las predicciones de SysCV en las 10.000 imágenes de validación, sirve para reproducir experimentos y comparar contra la referencia publicada.
- Demostraciones y prototipos en tiempo real: la integración con webcam (`python infer.py 0 --show`) permite construir demos interactivas de etiquetado de escena sin infraestructura pesada.
- Filtrado de datos para anotación humana: las puntuaciones por clase permiten seleccionar imágenes ambiguas o de clases poco representadas (por ejemplo, gasolineras o túneles) para revisión manual, optimizando el esfuerzo de anotación.
- Control de calidad de datasets: detectar imágenes mal etiquetadas o fuera de distribución comparando la etiqueta original con la predicción del modelo.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (procedentes de los ficheros de puntuaciones de SysCV), con precisión, exhaustividad y F1 promediados macro sobre las siete clases, incluida `undefined`:

| Split | Top-1 accuracy | Precision | Recall | F1 |
|---|---|---|---|---|
| val | 77,84 | 58,95 | 46,26 | 48,72 |
| test | 77,11 | 52,45 | 42,48 | 43,69 |

No se han publicado en la información disponible resultados comparativos con otros modelos sobre las mismas métricas.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, inferior a 1 GB para el modelo (11,2 M de parámetros) más el espacio de activaciones de una entrada 224x224; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA 11.8; el autor verificó con una RTX 4070 SUPER. Para lotes grandes, una A100 o H100 aportarían mayor throughput, aunque el cuello de botella en este modelo suele ser la decodificación de imagen.
- Cabe en GPU consumer: sí, en cualquier modelo con al menos 2 GB de VRAM, incluidas GTX 1050 Ti, RTX 3060, RTX 4060 o superiores.
- Opciones de despliegue: el repositorio incluye `infer.py` con entornos fijados para CUDA 11.8 y CPU; al ser un modelo mmcls, puede servirse también con las herramientas de OpenMMLab, aunque no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un clasificador de visión de este tipo).
- Latencia y throughput: 0,005 s por imagen en RTX 4070 SUPER (con decodificación JPEG incluida) y 0,01 s por imagen con 8 hilos de CPU, según el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (ResNet-18, 5x, 224) | 11,2 M | 224x224 píxeles | 77,84 top-1 en val BDD100K | BDD100K (no comercial) | Hugging Face (espejo) |
| Otras variantes del zoo SysCV de tagging | no disponible en la información | no disponible | no disponible | Apache-2.0 (config) | Repositorio GitHub de SysCV |
| Otros clasificadores de escena de conducción | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos de otros modelos comparables con métricas sobre BDD100K; la comparativa queda limitada a la referencia del propio zoo de SysCV.

## Limitaciones y advertencias

- Licencia BDD100K: restringida a uso educativo, de investigación y sin ánimo de lucro; el uso comercial requiere evaluación legal y probablemente no está permitido sin autorización adicional.
- El modelo solo distingue siete clases de escena y no detecta objetos, vehículos, peatones ni señales; no debe confundirse con un detector o segmentador.
- La etiqueta `undefined` forma parte de las clases, lo que reduce la precisión y la exhaustividad macro (58,95 y 46,26 en validación) pese al 77,84 % de top-1; las clases minoritarias como gasolineras o túneles tienen peor rendimiento.
- La entrada se reduce a un recorte central de 224x224, por lo que se pierde información de los bordes de la imagen; escenas con contexto relevante en los márgenes pueden clasificarse mal.
- El modelo se entrenó sobre BDD100K, con la distribución geográfica y de condiciones de ese dataset (principalmente Estados Unidos); su generalización a otros países, condiciones meteorológicas extremas o cámaras distintas no está documentada.
- Riesgo de alucinación en sentido figurado: siempre devuelve una de las siete etiquetas con una puntuación, incluso ante imágenes que no corresponden a ninguna clase, por lo que conviene aplicar umbrales de confianza.
- Dependencia de versiones antiguas: el entorno fijado (torch 2.0.1, mmcv-full 1.7.2, mmcls 0.25.0, Python 3.10) puede dificultar la integración en stacks modernos.
- Los pesos originales se recuperaron de Wayback Machine porque el host de SysCV está caído; la integridad se verificó con MD5, pero la cadena de custodia depende de un espejo de terceros.
- No se documentan sesgos demográficos ni de otro tipo más allá de los inherentes al dataset BDD100K.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-syscv-resnet18-5x-224x224-scene
- Repositorio de modelos de SysCV (tagging): https://github.com/SysCV/bdd100k-models/tree/main/tagging
- Configuración original de SysCV: https://github.com/SysCV/bdd100k-models/blob/0935a8a3eb4c7442efdce2a8ce4b93fbe585be15/tagging/configs/scene/resnet18_5x_224x224_scene_tag_bdd100k.py
- Paper de ResNet (CVPR 2016): https://arxiv.org/abs/1512.03385
- Paper de BDD100K (CVPR 2020): https://arxiv.org/abs/1805.04687
- Licencia del modelo: https://huggingface.co/dronefreak/bdd100k-syscv-resnet18-5x-224x224-scene/blob/main/LICENSE.txt
