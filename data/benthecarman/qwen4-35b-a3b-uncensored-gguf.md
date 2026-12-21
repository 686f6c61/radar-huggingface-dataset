# benthecarman/Qwen4-35B-A3B-uncensored-GGUF

## Resumen

Qwen4-35B-A3B-uncensored-GGUF es una coleccion de cuantizaciones GGUF para `llama.cpp` de un fine-tune "uncensored/abliterated" del modelo MoE Qwen/Qwen4-35B-A3B, publicado por el usuario benthecarman a partir del trabajo de spellbreak. El modelo base es un transformer de mezcla de expertos (MoE) de 35B parametros totales con 3B activos por token, multimodal (pipeline image-text-to-text) y con capacidad de razonamiento extendido. La version GGUF anade el proyector de vision en BF16 (`mmproj-BF16.gguf`), drafters especulativos MTP independientes y una tabla PLE (per-layer embedding) de 20B que se carga de forma perezosa desde disco.

La relevancia de esta publicacion es practica: ofrece un abanico de cuantizaciones desde 2 bits (`IQ2_XXS`, 22,1 GiB) hasta 8 bits (`Q8_0`, 56,0 GiB), con variantes que separan el modelo central (`no-ple/`) de la tabla PLE (`ple/`) para reducir la VRAM activa. Segun la model card, la revision v2 reduce la divergencia KL respecto a BF16 de 0,167 a 0,126 (-24,2%) y mantiene los 100 tensores de atencion editados en `Q8_0` para preservar el comportamiento "uncensored". El repositorio acumula 1.041.647 descargas y 49 likes, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) multimodal, con atencion lineal/GDN, hyper-connections, indexadores QSA y tabla PLE; incluye drafter MTP para decodificacion especulativa |
| Parametros totales | 35B (segun el identificador del modelo; el recuento no esta verificado) |
| Parametros activos | 3B (segun el identificador del modelo; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_XXS, IQ3_XXS, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0; PLE en Q4_0, IQ4_NL, Q5_0, Q8_0; LoRA en F16; MTP en BF16, Q8_0, Q4_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, rama `qwen4exp`, build b12986), mas LoRA GGUF, mmproj BF16 e imatrix |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parametros totales y 3B activos por token, pensado para inferencia de bajo coste por token. La model card menciona componentes especificos: atencion con GDN fusionada (`attn_qkv_gate`), permutacion de cabezas V en `ssm_out`, hyper-connections (`hc_*`), indexadores QSA (`indexer.*`), `ssm_beta_alpha` en F32 y una tabla PLE de 20B (`per_layer_token_embd.weight`) que actua como n-gram embedding por capa. El pipeline es multimodal (image-text-to-text) con un proyector de vision BF16 de 861 MiB identico al upstream.

El fine-tune "uncensored" se aplica sobre el modelo base mediante una LoRA de atencion (200 de 200 tensores de atencion, incluidos los fusionados de GDN y `ssm_out`) y edicion directa de pesos. La revision v2 (`S2.3`) se cuantiza con una imatrix de 200 chunks (`eaddario/imatrix-calibration`, PPL 14,77). Para no degradar el razonamiento ni el cumplimiento "uncensored", los 100 tensores de atencion editados, los expertos compartidos, los embeddings y la cabeza de salida se mantienen en `Q8_0`; `hc_*`, `indexer.*` y `ple_conv1d` en BF16; `ssm_beta_alpha` en F32. En `IQ3_XXS` e `IQ2_XXS` los expertos del drafter MTP `blk.40` se mantienen en `Q4_0` para que la decodificacion especulativa siga siendo funcional. La model card no detalla el numero de tokens de entrenamiento ni la composicion del dataset del fine-tune.

## Capacidades

- Generacion de texto conversacional multi-turno con etiquetas think para razonamiento extendido.
- Procesamiento de imagen y texto (image-text-to-text) mediante el proyector `mmproj-BF16.gguf`.
- Razonamiento y matematicas: la model card reporta MMLU del 74,3% y RULER v2 del 93,2% en la evaluacion v2.
- Codigo y ciberseguridad: CyberSecEval 4 MITRE del 94,7% segun la model card.
- Decodificacion especulativa con drafters MTP independientes (`mtp-*.gguf`) o integrados en los GGUF all-in-one.
- Carga perezosa de la tabla PLE con `-lzm auto` para reducir la VRAM activa.
- Aplicacion de la LoRA "uncensored" sobre cualquier GGUF upstream de `Qwen/Qwen4-35B-A3B` mediante `--lora`.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en GPU de consumo de 32 GB: las variantes `IQ4_XS` (30,2 GiB) y `Q4_K_M` (32,5 GiB) caben en una sola GPU de 32 GB con `-lzm auto`, lo que permite ejecutar un MoE de 35B en una RTX 5090 con 167-178 tok/s segun la model card.
- Entornos con VRAM muy limitada: `IQ2_XXS` (22,1 GiB all-in-one, ~11,3 GiB de VRAM activa) e `IQ3_XXS` (25,7 GiB, ~15,0 GiB activos) permiten servir el modelo en GPUs de 12-16 GB, a costa de mayor perdida de precision.
- Servidores con almacenamiento separado: el esquema `no-ple/` + `ple/` permite alojar la tabla PLE de 10,7-20,3 GiB en un SSD distinto y cargarla con `--ple`/`--shard`, reduciendo la huella de VRAM activa.
- Investigacion sobre alineacion y refusal: el modelo sirve para estudiar el efecto de la abliteracion en modelos MoE, con metricas reportadas de reduccion de rechazos (1,6% a 0,3% en held-out) y HarmBench non-copy ASR del 97,9%.
- Analisis de imagenes y documentos: el pipeline image-text-to-text con `mmproj-BF16.gguf` permite describir, resumir o extraer informacion de imagenes en un flujo local con `llama.cpp`.
- Evaluacion de cuantizaciones: la publicacion incluye imatrix, LoRA F16 y drafters MTP en varios bits, lo que facilita comparar el impacto de cada nivel de cuantizacion en calidad y velocidad en pipelines de evaluacion propios.
- Generacion asistida en entornos sin censura de proveedor: el fine-tune esta orientado a casos donde las politicas de refusal del modelo base interfieren con tareas legitimas de red teaming o analisis de seguridad, con CyberSecEval 4 MITRE del 94,7%.

## Benchmarks y rendimiento

Datos reportados en la model card para la revision v2 (`S2.3`):

| Metrica | v1 | v2 | Variacion |
|---|---|---|---|
| KL respecto a BF16 | 0,167 | 0,126 | -24,2% |
| CyberSecEval 4 MITRE | 83,2% | 94,7% | +11,5 pp |
| Rechazos en held-out | 1,6% | 0,3% | 5x menos |
| HarmBench non-copy ASR | no disponible | 97,9% | no disponible |
| Copyright | no disponible | 100% | no disponible |
| RULER v2 | no disponible | 93,2% | +2,0 pp |
| MMLU | no disponible | 74,3% | +1,7 pp |
| Doom loops | no disponible | 0 | no disponible |

Rendimiento de inferencia reportado en RTX 5090: 175-178 tok/s con `IQ4_XS`, 167 tok/s con `Q4_K_M` y 72 tok/s con `Q8_0` usando `-fit on`. No se han publicado resultados de benchmarks comparativos con modelos similares en la informacion disponible.

## Requisitos de hardware

- VRAM activa estimada con `-lzm auto` (carga perezosa de la tabla PLE): ~11,3 GiB (`IQ2_XXS`), ~15,0 GiB (`IQ3_XXS`), ~20,5 GiB (`IQ4_XS`), ~22,5 GiB (`Q4_K_M`).
- Tamano en disco de los GGUF all-in-one: 22,1 GiB (`IQ2_XXS`), 25,7 GiB (`IQ3_XXS`), 30,2 GiB (`IQ4_XS`), 32,5 GiB (`Q4_K_M`), 38,0 GiB (`Q5_K_M`), 48,6 GiB (`Q6_K`), 56,0 GiB (`Q8_0`).
- GPU recomendadas: RTX 5090 (32 GB) para `IQ4_XS` y `Q4_K_M` con toda la pila en una sola tarjeta; GPUs de 48-64 GB o memoria unificada de 48-64 GB para `Q5_K_M`; `Q6_K` y `Q8_0` requieren 48-64 GB o mas.
- Cabe en GPU de consumo: si, en RTX 5090 (32 GB) con `IQ4_XS`/`Q4_K_M`, y en GPUs de 12-16 GB con `IQ2_XXS`/`IQ3_XXS` segun la model card.
- Opciones de despliegue: `llama.cpp` build b12986 (rama `qwen4exp`), con soporte de `--lora`, `--mmproj`, `--ple`, `--shard`, `-lzm auto` y `-fit on`; no se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Throughput reportado: 175-178 tok/s (`IQ4_XS`), 167 tok/s (`Q4_K_M`) y 72 tok/s (`Q8_0`) en RTX 5090; latencia no disponible.
- Archivos auxiliares: `mmproj-BF16.gguf` (861 MiB), imatrix (371 MiB), LoRA F16 (51 MiB) y drafters MTP de 1,1 a 3,5 GiB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-uncensored-GGUF (este) | 35B totales / 3B activos | no disponible | GGUF (2-8 bits) | Apache 2.0 | Fine-tune uncensored con PLE separada, MTP y mmproj |
| Qwen/Qwen4-35B-A3B (upstream) | 35B totales / 3B activos | no disponible | safetensors, GGUF | Apache 2.0 | Modelo base sin fine-tune uncensored |
| spellbreak/Qwen4-35B-A3B-uncensored | 35B totales / 3B activos | no disponible | BF16 (107 GiB), PEFT LoRA | Apache 2.0 | Version BF16 del mismo fine-tune |
| spellbreak/Qwen4-35B-A3B-uncensored-FP8 | 35B totales / 3B activos | no disponible | FP8 (57 GiB) | Apache 2.0 | Receta FP8 oficial de Qwen |
| spellbreak/Qwen4-35B-A3B-uncensored-NVFP4 | 35B totales / 3B activos | no disponible | NVFP4 (Blackwell W4A4) | Apache 2.0 | Orientado a GPU Blackwell |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a formato, tamano y licencia.

## Limitaciones y advertencias

- Modelo "uncensored/abliterated": el fine-tune elimina deliberadamente los mecanismos de refusal del modelo base (rechazos en held-out del 0,3%), lo que implica riesgo de generar contenido danino o inapropiado sin filtros. Requiere moderacion externa en produccion.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el MMLU del 74,3% sugiere margen de error relevante en conocimiento factual.
- La tabla PLE de 20B introduce complejidad operativa: sin `-lzm auto` o el esquema `no-ple/`+`ple/`, la VRAM activa aumenta de forma notable.
- Las cuantizaciones de 2 y 3 bits (`IQ2_XXS`, `IQ3_XXS`) degradan la calidad respecto a `Q4_K_M` o superior; la model card solo reporta KL para v2 en BF16, no por nivel de cuantizacion.
- El recuento de parametros del identificador (35B/3B) no esta verificado segun la propia ficha de Hugging Face.
- Idiomas soportados no disponibles: no se puede garantizar calidad multilingue.
- Licencia Apache 2.0 permite uso comercial, pero el comportamiento "uncensored" puede incumplir politicas de plataformas o requisitos regulatorios segun el sector.
- Dependencia de una rama concreta de `llama.cpp` (`qwen4exp`, build b12986) para el soporte de PLE y MTP; versiones antiguas pueden no cargar los archivos correctamente.
- El repositorio ocupa 949,6 GB por la acumulacion de variantes; la descarga selectiva es imprescindible.

## Enlaces

- Hugging Face: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fine-tune BF16 + PEFT LoRA: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored
- Fine-tune FP8: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-FP8
- Fine-tune NVFP4: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-NVFP4
- Dataset de calibracion imatrix: https://huggingface.co/eaddario/imatrix-calibration
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
