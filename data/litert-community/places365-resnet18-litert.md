# litert-community/Places365-ResNet18-LiteRT

## Resumen

Places365-ResNet18-LiteRT es una version convertida y cuantizada en fp16 del modelo ResNet18 entrenado por CSAILVision sobre el dataset Places365 para clasificacion de escenas y lugares en 365 categorias (playa, cocina, bosque, oficina, restaurante, etc.). Lo publica la organizacion `litert-community` y esta pensado para inferencia on-device en Android, con residencia total del grafo en la GPU mediante el acelerador `CompiledModel` de LiteRT (ML Drift) y compatibilidad con NPU Hexagon de Snapdragon.

El modelo es relevante porque demuestra un pipeline de conversion numericanmente exacto desde PyTorch (`litert-torch`) que elimina operadores problematicos para los delegados de GPU moviles, logrando 61 de 61 nodos en GPU y correlacion 1.0 frente al modelo original. Ocupa 22,8 MB en fp16, lo que lo hace viable en dispositivos con recursos limitados: inferencias de 3,49 ms en GPU y 0,918 ms en NPU sobre un Galaxy S26, 34,0 ms en CPU (4 hilos) en una Raspberry Pi 5 y 2,72 ms en WebGPU en un navegador.

No es un modelo generativo: es un clasificador de imagenes de 365 clases que se usa como componente de reconocimiento de contexto, no como sustituto de un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN ResNet18 (variante torcida para LiteRT) |
| Parametros totales | no disponible (tamano de archivo fp16: 22,8 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada fija 1x3x224x224, salida 1x365 |
| Tipos de cuantizacion | fp16 (archivo publicado); no se mencionan otras variantes |
| Idiomas soportados | no disponible (no aplica; etiquetas en ingles) |
| Licencia | other / cc-by (terminos en CSAILVision/places365) |
| Formato de pesos | tflite / LiteRT (CompiledModel) |

## Arquitectura y entrenamiento

La arquitectura es ResNet18, una red neuronal convolucional de 18 capas con conexiones residuales, tomada del repositorio Places365 de CSAILVision. El modelo se ha convertido a LiteRT aplicando dos reescrituras equivalentes numericamente: la pooling global `AdaptiveAvgPool2d(1)` se sustituye por `mean(3).mean(2)` (pooling multieje), y el stem `MaxPool2d(3, s2, p1)` se reemplaza por padding a cero mas max-pool valido, porque el padding con `-inf` de PyTorch genera un operador `PADV2` que el delegado de Mali no puede delegar. Como el pooling va despues de una ReLU (entradas no negativas), el padding a cero es exactamente equivalente.

Los datos de entrenamiento corresponden al dataset Places365 de CSAILVision; la model card no detalla numero de imagenes, composicion ni proceso de ajuste. El resultado de la conversion es un grafo con todos los tensores de dimensiones menores o iguales a 4 y sin operadores prohibidos, con correlacion 1.0 frente a PyTorch tanto en tflite como en dispositivo.

## Capacidades

- Clasificacion de escenas y lugares en 365 categorias (beach, kitchen, forest, office, restaurant, entre otras).
- Salida de logits `[1, 365]` sobre los que aplicar softmax y argmax para top-k.
- Inferencia totalmente en GPU movil (61/61 nodos en `LITERT_CL`), con aceleracion en NPU Hexagon de Snapdragon.
- Ejecucion en CPU via XNNPACK y en navegador via WebGPU con LiteRT.js.
- Preprocesado documentado: recorte central cuadrado, redimension 224x224, division por 255, normalizacion ImageNet (mean/std) y formato NCHW.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto.
- No incluye vision generativa, audio ni capacidades multimodales de chat.

## Casos de uso

- Etiquetado automatico de fotos en galerias moviles: el modelo clasifica la escena de cada imagen en 365 categorias en 0,918 ms en NPU, permitiendo organizar y filtrar fotos por lugar (playa, montana, interior) sin enviar datos al servidor.
- Precategorizacion en aplicaciones de realidad aumentada: usandolo como modulo de contexto para decidir que interfaz o contenido mostrar segun el entorno detectado, con coste energetico bajo gracias a la residencia total en GPU.
- Filtrado y moderacion automatica de imagenes subidas: clasificar escenas potencialmente sensibles o no deseadas antes de pasar a modelos mas costosos, reduciendo el coste computacional en el dispositivo.
- Deteccion de contexto en robots y dispositivos IoT con Raspberry Pi 5: el modelo logra 34,0 ms por inferencia en CPU (4 hilos, XNNPACK), suficientemente rapido para navegacion reactiva o disparo de eventos por entorno.
- Clasificacion en navegador sin backend: con LiteRT.js 2.5.3 y WebGPU obtiene 2,72 ms p50 en un M4 Max, lo que permite demostraciones web o aplicaciones privadas que nunca envian la imagen al servidor.
- Analisis de escenas en proyectos de vision clasica: como punto de partida para sistemas de monitoreo de espacios (oficinas, tiendas, parking) donde basta una etiqueta de entorno a bajo coste.
- Reconocimiento de lugar en aplicaciones de accesibilidad: describir el tipo de entorno al usuario mediante la etiqueta de escena, sin modelos de lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (top-1/top-5 sobre Places365) en la informacion disponible. Los datos de rendimiento publicados son de inferencia en dispositivo:

| Dispositivo / backend | Precision | Tiempo p50 | Notas |
|---|---|---|---|
| Galaxy S26, NPU QNN/HTP (Hexagon v81) | 0,918 ms (min 0,900 ms) | Carga en cache 104 ms; carga inicial con JIT 508 ms | 3,80x mas rapido que GPU; 4,86x carga mas rapida |
| Galaxy S26, GPU ML Drift (`LITERT_CL`) | 3,49 ms (min 3,16 ms) | Carga 507 ms | LiteRT 2.2.0, un acelerador por proceso, N=50 tras 5 warm-up |
| Galaxy S26, GPU Adreno | 3,49 ms | — | Adreno, status termico NONE, headroom 0,80 |
| Pixel 8a (Tensor G3) | no reportado | 61/61 nodos en GPU con `LITERT_CL` y con `TfLiteGpuDelegateV2` | Correlacion dispositivo-vs-PyTorch 1.0, top-1 match |
| Raspberry Pi 5 Model B Rev 1.1 (8 GB), CPU XNNPACK 4 hilos | no reportado | 34,0 ms p50 | LiteRT 2.2.0.dev20260804 |
| Navegador Chromium 151 en M4 Max, LiteRT.js 2.5.3 WebGPU | no reportado | 2,72 ms p50 | Salida coincide con CPU |

## Requisitos de hardware

- Huella de disco: 22,8 MB en fp16, sin necesidad de VRAM dedicada al ser un modelo on-device.
- Moviles Android con GPU Mali/Adreno compatibles con `CompiledModel` GPU (ML Drift): residencia completa 61/61 nodos. Verificado en Pixel 8a (Tensor G3).
- Moviles con Snapdragon 8 Elite Gen 5 (SM8850) y Hexagon v81: ejecucion en NPU tras compilacion JIT en dispositivo (508 ms la primera vez, 104 ms en cargas posteriores).
- Raspberry Pi 5 con 8 GB y Raspberry Pi OS 64-bit: CPU con XNNPACK a 4 hilos, 34,0 ms p50.
- Navegador de escritorio con WebGPU (Chromium 151 sobre M4 Max): LiteRT.js 2.5.3, 2,72 ms.
- Opciones de despliegue: LiteRT `CompiledModel` (Android, Kotlin), TFLite `benchmark_model` con `TfLiteGpuDelegateV2` o CPU XNNPACK, `ai_edge_litert.interpreter.Interpreter` en Python para verificacion en escritorio, y LiteRT.js en web.
- No requiere GPU de servidor (A100, H100, RTX 4090); no aplica despliegue con vLLM, llama.cpp, Ollama ni TGI al no ser un modelo de lenguaje.
- Throughput estimado: no disponible en la informacion proporcionada; los tiempos citados corresponden a inferencias individuales tras 5 warm-up y N=50 ejecuciones cronometradas.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada / salida | Contexto/entrada | Licencia | Disponibilidad | Notas de rendimiento |
|---|---|---|---|---|---|---|
| Places365-ResNet18-LiteRT | ResNet18 (22,8 MB fp16) | 1x3x224x224 a 365 logits | Entrada fija 224x224 | cc-by | LiteRT / tflite / LiteRT.js | 0,918 ms NPU, 3,49 ms GPU, 34,0 ms CPU RPi5 |
| CSAILVision/places365 (original PyTorch) | ResNet18 | 1x3x224x224 a 365 logits | Entrada fija 224x224 | Terminos CSAILVision (ver enlace) | Pesos PyTorch | Sin versiones moviles optimizadas; no mide en dispositivo en esta informacion |
| Otros clasificadores de escena on-device (por ejemplo, variantes MobileNet LiteRT) | no disponible | no disponible | no disponible | no disponible | no disponible | No hay datos en la informacion proporcionada para comparar numericamente |

Los datos de benchmark del original Place365 (top-1/top-5) no figuran en la informacion proporcionada, por lo que la comparativa se limita a la existencia de una version PyTorch base y a la version LiteRT publicada.

## Limitaciones y advertencias

- Clasificador cerrado de 365 categorias: cualquier imagen fuera de Places365 se asigna a la etiqueta mas cercana; no hay clase "desconocida" ni puntuacion de confianza calibrada publicada.
- Sin evaluacion publicada de top-1/top-5 en la informacion disponible: no se puede asegurar la precision final del modelo convertido mas alla de la equivalencia numerica 1.0 frente a PyTorch.
- Preprocesado fijo y sensible: recorte central cuadrado y normalizacion ImageNet son obligatorios; un preprocesado distinto degrada la salida sin aviso.
- Licencia `cc-by` con terminos enlazados por CSAILVision: es necesario revisar el enlace de licencia (reconocimientos y condiciones de uso del dataset Places365) antes de uso comercial, en especial la atribucion.
- Al ser una version cuantizada en fp16, la equivalencia con PyTorch se reporta como correlacion 1.0 pero no se acompaña de error absoluto por clase.
- Dependencia de backend: la residencia total en GPU depende de LiteRT y de los delegados del dispositivo; en dispositivos no verificados puede haber particiones de grafo afectando a la latencia.
- Etiquetas en ingles: los nombres de clase provienen de `categories_places365.txt`; cualquier localizacion a otro idioma es responsabilidad de la aplicacion cliente.
- No apto para generacion de texto, codigo, razonamiento ni tareas multimodales; no expone etiquetas think ni modos de pensamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litert-community/Places365-ResNet18-LiteRT
- Modelo base: https://huggingface.co/CSAILVision/places365
- Dataset Places365: http://places2.csail.mit.edu/
- Licencia y reconocimientos de Places365: https://github.com/CSAILVision/places365#acknowledgements-and-license
- Lista de categorias: https://raw.githubusercontent.com/CSAILVision/places365/master/categories_places365.txt
- Ficha de edge-compat con mediciones: https://github.com/john-rocky/edge-compat/blob/main/cards/places365-resnet18/CARD.md
- Guia de GPU en Android: https://github.com/john-rocky/hf-to-litertlm/blob/main/docs/android-gpu.md
- Guia de NPU en Android: https://github.com/john-rocky/hf-to-litertlm/blob/main/docs/android-npu.md
- Herramienta benchmark_model de LiteRT: https://ai.google.dev/edge/litert/models/measurement
