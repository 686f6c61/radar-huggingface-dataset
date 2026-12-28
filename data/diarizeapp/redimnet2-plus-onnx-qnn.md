# diarizeapp/redimnet2-plus-onnx-qnn

## Resumen

ReDimNet2-Plus ONNX QNN es un paquete de modelos precompilados para el procesador neuronal (NPU) Hexagon HTP de los SoC Qualcomm Snapdragon X Elite, orientado a la extraccion de embeddings de locutor y a la diarizacion de hablantes. Lo publica el usuario `diarizeapp` y deriva del modelo original `lab260/redimnet2-plus`, que actua como referencia FP32 frente a la cual se valida la precision de las versiones compiladas.

El repositorio contiene dos "buckets" o variantes fijas de forma de entrada (`1x150` y `4x300`) con sus envoltorios ONNX y sus binarios de contexto QNN (`EPContext`), lo que permite ejecutar la inferencia directamente sobre la NPU sin recompilacion en tiempo de ejecucion. Esta orientacion a despliegue en hardware concreto resulta relevante para aplicaciones de diarizacion en portatiles con Snapdragon X Elite, donde la descarga de la CPU y el consumo energetico son factores criticos.

El tamano total del repositorio es de aproximadamente 0,1 GB y la licencia es Apache 2.0. La model card no detalla arquitectura interna, numero de parametros, contexto ni idiomas; la informacion disponible se limita a los datos de compilacion QNN, precision frente a FP32 y latencias medidas en NPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de embeddings de locutor ReDimNet2 (detalle interno no disponible); empaquetada como ONNX con binarios EPContext de QNN |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de embeddings de audio); buckets de entrada fijos `1x150` y `4x300` |
| Tipos de cuantizacion | `fp16_htp` (precompilado para Hexagon HTP) |
| Idiomas soportados | no disponible (modelo de audio independiente del idioma) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (envoltorio) y binario de contexto QNN (`_qnn.bin`) |

Datos especificos de compilacion QNN:

| Parametro | Valor |
|---|---|
| SoC objetivo | Snapdragon X Elite |
| `soc_model` | 60 |
| `htp_version` | 73 |
| Precision HTP | `fp16_htp` |

## Arquitectura y entrenamiento

El modelo base es ReDimNet2-Plus de `lab260/redimnet2-plus`, una red de extraccion de embeddings de locutor. La model card no documenta la arquitectura interna (capas, bloques, dimension del embedding) ni los datos de entrenamiento, funcion de perdida o procesos de ajuste. Lo unico verificable es que se trata de una red que consume espectrogramas tipo Fbank (por la nomenclatura `fbank` de los ficheros) y produce embeddings de locutor utilizables para diarizacion.

La innovacion de esta publicacion es el empaquetado: se han precompilado dos grafos con formas de entrada fijas (`b1_t150` y `b4_t300`, es decir, lote 1 con 150 frames y lote 4 con 300 frames) en binarios `EPContext` de QNN para el Hexagon HTP del Snapdragon X Elite. La precision frente a la referencia FP32 es practicamente identica: coseno minimo de 0,999845 y coseno medio de 0,999866 para el bucket `1x150`, y 0,999935 en ambos metricos para el bucket `4x300`.

## Capacidades

- Extraccion de embeddings de locutor a partir de audio (espectrogramas Fbank).
- Diarizacion de hablantes cuando se combina con un modulo de segmentacion y clustering (no incluido en el repositorio).
- Ejecucion acelerada en NPU Hexagon HTP mediante QNN `EPContext` sin recompilacion en tiempo de ejecucion.
- Dos perfiles de inferencia: lote 1 con 150 frames (baja latencia) y lote 4 con 300 frames (mayor rendimiento por lotes).
- No dispone de generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multimodales: es un modelo puramente de audio y embeddings.

## Casos de uso

- Diarizacion en portatiles con Snapdragon X Elite: ejecutar el bucket `1x150` para segmentos cortos de audio mientras la CPU queda libre para el resto del pipeline (VAD, clustering).
- Transcripcion de reuniones con etiquetado de hablantes: encadenar el bucket `4x300` tras un ASR para asociar cada segmento a un locutor concreto sin salir del portatil.
- Procesado por lotes de llamadas de atencion al cliente: el bucket `4x300` permite procesar varios segmentos en paralelo con 605,83 ms de p50 en NPU.
- Verificacion de locutor (autenticacion de voz): comparar el embedding extraido con un embedding de referencia almacenado mediante similitud coseno.
- Aplicaciones de grabacion y notas de voz en tiempo real: la latencia de 77,64 ms (p50) del bucket `1x150` permite integrar el modelo en flujos casi interactivos.
- Investigacion en biometria de voz: generar embeddings estandarizados sobre NPU para experimentos de reconocimiento de locutor o analisis de similitud entre muestras.

## Benchmarks y rendimiento

Metricas NPU publicadas por el autor (p50 de latencia y similitud coseno frente a la referencia FP32):

| Bucket | Envoltorio ONNX | Binario de contexto | Tamano binario | Coseno min vs FP32 | Coseno medio vs FP32 | NPU p50 |
|---|---|---|---|---|---|---|
| `1x150` | `redimnet2_plus_fbank_b1_t150_qnn_ctx.onnx` | `redimnet2_plus_fbank_b1_t150_qnn_ctx_qnn.bin` | 48,36 MiB | 0,999845 | 0,999866 | 77,64 ms |
| `4x300` | `redimnet2_plus_fbank_b4_t300_qnn_ctx.onnx` | `redimnet2_plus_fbank_b4_t300_qnn_ctx_qnn.bin` | 55,25 MiB | 0,999935 | 0,999935 | 605,83 ms |

No se han publicado resultados de benchmarks estandar (DER, EER, MMLU, etc.) en la informacion disponible.

## Requisitos de hardware

- Hardware obligatorio: NPU Hexagon HTP de los SoC Snapdragon X Elite con `soc_model=60` y `htp_version=73`. Los binarios `EPContext` no son portables a otras NPU, GPU o CPU.
- VRAM de GPU: no aplica; la ejecucion es sobre NPU, no sobre GPU.
- Tamano en disco: 48,36 MiB para el bucket `1x150` y 55,25 MiB para el bucket `4x300` (mas los envoltorios ONNX).
- Lotes maximos: 1 (bucket `1x150`) y 4 (bucket `4x300`); no se admiten formas dinamicas.
- Runtime: ONNX Runtime con el Execution Provider de Qualcomm QNN (EPContext).
- Latencia: 77,64 ms p50 por inferencia en `1x150`; 605,83 ms p50 en `4x300` (lote de 4, ~151 ms por elemento).
- No hay datos de throughput para otras configuraciones ni benchmarks de consumo energetico.

## Comparativa con modelos similares

| Modelo | Formato | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|
| ReDimNet2-Plus ONNX QNN (este) | ONNX + QNN EPContext (fp16) | Snapdragon X Elite Hexagon HTP | Apache 2.0 | Hugging Face (`diarizeapp/redimnet2-plus-onnx-qnn`) |
| `lab260/redimnet2-plus` | ONNX / PyTorch (no especificado) | Generico (CPU/GPU) | No disponible en la ficha | Hugging Face (`lab260/redimnet2-plus`) |
| Otros modelos de speaker embedding (no disponibles en la informacion proporcionada) | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo original, del que este paquete deriva; la informacion proporcionada no incluye otros modelos comparables.

## Limitaciones y advertencias

- Los binarios QNN `EPContext` son especificos de `soc_model=60` y `htp_version=73`; cualquier otro hardware fallara o requerira recompilacion con el SDK de Qualcomm.
- Las formas de entrada son fijas (`1x150` y `4x300`); los audios deben segmentarse y rellenarse para encajar en esos buckets.
- El modelo solo genera embeddings de locutor: no realiza diarizacion completa, es decir, no incluye VAD, segmentacion ni clustering.
- No hay informacion sobre el numero de hablantes soportado, el dominio de entrenamiento ni los idiomas.
- No se han publicado metricas de evaluacion de calidad (DER, EER, F1) para la version QNN; las unicas cifras son de fidelidad numerica frente a FP32.
- El modelo hereda los sesgos y las limitaciones de `lab260/redimnet2-plus`, no documentados en la informacion disponible.
- Aunque la licencia es Apache 2.0, la redistribucion debe respetar las condiciones del SDK y los binarios de Qualcomm necesarios para ejecutar los `EPContext`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/diarizeapp/redimnet2-plus-onnx-qnn
- Modelo original: https://huggingface.co/lab260/redimnet2-plus
