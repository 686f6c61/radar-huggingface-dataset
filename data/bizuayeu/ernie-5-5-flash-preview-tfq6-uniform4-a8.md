# Bizuayeu/ERNIE-5.5-Flash-Preview-TFQ6-Uniform4-A8

## Resumen

ERNIE-5.5-Flash-Preview-TFQ6-Uniform4-A8 es una cuantizacion de los expertos enrutados (routed experts) del modelo ERNIE 5.5 Flash Preview de Baidu, publicada por el usuario Bizuayeu. Se trata de un modelo de arquitectura MoE (Mixture of Experts) en el que los 512 expertos enrutados de cada una de las 42 capas MoE han sido cuantizados con la herramienta TFQ (TensorFold Quantization) en su formato TFP6 (TFQ v6), a 4,0 bits por peso de forma uniforme. El resto de pesos del modelo se mantiene tal y como los distribuye el lanzamiento oficial.

La relevancia de esta ficha radica en que no es un modelo nuevo, sino una variante cuantizada que busca reducir el tamano de los expertos enrutados (de 133,9 GiB en MXFP4 a 126,5 GiB, un 5,5% menos) y mejorar la fidelidad respecto al modelo de referencia con expertos en BF16: la divergencia KL sobre el vocabulario completo baja de 0,0496 a 0,0222, y la tasa de acuerdo top-1 sube del 94,6% al 96,3%. Las shards estan marcadas con el modo A8 de TFP6, que rota la entrada de cada experto con una transformada de Hadamard y la cuantiza a int8.

El repositorio ocupa 135,9 GB e incluye unicamente las 42 shards de expertos enrutados (`moe_L01.tffp6` a `moe_L42.tffp6`), cada una de 3.234.807.808 bytes. Para su uso es necesario descargar el modelo base oficial y cargar las shards con TensorFold 1.4.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), 42 capas MoE, 512 expertos enrutados por capa |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (en las pruebas de velocidad se uso contexto de 16.384 tokens) |
| Tipos de cuantizacion | TFP6 (TFQ v6) a 4,0 bpw (4,017 con escalas) en expertos enrutados; MXFP4 en el resto del modelo base |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | `.tffp6` (shards por capa MoE, con checksum XXH64 por tensor y SHA256SUMS) |

## Arquitectura y entrenamiento

El modelo base, ERNIE 5.5 Flash Preview de Baidu, es un transformer de tipo MoE con 42 capas MoE, cada una con 512 expertos enrutados cuyas matrices gate, up y down tienen dimensiones 2048 x 2048. Esta variante cuantizada no reentrena el modelo: unicamente sustituye los tensores de expertos enrutados del lanzamiento oficial (que venian en MXFP4 a 4,25 bpw) por versiones cuantizadas con TFQ v6 a 4,0 bpw, sin usar datos de calibracion.

La innovacion tecnica principal es el modo A8 de TFP6: el motor rota la entrada de cada experto con una transformada de Hadamard y la cuantiza a int8 antes de la multiplicacion. Segun la model card, este modo hace el prefill un 31% mas rapido y el decode un 4,2% mas lento respecto a los mismos pesos sin el flag A8, y frente al lanzamiento oficial (MXFP4) resulta un 2% mas rapido en prefill y un 6% mas rapido en decode. El modelo base incluye ademas un borrador DSpark (`--drafter ernie55`) para decodificacion especulativa, aunque las mediciones de velocidad se realizaron sin el.

## Capacidades

- Generacion de texto en ingles y chino.
- Razonamiento y modo de pensamiento (thinking), desactivable en el servidor (`thinking off` en las pruebas).
- Soporte de multiples flujos concurrentes (cuatro streams en las pruebas de velocidad).
- Decodificacion especulativa mediante el borrador DSpark incluido en el lanzamiento oficial.
- Capacidades de tool calling y agentes: no disponibles en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue de ERNIE 5.5 Flash Preview con menor huella de memoria: al reducir los expertos enrutados de 133,9 a 126,5 GiB, permite servir el modelo en configuraciones de dos GPU GB10 con tensor parallelism, liberando espacio para cache KV o mayor contexto.
- Inferencia de alta fidelidad respecto al modelo BF16: con una KL de 0,0222 sobre el vocabulario completo de 201.216 tokens y un acuerdo top-1 del 96,3%, es adecuado para tareas donde la calidad de la distribucion de salida importa, como generacion de codigo o respuestas tecnicas en chino e ingles.
- Servicio de chat multi-turno: las pruebas se realizaron con contexto de 16.384 tokens y cuatro streams concurrentes, lo que lo hace apto para atencion al cliente o asistentes conversacionales con historial largo.
- Procesamiento por lotes en prefill: el modo A8 acelera el prefill un 31% frente a los mismos pesos sin flag, por lo que es util en cargas con prompts largos (8.000 tokens medidos) como resumen de documentos o analisis de codigo.
- Evaluacion comparativa de tecnicas de cuantizacion: el repositorio proporciona metricas reproducibles (SNR, KL, ΔNLL, top-1) y checksums, lo que lo convierte en un caso de estudio para investigadores que comparan TFP6 frente a MXFP4.
- Integracion en pipelines con TensorFold: el modelo se sirve mediante `tensorfold-native serve` con backend CUDA y tensor parallelism, adecuado para entornos de investigacion que ya usan TensorFold.

## Benchmarks y rendimiento

Metricas de fidelidad frente al modelo con expertos en BF16 (solo difieren los expertos enrutados):

| Expertos enrutados | bpw | Tamano | Weight SNR | KL [95%] | ΔNLL [95%] | Top-1 |
|---|---|---|---|---|---|---|
| Lanzamiento oficial (MXFP4) | 4,25 | 133,9 GiB | 18,59 dB | 0,0496 [0,0381, 0,0617] | +0,022 [+0,012, +0,033] | 94,6% |
| Este repo (A8) | 4,000 | 126,5 GiB | 23,36 dB | 0,0222 [0,0176, 0,0275] | +0,012 [+0,006, +0,018] | 96,3% |
| Mismos pesos, flag A8 desactivado | 4,000 | 126,5 GiB | 23,36 dB | 0,0221 [0,0175, 0,0274] | +0,011 [+0,004, +0,017] | 96,2% |

Velocidad medida en dos NVIDIA GB10 con tensor parallelism y TensorFold 1.4.1 (contexto 16.384, cuatro streams, thinking off, sin draft model):

| Expertos enrutados | Prefill, prompt de 8.000 tokens | Decode, 128 tokens |
|---|---|---|
| Lanzamiento oficial (MXFP4) | 408,9–409,5 tok/s | 12,90–12,94 tok/s |
| Este repo (A8) | 417,0–417,3 tok/s | 13,60–13,72 tok/s |
| Mismos pesos, flag A8 desactivado | 318,8–318,9 tok/s | 14,23–14,28 tok/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 126,5 GiB para los expertos enrutados cuantizados, mas 20,6 GiB del resto de pesos del lanzamiento oficial; en total aproximadamente 147 GiB.
- GPU recomendadas: dos NVIDIA GB10 (una por rank, con tensor parallelism `--tp 2`), segun las pruebas del autor.
- Cabe en GPU de consumo: no disponible; el tamano del modelo exige hardware de centro de datos o estaciones con multiples aceleradores.
- Opciones de despliegue: TensorFold 1.4.1 (`tensorfold-native serve --backend cuda --tp 2`), compilado desde fuente con nvcc 13.0 y sm_121. No se ha probado el archivo de release 1.4.1 con estas shards. Sin TensorFold, el uso de las shards no esta documentado en la informacion disponible.
- Latencia y throughput: prefill de 417,0–417,3 tok/s con prompt de 8.000 tokens y decode de 13,60–13,72 tok/s en dos GB10 con TP=2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ERNIE-5.5-Flash-Preview (MXFP4, oficial) | no disponible | no disponible | KL 0,0496, top-1 94,6%, 133,9 GiB en expertos | apache-2.0 | Hugging Face (baidu) |
| Este repo (TFQ6 Uniform4 A8) | no disponible | no disponible | KL 0,0222, top-1 96,3%, 126,5 GiB en expertos | apache-2.0 | Hugging Face (Bizuayeu) |
| Mismos pesos sin flag A8 | no disponible | no disponible | KL 0,0221, top-1 96,2%, 126,5 GiB en expertos | apache-2.0 | mismo repo |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio solo contiene las 42 shards de expertos enrutados; es imprescindible descargar el modelo base `baidu/ERNIE-5.5-Flash-Preview` en la revision `ace1100dcde7bf4eb06add6ae11ce4f43a11ddfe` para completar los pesos.
- El modo A8 emula el paso int8 en float64 en las mediciones de fidelidad, no en el kernel real del motor; los numeros de KL y SNR pueden diferir ligeramente en ejecucion real.
- Las pruebas de velocidad se hicieron con una build de v1.4.1 compilada desde fuente; no se ha validado el archivo de release oficial.
- No se usaron datos de calibracion para la cuantizacion, lo que puede afectar a dominios muy alejados de la distribucion original.
- El modelo solo declara soporte para ingles y chino.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.
- La licencia apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base de Baidu.
- El repositorio tiene 0 descargas y 1 like, por lo que no hay validacion comunitaria extensa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Bizuayeu/ERNIE-5.5-Flash-Preview-TFQ6-Uniform4-A8
- Modelo base: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview
- Herramienta TFQ: https://github.com/ashhart/TFQ
- TensorFold (PR #6789): https://github.com/ashhart/TensorFold/pull/6789
- TensorFold changelog 1.4.1: https://github.com/ashhart/TensorFold/blob/v1.4.1/CHANGELOG.md
- Receta GLM two-GB10: https://github.com/ashhart/TensorFold/blob/v1.4.1/docs/recipes/glm-5.3-flash-cuda.md
- SECURITY.md de TensorFold: https://github.com/ashhart/TensorFold/blob/v1.4.1/SECURITY.md#ranks-on-more-than-one-host
