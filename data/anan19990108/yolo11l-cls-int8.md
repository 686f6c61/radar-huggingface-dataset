# anan19990108/yolo11l-cls-int8

## Resumen

YOLO11l-cls-int8 es un paquete de inferencia cuantizada en INT8 del modelo de clasificacion de imagenes YOLO11l de Ultralytics, exportado a ONNX, TFLite y un contexto compilado para el backend QNN HTP de Qualcomm. Lo publica el usuario anan19990108 en Hugging Face y resuelve la clasificacion de 1.000 clases de ImageNet a partir de recortes RGB de 224 × 224 píxeles. Su relevancia radica en que ofrece el mismo checkpoint en tres formatos de ejecucion con precision casi identica al modelo FP32 original, medido sobre ImageNetV2, y con latencias de milisegundos en hardware Qualcomm Linux AArch64.

El paquete incluye los pesos cuantizados (14,01 MiB en ONNX, 13,98 MiB en TFLite y 13,80 MiB en el contexto HTP), un `config.json` con etiquetas, preprocesado y codificacion de tensores, ejemplos de inferencia en Python y un script para ejecutar el contexto nativo. La cuantizacion es PTQ (post-training quantization) por defecto, con una receta de calibracion determinista documentada en el repositorio. La licencia es AGPL-3.0, heredada del checkpoint oficial de Ultralytics.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN de clasificacion (familia YOLO11, variante `l` de clasificacion) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 224 × 224 RGB) |
| Tipos de cuantizacion | INT8 (PTQ por defecto, calibracion determinista) |
| Idiomas soportados | no disponible (salida: 1.000 etiquetas de ImageNet) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (14,01 MiB), TFLite (13,98 MiB), contexto QNN HTP (13,80 MiB) |

## Arquitectura y entrenamiento

El modelo es la variante de clasificacion `yolo11l-cls` de Ultralytics, una red convolucional que predice 1.000 clases de ImageNet sobre recortes RGB de 224 × 224. El paquete no reentrena el modelo: parte del checkpoint oficial `yolo11l-cls.pt` (v8.4.0) y aplica transformaciones de grafo y cuantizacion INT8 post-entrenamiento para generar los tres artefactos de despliegue.

La cuantizacion se realiza con una receta de calibracion determinista y reproducible, documentada en `examples/rebuild/README.md`, junto con las transformaciones de grafo necesarias. El autor indica que el export ONNX por defecto sin modificar fallo los controles de calidad del HTP y quedo excluido de la comparativa principal de velocidad; las versiones ONNX y nativa comparten una normalizacion de codificacion de atencion corregida, mientras que TFLite usa el valor por defecto sin cambios. Los hashes del checkpoint estan en `config.json`.

## Capacidades

- Clasificacion de imagenes en 1.000 clases de ImageNet sobre recortes RGB de 224 × 224.
- Inferencia en tres runtimes: ONNX Runtime con QNN EP, LiteRT/TFLite con delegado QNN y contexto nativo QNN HTP.
- Ejecucion en CPU mediante el ejemplo Python (`examples/classify.py`) y en HTP de Qualcomm en Linux AArch64.
- Salida de las cinco etiquetas con mayor puntuacion y sus probabilidades en el ejemplo Python.
- Codificacion de probabilidades y layouts de tensor definidos en `config.json`.
- No dispone de tool calling, agentes, razonamiento multi-paso, capacidades multilingues ni modos especiales de pensamiento.

## Casos de uso

- Clasificacion de fotos en dispositivos Qualcomm Linux AArch64: el contexto HTP compilado permite ejecutar inferencia en el DSP con latencias p95 de 2,875 ms por imagen, adecuado para pipelines embebidos con requisitos de tiempo real.
- Clasificacion en servidor con ONNX Runtime: el artefacto ONNX de 14,01 MiB se integra en servicios Python existentes con QNN EP y mantiene un Top-1 de 66,68% en ImageNetV2 MatchedFrequency, practicamente identico al FP32.
- Despliegue en aplicaciones moviles o edge con LiteRT/TFLite: el modelo TFLite de 13,98 MiB con delegado QNN ofrece la latencia mas baja de las tres rutas (1,122 ms p95) para clasificacion en dispositivo.
- Etiquetado automatico de datasets: al predecir las 1.000 clases de ImageNet con precision cercana a FP32, sirve para pre-anotar grandes volumenes de imagenes antes de revision humana.
- Filtrado y enrutado de contenido visual: clasificar imagenes entrantes en categorias conocidas para decidir que pipeline posterior aplicar (por ejemplo, separar fotos de producto de imagenes de documento).
- Validacion de modelos cuantizados: el paquete incluye auditorias de precision, checksums y recetas de reconstruccion que permiten reproducir la cuantizacion y comparar contra el checkpoint FP32 en un entorno de investigacion.
- Prototipado de vision en CPU: el ejemplo Python ejecuta el modelo en CPU sin hardware Qualcomm, util para pruebas de integracion y desarrollo local antes del despliegue en HTP.

## Benchmarks y rendimiento

Precision Top-1 / Top-5 sobre recortes RGB identicos, medido el 2026-12-10:

| Evaluacion | Imagenes | FP32 | ONNX | TFLite | Nativo |
|---|---:|---:|---:|---:|---:|
| ImageNetV2 MatchedFrequency | 10000 | 66,86% / 87,12% | 66,68% / 86,49% | 66,78% / 86,42% | 66,68% / 86,49% |
| ImageNetV2 Threshold0.7, subconjunto disjunto | 3902 | 74,81% / 93,23% | 74,91% / 92,80% | 75,09% / 92,75% | 74,91% / 92,80% |
| ImageNetV2 TopImages, confirmacion final disjunta | 3869 | 82,73% / 97,00% | 82,86% / 96,77% | 83,10% / 96,82% | 82,86% / 96,77% |

Latencia en Linux (JPEG a top-5, p95, 224 × 224, misma placa y afinidad de CPU, 10 warmups y 500 imagenes por ejecucion, mediana de cuatro mediciones p95):

| Runtime | p95 | Referencia p95 | Reduccion |
|---|---:|---:|---:|
| ONNX QNN EP | 1,543 ms | 1,712 ms | 9,91% |
| TFLite QNN delegate | 1,122 ms | 1,221 ms | 8,17% |
| QNN nativo | 2,875 ms | 3,213 ms | 10,52% |

El autor advierte que estas mediciones no sustituyen el benchmark oficial de validacion de ImageNet y que el solapamiento con el conjunto de entrenamiento es desconocido. Consumo de energia, temperatura y memoria no se midieron.

## Requisitos de hardware

- VRAM/RAM estimada: los artefactos ocupan entre 13,80 y 14,01 MiB, por lo que la huella de memoria del modelo es minima; el consumo total depende del runtime y del buffer de entrada.
- GPU recomendadas: no se documentan GPU; el paquete esta orientado a CPU y a DSP HTP de Qualcomm.
- Hardware objetivo nativo: QTI Linux AArch64, SoC Qualcomm con ID 603, QAIRT 2.47.0.
- Compatibilidad con GPU consumer: no disponible; no hay soporte documentado para CUDA ni GPUs de escritorio.
- Opciones de despliegue: ONNX Runtime con QNN EP, LiteRT/TFLite con delegado QNN, QNN HTP nativo, y ejecucion en CPU mediante el ejemplo Python.
- Latencia: p95 de 1,122 ms (TFLite QNN), 1,543 ms (ONNX QNN EP) y 2,875 ms (QNN nativo) en el hardware de referencia.
- Throughput: no disponible de forma explicita; con p95 de ~1-3 ms por imagen el limite practico es de cientos de imagenes por segundo en el hardware medido.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Licencia | Formatos | Notas |
|---|---|---|---|---|---|
| YOLO11l-cls-int8 (este) | no disponible | 224 × 224 RGB | AGPL-3.0 | ONNX, TFLite, QNN HTP | Cuantizado INT8, Top-1 66,86% FP32 en ImageNetV2 MatchedFrequency |
| YOLO11l-cls oficial (Ultralytics) | no disponible | 224 × 224 RGB | AGPL-3.0 | PyTorch (.pt) | Checkpoint FP32 de origen, sin cuantizar |
| Otros clasificadores ImageNet cuantizados | no disponible | variable | variable | variable | No se dispone de datos comparativos en la informacion proporcionada |

No se han encontrado en la informacion disponible comparativas con modelos de la misma categoria (clasificadores ImageNet INT8 para edge) con datos verificables.

## Limitaciones y advertencias

- Licencia AGPL-3.0: el uso comercial en productos o servicios en red puede obligar a liberar el codigo fuente; revisar la licencia de Ultralytics antes de integrarlo.
- Solo clasifica 1.000 clases fijas de ImageNet; no detecta objetos, no segmenta y no genera texto.
- Entrada restringida a recortes RGB de 224 × 224; requiere preprocesado especifico definido en `config.json`.
- Riesgo de alucinacion en el sentido de clasificaciones erroneas con alta confianza, especialmente en clases fuera de la distribucion de ImageNet.
- El solapamiento del conjunto de evaluacion con el de entrenamiento es desconocido, por lo que las cifras de ImageNetV2 pueden estar optimistas.
- El export ONNX por defecto sin la normalizacion de codificacion de atencion fallo los controles de calidad del HTP; usar los artefactos corregidos del paquete.
- El contexto nativo solo es valido para el SoC ID 603 y QAIRT 2.47.0 indicados; otros chips o versiones requieren recompilacion.
- No hay datos de sesgos, consumo energetico, temperatura ni memoria medidos.
- El repositorio tiene 0,0 GB de tamano reportado y 74 descargas, con 0 likes; no hay evidencia de uso en produccion por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/anan19990108/yolo11l-cls-int8
- Checkpoint oficial de origen: https://github.com/ultralytics/assets/releases/download/v8.4.0/yolo11l-cls.pt
- Licencia Ultralytics: https://www.ultralytics.com/license
- Detalles de evaluacion: evaluation/results.json (incluido en el repositorio)
- Receta de reconstruccion: examples/rebuild/README.md (incluido en el repositorio)
