# master-is-six/Qwen4-35B-A3B-RP-Uncensored-Orca-RCO-GGUF

## Resumen

Qwen4-35B-A3B-RP-Uncensored-Orca-RCO-GGUF es una cuantizacion GGUF de precision mixta del modelo Qwen4-35B-A3B-RP-Uncensored, un fine-tune de rol y sin censura sobre la base Qwen4-35B-A3B. Lo publica el usuario master-is-six y esta pensado para ejecucion local con llama.cpp, LM Studio y runtimes compatibles con el formato GGUF. La relevancia actual reside en que comprime un modelo MoE de aproximadamente 35.900 millones de parametros totales en ficheros de entre 13,8 y 17,1 GB, lo que lo hace viable en GPUs de consumo de 16 y 24 GB.

El autor aplica una tecnica propia denominada Orca-RCO+, que combina una asignacion de bits por tensor (911 tensores) con escudos de sensibilidad KL sobre capas concretas: salidas de SSM (Gated DeltaNet), cabeza de salida, capas de frontera y la capa MTP de decodificacion especulativa. Ademas usa una arquitectura de PLE (embeddings de entrada) compartida y externa, con una tabla n-gram de 21,76 GB mapeada desde disco sin consumo de VRAM, y un proyector de vision multimodal.

El modelo soporta entrada de imagen y texto (pipeline image-text-to-text), decodificacion especulativa nativa MTP y un modo de rol sin censura. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con Gated DeltaNet (SSM hibrido), MTP y PLE externo compartido |
| Parametros totales | 35.896.231.808 (aprox. 35,9 B) |
| Parametros activos | no disponible (el nombre A3B sugiere ~3 B activos, dato no confirmado en la informacion) |
| Longitud de contexto | 65.536 tokens en el ejemplo de lanzamiento; el autor menciona "256K KV" como escenario de 24 GB, contexto maximo nativo no confirmado |
| Tipos de cuantizacion | IQ2_S (2,75 bpw), Q2_K_XL (3,00 bpw), IQ3_XXS (3,25 bpw), IQ3_S (3,50 bpw); KV cache q8_0 |
| Idiomas soportados | no disponible (el imatrix cubre dominios EN, ZH, multilingue de codigo y agentes) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (multiples ficheros) + tabla n-gram GGUF externa + mmproj F16 para vision |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) que incorpora capas de atencion hibridas con Gated DeltaNet (SSM), una capa MTP (multi-token prediction) para decodificacion especulativa y un esquema de PLE (embeddings de entrada) compartido y externo. La cuantizacion mantiene en BF16 nativo los tensores `token_embd.weight`, `attn_k`, `attn_v`, `indexer` y `ssm_beta_alpha`, y protege `output.weight` en Q6_K/Q8_0. Las salidas de SSM (`ssm_out.weight`) de 30 capas se elevan a Q6_K/Q8_0 al ser, segun el autor, 12,75 veces mas sensibles a KL que la atencion completa. Las capas de frontera (`blk.0..3` y `blk.36..39`) reciben un suelo minimo de IQ2_XXS para evitar bucles y recuperacion de rechazos en bits bajos, y la capa MTP `blk.40.*` se eleva a Q6_K con indexer BF16.

El fine-tune RP-Uncensored se convierte directamente desde el checkpoint BF16 nativo con un imatrix multilingue de cuatro dominios (STEM/matematicas en ingles, literatura y rol en chino, codigo multilingue, y JSON de tool calling con cumplimiento neutro sin censura), con 87 chunks y 632 entradas de tensor para cubrir los 256 expertos MoE. No se especifican en la informacion el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el fine-tune de rol.

## Capacidades

- Generacion de texto conversacional y de rol, con un fine-tune orientado a escenarios de roleplay sin censura.
- Entrada multimodal imagen-texto mediante el proyector mmproj F16 (0,90 GB).
- Tool calling y function calling con JSON estricto (validado en 6/6 prompts en las pruebas del autor).
- Razonamiento multi-paso y uso como agente, con soporte de plantilla Jinja (`--jinja`).
- Decodificacion especulativa nativa via MTP (tasa de aceptacion medida del 49,73%).
- Capacidades multilingues cubiertas parcialmente por el imatrix (ingles, chino, codigo multilingue), sin lista oficial de idiomas.
- Cumplimiento de instrucciones sin censura (compliance medido 7/8 en IQ3_XXS y 8/8 en IQ2_S).

## Casos de uso

- Roleplay y narrativa interactiva local: el fine-tune RP-Uncensored y las pruebas anti-bucle (6/6) lo hacen adecuado para conversaciones largas de ficcion en una sola GPU de 24 GB.
- Asistente personal sin filtros en equipos de consumo: la variante IQ2_S de 13,8 GB cabe en GPUs de 16 GB (4060 Ti, 4080, 5070 Ti) con contexto extendido.
- Agentes con tool calling: el JSON estricto validado y el soporte Jinja permiten integrarlo en pipelines de agentes que invocan funciones externas.
- Procesamiento de documentos con imagen: el proyector de vision permite extraer y razonar sobre capturas, diagramas o formularios escaneados.
- Generacion de codigo asistida en local: el imatrix incluye dominio de codigo multilingue, util para autocompletado y explicacion de codigo sin enviar datos a la nube.
- Servicio de inferencia self-hosted: con llama-server, offload completo (`-ngl 99`) y KV cache q8_0 se obtienen 66,9 tok/s en A100 con MTP, suficiente para prototipos y uso interno.
- Experimentacion en investigacion de alineacion: al ser un modelo sin censura, sirve para estudiar comportamientos de rechazo y sesgos en entornos controlados.

## Benchmarks y rendimiento

Referencia Q8_0 en WikiText-2: PPL 5,6600 ± 0,1543 (32 chunks x 512 tokens, PLE n-gram Q8_0 compartido).

| Variante | Tamano principal | KLD medio ± SE | KLD maximo | Same Top-1 |
|---|---|---|---|---|
| IQ3_XXS uniforme (sin RCO) | 15,20 GB | 0,2279 ± 0,0046 | 6,591 | 80,96% |
| ISTA-RCO puro (IQ3_XXS) | 15,54 GB | 0,1134 ± 0,0030 | 6,157 | 86,41% |
| Orca-RCO+ (IQ3_XXS, publicado) | 15,88 GB | 0,1099 ± 0,0028 | 5,945 | 87,16% |

| Tier | bpw | Tamano | KLD medio | KLD maximo | Same Top-1 |
|---|---|---|---|---|---|
| IQ2_S | 2,75 | 13,80 GB | 0,2082 ± 0,0054 | 9,983 | 82,83% |
| Q2_K_XL | 3,00 | 14,77 GB | 0,1534 ± 0,0037 | 9,869 | 84,47% |
| IQ3_XXS | 3,25 | 15,88 GB | 0,1099 ± 0,0028 | 5,945 | 87,16% |
| IQ3_S | 3,50 | 17,06 GB | 0,0847 ± 0,0022 | 4,624 | 88,68% |

Rendimiento en A100-SXM4-40GB con llama-server: 58,25 tok/s sin MTP y 66,90 tok/s con MTP (`--spec-draft-n-max 3`, aceptacion 49,73%). No hay resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 13,8 GB (IQ2_S) hasta 17,1 GB (IQ3_S) para los pesos, mas KV cache q8_0 (hasta 256K en 24 GB segun el autor) y 0,90 GB para el proyector de vision.
- La tabla n-gram externa (21,76 GB) se mapea desde SSD y no consume VRAM.
- GPU recomendadas: 16 GB para IQ2_S y Q2_K_XL (RTX 4060 Ti 16G, 4080, 5070 Ti); 24 GB para IQ3_XXS e IQ3_S (RTX 3090, RTX 4090); A100-SXM4-40GB para las pruebas del autor.
- Cabe en GPU de consumo: si, en modelos de 16 y 24 GB.
- Despliegue: llama.cpp (llama-server con `--ple`, `-ngl 99`, `-ctk q8_0`, `-ctv q8_0`, `--jinja`), LM Studio y runtime Strata; vLLM y TGI no estan mencionados.
- Throughput medido: 58,25 tok/s sin MTP y 66,90 tok/s con MTP en A100-40GB con IQ3_XXS.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-RP-Uncensored-Orca-RCO (este) | 35,9 B totales | 65K en ejemplo | GGUF mixto 2,75-3,50 bpw | Apache 2.0 | Fine-tune sin censura, vision, MTP |
| Qwen4-35B-A3B (base) | 35,9 B totales | no disponible | BF16 / safetensors | Apache 2.0 | Modelo base oficial, con censura |
| Qwen4-35B-A3B-RP-Uncensored | 35,9 B totales | no disponible | BF16 | Apache 2.0 | Fine-tune sin cuantizar del que deriva este GGUF |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo sin censura: puede generar contenido ofensivo, sexual o violento; requiere moderacion y supervision en produccion.
- Riesgo de alucinacion inherente al fine-tune de rol y agravado en los tiers de menor precision (KLD maximo de 9,983 en IQ2_S).
- En bits muy bajos pueden aparecer bucles de repeticion y recuperacion de rechazos; el autor mitiga con el suelo de capas de frontera, pero persiste el riesgo.
- La lista de idiomas no esta publicada; el soporte multilingue se infiere del imatrix y no esta garantizado.
- La tecnica Orca-RCO+ no es codigo abierto de IST-DASLab; el autor declara que usa su propio esquema, por lo que la reproducibilidad depende de sus notas.
- La tabla n-gram externa es obligatoria para el funcionamiento correcto y anade 21,76 GB de descarga y almacenamiento.
- El contexto maximo real no esta confirmado; los 256K mencionados dependen de la configuracion de KV cache y del hardware.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado sin censura puede incumplir politicas de plataformas o normativa local.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-Orca-RCO-GGUF
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fine-tune sin cuantizar: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored
- Manifiesto de auditoria (mencionado en la model card): EVAL_AUDIT_MANIFEST.json en el repositorio
- Referencia IST-DASLab GSQ: https://github.com/IST-DASLab/GSQ (mencionado en la model card)
