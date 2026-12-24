# ciruai/Qwen4-35B-A3B-Ciru-MASTERCLASS

## Resumen

Qwen4-35B-A3B-Ciru-MASTERCLASS es una distribucion cuantizada en formato GGUF del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario ciruai. El modelo base es un transformer MoE de Qwen con 35.000 millones de parametros totales y 3.000 millones activos (de ahi el sufijo A3B), con soporte de entrada de imagen y texto (pipeline `image-text-to-text`). Los metadatos del Hub reportan 395.158.784 parametros de pesos completos.

La aportacion de ciruai no es un modelo nuevo, sino una pila de cuantizacion y kernels de inferencia optimizada para AMD Strix Halo (arquitectura gfx1151, Ryzen AI Max+ 395) y para el runtime HRX / Loom. La model card describe un nucleo Wave32 G4 con calibracion Col-GPTQ exacta y descomposicion Hessian CD, calibracion MoE por experto, un `lm_head` especializado en codigo, un shard PLE en Q8_0 exacto y un proyector de vision en BF16.

La version v6.1 anade un borrador especulativo DFlash2 hibrido Q4_K de 285,5 MiB con verificacion `B=8 -> B=16`, seleccion de ancho de verificacion mediante Logistic Dinkelbach con 16 slots, una cache de prefijos de agente de 16 slots en todos los presets, un preset de prefill de 8K con menor consumo de memoria y un preset opcional para maquinas de 64 GB. El repositorio ocupa 62,8 GB y acumula mas de 40.000 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen4-35B-A3B) con proyector de vision; cuantizacion GGUF optimizada para AMD gfx1151 |
| Parametros totales | 35B (modelo base); 395.158.784 parametros reportados en los metadatos de pesos del Hub |
| Parametros activos | 3B (sufijo A3B del modelo base) |
| Longitud de contexto | Hasta 1M tokens en el preset por defecto `vision-mtp-1m-c8`; 256K por peticion en el preset de 64 GB `vision-dflash-64gb` |
| Tipos de cuantizacion | Mixta: G4 (Col-GPTQ + Hessian CD), Q8_0 exacto para el shard PLE, Q4_K para el borrador DFlash2, BF16 para el proyector de vision |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (presets de inferencia Loom/HRX) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos de Qwen con 35B parametros totales y 3B activos por token. Ciruai conserva esa arquitectura y reconstruye la pila de inferencia con cuantizacion calibrada: cuantizacion G4 exacta en 0-ULP mediante Col-GPTQ con descomposicion Hessian CD, calibracion especifica por experto en el caso de los expertos enrutados del MoE, un `lm_head` calibrado hacia distribuciones de codigo y un shard de tablas PLE (parameter look-up) en Q8_0 sin perdida. El proyector de vision se mantiene en BF16 para preservar la calidad multimodal.

Sobre esa base, la v6.0 anade decodificacion especulativa con un borrador DFlash2 hibrido cuantizado en Q4_K (285,5 MiB, `draft_depth = 15`) y compuertas por rafagas (`Burst-Gated`) con verificacion `B=8 -> B=16`, seleccion del ancho de verificacion mediante un controlador Logistic Dinkelbach de 16 slots calibrados y una lista corta de 98K entradas para el `lm_head` de borrado en Wave32 G4. La model card afirma paridad bit a bit (0-ULP) frente a decodificacion autorregresiva simple y al borrador MTP-3 de la v5.7 para `M=1..16`.

La v6.1 no cambia pesos ni kernels, solo la forma de servir: cache de prefijos de agente de 16 slots en todos los presets, preset de prefill de 8K que libera unos 11 GiB de memoria de trabajo a cambio de un 1-3% de velocidad de prefill, preset opcional de 64 GB y una guarda adaptativa para bucles de herramientas bajo la plantilla de razonamiento adaptativo de Qwen4 (exclusion del token 0 `</think>` tras tres o mas turnos consecutivos de herramienta con razonamiento vacio). Los datos de entrenamiento del modelo base, el numero de tokens, la composicion del dataset y si hubo RLHF o DPO no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento de tipo thinking adaptativo, con etiquetas think integradas en la plantilla de chat de Qwen4.
- Entrada multimodal de imagen y texto (`image-text-to-text`) mediante proyector de vision en BF16.
- Generacion de codigo, con `lm_head` calibrado especificamente en distribuciones de codigo y resultados medidos en tareas algoritmicas (Dijkstra con `heapq`).
- Razonamiento matematico y derivaciones simbolicas (por ejemplo, derivacion Ridge).
- Generacion de JSON estructurado para especificaciones de configuracion.
- Tool calling y bucles de agente: la v6.1 incorpora guarda contra derivas de razonamiento en cadenas largas de llamadas a herramientas y cache de prefijos de 16 slots optimizada para agentes que reenvian todo su historial.
- Contexto muy largo: hasta 1M tokens en el preset por defecto y 256K por peticion en el modo de 64 GB, con cache de prefijos para reanudar conversaciones largas.
- Decodificacion especulativa y modos de servicio de alta concurrencia (`c=32`) mediante presets MTP-3 persistentes.
- Idiomas soportados: no disponible; la model card no los enumera.

## Casos de uso

- Asistente de codigo en local sobre AMD Strix Halo: el preset DFlash2 alcanza 172,19 tok/s en generacion de codigo y permite ciclos de autocompletado e iteracion con latencia baja sin depender de la nube.
- Agentes de multiples pasos con llamadas a herramientas: la cache de prefijos de 16 slots y la guarda de token 0 evitan releer el historial completo y contrarrestan los bucles de herramienta repetidos, con un 79,8% de tokens de prompt servidos desde cache en una reproduccion de 12 turnos.
- Analisis de documentos e imagenes extensos: con 1M de contexto y soporte `image-text-to-text` el modelo puede procesar capturas, diagramas o PDFs renderizados junto a texto largo en una sola peticion.
- Servicio de inferencia multiusuario autoalojado: los presets `he-fast-c32` y `he-fast-c64` mantienen concurrencia de 32 peticiones sobre el mismo servidor que atiende el preset de vision en 1M.
- Razonamiento matematico y normativo: derivaciones simbolicas y generacion de especificaciones JSON verificables, con decodificacion determinista (`temperature = 0`) y paridad 0-ULP verificable para auditoria.
- Despliegue en maquinas de 64 GB: el preset `vision-dflash-64gb` mantiene pesos completos y vision, limita cada peticion a 256K y deja el servidor por debajo de 58,3 GiB, lo que permite atender hasta cuatro peticiones concurrentes de 95K-123K tokens.
- Evaluacion comparativa de cuantizaciones: los recibos de la model card documentan paridad bit a bit frente a autorregresivo simple y MTP-3, util como referencia de control de calidad en pipelines internos de cuantizacion.
- Chat de voz o asistente personal extremo a extremo: con prefill de 3.700-3.900 tok/s en prompts de 16K-79K puede gestionar contextos conversacionales largos con tiempo a primer token bajo, aunque la capa de audio no esta en el modelo.

## Benchmarks y rendimiento

Resultados de la model card en AMD Strix Halo 128 GB (Ryzen AI Max+ 395, Loom 0.3.0), conjunto sellado de 6 prompts, `max_tokens = 256`, `temperature = 0`, `enable_thinking = False`, 1.530 tokens posteriores al primero. Todos los resultados de v6.0 son exactos a 0-ULP frente a autorregresivo simple (`M=1`) y a MTP-3 de v5.7.

| Carga | AR simple (`vision-ar`) | v5.7 MTP-3 (`vision-mtp-1m-c8`) | v6.0 DFlash2 (`vision-dflash-1m-c8`) | vs. v5.7 | vs. AR | Paridad greedy |
|---|---:|---:|---:|---:|---:|---|
| Codigo (Dijkstra con `heapq`) | 78,45 tok/s | 141,55 tok/s | 172,19 tok/s | +21,6% | 2,19x | Exacta 0-ULP |
| Matematicas (derivacion Ridge) | 80,54 tok/s | 157,23 tok/s | 215,51 tok/s | +37,1% | 2,68x | Exacta 0-ULP |
| JSON (especificacion de cluster de 4 nodos) | 80,55 tok/s | datos parciales en la fuente | datos parciales en la fuente | no disponible | no disponible | no disponible |

Rendimiento de prefill de v6.1 medido en Sozo:

| Tokens de prompt (sin cache) | `vision-dflash-1m-c8` (16K, por defecto) | `vision-dflash-1m-c8-prefill8k` |
|---|---:|---:|
| ~16-20K | 3.941 tok/s | 3.893 tok/s |
| ~33-45K | 3.920 tok/s | 3.830 tok/s |
| ~66-79K | 3.868 tok/s | 3.756 tok/s |

Otros datos de la model card: prefill de 3.773 tok/s en un prompt de 76K tokens en modo de 64 GB; en el bucle de herramientas reproducible, la guarda de token 0 cambia el razonamiento activo de 0/5 a 10/10 y elimina las repeticiones a ciegas (0/10) y la deriva fuera de tema (0/10). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K y similares) en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory: el preset de 64 GB limita el pool a 38 GiB (`--memory_bytes=40802189312`) y lee la tabla PLE de 20,3 GiB mediante cache de ficheros fuera de ese limite, con un total del servidor por debajo de 58,3 GiB. En la prueba con cuatro peticiones concurrentes de 95K-123K tokens el pico fue de 34,7 GiB de pool mas 15,9 GiB de PLE en cache (50,6 GiB total).
- GPU objetivo: AMD Ryzen AI Max+ 395 con arquitectura gfx1151 y 128 GB de memoria unificada; la configuracion de 64 GB requiere mapear al menos 40 GiB en el GPU, por ejemplo con el parametro de kernel `ttm.pages_limit=10485760`.
- No se documenta soporte para GPU NVIDIA (A100, H100, RTX 4090) ni para GPU de consumo convencionales: la pila de kernels Wave32 G4 esta orientada a AMD.
- Opciones de despliegue: servidor `loom-serve` con HRX / Loom 0.3.0 y parches `0.3.0+ciru.1..5`. Ejemplo de arranque del modo de 64 GB: `loom-serve --model=./ciru-masterclass/model.json --preset=vision-dflash-64gb '--device=amdgpu://?completion_spin_ns=4294967295' --pool_backing=elastic --memory_bytes=40802189312 --listen=127.0.0.1:8080 --heartbeat_ms=1000`.
- Presets disponibles: `vision-dflash-1m-c8` (por defecto), `vision-dflash-1m-c8-prefill8k` (libera unos 11 GiB de memoria de trabajo), `vision-dflash-64gb` (opcional, 64 GB), `vision-ar`, `vision-mtp-1m-c8`, `he-fast-c32`, `he-fast-c64`.
- Throughput estimado: 172-215 tok/s de generacion en decodificacion especulativa con una sola peticion y 3.756-3.941 tok/s de prefill segun chunk de 8K o 16K.
- Compatibilidad con vLLM, llama.cpp, Ollama o TGI: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Ciru-MASTERCLASS (esta ficha) | 35B totales, 3B activos | 1M (256K por peticion en 64 GB) | 172,19-215,51 tok/s en codigo y matematicas sobre Strix Halo | Apache 2.0 | GGUF para Loom/HRX |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, 3B activos | No disponible en la informacion | No disponible; la model card usa BF16/W8 como referencia de paridad 0-ULP | Apache 2.0 (heredada) | HF original |
| v5.7 `1207` MTP-3 (`vision-mtp-1m-c8`) | Mismo base | 1M | 141,55-157,23 tok/s en codigo y matematicas; se mantiene para concurrencia `c=32` | Apache 2.0 | Incluido en el mismo repo |
| Referencia BF16/W8 | Mismo base | No disponible en la informacion | Sirve de referencia de calidad, sin cifras en la informacion | Apache 2.0 | No disponible |

## Limitaciones y advertencias

- Riesgo de alucinacion: la model card documenta un fallo concreto de la plantilla de razonamiento adaptativo de Qwen4: tras tres o mas turnos de herramienta con razonamiento vacio en el mismo ciclo, el modelo puede predecir `</think>` en el token 0 y repetir llamadas previas sin razonar. La guarda de la v6.1 mitiga este comportamiento pero solo bajo la logica descrita.
- Sesgos conocidos: no disponible; la model card no los evalua.
- Idiomas: no disponible. La model card no enumera las lenguas soportadas por el modelo base.
- Licencia: Apache 2.0, permisiva para uso comercial, pero el usuario debe cumplir ademas la licencia del modelo base Qwen4-35B-A3B, que no se detalla en la informacion proporcionada.
- Hardware: los kernels Wave32 G4 estan calibrados para AMD Strix Halo (gfx1151). En otras GPU no hay garantia de funcionalidad ni de paridad 0-ULP; no se documenta soporte CUDA.
- Memoria: el preset por defecto de 1M puede superar los 64 GB; en maquinas pequenas hay que usar `vision-dflash-1m-c8-prefill8k` o `vision-dflash-64gb`, aceptando perdidas de contexto (256K por peticion) o de prefill (1-3%).
- Preset de 64 GB: no carga el borrador MTP-3, limita el prefill a chunks de 4K y restringe el contexto por peticion a 256K; el resto de capacidades se mantiene.
- Paridad exacta solo verificada con decodificacion greedy (`temperature = 0`) en el conjunto de 6 prompts de la model card; no hay garantia de equivalencia con muestreo estocastico.
- Error de tres horas de artefacto: la fila de JSON de la tabla v6.0 esta truncada en la model card, por lo que los valores de esa carga no estan disponibles.
- Dependencia de parches: el ahorro de la cache de prefijos al final de prompts largos requiere el Loom parcheado por ciruai; con Loom 0.3.0 de serie se pierde esa parte (la cache de 16 slots si funciona en stock).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ciruai/Qwen4-35B-A3B-Ciru-MASTERCLASS
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Informe de investigacion v5.2 -> v5.7 -> v6.0 con graficas: https://rcs.ciru.ai/research/ciru-masterclass
- Recibo de benchmark v6.1 en Sozo (relativo al repo): `benchmarks/v61-cache-64gb-sozo.json`
- Imagen de portada de la version (relativa al repo): `assets/masterclass-v6.png`
