# javierrd/brecha-vision

## Resumen
`javierrd/brecha-vision` es una exportacion a ONNX del modelo Depth-Anything-V2-Metric-Indoor-Small, realizada por el usuario javierrd para su uso en navegador mediante transformers.js. Se trata de un modelo de estimacion de profundidad metrico (predice distancias en metros, no profundidad relativa) especializado en escenas de interior, derivado del checkpoint oficial `depth-anything/Depth-Anything-V2-Metric-Indoor-Small-hf` de Depth Anything.

El modelo resuelve la tarea de estimar un mapa de profundidad en metros a partir de una unica imagen RGB, con una ventana de profundidad maxima de 20 metros (cabeza indoor). Su relevancia practica reside en que, al estar exportado a ONNX con variantes fp32, fp16 y cuantizada en uint8 dinamico, puede ejecutarse integramente en el navegador del cliente sin backend GPU, lo que facilita aplicaciones de realidad aumentada, medicion de espacios o vision asistida en dispositivos de consumo.

El repositorio ocupa aproximadamente 0,2 GB y se distribuye bajo licencia Apache-2.0. No se proporcionan datos sobre numero de parametros, contexto ni idiomas, al tratarse de un modelo puramente visual sin componente textual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (Depth-Anything-V2, cabeza metrico indoor); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada imagen RGB con H y W multiplos de 14) |
| Tipos de cuantizacion | fp32, fp16 (pesos fp16 con E/S fp32), uint8 dinamico (QUInt8) |
| Idiomas soportados | no disponible (modelo de vision, sin componente linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`onnx/model.onnx`, `onnx/model_fp16.onnx`, `onnx/model_quantized.onnx`) |

## Arquitectura y entrenamiento
El modelo es una exportacion ONNX del checkpoint Depth-Anything-V2-Metric-Indoor-Small, que emplea la arquitectura Depth-Anything-V2 con una cabeza de profundidad metrica entrenada sobre el dataset Hypersim (escenas de interior). La exportacion se realizo con `torch.onnx.export` (exportador legacy, opset 17) con dimensiones H y W dinamicas, envolviendo la salida `predicted_depth`. La variante fp16 se genero con `onnxruntime.transformers.float16.convert_float_to_float16(keep_io_types=True)` y la cuantizada con `quantize_dynamic(weight_type=QUInt8)`.

El contrato de entrada es `pixel_values` float32 de forma `[1, 3, H, W]`, con H y W dinamicos y multiplos de 14, preprocesado con redimensionado bilineal, division por 255 y normalizacion ImageNet (media `[0.485, 0.456, 0.406]`, desviacion `[0.229, 0.224, 0.225]`). La salida es `predicted_depth` float32 de forma `[1, H, W]` en metros. El script de exportacion se encuentra en `tools/export_metric_depth.py` del repositorio DepthLens-Live. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO.

## Capacidades
- Estimacion de profundidad metrica en metros a partir de una imagen RGB, con profundidad maxima de 20 m (cabeza indoor).
- Entrada de resolucion dinamica: H y W arbitrarios siempre que sean multiplos de 14.
- Ejecucion en navegador mediante transformers.js y ONNX Runtime Web (variantes fp32, fp16 y cuantizada uint8).
- Inferencia en CPU con ONNX Runtime (paridad verificada frente al modelo PyTorch original).
- No dispone de generacion de texto, razonamiento linguistico, codigo, tool calling, agentes ni capacidades multilingues, al ser un modelo exclusivamente de vision.
- No dispone de modo thinking ni etiquetas think.

## Casos de uso
- Medicion de espacios en interior: el modelo predice profundidad en metros con un maximo de 20 m, adecuado para calcular distancias a paredes u objetos en aplicaciones de reforma, inmobiliaria o inventario.
- Realidad aumentada en navegador: al ejecutarse via transformers.js y ONNX, permite insertar objetos virtuales con oclusion correcta en el cliente sin servidor GPU.
- Vision asistida para personas con discapacidad visual: estimacion de distancias a obstaculos en tiempo real desde la camara de un movil o portatil.
- Robotica de interior y navegacion: generacion de mapas de profundidad metricos para planificacion de trayectorias en espacios cerrados.
- Fotografia computacional: generacion de mapas de profundidad para efectos de desenfoque, reiluminacion o cambio de fondo en aplicaciones web.
- Control de calidad en e-commerce de mobiliario: estimacion de dimensiones de habitaciones a partir de fotos subidas por usuarios.
- Prototipado de bajo coste: la variante cuantizada uint8 permite desplegar en dispositivos de consumo sin GPU dedicada, con la cautela de su menor precision (ver limitaciones).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, etc.) en la informacion disponible, al no ser aplicables a un modelo de profundidad. Si se proporcionan metricas de paridad frente al modelo PyTorch original:

| Variante | Metrica | Resultado |
|---|---|---|
| fp32 | Diferencia absoluta maxima | 8,96e-05 m |
| fp32 | Peor mediana de diferencia relativa | 4,71e-06 |
| fp16 | Verificacion | solo mediante self-test en navegador (ONNX Runtime CPU no lo ejecuta) |
| q8 (uint8) | Mediana de diferencia relativa | 0,0304 |
| q8 (uint8) | Peor imagen/tamano | 0,279 |
| q8 (uint8) | Diferencia absoluta maxima | 3,97 m |

Las pruebas de paridad se realizaron sobre 50 fotogramas de ARKitScenes a 256x192, evaluados a tamanos (W x H) de 280x210, 224x168, 168x126 y 518x392, con ONNX Runtime 1.24.4 en CPU.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 0,2 GB, por lo que la variante fp32 requiere del orden de cientos de MB en memoria y la cuantizada uint8 sustancialmente menos.
- GPU recomendadas: no se especifican; el modelo esta pensado para ejecucion en CPU y en navegador.
- Cabe en GPU de consumo: si, al tratarse de un modelo pequeno (variante Small) y con variantes cuantizadas; no se detallan modelos concretos.
- Opciones de despliegue: transformers.js (objetivo principal), ONNX Runtime (CPU y Web), y cualquier runtime compatible con ONNX.
- Latencia y throughput: no disponibles; las pruebas de paridad se ejecutaron en CPU con ONNX Runtime 1.24.4 sin reportar tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo de profundidad | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| javierrd/brecha-vision | no disponible (variante Small) | Metrica indoor (max 20 m) | ONNX (fp32/fp16/uint8) | Apache-2.0 | Hugging Face |
| depth-anything/Depth-Anything-V2-Metric-Indoor-Small-hf | no disponible (variante Small) | Metrica indoor (max 20 m) | PyTorch (safetensors) | Apache-2.0 | Hugging Face |
| Depth-Anything-V2 (otras variantes) | no disponible | Relativa o metrica segun cabeza | PyTorch / ONNX | Apache-2.0 | Hugging Face |

La diferencia principal frente al checkpoint original es el formato: `brecha-vision` ofrece ONNX listo para navegador con tres niveles de precision, mientras que el modelo base se distribuye en PyTorch. No se dispone de datos comparativos de rendimiento frente a otros modelos de profundidad.

## Limitaciones y advertencias
- La cabeza metrica no es invariante a la escala segun el tamano de entrada: la mediana de profundidad a 280x210 dividida por la mediana a 518x392 es 1,300, por lo que un consumidor que ejecute a tamanos pequenos puede necesitar reescalar la salida.
- La variante cuantizada uint8 presenta una mediana de diferencia relativa de 0,0304 y una diferencia absoluta maxima de 3,97 m, con un peor caso de 0,279; no es adecuada para aplicaciones que exijan precision metrica estricta.
- La variante fp16 no ha sido verificada frente a PyTorch en CPU (ONNX Runtime CPU no la ejecuta); solo se comprobo mediante self-test en navegador.
- Entrenado sobre Hypersim (interior): el rendimiento en escenas exteriores o con profundidades superiores a 20 m no esta garantizado.
- Las dimensiones de entrada deben ser multiplos de 14; no se indica comportamiento con otras resoluciones.
- No se proporcionan datos de sesgos, alucinaciones ni evaluaciones cualitativas.
- Licencia Apache-2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/javierrd/brecha-vision
- Modelo base: https://huggingface.co/depth-anything/Depth-Anything-V2-Metric-Indoor-Small-hf
- Repositorio DepthLens-Live (mencionado en la model card, sin URL proporcionada): no disponible
- Paper de Depth-Anything-V2: no disponible en la informacion proporcionada
