# Advantech-EIOT/AMD_yolox-s_640x640_A8W8

## Resumen

`Advantech-EIOT/AMD_yolox-s_640x640_A8W8` es un modelo de deteccion de objetos YOLOX-s exportado a ONNX y cuantizado a INT8 con esquema A8W8 (activaciones de 8 bits y pesos de 8 bits), distribuido por Advantech para su linea AMD VisionAI sobre procesadores Ryzen AI. No es un modelo de lenguaje: es un detector anchor-free de una sola etapa, entrenado sobre COCO con 80 clases, con entrada fija de 640x640 en formato NCHW/BGR y salida `[1, 84, 8400]` que combina caja y puntuaciones de clase sin NMS incluido.

El modelo deriva del checkpoint oficial `yolox_s.pth` de Megvii (Advantech no ha reentrenado los pesos) y se obtiene por cuantizacion post-entrenamiento del modelo FP32 del mismo autor (`Advantech-EIOT/AMD_yolox-s_640x640_FP32`) mediante AMD Quark 0.11.2. Su relevancia practica radica en que permite ejecutar deteccion en tiempo real sobre la NPU de Ryzen AI con un grafo ONNX opset 17 de batch 1, manteniendo la interfaz de entrada y salida en FP32 y dejando la cuantizacion encapsulada en pares QuantizeLinear/DequantizeLinear.

La ficha se publica en el contexto de un blog tecnico sobre IA open source; conviene senalar que el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y que el autor no aporta reevaluacion de precision tras la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOX-s (detector de objetos anchor-free de una etapa, basado en CSPNet/Darknet con decoupled head) |
| Parametros totales | no disponible en la informacion proporcionada (YOLOX-s tiene aproximadamente 9,0 M de parametros en la implementacion oficial de Megvii; dato no confirmado en la model card) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada fija 1x3x640x640) |
| Tipos de cuantizacion | INT8 A8W8: pesos INT8 per output channel, activaciones UINT8 asimetricas con zero point, bias INT32; calibracion MinMax con 200 imagenes de COCO val2017; decodificacion final (sigmoid, grids, strides, exp) en FP32 |
| Idiomas soportados | no disponible (modelo de vision; las etiquetas de clase COCO estan en ingles en los metadatos `names`) |
| Licencia | Apache-2.0 (YOLOX, Copyright (c) 2021-2022 Megvii Inc.) |
| Formato de pesos | ONNX (opset 17, QDQ, batch 1, 640x640, sin NMS) |

## Arquitectura y entrenamiento

YOLOX-s es un detector anchor-free de una etapa que sustituye el esquema clasico basado en anchors por predicciones directas de centro y tamano de caja, con una cabeza desacoplada (decoupled head) que separa la rama de clasificacion de la de regresion, y con asignacion dinamica de etiquetas tipo SimOTA. El modelo se entreno originalmente sobre COCO (80 clases) y sus pesos son los oficiales `yolox_s.pth` de Megvii; Advantech no ha realizado entrenamiento adicional, solo exportacion a ONNX y cuantizacion.

La cuantizacion se hizo con AMD Quark 0.11.2 en modo post-entrenamiento, sin reentrenamiento, calibrando con las 200 primeras imagenes de COCO val2017 ordenadas por nombre de fichero y aplicando letterbox a 640x640 con relleno gris 114, igual que en inferencia. La interfaz del grafo mantiene entrada `images` F32 `[1, 3, 640, 640]` en NCHW/BGR con rango 0-255 sin normalizar y salida `output0` F32 `[1, 84, 8400]` con `cx, cy, w, h` en pixeles de entrada seguidos de 80 puntuaciones de clase (objetividad multiplicada por probabilidad de clase). El NMS no forma parte del grafo y debe aplicarse en postproceso. No se aporta ninguna reevaluacion de precision tras la cuantizacion.

## Capacidades

- Deteccion de objetos en imagenes de 640x640 sobre las 80 clases de COCO, con cajas en formato centro-tamano (`cx, cy, w, h`) y puntuaciones por clase.
- Inferencia sobre NPU de AMD Ryzen AI (etiqueta `AMD P100 : NPU` en la model card), con grafo ONNX opset 17 de batch 1.
- Ejecucion con cuantizacion INT8 interna (QDQ) manteniendo entrada y salida en FP32 para integrarse en pipelines existentes.
- Postproceso desacoplado: al no incluir NMS, permite ajustar umbrales de confianza, IoU y estrategia de supresion segun la aplicacion.
- Metadatos de clases COCO embebidos en el modelo bajo la clave `names`.
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes, modo thinking, audio ni otras modalidades distintas de vision.

## Casos de uso

- Vigilancia industrial en el borde: el modelo se ejecuta en la NPU de un Ryzen AI para detectar personas, vehiculos o equipos en flujos de camara a 640x640, con el NMS aplicado en CPU tras recibir `[1, 84, 8400]`; la cuantizacion INT8 reduce el consumo y la latencia frente al modelo FP32.
- Control de aforo y analitica de retail: deteccion de personas en imagenes o fotogramas fijos para contar ocupantes por zona, aprovechando que las 80 clases COCO incluyen `person` y objetos de uso comun en tienda.
- Analisis de trafico y aparcamiento: deteccion de `car`, `bus`, `truck`, `motorcycle` y `bicycle` en camaras urbanas, con postproceso propio para filtrar por region de interes y umbral de confianza.
- Automatizacion de inventario en almacen: deteccion de clases COCO utiles (`bottle`, `box` si se remapea, `laptop`, `cell phone`) sobre imagenes capturadas por camaras fijas, integrando el ONNX en un servicio local sin dependencia de nube.
- Prototipado rapido de pipelines de vision en PC con Ryzen AI: al ser un ONNX opset 17 estandar con cuantizacion QDQ, sirve como referencia para validar el flujo Quark -> ONNX Runtime / Vitis AI EP antes de portar modelos propios.
- Filtrado previo en sistemas de videovigilancia: usar el detector como primera etapa para recortar regiones con objetos y enviar solo esos recortes a un clasificador o modelo mayor, reduciendo el coste computacional aguas abajo.
- Docencia y benchmarking de cuantizacion: comparar el modelo FP32 base con esta version A8W8 para medir el impacto de la cuantizacion post-entrenamiento en latencia y precision en un caso real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se reclama ninguna reevaluacion de precision para esta cuantizacion ("No accuracy re-evaluation is claimed for this quantization"). Tampoco se aportan medidas de latencia o throughput.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: no disponible en la informacion proporcionada. Por el tamano del modelo (YOLOX-s, del orden de 9 M de parametros) y la cuantizacion INT8, la huella de pesos es de decenas de MB, pero la model card no publica cifras.
- GPU/NPU recomendadas: la model card apunta a NPU de AMD Ryzen AI (etiqueta `AMD P100 : NPU`); no se mencionan GPU NVIDIA ni otras aceleradoras.
- Cabe en hardware consumer: si, en equipos con Ryzen AI; no hay datos sobre ejecucion en GPU consumer NVIDIA en la informacion disponible.
- Opciones de despliegue: ONNX Runtime (con proveedor de ejecucion compatible con Ryzen AI / Vitis AI EP) o cualquier runtime que soporte ONNX opset 17 con QDQ. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de vision.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AMD_yolox-s_640x640_A8W8 (este) | no disponible (YOLOX-s ~9 M, no confirmado) | 640x640 fija | Sin datos publicados | Apache-2.0 | Hugging Face, ONNX INT8 |
| AMD_yolox-s_640x640_FP32 | no disponible | 640x640 fija | Sin datos en esta ficha | Apache-2.0 | Hugging Face, ONNX FP32 |
| YOLOX-s oficial (Megvii) | ~9 M (referencia externa, no confirmada aqui) | configurable | mAP COCO publicado por Megvii en el paper, no reproducido aqui | Apache-2.0 | GitHub / pesos `.pth` |

No se dispone en la informacion proporcionada de comparativas con otros detectores (por ejemplo, variantes de YOLO de otras familias) ni de cifras de mAP para esta version cuantizada.

## Limitaciones y advertencias

- No hay reevaluacion de precision tras la cuantizacion: la caida de mAP respecto al modelo FP32 es desconocida y debe medirse en el dataset objetivo antes de produccion.
- La calibracion usa solo 200 imagenes de COCO val2017 con letterbox gris 114; dominios muy distintos (iluminacion, resolucion, clases fuera de COCO) pueden degradar la precision de forma no cuantificada.
- Entrada fija 1x3x640x640 en NCHW/BGR sin normalizar: cualquier pipeline debe replicar exactamente el preprocesado (incluido el letterbox) o los resultados seran incorrectos.
- El grafo no incluye NMS: es obligatorio implementar postproceso (umbral de confianza, IoU, supresion) y convertir las salidas `cx, cy, w, h` a coordenadas de la imagen original.
- Solo detecta las 80 clases de COCO; no cubre clases personalizadas sin reentrenamiento.
- El modelo base se entreno con imagenes de COCO procedentes de Flickr bajo licencias diversas; el uso comercial de los pesos esta amparado por Apache-2.0, pero las implicaciones sobre datos de entrenamiento no se detallan.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia publica de validacion por terceros.
- No es un modelo de lenguaje: no aplican contextos largos, multilingueismo ni capacidades de razonamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Advantech-EIOT/AMD_yolox-s_640x640_A8W8
- Modelo base FP32: https://huggingface.co/Advantech-EIOT/AMD_yolox-s_640x640_FP32
- Repositorio YOLOX: https://github.com/Megvii-BaseDetection/YOLOX
- Paper YOLOX (arXiv:2107.08430): https://arxiv.org/abs/2107.08430
- Documentacion de AMD Quark: https://quark.docs.amd.com/
- Licencia YOLOX: https://github.com/Megvii-BaseDetection/YOLOX/blob/main/LICENSE
