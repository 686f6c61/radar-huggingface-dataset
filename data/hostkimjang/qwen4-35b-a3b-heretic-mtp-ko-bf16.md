# hostkimjang/Qwen4-35B-A3B-Heretic-MTP-KO-BF16

## Resumen

Qwen4-35B-A3B-Heretic-MTP-KO-BF16 es un checkpoint comunitario derivado de Qwen4-35B-A3B, el modelo de mezcla de expertos (MoE) del equipo Qwen de Alibaba. Lo publica el usuario hostkimjang y combina tres intervenciones sobre el modelo original: una "abliteracion" (eliminacion de rechazos) heredada de synthetic0x/Qwen4-35B-A3B-Heretic, la restauracion de los 31 tensores MTP (multi-token prediction) originales en BF16, y la fusion de una LoRA de correccion multilingue (rango 24, aplicada solo sobre `lm_head.weight`) que elimina la fuga de caracteres Hanzi en texto coreano.

El problema que aborda es concreto: el modelo base, en generacion de prosa coreana, mezcla caracteres de escrituras extranjeras (hasta 13,22 incidentes por cada 10.000 caracteres Hangul segun la propia model card). Esta variante reduce esa cifra a cero sin coste de inferencia adicional, porque la LoRA se fusiona en los pesos del cabezal de salida y no anade capa alguna en tiempo de ejecucion. Ademas, al mantener intactas las 40 capas del decodificador, sigue siendo compatible con adaptadores de profundidad recurrente como Looped-Qwen4-35B-A3B.

El checkpoint se distribuye en BF16 completo (113,7 GB de repositorio, 55.964.637.040 parametros segun safetensors) y esta pensado para servirse con vLLM, con soporte declarado de tool calling y parser de razonamiento propios de la familia Qwen4. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Qwen4, tag `qwen4_moe`), con modulo MTP de 31 tensores |
| Parametros totales | 55.964.637.040 (55,96 mil millones) |
| Parametros activos | 3B segun la nomenclatura A3B del modelo base (no verificado de forma independiente) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (checkpoint publicado); la model card reporta variantes NVFP4 W4A16 y FP8 block-128 validadas |
| Idiomas soportados | Coreano (ko), ingles (en), multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos de la familia Qwen4 con 55,96 mil millones de parametros totales y aproximadamente 3 mil millones activos por token (de ahi la denominacion A3B). Incluye un modulo de prediccion multi-token (MTP) de 31 tensores que en esta variante se han restaurado literalmente desde el checkpoint oficial Qwen/Qwen4-35B-A3B, con verificacion SHA-256. Dicho modulo habilita decodificacion especulativa nativa y suele mejorar el throughput en servido.

No se trata de un entrenamiento desde cero sino de una composicion de pesos: la base es la version "abliterated" de synthetic0x, que elimina direcciones de rechazo del espacio de activaciones; sobre ella se fusiona a escala 1.0 una LoRA de rango 24 entrenada unicamente sobre `lm_head.weight` para corregir la fuga de escrituras extranjeras en coreano. Al afectar solo al cabezal de salida, las 40 capas del decodificador quedan ortogonales y el checkpoint compone con adaptadores de profundidad recurrente. No se dispone de datos sobre volumen de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento en coreano e ingles, con soporte multilingue declarado.
- Procesamiento de imagen y texto (`pipeline_tag: image-text-to-text`), aunque la model card no detalla el codificador visual.
- Tool calling y function calling: la configuracion de vLLM usa `--tool-call-parser qwen4` y `--enable-auto-tool-choice`.
- Modo de razonamiento explicito mediante `--reasoning-parser qwen4` (etiquetas think gestionadas por el parser).
- Prediccion multi-token (MTP) para decodificacion especulativa.
- Comportamiento "uncensored": la abliteracion reduce los rechazos ante peticiones que el modelo base declinaria.
- Correccion de fuga de escrituras: sin caracteres Hanzi espurios en prosa coreana segun la benchmark del autor.
- Compatibilidad con adaptadores de profundidad recurrente (Looped-Qwen4) mediante `--hf-overrides`.

## Casos de uso

- Generacion de contenido en coreano de calidad editorial: la fusion de la LoRA sobre `lm_head` elimina la contaminacion con caracteres Hanzi, lo que lo hace adecuado para articulos, documentacion y localizacion donde la pureza ortografica es critica.
- Asistentes conversacionales multilingues para mercado coreano: combina contexto multilingue con correccion de escritura, util en atencion al cliente donde el modelo base producia mezclas de alfabetos.
- Pipelines de agentes con tool calling: el soporte de `qwen4` tool parser en vLLM permite integrarlo en orquestadores que requieren llamadas a funciones y JSON estructurado.
- Razonamiento multi-paso con modo thinking: el reasoning parser separa la traza de razonamiento de la respuesta final, util para tareas de analisis y matematicas (la model card reporta 4/4 en pruebas de respuesta exacta).
- Investigacion sobre alineacion y abliteracion: sirve como caso de estudio de como eliminar rechazos sin degradar capacidades, con benchmarks comparativos frente al modelo stock.
- Despliegue en infraestructura con memoria limitada: las variantes NVFP4 (63 GB) y FP8 block-128 (76 GB) permiten servirlo en una sola A100 de 80 GB con tensor-parallel reducido.
- Experimentacion con profundidad recurrente: al mantener intactas las capas, se puede combinar con Looped-Qwen4 para estudiar adaptadores de bucle.

## Benchmarks y rendimiento

Datos reportados por el autor en NVIDIA A100-SXM4-80GB con vLLM 0.35.0rc1:

| Variante | Tamano export | Fuga coreana (por 10k Hangul) | Bucles / errores | Rechazos ante preguntas respondibles | Tool / JSON / Trap | Matematicas (exactas) |
|---|---:|---:|---:|---:|---|---|
| Qwen4-35B-A3B stock BF16 | 106 GB | 5 incidentes (13,22) | 0 / 0 | 0 / 6 | 2/2 · 2/2 · 3/3 | 4/4 |
| Heretic + MTP-31 + LPF BF16 | 106 GB | 0 (0,00) | 0 / 0 | 0 / 6 | 2/2 · 2/2 · 3/3 | 4/4 |
| Heretic + MTP-31 + LPF NVFP4 W4A16 | 63 GB | 0 (0,00) | 0 / 0 | 0 / 6 | 2/2 · 2/2 · 3/3 | 4/4 |
| Heretic + MTP-31 + LPF FP8 block-128 | 76 GB | 0 (0,00) | 0 / 0 | 0 / 6 | 2/2 · 2/2 · 3/3 | 4/4 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM en BF16: aproximadamente 106 GB de pesos, mas cache KV; requiere al menos dos GPU de 80 GB con tensor-parallel 2 (configuracion recomendada en la model card).
- VRAM en FP8 block-128: unos 76 GB de pesos, viable en una A100 80 GB con margen ajustado para cache KV.
- VRAM en NVFP4 W4A16: unos 63 GB de pesos, la opcion mas holgada para una sola GPU de 80 GB.
- GPU recomendadas: A100-SXM4-80GB (validada por el autor), H100 80GB para mayor throughput. No cabe en GPU de consumo (RTX 4090 de 24 GB) ni siquiera en cuantizaciones de 4 bits, dado el tamano total de 56B parametros.
- Despliegue: vLLM con `--trust-remote-code`, `--attention-config.indexer_kv_dtype bf16`, `--engram-config '{"cpu_offload":true}'` y parsers `qwen4`. La model card no menciona soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma numerica; el autor no publica tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| hostkimjang/Qwen4-35B-A3B-Heretic-MTP-KO-BF16 | 55,96B (3B activos) | no disponible | Apache-2.0 | Abliterado, MTP restaurado, fix coreano |
| Qwen/Qwen4-35B-A3B (stock) | 55,96B (3B activos) | no disponible | Apache-2.0 | Base oficial; presenta fuga Hanzi en coreano |
| synthetic0x/Qwen4-35B-A3B-Heretic | no disponible | no disponible | no disponible | Abliteracion sin fix multilingue ni MTP restaurado |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA | adaptador LoRA | no disponible | Apache-2.0 | Solo la LoRA de correccion, no un modelo completo |

La comparativa con modelos de otras familias (por ejemplo, otros MoE de ~50B con 3B activos) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteracion elimina rechazos de seguridad: el modelo puede generar contenido que el base declinaria, con implicaciones legales y de moderacion en produccion.
- Riesgo de alucinacion no evaluado: no hay benchmarks de veracidad en la informacion disponible.
- La correccion multilingue se ha validado solo en coreano; el comportamiento en otros idiomas con escrituras mixtas (japones, chino) no esta documentado.
- Longitud de contexto no declarada, lo que impide planificar cargas con ventanas largas.
- El checkpoint depende de `--trust-remote-code` y de opciones especificas de vLLM (`engram-config`, `indexer_kv_dtype`), lo que limita la portabilidad a otros motores de inferencia.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion independiente de la comunidad.
- El autor reporta verificacion SHA-256 de los tensores MTP, pero no se aportan hashes publicos para reproducir la comprobacion.
- Uso comercial permitido por Apache-2.0, pero la responsabilidad sobre el contenido generado por la variante abliterada recae en el desplegador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hostkimjang/Qwen4-35B-A3B-Heretic-MTP-KO-BF16
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Abliteracion de referencia: https://huggingface.co/synthetic0x/Qwen4-35B-A3B-Heretic
- LoRA de correccion multilingue: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Adaptador de profundidad recurrente: https://huggingface.co/sliderforthewin/Looped-Qwen4-35B-A3B
- Licencia Apache-2.0 del base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
