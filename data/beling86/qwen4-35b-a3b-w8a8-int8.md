# Beling86/Qwen4-35B-A3B-W8A8-INT8

## Resumen

Qwen4-35B-A3B-W8A8-INT8 es una cuantizacion mixta de precision del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario Beling86 bajo licencia Apache 2.0. Se trata de un checkpoint "fidelity-first" y text-only que convierte la mayoria de las capas MoE a INT8 simetrico por canal (W8A8) usando el formato `compressed-tensors`, manteniendo en BF16 intacto todo el backbone denso, las conexiones hiper (hyper-connections), el modulo MTP y la tabla PLE. El objetivo es servir el modelo en GPUs Ampere (sm_80/sm_86, como la CMP 170HX de 64 GB o la A100) con vLLM, reduciendo el peso de los expertos sin degradar la fidelidad respecto al profesor BF16.

La relevancia de esta ficha es practica: demuestra una metodologia de cuantizacion basada en analisis de outliers de activacion y seleccion empirica de capas calientes, con evaluacion de divergencia KL sobre el vocabulario completo (248.320 tokens) frente al modelo original. El resultado es un checkpoint que ocupa 78,16 GiB en disco (20 shards safetensors, 56.357 tensores) y que cabe en una sola GPU de 64 GB con la tabla PLE descargada a disco o CPU.

Arquitectura MoE de 40 capas (30 GDN + 10 QSA), 256 expertos con top-8, conexiones hiper de 4 flujos, 20,48B de parametros en PLE y una capa MTP QSA. El modelo base declara 35B de parametros totales y 3B activos, segun el nombre del checkpoint. La torre de vision ha sido eliminada (`language_model_only: true`), por lo que la entrada es exclusivamente texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4MoeForConditionalGeneration): 40 capas, 30 GDN + 10 QSA, 256 expertos top-8, 4-stream hyper-connections, PLE de 20,48B, 1 capa MTP QSA |
| Parametros totales | 35B (segun denominacion del modelo base) |
| Parametros activos | 3B (segun denominacion del modelo base) |
| Longitud de contexto | No disponible de forma explicita; la evaluacion usa contextos de 512 y 4096 tokens, y se reportan 295.393 tokens KV QSA FP8 en una GPU de 64 GB |
| Tipos de cuantizacion | W8A8 INT8 simetrico por canal (pesos INT8 con escalas FP32, activaciones INT8 dinamicas por token); 4 capas MoE calientes en BF16; backbone, MTP y PLE en BF16 |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (20 shards, formato `compressed-tensors`, `int-quantized`) |

## Arquitectura y entrenamiento

El checkpoint no entrena un modelo nuevo: cuantiza el modelo base Qwen/Qwen4-35B-A3B (commit `849378c8db0d4537b7c6731738147378729d8920`). La arquitectura del base es un MoE de 40 capas con dos tipos de capa (30 GDN y 10 QSA), 256 expertos con enrutado top-8, conexiones hiper de 4 flujos, una tabla PLE de 20,48B de parametros y una capa MTP de tipo QSA. La cuantizacion conserva el 100% del backbone denso, atencion, hyper-connections, MTP y PLE en BF16, y solo convierte a INT8 las 36 capas MoE no protegidas; las 4 capas con mayores outliers de activacion (L0, L6, L7, L22) se mantienen en BF16.

El proceso de calibracion uso 524.288 tokens (256 secuencias de 2048) en seis dominios: chat, codigo agentico, codigo, matematicas/razonamiento, contexto largo y prosa general, tokenizados con el encoder nativo tiktoken de Qwen4. Se detectaron picos extremos en `down_proj` de SwiGLU (L22 hasta 9.920) y se comparo SmoothQuant exacto con recorte MSE por canal, eligiendo este ultimo y protegiendo las 4 capas calientes. La evaluacion se hizo con divergencia KL sobre el vocabulario completo (248.320 tokens) contra el profesor BF16, con dos modos de servicio en vLLM: backend `triton` (W8A8 INT8 real) y backend `humming` (W8A16, pesos float8e0m7 sin cuantizacion de activaciones).

## Capacidades

- Generacion de texto y razonamiento multilingue (ingles, chino y otros idiomas).
- Generacion de codigo y codigo agentico, segun los dominios incluidos en la calibracion.
- Razonamiento matematico y de contexto largo (evaluado hasta 4096 tokens).
- Soporte de tool calling y function calling heredado del modelo base (no se detalla en la model card, pero es coherente con el pipeline text-generation y el tokenizador de chat nativo).
- Capacidades de agente y razonamiento multi-paso, con tokens de protocolo de chat (`<|im_start|>`, `<|im_end|>`, etiquetas think) preservados en la tokenizacion.
- Modo de pensamiento (thinking mode) a traves de las etiquetas think del tokenizador nativo.
- Doble modo de servicio en vLLM: W8A8 INT8 (backend triton) o W8A16 (backend humming).
- Sin capacidad de vision: la torre visual fue eliminada del checkpoint.

## Casos de uso

- Servicio de inferencia en GPU Ampere de 64 GB: el checkpoint cabe con la tabla PLE descargada a disco o CPU, lo que permite desplegar un MoE de 35B en una unica CMP 170HX o A100 sin clúster multi-GPU.
- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con tokens de protocolo de chat preservados y contexto largo, adecuado para historiales extensos de soporte.
- Generacion de codigo en produccion: los dominios de codigo y codigo agentico estan incluidos en la calibracion, y el soporte de tool calling permite integrarlo en pipelines de CI/CD para revision y generacion de parches.
- Razonamiento matematico asistido: util para tutoria o verificacion de problemas paso a paso, con modo de pensamiento activable mediante etiquetas think.
- Procesamiento de documentos largos: la evaluacion a 4096 tokens y los 295.393 tokens KV QSA en 64 GB permiten analisis de contratos, informes o articulos extensos.
- Despliegue con vLLM en produccion: la doble configuracion de kernel (triton para W8A8, humming para W8A16) permite elegir entre menor huella y mayor fidelidad segun el SLA.
- Investigacion en cuantizacion: el checkpoint sirve como referencia reproducible de cuantizacion mixta con evaluacion KL de vocabulario completo, util para comparar metodologias.

## Benchmarks y rendimiento

La model card no publica benchmarks estandar (MMLU, HumanEval, GSM8K). En su lugar reporta divergencia KL de vocabulario completo frente al profesor BF16:

| Candidato | KL media | KL mediana | KL P99 | KL P99.9 | Delta NLL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| W8A16 RTN uniforme (control) | 0,034330 | 0,006508 | 0,44396 | 2,5660 | -0,00444 | 93,93% |
| W8A8 INT8 RTN uniforme (control) | 0,038885 | 0,007385 | 0,52425 | 2,9085 | -0,00110 | 93,33% |
| Este checkpoint, triton (W8A8 INT8) | 0,034869 | 0,006961 | 0,45528 | 2,4156 | -0,00070 | 93,77% |
| Este checkpoint, humming (W8A16) | 0,034474 | 0,006576 | 0,44800 | 2,6096 | -0,00422 | 93,83% |

En contexto largo (4 x 4096), la KL media es 0,06499 con triton (14,8% mejor que W8A8 uniforme) y 0,05669 con humming (11,4% mejor que W8A16 uniforme). El profesor BF16 reporta NLL 2,1805 / PPL 8,850 en el conjunto core (24.528 posiciones) y NLL 2,3662 / PPL 10,657 en contexto largo (16.380 posiciones).

## Requisitos de hardware

- VRAM del backbone: 39,97 GiB con MTP en BF16; 38,57 GiB en carga sin MTP.
- Tabla PLE: 38,15 GiB en BF16, descargable a disco o CPU mediante `--engram-config '{"disk_offload":true}'` o `'{"cpu_offload":true}'` en vLLM (0 GiB de VRAM).
- GPU recomendadas: Ampere sm_80/sm_86 (CMP 170HX de 64 GB, A100) y tambien Ada/Hopper para servicio vLLM.
- Cabe en GPU consumer: no de forma directa; requiere al menos 64 GB de VRAM con la PLE descargada. No cabe en RTX 4090 (24 GB).
- Despliegue: vLLM con `--kernel-config '{"moe_backend":"triton"}'` o `'{"moe_backend":"humming"}'`, y `--engram-config` para la PLE. Requiere `trust_remote_code=True` por el tokenizador nativo tiktoken.
- Capacidad KV: 295.393 tokens KV QSA en FP8 en una GPU de 64 GB con utilizacion 0,88.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Beling86/Qwen4-35B-A3B-W8A8-INT8 | 35B totales / 3B activos | No disponible (evaluado a 4K) | W8A8 INT8 mixta, PLE/MTP en BF16 | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | No disponible | BF16 | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B-FP8 | 35B totales / 3B activos | No disponible | FP8 E4M3 | Apache 2.0 | Hugging Face |

Frente al checkpoint FP8 oficial, esta version reporta una distorsion L2 de pesos de expertos entre 0,76% y 1,06%, frente al 2,66% del FP8, segun la model card. No se dispone de comparativas con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Solo texto: la torre de vision fue eliminada, por lo que no admite entradas de imagen pese al tag `image-text-to-text` del repositorio.
- El checkpoint no ha sido entrenado ni ajustado; hereda los sesgos y riesgos de alucinacion del modelo base Qwen4-35B-A3B.
- La evaluacion de fidelidad se limita a KL y top-1 sobre conjuntos de 24.528 y 16.380 posiciones; no hay benchmarks de tareas (MMLU, HumanEval, GSM8K) que confirmen el rendimiento downstream.
- El top-1 de aproximadamente 93,8% se presenta como suelo arquitectonico del modelo base, pero implica que cerca del 6% de las decisiones de siguiente token difieren del profesor BF16.
- Requiere `trust_remote_code=True` y el tokenizador nativo tiktoken, lo que anade dependencia de codigo remoto en produccion.
- El despliegue exige vLLM con configuracion de kernel y engram especifica; no es plug-and-play en otros runtimes.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el checkpoint cuantizado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Beling86/Qwen4-35B-A3B-W8A8-INT8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint FP8 oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
