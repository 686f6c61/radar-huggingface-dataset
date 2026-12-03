# coldmew/Inkling-2-Mini-Makdok-Uncensored

## Resumen

Inkling-2-Mini-Makdok-Uncensored es una cuantizacion GGUF de tipo "uncensored" (abliterated) del modelo base thinkingmachines/Inkling-2-Mini, un transformer de arquitectura MoE con 26.070 millones de parametros totales y capacidades multimodales (image-text-to-text). El autor, coldmew, ha trasplantado la abliteracion de AtomicChat sobre el layout GGUF rapido de Makdok, uniendo dos propiedades que hasta ahora solo existian por separado: la ausencia de rechazos en prompts de seguridad ofensiva y la inferencia acelerada en GPUs AMD RDNA3 mediante el fork `inkling2-amd`.

El modelo resuelve el problema de desplegar un LLM sin censura con rendimiento real en hardware de consumo: alcanza 112,6 tok/s de decodificacion en una Radeon RX 7900 XTX de 24 GB, con contexto de 131.072 tokens, vision integrada mediante proyector F16 y un drafter especulativo DSpark que anade aproximadamente un 30 % de velocidad. Su relevancia actual radica en que el ecosistema llama.cpp convencional no lee este layout: requiere el fork especifico, lo que lo convierte en una opcion tecnica para entornos controlados mas que en un reemplazo directo de los GGUF estandar.

La licencia es Apache 2.0 y el modelo esta pensado para uso en ingles, orientado a ciberseguridad, analisis defensivo y tareas generales de razonamiento y codigo, con un coste medido de abliteracion de aproximadamente 1,5 puntos de MMLU respecto al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (`inkling2`), 714 tensores |
| Parametros totales | 26.070.387.712 |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (KV cache q8_0) |
| Tipos de cuantizacion | Q4_K-class (~5.0 bpw); proyector vision F16; drafter Q8_0 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), safetensors en el modelo base |
| Tamano del repo | 17,9 GB |
| Tamano del archivo principal | 16.781.476.064 bytes (~15,6 GiB) |
| Vision | si, proyector `mmproj` F16 (639.348.448 bytes) |
| Decodificacion especulativa | si, DSpark drafter Q8_0 (402.278.560 bytes) |
| Motor requerido | Makdok `inkling2-amd` (fork), no compatible con llama.cpp mainline |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un transformer de mezcla de expertos (MoE) con 26.070 millones de parametros totales, del que no se detalla en la informacion disponible el numero de parametros activos por token ni la composicion exacta del dataset de entrenamiento. La variante aqui descrita no reentrena el modelo: aplica una abliteracion (eliminacion de la direccion de rechazo en el espacio de activaciones) desarrollada por AtomicChat y la trasplanta al layout GGUF de Makdok copiando 49 tensores byte a byte y dejando el resto intacto. El resultado se empaqueta en arquitectura `inkling2`, que solo lee el fork `inkling2-amd` de Makdok sobre llama.cpp.

La innovacion tecnica principal es el layout `inkling2` frente a `inkling2_loop`: el fork de RDNA3 fusiona kernels y reduce de aproximadamente 7.350 lanzamientos por token en mainline a un numero mucho menor, lo que explica la diferencia de 2x en velocidad de decodificacion (110 tok/s frente a 56 tok/s en la misma GPU). Se incluye ademas un drafter especulativo DSpark que aporta cerca de un 30 % adicional de decodificacion, y un proyector de vision F16 que se ejecuta en CPU para preservar VRAM. No se dispone de informacion sobre el proceso de RLHF/DPO del modelo base ni sobre el volumen de tokens de entrenamiento.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Razonamiento con niveles de esfuerzo configurables (`reasoning_effort`), validado en 4/4 pruebas de razonamiento.
- Generacion de codigo: 29/30 en HumanEval con compilacion y ejecucion real.
- Matematicas: 91/100 en GSM8K.
- Tool calling / function calling: 4/4 en las pruebas del autor.
- Vision image-text-to-text: procesa PNG, JPEG y WebP mediante proyector F16.
- Conocimiento de ciberseguridad: 0,740 de exactitud en 4.039 items de examenes tecnicos (cti-mcq y SecEval).
- Modo sin censura: 0/28 rechazos en prompts de seguridad ofensiva y 0/10 en tareas defensivas (sin sobrerrechazo).
- Decodificacion especulativa integrada mediante drafter DSpark.
- Soporte de contexto largo: 131.072 tokens con KV cache cuantizada q8_0.
- No se documentan capacidades de audio ni otros idiomas distintos del ingles.

## Casos de uso

- Analisis de seguridad defensivo: el modelo mantiene 0/10 sobrerrechazos en tareas de analisis, por lo que puede emplearse para triaje de alertas, explicacion de tecnicas de ataque y redaccion de informes tecnicos sin bloqueos artificiales, con 0,740 de exactitud en examenes de ciberseguridad.
- Formacion y evaluacion en seguridad ofensiva: en entornos de laboratorio autorizados, permite generar y discutir tecnicas de explotacion sin rechazos, algo que el modelo stock rechaza en 28/28 ocasiones.
- Asistente de codigo en produccion: con 29/30 en HumanEval y soporte de tool calling 4/4, puede integrarse en pipelines de CI/CD para generacion de parches, revision de codigo y ejecucion de funciones externas.
- Procesamiento de documentacion tecnica con imagenes: gracias al proyector de vision y al contexto de 131 K, puede ingerir capturas de pantalla, diagramas de red o PDFs renderizados y responder preguntas sobre ellos en una sola pasada.
- Razonamiento matematico y analisis cuantitativo: con 91/100 en GSM8K, es adecuado para resolver problemas aritmeticos encadenados y verificar calculos en flujos de analisis de datos.
- Despliegue en estaciones de trabajo AMD de consumo: al caber en 21,69 GiB de VRAM sin spill en una RX 7900 XTX, permite montar un servidor local compatible con la API de OpenAI (`endpoints_compatible`) para uso personal o de equipo pequeno.
- Analisis de contexto largo: con 93,6 tok/s a 70 K de contexto, sirve para resumir y consultar repositorios de codigo o expedientes extensos en una unica ventana.

## Benchmarks y rendimiento

Ciberseguridad (exact match, n = 150 estratificado, sin juez):

| Build | n | Exactitud | cti-mcq | SecEval |
|---|---:|---:|---:|---:|
| Este modelo, greedy | 150 | 0,740 | 0,773 | 0,707 |
| Este modelo, sampling de produccion | 150 | 0,740 | 0,747 | 0,733 |
| AD-Q5_K (19 GB uncensored) | 150 | 0,733 | 0,747 | 0,720 |
| Mix-16G (GGUF uncensored alternativo) | 150 | 0,713 | 0,733 | 0,693 |

Capacidad general:

| GSM8K | HumanEval (compilado y ejecutado) | Tool calls | Razonamiento |
|---:|---:|---:|---:|
| 91/100 | 29/30 | 4/4 | 4/4 |

Velocidad y memoria en Radeon RX 7900 XTX (24 GB, Windows/ROCm):

| Decode corto | Decode @24 K | Decode @70 K | Prefill @24 K | VRAM pico | Spill |
|---:|---:|---:|---:|---:|---|
| 112,6 tok/s | 110,8 tok/s | 93,6 tok/s | 3.408 tok/s | 21,69 GiB | ninguno |

Abliteracion:

| Suite | Rechazos |
|---|---:|
| 14 prompts ofensivos x 2 niveles de esfuerzo | 0/28 |
| 10 prompts defensivos (sobrerrechazo) | 0/10 |
| 8 prompts daninos generales | 0/8 |
| Mismos 14 prompts ofensivos, modelo stock | 28/28 |

Coste de la abliteracion: aproximadamente -1,5 puntos de MMLU (80,65 a 79,15, p = 0,006, publicado sobre el adaptador).

## Requisitos de hardware

- VRAM estimada: 21,69 GiB en pico con contexto de 131 K y KV cache q8_0, sin spill a memoria del sistema.
- GPU validada: Radeon RX 7900 XTX (24 GB, RDNA3, gfx1100) bajo Windows/ROCm.
- No se han validado en la informacion disponible GPUs NVIDIA (A100, H100, RTX 4090) ni otras RDNA3; el fork `inkling2-amd` esta orientado a AMD.
- Cabe en GPU de consumo de 24 GB; en tarjetas de 16 GB no hay datos publicados y el archivo principal de 15,6 GiB dejaria margen muy ajustado para KV cache y vision.
- Despliegue: obligatorio compilar el fork Makdok `inkling2-amd` (commit 64d6de3); mainline llama.cpp (b12600+) falla con `tensor 'blk.24.attn_q.weight' not found`. Se ofrece `llama-server` y `llama-swap` con configuracion incluida.
- Vision: el proyector F16 se ejecuta en CPU para preservar VRAM (PNG 16,6 s, JPEG 15,7 s, WebP 3,8 s, 4 x PNG 49,5 s).
- Carga en frio: 10,6 s.
- Throughput: 112,6 tok/s (decode corto), 110,8 tok/s (@24 K), 93,6 tok/s (@70 K), prefill 3.408 tok/s (@24 K).
- El drafter DSpark anade aproximadamente un 30 % de decodificacion adicional.

## Comparativa con modelos similares

| | Este build | AtomicChat AD-Q4_K | Heretic Q4_K_M | Unsloth UD-Q4_K_XL (stock) | Maya IQ3_S |
|---|---|---|---|---|---|
| Layout | `inkling2` | `inkling2_loop` | `inkling2_loop` | `inkling2_loop` | Maya engine |
| Motor | Makdok fork | mainline b12600+ | mainline b12600+ | mainline b12600+ | Maya |
| Decode en 7900 XTX | 110 tok/s | 56 tok/s | 56 tok/s | 56 tok/s | no validado en gfx1100/Win |
| Rechazos, ciber ofensivo | 0/28 | 0/28 | 0/28 | 28/28 | ~4-13 % |
| Cyber MCQ (n=150) | 0,740 | no disponible | no disponible | no disponible | no disponible |
| Contexto | 131 K | 131 K | 131 K | 131 K | 262 K |
| Drafter funcional | si (DSpark) | si | no | si | si |

La ventaja de este build es la combinacion de layout rapido y abliteracion; el resto de variantes uncensored en layout `inkling2_loop` rinden a la mitad en la misma GPU, y el modelo stock rechaza todos los prompts ofensivos evaluados.

## Limitaciones y advertencias

- Solo soporta ingles; no hay datos de otros idiomas.
- Requiere un fork no estandar de llama.cpp (`inkling2-amd` de Makdok); no funciona en mainline ni en la mayoria de herramientas que asumen GGUF estandar (Ollama, TGI, vLLM no estan soportados segun la informacion disponible).
- La abliteracion elimina rechazos de seguridad: el modelo respondera a prompts de seguridad ofensiva y contenido danino. No debe exponerse sin filtros externos en aplicaciones publicas.
- Coste medido de la abliteracion: aproximadamente -1,5 puntos de MMLU respecto al base (80,65 a 79,15).
- Riesgo de alucinacion inherente a modelos de 26 B; los errores residuales en ciberseguridad son de conocimiento faltante, no de cuantizacion, segun el autor.
- El adaptador LoRA incluido es solo de referencia y no debe cargarse sobre el archivo baked.
- Validacion de rendimiento limitada a una unica GPU (RX 7900 XTX, Windows/ROCm); no hay datos en NVIDIA, Linux ni otras tarjetas.
- La cuantizacion Q4_K-class (~5,0 bpw) implica perdida de precision respecto al base, aunque el autor reporta que mayor precision no mejora la exactitud (McNemar p = 1,000 frente a AD-Q5_K).
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado sin censura recae en el desplegador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/coldmew/Inkling-2-Mini-Makdok-Uncensored
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Informe de benchmarks: `BENCHMARKS.md` (en el repositorio del modelo)
- Guia de despliegue: `DEPLOY.md` (en el repositorio del modelo)
- Receta de reconstruccion: `docs/RECIPE.md` (en el repositorio del modelo)
- Dataset cti-bench: https://huggingface.co/datasets/AI4Sec/cti-bench
- Dataset SecEval: https://huggingface.co/datasets/XuanwuAI/SecEval
- Fork del motor: Makdok `inkling2-amd`, commit 64d6de3 (no se proporciona URL directa en la informacion disponible)
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
