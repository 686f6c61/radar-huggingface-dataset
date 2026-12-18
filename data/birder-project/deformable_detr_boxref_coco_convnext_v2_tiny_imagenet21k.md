# birder-project/deformable_detr_boxref_coco_convnext_v2_tiny_imagenet21k

## Resumen

El modelo `deformable_detr_boxref_coco_convnext_v2_tiny_imagenet21k`, publicado por birder-project, es un detector de objetos basado en Deformable DETR con refinamiento de cajas (box refinement) y un backbone ConvNeXt v2 Tiny preentrenado en ImageNet-21K, ajustado posteriormente sobre COCO 2017 (80 clases). Con 40 millones de parametros, se posiciona como una alternativa ligera para deteccion de objetos end-to-end sin necesidad de postprocesado NMS obligatorio (aunque soporta Soft-NMS opcional).

El modelo resuelve el problema de deteccion de objetos en imagenes RGB con un pipeline sencillo: carga via la libreria `birder`, transformacion de inferencia y salida directa como diccionario con cajas, etiquetas y puntuaciones. Su relevancia radica en combinar la eficiencia de Deformable DETR (atencion deformable que reduce coste computacional frente a DETR original) con un backbone moderno ConvNeXt v2, logrando mAP de 46,36 a 640 px y 47,33 a 800 px sobre COCO, con un peso de repositorio de solo 0,3 GB.

La licencia Apache 2.0 y el soporte de kernels personalizados (con opcion de desactivarlos via `DISABLE_CUSTOM_KERNELS=1`) lo hacen adecuado para entornos de produccion donde se requiera control sobre la compilacion y el despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Deformable DETR con box refinement y backbone ConvNeXt v2 Tiny |
| Parametros totales | 40,0 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada 640x640 lado corto, dinamico) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (libreria `birder`); tamano del repo 0,3 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Deformable DETR (Zhu et al., 2021), que sustituye la atencion global del transformer original por atencion deformable sobre un numero reducido de puntos de muestreo por consulta, reduciendo drasticamente el coste computacional y acelerando la convergencia. Incorpora refinamiento iterativo de cajas (box refinement) para mejorar la localizacion. El backbone es ConvNeXt v2 Tiny (Woo et al., 2023), una red convolucional moderna co-disenada con masked autoencoders, preentrenada en ImageNet-21K antes del ajuste en COCO 2017.

El entrenamiento se realiza sobre COCO 2017 con 80 clases. El modelo usa kernels personalizados optimizados para Soft-NMS y operaciones de atencion deformable; si hay problemas de compilacion, se puede activar `DISABLE_CUSTOM_KERNELS=1` para usar implementaciones puras de PyTorch. Soft-NMS (Bodla et al., 2017) es opcional y se activa mediante `custom_config={"soft_nms": True}`. No se dispone de informacion sobre el numero exacto de tokens/imagenes de entrenamiento, composicion detallada del dataset ni si se empleo RLHF/DPO (no aplica en vision).

## Capacidades

- Deteccion de objetos en imagenes RGB con 80 clases de COCO 2017.
- Salida end-to-end: cajas en formato [x1, y1, x2, y2], etiquetas de clase y puntuaciones de confianza.
- Soporte de refinamiento de cajas (box refinement) para mejor localizacion.
- Soft-NMS opcional para suprimir detecciones duplicadas.
- Entrada de tamano dinamico (entrenado a 640x640 lado corto, evaluado tambien a 512 y 800 px).
- Inferencia con kernels personalizados optimizados o implementacion pura de PyTorch.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un modelo de vision puro).
- No dispone de modo thinking, vision-language, audio ni generacion de texto.

## Casos de uso

- Deteccion de objetos en imagenes de vigilancia o control de aforo: el modelo procesa imagenes RGB a 640 px con mAP 46,36, adecuado para contar personas o vehiculos en escenas controladas con un coste computacional bajo (40 M de parametros).
- Analisis de inventario en retail: deteccion de productos en estanterias usando las 80 clases de COCO como base o como punto de partida para fine-tuning en clases especificas.
- Preprocesado en pipelines de vision para conduccion autonoma simulada: deteccion de peatones, vehiculos y senales con entrada dinamica (hasta 800 px para mayor precision, mAP 47,33).
- Moderacion de contenido visual: localizacion de objetos potencialmente sensibles en imagenes antes de un filtro posterior, aprovechando la salida estructurada con puntuaciones.
- Automatizacion de anotacion de datasets: generacion de cajas y etiquetas preliminares sobre imagenes nuevas para acelerar el etiquetado humano, con Soft-NMS para reducir duplicados.
- Integracion en sistemas embebidos o edge: con 40 M de parametros y repo de 0,3 GB, es viable en GPUs consumer o dispositivos con memoria limitada para inferencia en tiempo real.
- Analisis de imagenes medicas o industriales como modelo base: fine-tuning sobre dominios especificos aprovechando el backbone ConvNeXt v2 preentrenado en ImageNet-21K.

## Benchmarks y rendimiento

| Metrica | 512x512 px | 640 px (lado corto) BS=1 sin masking | 640 px BS=2 con masking | 800 px BS=1 sin masking | 800 px BS=2 con masking |
|---|---|---|---|---|---|
| mAP | 41,61 | 46,36 | 46,39 | 47,33 | 47,29 |
| mAP @ 0.50 | 60,48 | 66,11 | 66,15 | 67,39 | 67,36 |
| mAP @ 0.75 | 44,38 | 49,90 | 49,95 | 51,13 | 51,12 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 40 M de parametros y entrada de 640x640, el modelo es muy ligero (pesos en fp32 ~160 MB, en fp16 ~80 MB), por lo que la VRAM dominante sera la de las activaciones de la atencion deformable.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM es suficiente; A100, H100, RTX 4090, RTX 3090, RTX 3060 o incluso GPUs integradas modernas.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer con >= 4 GB de VRAM.
- Opciones de despliegue: libreria `birder` (PyTorch), exportacion a ONNX no documentada; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de vision de este tipo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/Entrada | mAP COCO | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| deformable_detr_boxref_coco_convnext_v2_tiny_imagenet21k | 40,0 M | 640 px lado corto (dinamico) | 46,36 (640 px) | Apache 2.0 | Hugging Face (birder-project) |
| Deformable DETR original (ResNet-50) | ~40 M | 800 px | ~43,8 (referencia paper) | Apache 2.0 | GitHub oficial |
| DETR (ResNet-50) | ~41 M | 800 px | ~42,0 (referencia paper) | Apache 2.0 | GitHub oficial |
| YOLOv8n | ~3,2 M | 640 px | ~37,3 | AGPL-3.0 | Ultralytics |

Nota: los valores de modelos comparativos son referencias generales de la literatura; no se han publicado comparativas directas en la informacion disponible. La licencia Apache 2.0 frente a AGPL-3.0 de YOLOv8 es una ventaja para uso comercial.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse en COCO 2017, hereda los sesgos de ese dataset (predominio de clases y escenas occidentales); no se documentan analisis de sesgo.
- Riesgo de alucinacion: en deteccion de objetos se traduce en falsos positivos o cajas mal localizadas, especialmente en clases poco representadas o escenas con oclusion.
- Limitaciones de contexto o idioma: no aplica procesamiento de lenguaje; la entrada es exclusivamente imagen RGB. No se especifican limitaciones de resolucion mas alla del tamano dinamico.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; incluir el aviso de licencia y cambios realizados.
- Caveats para produccion: los kernels personalizados pueden fallar en compilacion segun el entorno; usar `DISABLE_CUSTOM_KERNELS=1` como fallback (posible impacto en rendimiento). El modelo requiere la libreria `birder` para carga sencilla; no hay formatos GGUF/ONNX documentados. No se han publicado datos de latencia ni throughput, por lo que habria que medirlos en el hardware objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/birder-project/deformable_detr_boxref_coco_convnext_v2_tiny_imagenet21k
- Paper Deformable DETR: https://arxiv.org/abs/2010.04159
- Paper Soft-NMS: https://arxiv.org/abs/1704.04503
- Paper ConvNeXt V2: https://arxiv.org/abs/2301.00808
