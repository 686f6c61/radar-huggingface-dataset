# ipsilondev/depth-anything-v2-small-onnx

## Resumen

Depth-Anything-V2-Small en formato ONNX es una redistribucion de los pesos del modelo de estimacion de profundidad monocular Depth Anything V2 (variante Small) desarrollado por el equipo de DepthAnything. Este repositorio concreto, publicado por el usuario ipsilondev, no contiene una conversion propia: se limita a replicar dos ficheros (`model_fp16.onnx` y `model_int8.onnx`) del repositorio `onnx-community/depth-anything-v2-small`, verificados como byte-identicos al original.

El modelo resuelve la tarea de estimacion de profundidad relativa a partir de una unica imagen RGB, devolviendo un mapa de profundidad inversa (valores mayores indican mayor cercania). La arquitectura subyacente es un encoder DINOv2 de tipo ViT-S combinado con un decodificador DPT, aunque la model card no detalla estos componentes de forma explicita.

Su relevancia practica reside en el formato: al estar exportado a ONNX con variantes fp16 e int8, permite inferencia en CPU sin dependencias de PyTorch, con un peso de 27 MB (int8) o 49 MB (fp16), lo que lo hace adecuado para aplicaciones de escritorio o moviles con requisitos de tamano estrictos. La licencia Apache-2.0 facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la model card (modelo base: Depth Anything V2 Small, encoder ViT + decodificador DPT segun el paper de referencia) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | fp16 (49.642.442 bytes) e int8 (27.258.801 bytes) |
| Idiomas soportados | No disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (entradas y salidas float32; los pesos fp16 se convierten internamente en el grafo) |

## Arquitectura y entrenamiento

La model card de este repositorio no describe la arquitectura ni el proceso de entrenamiento; unicamente indica que es un espejo del modelo Depth Anything V2 Small y cita el paper "Depth Anything V2" (Yang et al., NeurIPS 2024). Por tanto, los detalles de composicion del dataset, numero de tokens o imagenes de entrenamiento, y uso de tecnicas de refinamiento no estan disponibles en la informacion proporcionada.

Lo que si documenta el repositorio es la interfaz de inferencia: la entrada `pixel_values` tiene forma `[batch, 3, height, width]` en formato NCHW, con altura y anchura multiplos de 14, y dtype float32. La salida `predicted_depth` tiene forma `[batch, 14*floor(height/14), 14*floor(width/14)]` y tambien float32. El preprocesado consiste en redimensionar la imagen RGB para que el lado largo sea aproximadamente 518 y ambos lados multiplos de 14 (bicubica), escalar a 0..1 y normalizar con media ImageNet `[0.485, 0.456, 0.406]` y desviacion `[0.229, 0.224, 0.225]`. La salida es profundidad inversa relativa (mayor = mas cerca), con rango medido de aproximadamente 1,7 a 3,8 sobre un tensor aleatorio, dependiente de la escena; se recomienda normalizar por imagen a [0, 1] antes de redimensionar al tamano original.

## Capacidades

- Estimacion de profundidad monocular relativa a partir de una imagen RGB.
- Salida de mapa de profundidad inversa con resolucion dependiente del tamano de entrada (multiplos de 14).
- Inferencia en CPU mediante onnxruntime, sin necesidad de GPU ni de PyTorch.
- Dos variantes de precision: fp16 (mayor fidelidad) e int8 (menor tamano y mayor robustez de carga).
- No soporta tool calling, agentes, razonamiento multi-paso, texto ni audio.
- No dispone de capacidades multilingues (no procesa lenguaje).
- No incluye modo thinking ni funcionalidades especiales mas alla de la estimacion de profundidad.

## Casos de uso

- Efecto de desenfoque de fondo en aplicaciones de fotografia: el mapa de profundidad permite separar primer plano y fondo para aplicar bokeh sintetico en el navegador o en escritorio con onnxruntime, sin GPU.
- Generacion de mapas de disparidad para vision estereo o reconstruccion 3D basica: la profundidad relativa normalizada sirve como entrada para pipelines de nubes de puntos o mallas.
- Realidad aumentada en movil: con el fichero int8 de 27 MB, el modelo cabe en el paquete de una app y permite ocluir objetos virtuales detras de elementos reales usando la profundidad estimada.
- Herramientas de edicion de imagen por capas: segmentacion asistida por profundidad para separar sujeto y fondo en flujos de trabajo de retoque.
- Robotica de bajo coste y drones: estimacion de obstaculos a partir de una camara monocular en tiempo casi real en CPU (1,5-2,2 s por fotograma en escritorio con int8, segun las notas del autor).
- Preprocesado en pipelines de datos de vision: generacion masiva de mapas de profundidad para datasets de entrenamiento de otros modelos, ejecutable en servidores sin GPU.
- Aplicaciones de escaneo de documentos o fotografia computacional que requieran informacion de profundidad aproximada sin hardware especializado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente aporta mediciones de tiempo de inferencia en CPU de escritorio (onnxruntime-python 1.24.1, entrada 518x392):

| Variante | Tiempo por ejecucion | Notas de carga |
|---|---|---|
| `model_int8.onnx` | 1,5-2,2 s | Carga con todos los niveles de optimizacion del grafo |
| `model_fp16.onnx` | 0,9-1,4 s (escritorio inactivo) / 2,6 s (nivel EXTENDED) | Falla al cargar con `ORT_ENABLE_ALL`; funciona con `ORT_ENABLE_EXTENDED`, `ORT_ENABLE_BASIC` y `ORT_DISABLE_ALL` |

La correlacion entre las salidas de ambas variantes es de 0,997-0,998 sobre un tensor aleatorio y de 0,9987 sobre una foto real (MAE de 0,014 del rango normalizado).

## Requisitos de hardware

- VRAM: no requiere GPU; la inferencia esta pensada para CPU con onnxruntime.
- GPU recomendadas: no aplica para el caso de uso documentado; al ser ONNX, podria ejecutarse en GPU con los execution providers correspondientes, pero no se documenta.
- Cabe en cualquier equipo de escritorio o portatil convencional: el fichero int8 ocupa 27 MB y el fp16 49 MB.
- Opciones de despliegue: onnxruntime (Python, C++, C#, Java, JS/WASM), con niveles de optimizacion configurables por sesion.
- Latencia: aproximadamente 1,5-2,2 s por imagen de 518x392 en CPU de escritorio con int8; 0,9-2,6 s con fp16 segun el nivel de optimizacion. No se documenta throughput por lotes.
- Nota de despliegue: para fp16 es necesario usar `GraphOptimizationLevel.EXTENDED_OPT` (o inferior), ya que `ORT_ENABLE_ALL` provoca un fallo de carga por la fusion SimplifiedLayerNorm.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Depth Anything V2 Small (este repositorio) | No disponible | No aplica (vision) | ONNX fp16/int8 | Apache-2.0 | Hugging Face |
| `onnx-community/depth-anything-v2-small` | No disponible | No aplica (vision) | ONNX (varias variantes) | Apache-2.0 | Hugging Face |
| `depth-anything/Depth-Anything-V2-Small` (upstream PyTorch) | No disponible | No aplica (vision) | safetensors/PyTorch | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar el rendimiento numerico frente a alternativas como MiDaS o modelos de profundidad de mayor tamano; la informacion proporcionada no los incluye.

## Limitaciones y advertencias

- La salida es profundidad inversa relativa, no metrica: no proporciona distancias absolutas en metros sin calibracion adicional.
- El rango de salida depende de la escena (medido aproximadamente 1,7-3,8 sobre un tensor aleatorio); es imprescindible normalizar por imagen antes de usar el mapa.
- La variante fp16 falla al cargar con `ORT_ENABLE_ALL`; en produccion hay que fijar el nivel de optimizacion a EXTENDED o inferior para ese fichero.
- No se documentan sesgos especificos, pero al ser un modelo entrenado con datos no descritos en la model card, el comportamiento en escenas atipicas (interiores, climas extremos, dominios no fotograficos) no esta caracterizado.
- Riesgo de alucinacion estructural: en regiones sin textura o con transparencias, el mapa de profundidad puede ser inconsistente.
- No procesa texto ni lenguaje, por lo que las limitaciones multilingues no aplican, pero tampoco puede combinarse con instrucciones en lenguaje natural.
- Licencia Apache-2.0: permite uso comercial y modificacion con atribucion; no obstante, el repositorio es un espejo no oficial y no ofrece garantias de mantenimiento.
- El autor advierte que la eleccion de int8 frente a fp16 en la app InkTrial se basa en tamano y robustez de carga, y que los tiempos en dispositivo estan pendientes de confirmar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ipsilondev/depth-anything-v2-small-onnx
- Repositorio ONNX de origen: https://huggingface.co/onnx-community/depth-anything-v2-small
- Modelo base en PyTorch: https://huggingface.co/depth-anything/Depth-Anything-V2-Small
- Codigo oficial: https://github.com/DepthAnything/Depth-Anything-V2
- Paper: Yang et al., "Depth Anything V2", NeurIPS 2024.
