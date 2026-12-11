# Arm/yolo26n-int8w-litert

## Resumen

YOLO26n INT8 Weight-only — LiteRT es un detector de objetos derivado de Ultralytics YOLO26n, convertido al formato LiteRT (`.tflite`) por Arm para su ejecución optimizada en CPU Arm en dispositivos de borde. El modelo mantiene las activaciones y los sesgos en float32, mientras que únicamente los pesos de las convoluciones Conv2D se cuantizan a INT8 de forma simétrica y por canal de salida. El resultado es un binario de 3,349 MB que ocupa 3,09 veces menos que el bundle FP16 original de 10,364 MB.

La relevancia de esta variante es su perfil de rendimiento: sobre un núcleo Arm de un Android Vivo X300 alcanza 21,06 ms de latencia p50 de extremo a extremo (preprocesado, inferencia y postprocesado incluidos), lo que supone 1,57 veces más velocidad que la línea base FP32, y sostiene 47,48 FPS. La calidad se mantiene prácticamente intacta, con un mAP50-95 del 39,90 % en COCO 2017 val frente al 40,25 % del FP32, una diferencia de solo 0,35 puntos porcentuales.

Se trata de un modelo puramente de visión por computador para detección de objetos en 80 clases de COCO, con entrada fija de 640 × 640 y hasta 300 detecciones por imagen. No es un modelo de lenguaje ni procesa texto: los campos de arquitectura lingüística, parámetros activos, contexto o idiomas no aplican en el sentido habitual y se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos convolucional (familia YOLO26n de Ultralytics), grafo sin operaciones Fully Connected |
| Parametros totales | 2.434.133 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de visión; entrada fija de 640 × 640 píxeles) |
| Tipos de cuantizacion | INT8 weight-only: pesos Conv2D simétricos y por canal de salida; activaciones, sesgos y Conv2D depthwise en float32; entrada y salida en float32 |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | LiteRT (`.tflite`), con manifiesto de configuración `.json` y mapeo de clases en JSON |
| Entrada | `img`, tensor float32 de forma `[1, 3, 640, 640]` |
| Salida | `output`, tensor float32 de forma `[1, 300, 6]` (300 detecciones, 6 valores por detección) |
| Postprocesado | NMS externo con umbral de confianza 0,25 (umbral NMS no disponible en el extracto) |
| Tamano del artefacto | 3,349 MB (3,09× menor que el bundle FP16 de 10,364 MB) |
| Dataset de evaluación | COCO 2017 val2017 (5.000 imágenes) |
| Modelo base | `Ultralytics/YOLO26` (`yolo26n.pt`, revisión `070ac3c51435984d992ba92eb3f234daf4e4500d`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de YOLO26n de Ultralytics, un detector de objetos de una sola etapa basado en convoluciones, sin capas totalmente conectadas en el grafo de origen. Arm no reentrena ni modifica la topología: parte de los pesos oficiales de Ultralytics y aplica un pipeline de conversión a LiteRT con cuantización weight-only. En concreto, las convoluciones Conv2D reciben cuantización INT8 simétrica por canal de salida, mientras que las activaciones, los sesgos y las capas Conv2D depthwise permanecen en float32. El conversor aplica el mismo esquema INT8 weight-only a operaciones Fully Connected cuando están presentes, aunque este grafo no las contiene.

Un detalle de ingeniería relevante es la conservación del tensor `dummy_fp16_constant`, que no se utiliza en la inferencia pero que el runtime emplea para detectar si es posible forzar la ejecución en FP16 a través de XNNPACK. Esta decisión mantiene la compatibilidad con rutas de ejecución alternativas del runtime sin alterar el grafo funcional. No se proporcionan datos sobre el número de tokens, la composición del dataset de entrenamiento ni sobre si hubo etapas de RLHF o DPO, ya que no son aplicables a un detector de objetos; la información disponible se limita a la evaluación sobre COCO 2017 val2017.

## Capacidades

- Detección de objetos en 80 clases del dataset COCO, con hasta 300 detecciones por imagen y cajas delimitadoras con puntuación de confianza.
- Entrada de imagen RGB de 640 × 640 píxeles en un tensor float32 con forma `[1, 3, 640, 640]`.
- Salida tensorial compacta `[1, 300, 6]` que requiere NMS externo con umbral de confianza de 0,25.
- Ejecución en CPU Arm de un solo núcleo, orientada a dispositivos de borde y móviles Android.
- Compatibilidad con el ecosistema LiteRT/TFLite y con el runtime XNNPACK, incluyendo la posibilidad de forzar FP16 en hardware que lo soporte.
- Integración con la herramienta Compute Flow de Arm mediante manifiestos JSON para configuración de inferencia y mapeo de nombres de clase.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, ni capacidades multilingües, de audio o de texto.

## Casos de uso

- Vigilancia y videovigilancia en el borde: el modelo procesa flujos de vídeo a 47,48 FPS en un solo núcleo Arm, lo que permite ejecutar detección en tiempo real en cámaras IP o gateways sin GPU dedicada, manteniendo la latencia p50 en 21,06 ms.
- Automoción y robótica de bajo consumo: con 80,04 MB de memoria media residente y 80,07 MB de pico, cabe en sistemas embebidos con restricciones estrictas de RAM, como módulos de percepción en robots móviles o drones.
- Aplicaciones móviles de realidad aumentada: la ventana de entrada fija de 640 × 640 y el tamaño de 3,349 MB permiten empaquetar el modelo dentro del APK de una app Android y ejecutar detección local sin conexión ni envío de imágenes a la nube.
- Control de calidad industrial: la detección de las 80 clases de COCO sirve como base para inspección visual de piezas, personas, vehículos y objetos comunes en líneas de producción, con despliegue sobre Raspberry Pi 5 u otros SoC Arm.
- Análisis de imágenes en el dispositivo para privacidad: al ejecutarse íntegramente en CPU local, evita transmitir imágenes a servidores externos, lo que resulta adecuado en entornos sanitarios o corporativos con requisitos de confidencialidad.
- Preprocesado de pipelines de visión más complejos: la salida `[1, 300, 6]` puede alimentar etapas posteriores de seguimiento multiobjeto, conteo de aforo o recorte selectivo de regiones, usando el detector como primer filtro de bajo coste.
- Prototipado rápido en macOS con Apple Silicon o Linux con CPU Arm: el flujo de Compute Flow permite instalar el modelo con un comando y ejecutar el CLI de ejemplo sobre una imagen de muestra, lo que acelera la validación antes de portar a dispositivo final.

## Benchmarks y rendimiento

Calidad sobre COCO 2017 `val2017` (5.000 imágenes, 640 × 640, batch size 1):

| Metrica | FP32 baseline | INT8 weight-only | Cambio |
|---|---:|---:|---:|
| mAP50-95 | 40,25 % | 39,90 % | 0,35 pp menos |
| mAP50 | 55,78 % | 55,55 % | 0,23 pp menos |
| mAP75 | 43,62 % | 43,38 % | 0,24 pp menos |

Rendimiento en Android Vivo X300, un núcleo Arm CPU, 100 calentamientos y 100 ejecuciones medidas:

| Metrica | FP32 baseline | INT8 weight-only | Mejora |
|---|---:|---:|---:|
| Latencia extremo a extremo p50 | 33,02 ms | 21,06 ms | 1,57× más rápido |
| Latencia extremo a extremo p90 | 34,628 ms | 21,494 ms | 1,61× más rápido |
| Fotogramas por segundo | 30,28 | 47,48 | 1,57× superior |
| Tiempo hasta la primera inferencia | 35,579 ms | 20,523 ms | 1,73× más rápido |
| Tiempo de carga del modelo | 9,504 ms | 7,644 ms | 1,24× más rápido |
| Memoria media | 82,36 MB | 80,04 MB | 2,82 % menos |
| Memoria pico | 82,39 MB | 80,07 MB | 2,82 % menos |

No se han publicado resultados de benchmarks en la información disponible para otras métricas distintas de las anteriores (por ejemplo, comparativas directas con otros detectores en el mismo hardware).

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el escenario documentado, que es ejecución en CPU Arm; la memoria residente media medida es de 80,04 MB y la pico de 80,07 MB.
- GPU recomendadas: no disponibles; el modelo está empaquetado y medido para CPU Arm. No se documenta ruta GPU.
- Cabe en GPU de consumo: no disponible como dato verificado; el artefacto de 3,349 MB es lo bastante pequeño como para caber en cualquier GPU de consumo en términos de memoria, pero no se han publicado mediciones en GPU.
- Hardware de referencia: Android Vivo X300 con un núcleo Arm CPU; también se documenta ejecución en macOS con Apple Silicon y Linux con CPU Arm, como Raspberry Pi 5.
- Opciones de despliegue: LiteRT (`.tflite`) con runtime XNNPACK, gestionado mediante la herramienta Compute Flow de Arm (`compute-flow model install object_detection:yolo yolo-v26n-litert-f16-int8w`) y manifiestos JSON. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 21,06 ms p50 y 47,48 FPS en el hardware de referencia con un solo núcleo; el tiempo de carga del modelo es de 7,644 ms y el tiempo hasta la primera inferencia de 20,523 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | mAP50-95 (COCO val) | Licencia | Formato / despliegue |
|---|---|---:|---:|---|---|
| YOLO26n INT8 weight-only — LiteRT (este) | 2.434.133 | 640 × 640 | 39,90 % | AGPL-3.0 | LiteRT `.tflite`, CPU Arm |
| YOLO26n FP32 baseline | no disponible | 640 × 640 | 40,25 % | AGPL-3.0 | Float32, referencia de comparación |
| YOLO26n FP16 bundle | no disponible | 640 × 640 | no disponible | AGPL-3.0 | Bundle FP16 de 10,364 MB |

No se dispone de datos de benchmarks frente a otros detectores de la misma categoría (por ejemplo, variantes de YOLOv8n, YOLOv11n o SSD MobileNet) en la información proporcionada, por lo que la comparativa se limita a las variantes del propio modelo base.

## Limitaciones y advertencias

- Licencia AGPL-3.0: el uso comercial en productos o servicios en red puede obligar a liberar el código fuente bajo los mismos términos; conviene revisar la implicación legal antes de integrarlo en producción.
- El modelo solo detecta las 80 clases de COCO; cualquier objeto fuera de ese vocabulario no será reconocido y puede generar falsos positivos o detecciones espurias.
- La cuantización INT8 weight-only introduce una pérdida medible de precisión de 0,35 puntos de mAP50-95, 0,23 puntos de mAP50 y 0,24 puntos de mAP75 frente a FP32; en dominios muy distintos de COCO la degradación podría ser mayor.
- La entrada está fijada a 640 × 640, lo que obliga a redimensionar imágenes y puede penalizar la detección de objetos muy pequeños en resoluciones altas.
- Requiere NMS externo con umbral de confianza 0,25; el umbral de NMS no está disponible en el extracto de la model card, por lo que debe consultarse el manifiesto antes de desplegar.
- El rendimiento documentado corresponde a un único hardware (Vivo X300, un núcleo Arm) y a un protocolo concreto de 100 calentamientos y 100 medidas; no debe extrapolarse sin medición propia a otros SoC, números de núcleos o versiones de runtime.
- No se documentan sesgos específicos del dataset COCO más allá de los conocidos del propio conjunto (posible infrarrepresentación de ciertas categorías y contextos geográficos), ni se ofrece información sobre calibración o evaluación por subgrupos.
- No hay soporte de texto, tool calling ni agentes; no debe emplearse en tareas de razonamiento lingüístico.
- El repositorio figura con tamaño 0,0 GB en Hugging Face, lo que puede indicar que los artefactos se distribuyen por otra vía (Compute Flow); verificar la disponibilidad real de los ficheros antes de integrarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Arm/yolo26n-int8w-litert
- Modelo base en Hugging Face: https://huggingface.co/Ultralytics/YOLO26
- Pesos base `yolo26n.pt` (revisión fijada): https://huggingface.co/Ultralytics/YOLO26/blob/070ac3c51435984d992ba92eb3f234daf4e4500d/yolo26n.pt
- Repositorio de Ultralytics: https://github.com/ultralytics/ultralytics
- Herramienta Compute Flow de Arm: https://github.com/ARM-software/ComputeFlow
