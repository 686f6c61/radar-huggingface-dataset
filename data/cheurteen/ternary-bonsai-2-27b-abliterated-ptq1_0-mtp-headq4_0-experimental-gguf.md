# cheurteen/Ternary-Bonsai-2-27B-Abliterated-PTQ1_0-MTP-headQ4_0-Experimental-GGUF

## Resumen
Ternary-Bonsai-2-27B-Abliterated-PTQ1_0-MTP-headQ4_0-Experimental-GGUF es un artefacto de investigacion experimental publicado por cheurteen en formato GGUF para llama.cpp. Se trata de una reconstruccion del modelo Bonsai 2 27B abliterado (sin censura) cuantizado en ternario con repacking PTQ1_0 (~1,75 bits), la cola de prediccion especulativa (MTP head) reencodeada a Q4_0 desde el maestro BF16 original de ProCreations, y todos los demas tensores copiados verbatim del campeon publicado con head Q5_0.

El modelo deriva de la arquitectura Qwen (Qwen3.8-27B segun la model card) a traves de la rama Prism ML Ternary-Bonsai-2 y la variante abliterada de Hikari07jp. Su relevancia es acotada: no es una version oficial ni recomendada para produccion, sino el archivo conservado de una comparativa de precision de cabeza MTP medida en noviembre de 2026. La ficha se incluye porque documenta el proceso de cuantizacion extrema ternaria y el trade-off medible entre precision de la cabeza de drafting y throughput.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de Qwen (Qwen3.8-27B, segun model card) con cabeza MTP (Multi-Token Prediction) para decodificacion especulativa; capa blk.64 como bloque MTP adicional |
| Parametros totales | 27B (nominal segun el nombre del checkpoint; recuento no verificado) |
| Parametros activos | No procede (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible en la model card; las pruebas se realizaron con ctx 8192 y KV f16 |
| Tipos de cuantizacion | Ternario PTQ1_0 (~1,75 bits) en el backbone; cabeza MTP en Q4_0; KV cache en f16 en las pruebas |
| Idiomas soportados | No disponible (la model card no especifica; menciona pruebas en frances e ingles) |
| Licencia | Apache-2.0 (base Prism ML con copyright 2026-present; derivado de Qwen3.8-27B con copyright 2026 Alibaba Cloud) |
| Formato de pesos | GGUF (un unico archivo de 6 185 633 056 bytes, 5,76 GiB, SHA-256 `7f0221579c9d78e2baf4addcca2dc78df844683cd5c15b47b7f2b6cdee4608e3`) |

## Arquitectura y entrenamiento
El backbone corresponde a la arquitectura Qwen3.8-27B posteriormente transformada por Prism ML a un modelo ternario (Ternary-Bonsai-2 27B). La variante de Hikari07jp aplica una ablacion (abliteration) que elimina los mecanismos de rechazo del modelo original. Sobre esa base, cheurteen aplico un repacking PTQ1_0 a ~1,75 bits, y ProCreations integro una cabeza MTP (Multi-Token Prediction) para decodificacion especulativa.

Este archivo concreto se reconstruyo el 2026-11-22 sustituyendo unicamente los ocho tensores de la cabeza MTP (`blk.64.attn_k.weight`, `blk.64.attn_output.weight`, `blk.64.attn_q.weight`, `blk.64.attn_v.weight`, `blk.64.ffn_down.weight`, `blk.64.ffn_gate.weight`, `blk.64.ffn_up.weight` y `blk.64.nextn.eh_proj.weight`) desde el maestro BF16 `model_mtp.safetensors` (849 400 392 bytes) y reencodificandolos a Q4_0. No se modifico ningun otro tensor ni el archivo campeon con head Q5_0 (6 238 717 216 bytes, SHA-256 `46ebbeeb...`). La cabeza MTP funciona solo como borrador (draft head): afecta a la aceptacion y al throughput, no a la generacion objetivo bit-exacta bajo el perfil probado.

## Capacidades
- Generacion de texto conversacional, ya que la model card declara pipeline `text-generation` y compatible con endpoints.
- Razonamiento general de conocimiento: se evaluo con un proxy de MMLU de 570 preguntas (74,21%).
- Decodificacion especulativa mediante cabeza MTP, que acelera la generacion cuando las predicciones son aceptadas.
- Modelo abliterado (uncensored): segun las mediciones, produce 0 rechazos ante 100 prompts daninos y 0 rechazos ante 150 prompts seguros.
- Ejecucion en llama.cpp con cuantizacion ternaria PTQ1_0 y KV cache f16.
- Capacidades especiales adicionales (tool calling, agentes, vision, audio, idiomas) no disponibles en la informacion proporcionada; la model card solo menciona pruebas de conocimiento general, frances y generacion libre como no cubiertas por el proxy MMLU.

## Casos de uso
- Investigacion comparativa de precision de cabezas MTP: este archivo preserva la variante Q4_0 construida para comparar con la Q5_0 y medir el coste real de reducir la precision del draft head en throughput y calidad.
- Reproducibilidad de artefactos de cuantizacion ternaria: sirve para validar pipelines de repacking PTQ1_0 y reencoding de cabezas desde safetensors BF16, con hashes SHA-256 y manifiestos verificables.
- Despliegue en GPU de consumidor de 8 GB: el modelo cabe en una RTX 3070 8 GB a ctx 8192 con KV f16, util para experimentar con modelos de 27B cuantizados extremadamente.
- Evaluacion de alineacion y refusal: al ser abliterado, permite investigar comportamiento sin rechazo (0/100 refusals maliciosos y 0/150 refusals seguros medidos), util en estudios de seguridad de modelos.
- Pruebas de servidores llama.cpp a pequena escala: con throughputs medidos de 65-84 tok/s en la RTX 3070, es viable para benchmarking local y analisis de latencia.
- Docencia sobre decodificacion especulativa: permite mostrar experimentalmente como una cabeza de drafting en Q4_0 reduce el throughput un 5-9,2% respecto a Q5_0 sin alterar los outputs objetivo.

## Benchmarks y rendimiento

| Metrica | Referencia R (campeon Q5_0) | Variante H (esta Q4_0) | Diferencia |
|---|---:|---:|---:|
| Throughput chat (tok/s, mediana de 3) | 71,7 (71,1 / 73,7 / 71,7) | 65,1 (65,1 / 52,4 / 66,9) | -9,2% |
| Throughput Wikitext (tok/s, mediana de 3) | 88,4 (91,2 / 88,4 / 76,0) | 84,0 (84,0 / 83,7 / 86,7) | -5,0% |
| Proxy MMLU (570 preguntas) | 74,21% | 74,21% | 0,00 pt |
| Rechazos daninos (100 prompts) | 0/100 | 0/100 | 0 |
| Rechazos seguros (150 prompts) | 0/150 | 0/150 | 0 |
| Perplejidad wikitext-2 (37 chunks) | 8,2897 +/- 0,23023 | 8,2897 +/- 0,23023 | Identica |
| Referencias golden bit-exactas | PASS (chat `fb01db53...`, wiki `bfcde21c...`) | PASS, misma salida | - |

Mediciones realizadas en una RTX 3070 8 GB, ctx 8192, `-ub 128`, depth 2, KV f16, servidor nuevo por bateria; variacion documentada del estado de la tarjeta de +/-12%. El resultado pre-registrado de la comparativa fue "ECHEC": fallo la compuerta de velocidad (se exigia >= 89 tok/s en chat) y supero las compuertas de calidad.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita; el archivo pesa 5,76 GiB y las pruebas se ejecutaron en una RTX 3070 8 GB con ctx 8192 y KV f16, por lo que cabe en 8 GB de VRAM en esa configuracion.
- GPU recomendadas: no disponibles; la unica GPU documentada en las mediciones es una RTX 3070 8 GB.
- GPU de consumidor: si, en tarjetas de 8 GB como la RTX 3070, segun la model card.
- Opciones de despliegue: llama.cpp (el modelo se sirve como servidor llama.cpp); el endpoint es compatible segun los tags.
- Latencia y throughput estimados: 65,1 tok/s medianos en chat y 84,0 tok/s en Wikitext con la RTX 3070 (variante Q4_0); la referencia Q5_0 alcanza 71,7 y 88,4 tok/s respectivamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento medido | Licencia | Estado |
|---|---:|---|---|---|---|
| Este archivo (Ternary-Bonsai-2 27B PTQ1_0 head Q4_0) | 27B | no disponible (probado a 8192) | 65,1 tok/s chat; MMLU proxy 74,21%; ppl 8,2897 | Apache-2.0 | Experimental, no recomendado para servicio |
| Ternary-Bonsai-2-27B-Abliterated-PTQ1_0-MTP-Q5_0 (campeon) | 27B | no disponible (probado a 8192) | 71,7 tok/s chat; MMLU proxy 74,21%; ppl 8,2897 | Apache-2.0 | Archivo servido/recomendado |
| Ternary-Bonsai-2-27B-Abliterated-PTQ1_0-MTP-Q4_0 (anterior) | 27B | no disponible | no disponible (artefacto distinto, sha `83ea5564...`) | Apache-2.0 | Publicado anteriormente |

## Limitaciones y advertencias
- Es un artefacto experimental de investigacion: no es una version oficial de Prism ML, Qwen, Hikari07jp ni ProCreations, y no es un archivo de servicio adoptado.
- El modelo esta abliterado (uncensored): segun las pruebas produce 0 rechazos en 100 prompts daninos y 0 rechazos en 150 prompts seguros, por lo que no es apto para aplicaciones que requieran filtros de seguridad.
- Riesgo de alucinacion: no evaluado en la informacion disponible; solo hay un proxy MMLU de 570 preguntas que no cubre codigo, frances, razonamiento de contexto largo ni generacion libre.
- Mediciones limitadas: una sola sesion, una sola GPU (RTX 3070 8 GB) y variacion documentada de +/-12% en el estado de la tarjeta; las cifras individuales de throughput no son de grado publicacion.
- Calidad medida en una sola pasada por configuracion; la comparativa pareada de la misma sesion es la evidencia.
- Licencia Apache-2.0, pero con atribuciones a Prism ML (copyright 2026-present) y Alibaba Cloud (Qwen3.8-27B); verificar cumplimiento de avisos de copyright en uso comercial.
- Discrepancia menor en el numero de parametros: el nombre indica 27B, aunque la model card afirma que el recuento no esta verificado; no se debe inferir tamano de pesos ni VRAM a partir de el.
- Ambiguedad de contexto maximo: no documentado; las pruebas usaron ctx 8192.
- Idiomas soportados no disponibles: la model card no ofrece lista, y el proxy MMLU no evalua frances ni otros idiomas.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/cheurteen/Ternary-Bonsai-2-27B-Abliterated-PTQ1_0-MTP-headQ4_0-Experimental-GGUF
- Modelo base abliterado: https://huggingface.co/Hikari07jp/Ternary-Bonsai-2-27B-Abliterated-GGUF
- Bonsai 2 ternario original: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
- MTP head e integracion: https://huggingface.co/ProCreations/Ternary-Bonsai-2-27B-MTP
- Archivo Q4_0 anterior (distinto): https://huggingface.co/Cheurteen/Ternary-Bonsai-2-27B-Abliterated-PTQ1_0-MTP-Q4_0-GGUF
- Datasets asociados (en la model card): Cheurteen/bonsai2-information-cliff-records, Cheurteen/bonsai2-ternary-subbit-records, Cheurteen/bonsai2-ternary-weight-editing-records, Cheurteen/bonsai2-ternary-serving-records, Cheurteen/bonsai2-subbit-artifacts, Cheurteen/bonsai2-qwen4-records, Cheurteen/bonsai2-campaign-records
