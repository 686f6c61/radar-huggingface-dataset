# litert-community/yolox-s-litert

## Resumen

YOLOX-S LiteRT es una conversión del detector de objetos YOLOX-S de Megvii (entrenado sobre COCO) a un archivo `.tflite` GPU-native, publicada por la comunidad litert-community. El modelo ejecuta la inferencia completa sobre el delegado GPU de LiteRT sin caídas a CPU, con pesos en FP16 y un tamaño de tan solo 18,2 MB, lo que lo hace apto para dispositivos móviles y edge.

La contribución técnica principal es la reescritura del grafo de operaciones: el stem Focus de YOLOX, que originalmente se traduce a operaciones `GATHER_ND` que el delegado GPU rechaza, se pliega en una convolución de 6×6 con stride 2 numéricamente equivalente. El resultado es un grafo sin operaciones problemáticas para GPU (sin GATHER, TopK ni Cast) y sin tensores de más de 4 dimensiones.

La entrada es una imagen de 640×640 en formato NHWC, BGR con rango 0-255 sin normalización (letterbox con relleno gris 114), y la salida son 8400 anclas con 85 valores por ancla (4 coordenadas de caja, 1 objectness y 80 clases). El decodificado de cajas y el NMS se realizan en el host.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (YOLOX-S) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | FP16 |
| Idiomas soportados | no aplica |
| Licencia | Apache-2.0 |
| Formato de pesos | TFLite (.tflite) |

## Arquitectura y entrenamiento

YOLOX-S es una red convolucional pura de detección de objetos de la familia YOLOX de Megvii. La modificación principal respecto al modelo original es la fusión del stem Focus (que hacía slicing space-to-depth con stride 2) junto con la convolución 3×3 posterior en una única convolución 6×6 con stride 2, numéricamente exacta. Las activaciones SiLU se traducen a LOGISTIC+MUL en el grafo. Las cajas no se decodifican dentro del grafo: la salida contiene coordenadas raw en unidades de rejilla que deben decodificarse en el host. Todo el grafo reside en el delegado GPU (residencia completa LITERT_CL, 362/362 operaciones en GPU, cero fallback a CPU).

El modelo fue entrenado por Megvii sobre COCO 2017 (train2017), un conjunto de datos público académico con licencia Creative Commons, sin datos adicionales ni privados. Los pesos son los oficiales de Megvii y no se han modificado; solo se ha recompilado el grafo de operaciones para la ejecución en GPU. No se dispone de información sobre RLHF ni DPO (no aplica a un modelo de detección).

## Capacidades

- Detección de objetos en 80 categorías de COCO.
- Inferencia completamente en GPU (delegado LiteRT/LITERT_CL) en Android, sin fallback a CPU.
- Inferencia en NPU Qualcomm Hexagon mediante compilación JIT en dispositivo al primer uso.
- Salida de cajas sin decodificar (raw anchors) para optimizar la compatibilidad con GPU.
- Ejecución local en dispositivos móviles (verificado en Pixel 8a y Samsung Galaxy S26).
- No incluye capacidades de texto, visión generativa, tool calling ni agentes.

## Casos de uso

- Detección de objetos en tiempo real en aplicaciones Android: el modelo cabe en memoria (18,2 MB) y se ejecuta sobre el delegado GPU de LiteRT sin fallback a CPU, lo que permite procesar fotogramas de cámara en streaming en un smartphone de gama media o alta. Se usaría con `CompiledModel.create` en acelerador GPU y decodificado+NMS en el host.
- Procesamiento en NPU de dispositivos con Snapdragon: en un Galaxy S26 con Hexagon v81 la inferencia mediana es de 2,91 ms frente a 11,19 ms en GPU (3,84x más rápido), y la carga inicial de 108 ms frente a 979 ms. Adecuado para pipelines que requieren latencia submilisegundo por fotograma dentro de un proceso único con `CompiledModel` 2.2.0.
- Conteo de peatones y vehículos en aplicaciones de movilidad urbana: COCO incluye las 80 categorías estándar (persona, coche, autobús, bicicleta…), y el formato de salida permite filtrar por clase y aplicar NMS por clase en el host para conteo fiable sobre secuencias de vídeo.
- Automatización industrial de bajo coste: el modelo puede desplegarse en placas Android o ARM con LiteRT, sirviendo para detectar piezas defectuosas, presencia de materiales o inventario en estanterías sin dependencia de nube.
- Prototipado rápido en escritorio con Python: el snippet con `ai_edge_litert.interpreter.Interpreter` permite validar el modelo en un portátil antes de portarlo a móvil, con el mismo preprocesado letterbox (relleno gris 114) y decodificado de anclas.
- Sistemas de vigilancia o análisis de imagen con requisitos de privacidad: al ejecutarse en dispositivo, las imágenes no salen del terminal. COCO contiene personas como categoría, pero el modelo solo emite clase y caja, sin atributos de identidad.
- Selección de backend en fase de diseño: la tabla de rendimiento del autor (Pixel 8a, Galaxy S26) permite decidir entre GPU (OpenCL) y NPU (Hexagon) para una carga de trabajo concreta antes de fijar el `Accelerator` en `CompiledModel.Options`.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| COCO val2017 AP | 40.5 | Referencia FP32 |
| Pixel 8a, GPU OpenCL (TfLiteGpuDelegateV2) | 362 / 362 operaciones en GPU | benchmark_model |
| Snapdragon 8 Elite Gen 5, NPU Hexagon v81 | 2,91 ms mediana / 2,71 ms mínima | N=50 tras 5 de calentamiento, sin throttling |
| Snapdragon 8 Elite Gen 5, GPU Adreno | 11,19 ms mediana / 10,85 ms mínima | N=50 tras 5 de calentamiento |
| Carga en NPU | 108 ms | JIT en dispositivo; compilación inicial 1,5 s |
| Carga en GPU | 979 ms | — |
| Aceleración NPU vs GPU | 3,84x en inferencia, 9,04x en carga | Fuente: autor |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K no aplican) en la información disponible.

## Requisitos de hardware

- Tamaño del modelo: 18,2 MB (FP16), lo que permite desplegarlo en prácticamente cualquier dispositivo Android moderno.
- GPU compatible: delegado GPU de LiteRT (OpenCL en Android). Verificado en Pixel 8a (Tensor G3, Android 16) con residencia completa en GPU.
- NPU compatible: Qualcomm Hexagon v81 (verificado en Samsung Galaxy S26 con Snapdragon 8 Elite Gen 5, SM8850, Android 16).
- No requiere GPU de escritorio; para validación en escritorio basta una CPU con el intérprete `ai_edge_litert`.
- Opciones de despliegue: LiteRT `CompiledModel` (Kotlin/Android, acelerador GPU o NPU), intérprete LiteRT en Python (`ai_edge_litert.interpreter.Interpreter`) y `benchmark_model` de TFLite.
- Latencia: 2,91 ms mediana en NPU Hexagon v81; 11,19 ms mediana en GPU Adreno. La aplicación debe aplicar el decodificado de anclas y el NMS en host, que se suman a esta latencia y no se han medido en la información disponible.
- No se dispone de datos de VRAM para GPU de escritorio porque el modelo está orientado a LiteRT móvil; su tamaño de 18,2 MB hace que quepa con holgura en cualquier GPU con varios GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | AP COCO val2017 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLOX-S (esta conversión LiteRT GPU) | no disponible | 640×640 | 40.5 (FP32) | Apache-2.0 | Hugging Face, litert-community |
| YOLOX-S original (Megvii) | no disponible | 640×640 | 40.5 | Apache-2.0 | Repositorio oficial Megvii |
| YOLOv8-S | no disponible | 640×640 | no disponible en esta ficha | AGPL-3.0 / enterprise | Ultralytics |
| YOLOv5-S | no disponible | 640×640 | no disponible en esta ficha | GPL-3.0 / enterprise | Ultralytics |

La comparativa con otros detectores no puede cuantificarse con datos verificados en esta ficha; solo se ha publicado el AP 40.5 del propio modelo. La ventaja diferencial verificada es la ejecución completa en GPU LiteRT y en NPU Hexagon sin fallback, con licencia Apache-2.0.

## Limitaciones y advertencias

- El modelo no decodifica cajas en el grafo; el integrador debe implementar en host la fórmula de decodificado (`cx=(raw_cx+gx)*stride`, `w=exp(raw_w)*stride`), la multiplicación `obj * max_class` y el NMS por clase. Omitir el NMS produce detecciones duplicadas.
- Preprocesado obligatorio: letterbox uniforme con relleno gris 114 abajo y a la derecha, entrada BGR en rango 0-255 sin normalización. Un preprocesado RGB o normalizado altera las detecciones.
- Solo 80 clases de COCO; no detecta categorías fuera de ese vocabulario.
- El modelo fue entrenado sobre COCO 2017; el sesgo del dataset (prevalencia de personas y objetos cotidianos en contextos occidentales) se hereda íntegramente. COCO incluye la categoría persona; el modelo solo emite clase y caja, sin atributos personales.
- No se dispone de información sobre robustez ante dominios fuera de COCO (cámaras térmicas, radiografía, visión nocturna).
- El rendimiento en NPU requiere dispositivos con Hexagon v81 (Snapdragon 8 Elite Gen 5) y LiteRT `CompiledModel` 2.2.0; en dispositivos anteriores el camino es GPU o CPU.
- Las mediciones de latencia corresponden a inferencia pura; el decodificado y NMS en host no están medidos y añaden tiempo al pipeline.
- Licencia Apache-2.0, permite uso comercial siempre que se conserven avisos de copyright y la licencia; el modelo está derivado de pesos oficiales de Megvii bajo la misma licencia.
- El modelo no tiene capacidades multilingües ni generativas; no debe evaluarse como LLM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litert-community/yolox-s-litert
- Repositorio de ejemplos y script de conversión (`compiled_model_api/object_detection`): https://github.com/google-ai-edge/litert-samples
- Herramienta `benchmark_model` de TFLite: https://ai.google.dev/edge/litert/models/measurement
