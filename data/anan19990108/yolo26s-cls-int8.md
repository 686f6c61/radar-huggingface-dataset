# anan19990108/yolo26s-cls-int8

## Resumen

`anan19990108/yolo26s-cls-int8` es un paquete de inferencia cuantizada en INT8 del clasificador de imagenes YOLO26s de Ultralytics, derivado del checkpoint oficial `yolo26s-cls.pt` (release v8.4.0). El modelo predice las 1.000 clases de ImageNet a partir de recortes RGB de 224 × 224 píxeles y se distribuye en tres formatos: ONNX (6,71 MiB), TFLite (6,70 MiB) y un contexto compilado para el backend QNN HTP de Qualcomm (6,63 MiB).

La relevancia de esta publicacion radica en que ofrece una ruta de despliegue en hardware de borde Qualcomm (SoC ID 603, QAIRT 2.47.0, Linux AArch64) con latencias de milisegundos y una perdida de precision inferior a un punto porcentual respecto al modelo FP32 de referencia. Incluye recetas deterministas de calibracion y transformaciones de grafo documentadas, lo que facilita la reproducibilidad.

No es un modelo de lenguaje: es un clasificador de imagenes convolucional cuantizado, orientado a inferencia en dispositivos con NPU/HTP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional de clasificacion (YOLO26s classification, Ultralytics) |
| Parametros totales | no disponible (pesos INT8 de ~6,7 MiB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen 224 × 224 RGB) |
| Tipos de cuantizacion | INT8 (pesos y activaciones en 8 bits; sesgo y acumulacion en INT32) |
| Idiomas soportados | no aplica (clasificacion de imagenes, 1.000 clases ImageNet) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX, TFLite (LiteRT), contexto QNN HTP compilado (`context.bin`) |

## Arquitectura y entrenamiento

El modelo base es el checkpoint oficial de clasificacion `yolo26s-cls.pt` de Ultralytics (v8.4.0), una red convolucional de la familia YOLO26 en su variante "s" (small) para clasificacion de imagen completa. La entrada es un recorte RGB de 224 × 224 y la salida son 1.000 logits/clases de ImageNet. Esta publicacion no reentrena el modelo: aplica cuantizacion post-entrenamiento (PTQ) con calibracion determinista documentada en `examples/rebuild/README.md`.

Los detalles tecnicos destacables son la cuantizacion INT8 de pesos y activaciones con sesgo y acumulacion en INT32, y la ejecucion de la parte neural en el HTP de Qualcomm mientras el preprocesado JPEG y el ranking se ejecutan en el host. El paquete incluye hashes de los checkpoints en `config.json` y un ejemplo de reconstruccion offline que reproduce las transformaciones de grafo y la comparacion de referencia. No se documenta el numero de tokens de entrenamiento ni la composicion del dataset original (corresponde al entrenamiento de Ultralytics, no publicado en esta ficha).

## Capacidades

- Clasificacion de imagenes en 1.000 clases de ImageNet a partir de recortes RGB de 224 × 224.
- Inferencia en tres runtimes: ONNX Runtime con Execution Provider QNN, LiteRT/TFLite con delegado QNN y QNN nativo sobre HTP.
- Ejecucion en CPU (ejemplo Python de clasificacion) y en NPU/HTP de Qualcomm (SoC ID 603, QAIRT 2.47.0, Linux AArch64).
- Cuantizacion INT8 con precision dentro de un punto porcentual del modelo FP32 en las tres distribuciones evaluadas.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (no es un modelo de lenguaje).
- No dispone de modo "thinking", vision generativa ni audio: solo clasificacion.

## Casos de uso

- Clasificacion en dispositivos de borde con NPU Qualcomm: el paquete incluye `context.bin` listo para ejecutar en HTP, con latencias p95 de 0,8-2,2 ms, adecuado para camaras inteligentes o IoT industrial con SoC ID 603.
- Filtrado rapido de imagenes en pipelines de datos: clasificar lotes de recortes 224 × 224 para etiquetado preliminar o deduplicacion por clase antes de un modelo mayor.
- Modulo de pre-clasificacion en aplicaciones moviles Android: el formato TFLite con delegado QNN permite integrar el clasificador en apps con latencia sub-milisegundo por imagen.
- Control de calidad en linea de produccion: clasificar piezas o productos en tiempo real sobre hardware embebido Linux AArch64 con el runtime nativo QNN.
- Clasificacion en servidores con ONNX Runtime: desplegar `model.onnx` en infraestructura x86 o ARM con el EP QNN cuando se disponga de acelerador Qualcomm, o en CPU como fallback.
- Benchmarking y validacion de cuantizacion: usar los ejemplos y `evaluation/results.json` (hashes, precision por runtime) para comparar perdida de precision INT8 frente a FP32 en nuevas plataformas.
- Prototipado de vision clasica en entornos con recursos limitados: los ~6,7 MiB de pesos INT8 permiten cargar el modelo en memoria reducida sin GPU dedicada.

## Benchmarks y rendimiento

Precision Top-1 / Top-5 sobre recortes RGB identicos; cada modelo predice las 1.000 clases. Medido el 2026-12-10. No son resultados oficiales de validacion de ImageNet.

| Evaluacion | Imagenes | FP32 | ONNX | TFLite | Native |
|---|---:|---:|---:|---:|---:|
| ImageNetV2 MatchedFrequency | 10000 | 63,29% / 84,59% | 62,93% / 83,90% | 63,11% / 83,83% | 62,93% / 83,90% |
| ImageNetV2 Threshold0.7 (subconjunto disjunto) | 3902 | 72,35% / 91,65% | 72,17% / 91,13% | 72,22% / 90,90% | 72,17% / 91,13% |
| ImageNetV2 TopImages (confirmacion final disjunta) | 3869 | 81,57% / 96,17% | 81,75% / 95,86% | 81,88% / 95,86% | 81,75% / 95,86% |

Latencia en Linux (JPEG a top-5, p95, mediana de cuatro mediciones p95 por brazo, 500 imagenes por ejecucion, 10 calentamientos, orden ABBABAAB):

| Runtime | p95 | Referencia p95 | Reduccion |
|---|---:|---:|---:|
| ONNX QNN EP | 0,888 ms | 1,048 ms | 15,32% |
| TFLite QNN delegate | 0,817 ms | 0,889 ms | 8,06% |
| QNN native | 2,197 ms | 2,496 ms | 11,98% |

El tiempo incluye decodificacion JPEG en memoria, recorte, empaquetado, inferencia y ranking; excluye lecturas de fichero y setup. La comparacion ONNX/nativo usa el mismo grafo neural corregido con I/O en float restaurado; no es un modelo Qualcomm descargado ni un export ONNX por defecto sin tocar. No hay mediciones de potencia, termica ni memoria.

## Requisitos de hardware

- VRAM/RAM estimada: pesos INT8 de ~6,7 MiB; el consumo de memoria de inferencia no esta documentado en la informacion disponible.
- GPU recomendadas: no aplica GPU generica; el objetivo principal es el HTP de Qualcomm (SoC ID 603, QAIRT 2.47.0, Linux AArch64). En CPU funciona el ejemplo Python con ONNX/TFLite.
- Cabe en hardware de borde: si, con huella de ~6,7 MiB, apto para dispositivos Qualcomm con NPU HTP.
- Opciones de despliegue: ONNX Runtime con EP QNN, LiteRT/TFLite con delegado QNN, runtime QNN nativo (HTP) y ejecucion en CPU via Python (ejemplo `examples/classify.py`).
- Latencia y throughput: p95 de 0,817-2,197 ms (JPEG a top-5) segun runtime en el objetivo Linux AArch64 documentado; throughput no publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yolo26s-cls-int8 (este) | ~6,7 MiB INT8 (total no disponible) | Imagen 224 × 224, 1.000 clases | Top-1 62,93-81,88% segun distribucion ImageNetV2 | AGPL-3.0 | Hugging Face (ONNX/TFLite/QNN) |
| YOLO26s classification FP32 (base) | no disponible | Imagen 224 × 224, 1.000 clases | Top-1 63,29-81,57% segun distribucion ImageNetV2 | AGPL-3.0 | Ultralytics (checkpoint `.pt`) |
| Otros clasificadores ImageNet cuantizados INT8 | no disponible | Imagen 224 × 224 | no disponible | variable | no disponible |

La comparativa con alternativas externas (por ejemplo, clasificadores ResNet/MobileNet INT8) no esta documentada en la informacion disponible; solo se dispone de la comparacion frente al FP32 de origen, donde la perdida es inferior a un punto porcentual en todas las metricas y distribuciones.

## Limitaciones y advertencias

- Los resultados de precision son sobre ImageNetV2 y subconjuntos disjuntos, no sobre la validacion oficial de ImageNet; el solapamiento con el conjunto de entrenamiento es desconocido.
- Riesgo de sesgo y alucinacion: como clasificador de 1.000 clases, puede asignar etiquetas erroneas con alta confianza en imagenes fuera de distribucion; no hay analisis de sesgos publicado.
- Limitacion de dominio: solo clasificacion de imagen completa en 1.000 clases ImageNet; no hace deteccion, segmentacion ni generacion.
- Restriccion de licencia: AGPL-3.0, con implicaciones copyleft para uso comercial y distribucion; consultar la licencia de Ultralytics.
- El contexto QNN compilado esta atado a un objetivo concreto (Linux AArch64, SoC ID 603, QAIRT 2.47.0); no es portable a otros SoC o versiones de QAIRT sin recompilar.
- La comparacion de latencia es una reconstruccion propia con grafo corregido, no un export ONNX por defecto; los numeros no son directamente extrapolables a otros despliegues.
- No hay mediciones de potencia, termica ni memoria; el rendimiento en produccion puede variar con la carga y la afinidad de nucleos.
- El modelo no es multilingue ni de lenguaje: no aplica soporte de idiomas, tool calling ni agentes.

## Enlaces

- Hugging Face: https://huggingface.co/anan19990108/yolo26s-cls-int8
- Paquete completo (ONNX/TFLite/QNN): https://huggingface.co/anan19990108/yolo26s-cls-int8-onnx-tflite-qnn
- Checkpoint oficial YOLO26s classification: https://github.com/ultralytics/assets/releases/download/v8.4.0/yolo26s-cls.pt
- Licencia Ultralytics: https://www.ultralytics.com/license
- Detalles de evaluacion: `evaluation/results.json` (en el repositorio)
- Ejemplo de reconstruccion offline: `examples/rebuild/README.md` (en el repositorio)
