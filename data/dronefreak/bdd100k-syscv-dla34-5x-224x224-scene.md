# dronefreak/bdd100k-syscv-dla34-5x-224x224-scene

## Resumen

DLA-34 Scene Tagging es un clasificador de imágenes de escenas de conducción entrenado sobre el conjunto de datos BDD100K y publicado originalmente por el grupo SysCV de la ETH Zurich dentro de su zoo de modelos para BDD100K. El checkpoint permite asignar a cada fotograma una de siete etiquetas de escena: túnel, zona residencial, aparcamiento, indefinida, calle urbana, gasolinera y autopista. Es, por tanto, una pieza de percepción de bajo nivel útil en pipelines de conducción autónoma y análisis de vídeo de tráfico.

El modelo emplea la arquitectura Deep Layer Aggregation (DLA) en su variante de 34 capas, presentada en CVPR 2018, con una cabeza de clasificación simple (ClsHead) sobre la que se aplica una única etiqueta por imagen. Cuenta con 15.290.679 parámetros totales y un tamaño de repositorio de 0,1 GB, lo que lo sitúa en la categoría de modelos ligeros aptos para inferencia en tiempo real incluso en hardware de consumo. El entrenamiento se realizó sobre las 70.000 imágenes de entrenamiento de BDD100K durante 60 épocas con recortes aleatorios de 224x224.

Su relevancia actual es doble. Por un lado, el host original de SysCV (dl.cv.ethz.ch) está caído, y este repositorio actúa como espejo verificado de los pesos, la configuración y las predicciones originales, recuperados vía Wayback Machine. Por otro, ofrece un punto de partida reproducible para tareas de etiquetado de escena con licencia BDD100K (uso educativo, de investigación y sin ánimo de lucro).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DLA-34 (Deep Layer Aggregation, CVPR 2018) con ClsHead |
| Parametros totales | 15.290.679 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 224x224) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | BDD100K (uso educativo, investigación y sin ánimo de lucro); código de SysCV Apache-2.0 |
| Formato de pesos | safetensors (también `.pth` original) |

## Arquitectura y entrenamiento

La red es un clasificador DLA-34 con agregación profunda de capas, un diseño que combina conexiones densas jerárquicas para preservar información semántica y espacial a distintas resoluciones. Sobre el backbone se sitúa una cabeza de clasificación estándar de mmclassification (ClsHead) que produce una distribución sobre las siete clases de escena. La entrada se normaliza con la media y desviación estándar de ImageNet y se procesa como recorte central de 224x224 tras redimensionar el lado corto a 256 píxeles (una imagen de 1280x720 pasa a 455x256).

El entrenamiento usó las 70.000 imágenes de entrenamiento de BDD100K durante 60 épocas (configuración "5x"), con SGD (lr 0,1, momentum 0,9, weight decay 0,0001), decaimiento de la tasa de aprendizaje en las épocas 30 y 45, batch de 128 imágenes distribuidas en 4 GPU y aumentación consistente en recortes redimensionados aleatorios de 224x224 y volteos horizontales. La configuración no especifica inicialización del backbone desde pesos preentrenados. No se documenta el uso de RLHF, DPO ni técnicas de destilación; se trata de un entrenamiento supervisado clásico de clasificación.

## Capacidades

- Clasificación de escenas de conducción en siete categorías: túnel, zona residencial, aparcamiento, indefinida, calle urbana, gasolinera y autopista.
- Procesamiento de imágenes individuales, carpetas de imágenes, archivos de vídeo y flujo de webcam mediante el script `infer.py` incluido.
- Salida de la etiqueta predicha y de las puntuaciones de todas las clases en formato JSON con la opción `--json`.
- Inferencia rápida: 0,005 s por imagen en una RTX 4070 SUPER (incluyendo decodificación JPEG) y 0,02 s por imagen en 8 hilos de CPU.
- No dispone de tool calling, function calling, razonamiento multi-paso ni capacidades de agente.
- No soporta generación de texto, código, matemáticas, visión general ni audio; es exclusivamente un clasificador de escenas.
- No tiene capacidades multilingües ni modo de razonamiento extendido.

## Casos de uso

- Etiquetado automático de escenas en pipelines de conducción autónoma: el modelo asigna una etiqueta de escena por fotograma a 0,005 s/imagen en GPU, lo que permite preclasificar grandes volúmenes de vídeo antes de tareas más costosas como detección de objetos o segmentación.
- Análisis de vídeo de tráfico y movilidad urbana: clasificar secuencias de cámaras de tráfico en categorías como autopista, calle urbana o túnel para segmentar estudios de flujo vehicular por tipo de vía.
- Filtrado y curación de datasets: usar las puntuaciones por clase (salida JSON) para seleccionar o descartar imágenes según su escena y construir subconjuntos equilibrados para entrenar otros modelos.
- Enrutamiento contextual en sistemas embebidos: dado su tamaño de 15,3 M de parámetros y su velocidad en CPU (0,02 s/imagen en 8 hilos), puede ejecutarse en un vehículo o dispositivo de borde para activar configuraciones de percepción específicas según la escena (por ejemplo, ajustes distintos en túnel frente a autopista).
- Monitorización de flotas y análisis post-viaje: procesar grabaciones de dashcam para generar informes de exposición por tipo de entorno (porcentaje de tiempo en zona residencial, aparcamiento, gasolinera, etc.).
- Investigación en percepción visual: servir como baseline reproducible del zoo de SysCV para comparar arquitecturas de clasificación de escenas sobre BDD100K, con pesos verificados y predicciones de referencia incluidas en el repositorio.
- Demostración y docencia: el repositorio incluye un vídeo de demostración con las tres etiquetas más probables por fotograma en clips diurnos y nocturnos, útil para ilustrar tareas de clasificación de escenas en cursos de visión por computador.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (procedentes de los ficheros de puntuaciones de SysCV), con precisión, exhaustividad y F1 como medias macro sobre las siete clases, incluida la clase `undefined`:

| Split | Top-1 accuracy | Precision | Recall | F1 |
|---|---|---|---|---|
| Validación | 77,64 % | 65,44 % | 46,35 % | 48,50 % |
| Test | 77,13 % | 50,71 % | 45,01 % | 46,33 % |

El autor verificó la reproducibilidad sobre las 10.000 imágenes de validación en una RTX 4070 SUPER (CUDA 11.8, TF32 desactivado): misma etiqueta que las predicciones de SysCV para cada imagen y puntuaciones por clase con diferencias inferiores a 2e-06. En CPU, sobre 20 imágenes de validación, las etiquetas coinciden y las diferencias son inferiores a 8e-07. El MD5 de los pesos (`92cc4649c6abe3604f900bfbc14f76b5`) coincide con el fichero original de SysCV.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, del orden de cientos de MB con precisión FP32; no se publica una cifra exacta, pero un modelo de 15,3 M de parámetros ocupa aproximadamente 61 MB en FP32 y 31 MB en FP16, más el espacio de activaciones.
- GPU recomendadas: cualquier GPU con CUDA 11.8 o superior; el autor reporta 0,005 s/imagen en una RTX 4070 SUPER. Funciona igualmente en A100, H100 y GPUs de gama media.
- Cabe holgadamente en GPU de consumo: RTX 4090, RTX 4070 SUPER, RTX 3060 y similares, con margen amplio.
- Opciones de despliegue: el repositorio proporciona `infer.py` con entornos fijados (torch 2.0.1, mmcv-full 1.7.2, mmcls 0.25.0, Python 3.10) para GPU (CUDA 11.8) y CPU. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 0,005 s/imagen en RTX 4070 SUPER (incluyendo decodificación JPEG) y 0,02 s/imagen en 8 hilos de CPU, según el autor.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos alternativos de clasificación de escenas sobre BDD100K en la información proporcionada, por lo que no es posible establecer una comparativa numérica fiable. Como referencia cualitativa, el zoo de modelos de SysCV incluye otras variantes de etiquetado de escena sobre BDD100K con distintos backbones y resoluciones de entrada, pero sus métricas no se detallan en esta ficha.

| Modelo | Parámetros | Contexto/entrada | Top-1 (val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DLA-34 scene tagging (este) | 15,3 M | 224x224 | 77,64 % | BDD100K | Hugging Face (espejo) |
| Otras variantes del zoo SysCV | no disponible | no disponible | no disponible | BDD100K / Apache-2.0 | Parcial (host original caído) |

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se entrena exclusivamente con BDD100K, centrado en escenas de conducción de determinadas regiones y condiciones; puede degradarse en entornos no representados (clima extremo, países distintos, escenas no viales).
- Riesgo de alucinación: al ser un clasificador, no genera texto, pero puede asignar con alta confianza una etiqueta incorrecta; la clase `undefined` y las métricas macro bajas de precisión y exhaustividad (65,44 % y 46,35 % en validación) indican confusión frecuente entre clases.
- Limitaciones de entrada: resolución fija de 224x224 con recorte central; objetos pequeños o contexto periférico pueden perderse.
- Restricciones de licencia: la licencia BDD100K limita el uso a fines educativos, de investigación y sin ánimo de lucro; el uso comercial requiere revisar los términos del fichero `LICENSE.txt`. El código de SysCV es Apache-2.0, pero los pesos heredan la licencia del dataset.
- Caveat de producción: el host original de SysCV está caído y los pesos proceden de un espejo recuperado vía Wayback Machine; aunque el autor verifica el MD5 y la reproducibilidad, conviene fijar la versión del repositorio y validar las predicciones en el dominio objetivo antes de desplegar.
- Entorno de ejecución frágil: requiere versiones concretas de torch, mmcv-full y mmcls (Python 3.10); la instalación fuera de ese entorno puede fallar.
- No apto para tareas fuera de clasificación de escenas: no genera texto, no razona, no soporta tool calling ni procesa lenguaje natural.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-syscv-dla34-5x-224x224-scene
- Configuración original de SysCV: https://github.com/SysCV/bdd100k-models/blob/0935a8a3eb4c7442efdce2a8ce4b93fbe585be15/tagging/configs/scene/dla34_5x_224x224_scene_tag_bdd100k.py
- Zoo de modelos de etiquetado de SysCV: https://github.com/SysCV/bdd100k-models/tree/main/tagging
- Paper de Deep Layer Aggregation (DLA): https://arxiv.org/abs/1707.06484
- Dataset BDD100K: https://huggingface.co/dronefreak/BDD100K
- Licencia BDD100K: https://huggingface.co/dronefreak/bdd100k-syscv-dla34-5x-224x224-scene/blob/main/LICENSE.txt
