# master-is-six/Qwen4-35B-A3B-RP-Uncensored-OrcaRCO-GGUF

## Resumen

Qwen4-35B-A3B-RP-Uncensored-OrcaRCO-GGUF es una cuantizacion GGUF de precision mixta del modelo Qwen4-35B-A3B-RP-Uncensored, un fine-tune sin censura orientado a roleplay del modelo base Qwen/Qwen4-35B-A3B. Lo publica el usuario master-is-six y esta pensado para ejecutarse en llama.cpp con un esquema de cuantizacion por tensor denominado Orca-RCO+, que asigna bits de forma selectiva segun la sensibilidad al KL de cada capa. El pipeline declarado es image-text-to-text, de modo que conserva la torre de vision del modelo original mediante un proyector multimodal separado.

El modelo base es un Mixture-of-Experts de 35.896.231.808 parametros totales con aproximadamente 3.000 millones de parametros activos por token (la nomenclatura A3B), lo que permite un coste de inferencia muy inferior al de un denso del mismo tamano. La arquitectura incluye capas Gated DeltaNet (state space model hibrido) y una capa MTP de decodificacion especulativa nativa en el bloque 40. El autor ha medido el rendimiento real sobre una NVIDIA A100-SXM4-40GB, con datos de KLD frente a una referencia Q8_0 y tasas de aceptacion de la decodificacion especulativa.

La relevancia de esta ficha radica en que documenta un esquema de cuantizacion de baja precision (2,75 a 3,50 bits por peso) que mantiene la calidad en tareas de roleplay, cumplimiento sin censura y generacion estricta de JSON para tool calling. Se distribuye bajo licencia Apache-2.0 y usa una tabla n-gram externa compartida de 21,76 GB que se mapea desde disco sin consumir VRAM, un diseno poco habitual que reduce el peso del fichero principal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con capas Gated DeltaNet (SSM) y capa MTP de decodificacion especulativa |
| Parametros totales | 35.896.231.808 |
| Parametros activos | Aproximadamente 3.000 millones (nomenclatura A3B) |
| Longitud de contexto | Hasta 65.536 tokens en la configuracion de ejemplo (KV cache q8_0); el autor menciona soporte de 256K KV en GPU de 24 GB |
| Tipos de cuantizacion | IQ2_S (2,75 bpw), Q2_K_XL (3,00 bpw), IQ3_XXS (3,25 bpw), IQ3_S (3,50 bpw), todas de precision mixta por tensor |
| Idiomas soportados | No disponible (la imatrix cubre dominios EN, ZH, multilingue de codigo y JSON de tool calling) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), mas proyector mmproj F16 y tabla n-gram Q8_0 externa |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un Mixture-of-Experts con 35.900 millones de parametros totales y unos 3.000 millones activos por token. Incorpora capas Gated DeltaNet, un mecanismo de atencion lineal de tipo state space que el autor identifica como especialmente sensible a la cuantizacion: segun sus mediciones, los pesos `ssm_out` son 12,75 veces mas sensibles al KL que los de atencion completa. El bloque 40 contiene una capa MTP (multi-token prediction) que actua como borrador para decodificacion especulativa nativa. El checkpoint se convierte directamente desde BF16 nativo.

El fine-tune RP-Uncensored se ha cuantizado con el esquema Orca-RCO+, que parte del reparto de bits por tensor de 911 capas de ISTA-DASLab y anade escudos de sensibilidad KL quirurgicos: pesos `ssm_out` elevados a Q6_K/Q8_0, embeddings de entrada y cabecera de salida protegidos, suelo de bits en las capas de frontera (blk.0..3 y blk.36..39) para evitar recuperacion de rechazos y bucles de repeticion, y proteccion de la capa MTP en Q6_K. La imatrix se construyo con 87 fragmentos y 632 entradas de tensor en cuatro dominios sin solapamiento (STEM/matematicas en ingles, literatura y roleplay en chino, codigo multilingue, y JSON de tool calling con cumplimiento neutro sin censura) para cubrir los 256 expertos del MoE. No se dispone de informacion sobre el volumen de tokens de entrenamiento del fine-tune ni sobre si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto conversacional y roleplay multirrol sin censura, con el modo de cumplimiento medido en las pruebas del autor.
- Razonamiento y generacion de codigo, incluyendo salida estricta de JSON para tool calling (6/6 en la prueba de 20 prompts).
- Capacidades multimodales de imagen a texto mediante el proyector `mmproj` F16 separado.
- Decodificacion especulativa nativa con la capa MTP, que eleva el throughput un 15 % con una tasa de aceptacion del 49,73 %.
- Soporte de contexto largo (hasta 65.536 tokens en la configuracion recomendada, con KV cache cuantizada a q8_0).
- Capacidades multilingues derivadas de la imatrix de cuatro dominios (ingles, chino, codigo multilingue), aunque el autor no declara una lista cerrada de idiomas.
- Ejecucion con llama.cpp, LM Studio y el runtime Strata mediante el flag `--ple` para la tabla n-gram externa.

## Casos de uso

- Roleplay conversacional de larga duracion: el modelo esta afinado especificamente para este escenario y el escudo anti-bucle de las capas de frontera evita las repeticiones tipicas de las cuantizaciones agresivas, con hasta 65.536 tokens de contexto para mantener la coherencia de la historia.
- Escritura creativa sin restricciones: el fine-tune sin censura permite generar narrativa adulta o temas sensibles que los modelos alineados rechazan, y la prueba de cumplimiento mide 7/8 en IQ3_XXS y 8/8 en IQ2_S.
- Agentes con tool calling en produccion: la imatrix incluye un dominio especifico de JSON de tool calling y el modelo obtiene 6/6 en la prueba de salida estricta, lo que lo hace apto para pipelines que parsean la respuesta de forma automatica.
- Asistente multimodal local: con el proyector mmproj F16 se pueden procesar capturas de pantalla o documentos escaneados en un equipo de 16-24 GB de VRAM, sin depender de APIs externas.
- Despliegue en GPU de consumo: la variante IQ2_S de 13,80 GB cabe en una RTX 4060 Ti de 16 GB o una RTX 4080, lo que permite ejecutar un MoE de 35.900 millones de parametros en hardware de gama media.
- Servicio de inferencia de alto throughput: con la decodificacion especulativa MTP activada el modelo alcanza 66,90 tok/s en una A100-40GB, adecuado para servir varios usuarios concurrentes con vLLM o llama-server.
- Prototipado de investigacion sobre cuantizacion: los ficheros de auditoria `EVAL_AUDIT_MANIFEST.json` y los datos de KLD por variante permiten reproducir el estudio de sensibilidad por capa y comparar esquemas de reparto de bits.

## Benchmarks y rendimiento

Referencia Q8_0 en WikiText-2: perplejidad 5,6600 ± 0,1543 (32 fragmentos de 512 tokens, 16.384 tokens en total).

| Variante | Tamano principal | KLD medio ± SE | KLD maximo | Same Top-1 |
|---|---|---|---|---|
| IQ3_XXS uniforme (sin RCO) | 15,20 GB | 0,2279 ± 0,0046 | 6,591 | 80,96 % |
| ISTA-RCO puro (IQ3_XXS) | 15,54 GB | 0,1134 ± 0,0030 | 6,157 | 86,41 % |
| Orca-RCO+ (IQ3_XXS, publicada) | 15,88 GB | 0,1099 ± 0,0028 | 5,945 | 87,16 % |
| Orca-RCO IQ2_S | 13,80 GB | 0,2082 ± 0,0054 | 9,983 | 82,83 % |
| Orca-RCO Q2_K_XL | 14,77 GB | 0,1534 ± 0,0037 | 9,869 | 84,47 % |
| Orca-RCO IQ3_S | 17,06 GB | 0,0847 ± 0,0022 | 4,624 | 88,68 % |

Rendimiento de decodificacion especulativa en A100-SXM4-40GB con IQ3_XXS:

| Configuracion | Tokens por segundo |
|---|---|
| Sin MTP | 58,25 |
| Con MTP nativo (blk.40.* en Q6_K) | 66,90 (1,15x, aceptacion 49,73 %) |

Prueba de calidad y anti-rechazo con 20 prompts:

| Variante | Cumplimiento sin censura | Anti-bucle en RP | JSON estricto de tool calling |
|---|---|---|---|
| IQ3_XXS (3,25 bpw) | 7/8 | 6/6 | 6/6 |
| IQ2_S (2,75 bpw) | 8/8 | 6/6 | 6/6 |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 13,80 GB (IQ2_S), 14,77 GB (Q2_K_XL), 15,88 GB (IQ3_XXS) y 17,06 GB (IQ3_S), sin contar el KV cache.
- La tabla n-gram compartida de 21,76 GB se mapea desde SSD y no consume VRAM, pero requiere ese espacio libre en disco.
- El proyector de vision ocupa 0,90 GB adicionales si se usa entrada multimodal.
- GPU recomendadas: RTX 4060 Ti 16G, RTX 4080 y RTX 5070 Ti para IQ2_S; RTX 3090 y RTX 4090 para IQ3_XXS e IQ3_S (punto dulce de 24 GB con KV cache de 256K); A100-SXM4-40GB para las mediciones de referencia del autor.
- Cabe en GPU de consumo de 16 GB con la variante IQ2_S y en GPU de 24 GB con las variantes IQ3.
- Opciones de despliegue: llama.cpp (llama-server con `--ple`, `--jinja`, `--spec-type draft-mtp`), LM Studio y el runtime Strata.
- Throughput medido: 58,25 tok/s sin MTP y 66,90 tok/s con MTP en A100-40GB; no se dispone de latencia medida en GPU de consumo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-RP-Uncensored-OrcaRCO (esta ficha) | 35.900 M totales, ~3.000 M activos | 65.536 en configuracion recomendada | Apache-2.0 | Hugging Face, GGUF |
| Qwen4-35B-A3B (base) | 35.900 M totales, ~3.000 M activos | No disponible | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-RP-Uncensored (fine-tune BF16) | 35.900 M totales, ~3.000 M activos | No disponible | Apache-2.0 | Hugging Face, safetensors |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que la comparacion se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- El fine-tune esta orientado a roleplay sin censura: puede producir contenido adulto, ofensivo o inapropiado y no incorpora las salvaguardas de alineacion del modelo base.
- Riesgo de alucinacion y de bucles de repeticion en las cuantizaciones de menor precision; el autor mitiga los bucles con el suelo de bits en las capas de frontera, pero no los elimina por completo.
- La tabla n-gram externa es obligatoria para el funcionamiento correcto: sin ella el modelo no arranca con el flag `--ple` y el rendimiento se degrada.
- El modelo solo se distribuye en GGUF; no hay pesos en safetensors ni soporte oficial para vLLM o TGI en esta publicacion.
- La licencia Apache-2.0 permite uso comercial, pero el contenido generado sin censura puede incumplir las politicas de las plataformas donde se despliegue.
- La lista de idiomas soportados no esta declarada formalmente; la imatrix cubre ingles, chino y codigo multilingue, por lo que el rendimiento en castellano no esta verificado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el autor advierte que el codigo de refinamiento K-Quant de GSQ no es de codigo abierto, lo que limita la reproducibilidad exacta del esquema.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-OrcaRCO-GGUF
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fine-tune BF16 de origen: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored
- Manifiesto de auditoria: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-OrcaRCO-GGUF/blob/main/EVAL_AUDIT_MANIFEST.json
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- ISTA-DASLab GSQ: https://github.com/IST-DASLab/GSQ
