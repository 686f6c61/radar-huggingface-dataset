# Arm/efficient-sam-s-int8-mlas-onnx

## Resumen

EfficientSAM-S INT8 MLAS ONNX es una version optimizada del modelo de segmentacion de imagenes EfficientSAM-S, desarrollado originalmente por Meta AI Research (Yunyang Xiong et al.) y adaptado por Arm para su despliegue eficiente en CPUs basadas en arquitectura Arm. El modelo resuelve el problema de la segmentacion de imagenes guiada por cajas (box-prompted segmentation), tomando una imagen y una caja delimitadora como entrada para producir una mascara de segmentacion precisa del objeto contenido en dicha caja.

La relevancia de esta version radica en su optimizacion para hardware de servidor Arm, concretamente el procesador AWS Graviton G4 (Neoverse-V2). Mediante cuantizacion INT8 post-entrenamiento dinamica y el uso de los kernels MLAS y KleidiAI de ONNX Runtime, Arm consigue una mejora de 1,70x en latencia y una reduccion de 3,36x en tamano de modelo respecto a la version FP32, manteniendo practicamente identica la precision (mIoU de 74,71% frente a 74,62% del original).

El modelo se distribuye como un unico fichero ONNX de 31,818 MB, lo que lo hace especialmente adecuado para despliegues en infraestructura cloud basada en CPU sin aceleradores GPU dedicados. La licencia Apache-2.0 facilita su adopcion tanto en entornos de investigacion como comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientSAM-S (variante ligera de SAM con encoder de vision eficiente), exportada a ONNX Runtime |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | INT8 (pesos simetricos per-channel de 8 bits, activaciones INT8 dinamicas); atencion del encoder de imagen en INT8 dinamico, atencion del decodificador de mascaras y algunas capas lineales pequenas en FP32 |
| Idiomas soportados | no disponible (modelo de vision, independiente del idioma) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`.onnx`), 31,818 MB |

## Arquitectura y entrenamiento

EfficientSAM-S es una variante eficiente del Segment Anything Model (SAM) disenada para reducir el coste computacional manteniendo la calidad de segmentacion. La arquitectura sigue el esquema encoder-decoder de SAM: un encoder de imagen que procesa la imagen completa y un decodificador de mascaras ligero que, a partir de los embeddings de imagen y de las indicaciones (en este caso, cajas delimitadoras), genera la mascara de segmentacion. El modelo base fue desarrollado por Meta AI Research y entrenado sobre el conjunto de datos SA-1B, aunque los detalles exactos de composicion del dataset de entrenamiento no se especifican en la informacion disponible.

La version publicada por Arm no reentrena el modelo, sino que aplica un flujo de conversion y validacion consciente del hardware: conversion a ONNX Runtime, cuantizacion INT8 post-entrenamiento dinamica (sin conjunto de calibracion), seleccion del backend de ejecucion (CPU execution provider con kernels MLAS y KleidiAI) y actualizaciones de compatibilidad de grafo. Entre las innovaciones tecnicas destacan la eliminacion de cadenas de cuantizacion/descuantizacion de activaciones para que los kernels lineales INT8 cuantizen sus propias entradas, y la reescritura de las matmuls de atencion del encoder de imagen a INT8 dinamico con una escala por fila de softmax para la operacion atencion por valores.

## Capacidades

- Segmentacion de imagenes guiada por cajas delimitadoras (box-prompted segmentation): dada una imagen y una caja, genera la mascara del objeto contenido.
- Segmentacion de instancias en escenarios con multiples objetos mediante multiples indicaciones de caja.
- Inferencia en CPU sin necesidad de GPU, optimizada para arquitecturas Arm (Neoverse-V2 y superiores).
- Ejecucion via ONNX Runtime con el execution provider de CPU y kernels MLAS/KleidiAI.
- Independiente del idioma: procesa imagenes, no texto.
- Compatible con pipelines de vision por computador estandar (preprocesamiento de imagen, postprocesado de mascaras).
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto (no es un modelo de lenguaje).
- No dispone de modo thinking, vision multimodal ni audio.

## Casos de uso

- Segmentacion de objetos en imagenes para pipelines de anotacion automatica: el modelo puede generar mascaras a partir de cajas detectadas por un detector previo (por ejemplo, ViTDet-H, como en la evaluacion del autor), acelerando la creacion de datasets de segmentacion en proyectos de vision artificial.
- Edicion de imagenes y eliminacion de fondos: integrado en herramientas de retoque, permite aislar objetos delimitados por una caja para su recorte o reemplazo de fondo, con inferencia en CPU a ~1 FPS en AWS Graviton G4.
- Analisis de imagenes medicas o cientificas: segmentacion de regiones de interes delimitadas por cajas en imagenes de microscopia o radiologia, donde el despliegue en CPU evita depender de GPUs en entornos clinicos.
- Vision por computador en el borde (edge) y servidores Arm: al ejecutarse en CPUs Arm con ONNX Runtime, encaja en infraestructura cloud basada en Graviton o en dispositivos Arm de altas prestaciones sin acelerador grafico.
- Automatizacion de flujos de inspeccion industrial: segmentacion de piezas o defectos delimitados por cajas en cadenas de produccion, con latencia p50 inferior a 1 segundo por imagen en el hardware de referencia.
- Preprocesado para modelos downstream: generar mascaras que alimenten pipelines de clasificacion, conteo de objetos o analisis de formas, aprovechando el reducido tamano del modelo (31,8 MB) para despliegues con restricciones de memoria.
- Prototipado rapido en investigacion: el fichero ONNX unico y el ejemplo de inferencia incluido permiten validar segmentacion en CPU sin infraestructura GPU.

## Benchmarks y rendimiento

Resultados de precision sobre COCO 2017 val2017 (2500 muestras), comparando el modelo original con la version optimizada por Arm:

| Metrica | Original / baseline | Arm-optimized | Cambio |
|---|---:|---:|---:|
| mIoU (cajas ground-truth) | 74,62% | 74,71% | +0,09 pp |
| Segm mAP@0.5:0.95 (prompts ViTDet-H) | 42,81% | 42,91% | +0,10 pp |
| Segm mAP@0.5 | 69,91% | 70,17% | +0,26 pp |
| Segm mAP@0.75 | 45,03% | 45,11% | +0,08 pp |

Resultados de rendimiento en la configuracion de referencia (AWS Graviton G4, Neoverse-V2, Ubuntu 24.04.4 LTS, onnxruntime 1.26.0 CPU, MLAS + KleidiAI, 8 hilos intra-op, batch 1):

| Metrica | Original / baseline | Arm-optimized | Mejora |
|---|---:|---:|---:|
| Latencia p50 | 1656,103 ms | 971,796 ms | 1,70x |
| Latencia p90 | 1658,775 ms | 974,172 ms | 1,70x |
| Latencia p99 | 1663,513 ms | 976,27 ms | 1,70x |
| Throughput | 0,6 FPS | 1,03 FPS | 1,72x |
| Tamano del modelo | 106,838 MB | 31,818 MB | 3,36x menor |
| Memoria pico | 1321,57 MB | 1556,53 MB | 1,18x mas |

## Requisitos de hardware

- VRAM: no aplica; el modelo esta disenado para CPU. Memoria pico medida de 1556,53 MB en la configuracion de referencia.
- GPU recomendadas: no aplica (modelo optimizado para CPU Arm). Podria ejecutarse en GPU via ONNX Runtime, pero no es el objetivo de esta publicacion.
- CPU de referencia: AWS Graviton G4 con nucleos Neoverse-V2 (arm64), 8 hilos intra-op.
- Cabe en hardware consumer: si, en cualquier CPU moderna con suficiente RAM (~1,6 GB de pico); el modelo de 31,8 MB es muy ligero en almacenamiento.
- Opciones de despliegue: ONNX Runtime (CPU execution provider) con kernels MLAS y KleidiAI; el repositorio incluye `example.py`, `config.yaml`, `metadata.yaml`, `pyproject.toml` y `uv.lock` para reproducibilidad.
- Latencia y throughput estimados: ~972 ms p50 (1,03 FPS) en AWS Graviton G4 con batch 1; la latencia puede variar en otras CPUs Arm.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Precision (COCO val2017) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EfficientSAM-S INT8 MLAS ONNX (este) | no disponible | Imagen + cajas | mIoU 74,71% / mAP 42,91% | Apache-2.0 | ONNX, Hugging Face |
| EfficientSAM-S (original FP32) | no disponible | Imagen + cajas | mIoU 74,62% / mAP 42,81% | Apache-2.0 | GitHub, pesos originales |
| SAM (Segment Anything, Meta) | no disponible | Imagen + puntos/cajas/mascaras | no disponible en esta ficha | Apache-2.0 | GitHub, Hugging Face |

No se dispone de datos de benchmarks de otros modelos comparables en la informacion proporcionada. La comparativa con SAM completo se limita a categoria y licencia, ya que sus metricas no se incluyen en los datos disponibles.

## Limitaciones y advertencias

- Modelo de vision: no genera texto ni soporta razonamiento, tool calling ni agentes; su unica funcion es la segmentacion guiada por cajas.
- Requiere indicaciones de caja: no realiza segmentacion automatica sin prompt; depende de un detector previo o de cajas proporcionadas por el usuario.
- Precision limitada a COCO 2017: los resultados (mIoU 74,71%, mAP 42,91%) se han medido en ese conjunto; el rendimiento en dominios distintos (medico, industrial, satelital) puede degradarse y debe reevaluarse.
- Memoria pico superior al original: aunque el modelo es 3,36x mas pequeno, la memoria pico aumenta un 18% (1556,53 MB frente a 1321,57 MB), lo que debe tenerse en cuenta en entornos con RAM restringida.
- Optimizado para Arm: el rendimiento medido corresponde a AWS Graviton G4 con kernels MLAS/KleidiAI; en otras arquitecturas (x86) puede no alcanzar las mismas mejoras.
- Riesgo de alucinacion: en segmentacion se traduce en mascaras incorrectas o incompletas cuando la caja no delimita bien el objeto o hay oclusiones; conviene validar en produccion.
- Sesgos: no documentados en la informacion disponible; al entrenarse sobre SA-1B/COCO, puede heredar sesgos de representacion de dichos datasets.
- Licencia Apache-2.0: permite uso comercial, pero se recomienda revisar las condiciones de los datos de evaluacion (COCO) y de los modelos base.
- Sin garantia de rendimiento identico: el autor advierte que los resultados no garantizan el mismo rendimiento en todos los sistemas Arm.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Arm/efficient-sam-s-int8-mlas-onnx
- Model card en Arm AI Portal: https://developer.arm.com/ai/models/hugging-face/Arm/efficient-sam-s-int8-mlas-onnx/efficientsam-s-graviton-onnx-onnx
- Repositorio original EfficientSAM (Meta AI Research): https://github.com/yformer/EfficientSAM
