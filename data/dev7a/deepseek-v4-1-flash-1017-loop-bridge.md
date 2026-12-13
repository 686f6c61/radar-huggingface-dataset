# dev7a/DeepSeek-V4.1-Flash-1017-Loop-Bridge

## Resumen

DeepSeek-V4.1-Flash-1017 Loop Bridge (identificador interno `hadal-dsv41-bridge-v1`) es un adaptador de profundidad recurrente (recurrent-depth) publicado por el usuario dev7a sobre el modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1017`. No es un modelo completo, sino un conjunto de 40 tensores FP32 (39,1 MiB, 10,24 M de parametros) que se inyectan entre pasadas de inferencia para que el modelo base pueda ejecutarse en modo "looped" (T=2 o T=3), reutilizando el estado de una pasada anterior como contexto latente de la siguiente. La innovacion clave es que no modifica ninguna capa del modelo base: las 40 capas congeladas y el drafter especulativo `mtp.0` quedan intactos, de modo que la inferencia a una sola pasada (T=1) es byte-identica al modelo original.

El adaptador esta disenado para ejecutarse de forma nativa dentro de Hadal, un motor de inferencia para Apple Silicon (Metal) que aun no se ha publicado publicamente, aunque el autor documenta el formato y proporciona un modulo de referencia en PyTorch para portarlo a vLLM, SGLang, MLX o llama.cpp. La relevancia actual reside en que demuestra una via de mejora de razonamiento y generacion de codigo sin reentrenar el modelo base: en LiveCodeBench v6 el modo looped alcanza 51/53 frente a 48/53 del modo estandar, con reduccion del 8-15 % en tokens generados.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, un tamano de 0,0 GB (los pesos se distribuyen como ficheros de 39,1 MiB) y licencia MIT para el adaptador, mientras que el uso del modelo base sigue sujeto a la licencia de DeepSeek-V4.1-Flash-1017.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de profundidad recurrente (looped transformer) sobre transformer DeepSeek-V4.1-Flash; 5 puentes cross-pass con signo, `rank=64`, `passes=3`, FP32 |
| Parametros totales | 10,24 M (adaptador); el modelo base no se especifica en la informacion disponible |
| Parametros activos | no disponible (el modelo base es presumiblemente MoE, pero no se confirma) |
| Longitud de contexto | no disponible para el adaptador; las evaluaciones se ejecutan con `lcb53 @ 64k` y `100k` cap en el motor Hadal |
| Tipos de cuantizacion | El adaptador se distribuye en FP32; el modelo base se evalua en MXFP4/FP8/BF16/F32 |
| Idiomas soportados | no disponible |
| Licencia | MIT (adaptador); el modelo base se rige por la licencia de DeepSeek-V4.1-Flash-1017 |
| Formato de pesos | `bridge.json` (manifiesto + SHA-256) y `bridges.safetensors` (39,1 MiB) |

## Arquitectura y entrenamiento

El adaptador implementa un esquema de profundidad recurrente sobre las capas `L0..L39` del modelo base. Concretamente, define cinco puentes cross-pass con signo y sin ataduras (untied): un puente de reentrada antes de `L24` que mezcla el estado de salida de `L35` de la pasada anterior con el ancla de preludio de `L23`, y cuatro puentes intermedios tras `L26`, `L29`, `L32` y `L35` que integran el estado post-puente de la pasada previa en la pasada actual. Todos los puentes usan `rank=64` y se almacenan en FP32, con `passes=3` como parametro de configuracion. No hay LoRAs dentro de las capas ni cambios en `mtp.0`, por lo que el modo T=1 es byte-identico al modelo base y los modos `Standard`, `Fast` y `Looped` (T=2) pueden coexistir sobre una misma instancia cargada con caches de prompt aisladas.

El entrenamiento consistio en 320 pasos de SFT sobre un corpus 100 % on-policy y 100 % con licencias permisivas (MIT, Apache-2.0, CC-BY-4.0, CC0), compuesto por 956 stems concisos: 746 con spiral-gated `<=14k` supervisados y 210 de retencion direct-only. Se aplico KL forward solo en la cola (`tail=128`), `anchor_dropout=0.0` y muestreo de profundidad 50/50 entre T=2 y T=3. La arquitectura se atribuye a Jason Titus (looping recurrente sobre el core `L24..35` con readout DSpark congelado en `L38..39` y puentes cross-pass sin LoRA) y a Jordi Posthumus (ablaciones de inferencia looped por capa, filtrado spiral-gated de trazas concisas, retencion direct-only, anclaje KL de cola y compuertas de flujo por canal con signo).

## Capacidades

- Generacion de texto y razonamiento multi-paso: el modo looped (T=2) reutiliza estados intermedios para mejorar tareas de razonamiento matematico y logico.
- Generacion de codigo: evaluado en LiveCodeBench v6 con `effort=high`, con mejora de 48/53 a 51/53 en la métrica regraded.
- Razonamiento matematico: 45/50 en el suite `hard` y 24/25 en AIME dentro del suite `core`.
- Tool calling y agentes: `tool-eval-bench` con 69 escenarios alcanza 91-93 puntos; `llmprobe --full` agentic alcanza 74/88 (84,1 %).
- Decodificacion especulativa: mantiene el drafter `mtp.0` del modelo base sin modificaciones, con `89,1 tok/s` (`2,56×` spec) en M5 Ultra.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modos de ejecucion concurrentes: `Standard` (T=1), `Fast` y `Looped` (T=2) sobre el mismo modelo cargado, con caches de prompt aisladas.
- Portabilidad: modulo de referencia en PyTorch (`reference_loop_bridge.py`) con self-tests y exportacion determinista de vectores de paridad (`--dump-vectors`).

## Casos de uso

- Generacion de codigo en produccion: el modo looped mejora la tasa de acierto en LiveCodeBench v6 (51/53 frente a 48/53) y reduce un 8,1 % los tokens medios generados, lo que abarata la inferencia en pipelines de CI/CD que evaluan parches o generan tests.
- Razonamiento matematico asistido: con 24/25 en AIME dentro del suite `core`, el adaptador es adecuado para tutoria o verificacion de demostraciones donde se requiere precision y no solo fluidez.
- Agentes autonomos multi-paso: el rendimiento agentic de 74/88 (84,1 %) y los 91-93 puntos en `tool-eval-bench` lo hacen util para orquestacion de herramientas en entornos controlados.
- Servicio de inferencia con multiples niveles de calidad: al coexistir `Standard`, `Fast` y `Looped` sobre un unico modelo cargado, se puede enrutar por defecto a `Fast` y escalar a `Looped` cuando la tarea lo requiera, sin duplicar memoria.
- Investigacion en profundidad recurrente: el adaptador sirve como banco de pruebas reproducible para estudiar el efecto del looping en modelos grandes, con vectores de paridad exportables para validar portes a otros motores.
- Despliegue en Apple Silicon: disenado para Metal y Hadal, con 89,1 tok/s en M5 Ultra y 4.467 tok/s de prefill, adecuado para prototipado local en estaciones Mac Studio.
- Porte a motores existentes: el formato de 40 tensores y la documentacion en `PORTING.md` permiten integrarlo en vLLM, SGLang, MLX o llama.cpp para experimentacion en GPU convencionales.

## Benchmarks y rendimiento

Resultados publicados por el autor (LiveCodeBench v6, `lcb53 @ 64k`, `effort=high`, `seed=42`):

| Setting y hardware | Arm | lcb53 regraded | lcb53 raw | hard20 | all33 | Cap hits | Mean tok | Median tok | p90 tok |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `temp=1.0, top_p=1.0` (M3 Ultra, c=12) | Standard (T=1) | 48/53 (90,6 %) | 47/53 | 18/20 | 30/33 | 3 | 19.639 | 16.119 | 38.809 |
| `temp=1.0, top_p=1.0` (M3 Ultra, c=12) | Looped (T=2) | 51/53 (96,2 %) | 48/53 | 18/20 | 33/33 | 1 | 18.056 (−8,1 %) | 14.191 (−12,0 %) | 38.248 (−1,4 %) |
| `temp=0.0` (M5 Ultra, c=8) | Standard (T=1) | 46/53 (86,8 %) | 44/53 | 16/20 | 30/33 | 3 | 20.718 | 19.124 | 54.456 |
| `temp=0.0` (M5 Ultra, c=8) | Looped (T=2) | 46/53 (86,8 %) | 44/53 | 16/20 | 30/33 | 2 | 17.600 (−15,0 %) | 14.330 (−25,1 %) | 38.097 (−30,0 %) |

A `temp=1.0, top_p=1.0` la comparacion por pares es +3 / −0 (sin regresiones). Otras suites (Mac Studio M5 Ultra 512 GB):

| Suite | Standard (T=1) | Looped (T=2) |
|---|---|---|
| `llmprobe@0.6.17` quick conformance | 100 % (89/89) | 100 % (89/89) |
| `llmprobe@0.6.17` default | — | 100 % Cap (36/36), 8/8 Agentic, 100 % Fidelity (36/36), 89,1 tok/s (2,56× spec), 4.467 tok/s prefill, 46,5× cache |
| `llmprobe --full --no-bench` agentic (88 tareas) | 71-73/88 | 74/88 (84,1 %), 62.361 tok out |
| `llmprobe --eval-suite hard` (50 q) | 44/50 raw (45/50 math), 543k tok | 43/50 raw (45/50 math), 460k tok (−15,3 %) |
| `llmprobe --eval-suite core` (92 q @ 16k) | 76-82/92 (21-22/25 AIME, 6-11 caps) | 82/92 (24/25 AIME, 6 caps), 307k tok |
| `tool-eval-bench` (69 escenarios) | 91-92 | 91-93 |
| Solo Metal decode (c=1, greedy, thinking=off) | 88,9 tok/s | 74,7 tok/s (84,0 % de Standard) |

## Requisitos de hardware

- VRAM adicional del adaptador: 39,1 MiB en FP32; el coste dominante es el modelo base, cuyas necesidades no se detallan en la informacion disponible.
- GPU recomendadas: el autor reporta ejecuciones en Apple Silicon M3 Ultra y M5 Ultra con Metal; no se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: el adaptador en si cabe en cualquier GPU, pero el modelo base condiciona el requisito real; no disponible.
- Opciones de despliegue: Hadal (nativo, no publicado), y portes documentados a PyTorch, vLLM, SGLang, MLX y llama.cpp/ggml mediante `PORTING.md` y `reference_loop_bridge.py`.
- Latencia y throughput: 89,1 tok/s de decodificacion con spec en M5 Ultra, 4.467 tok/s de prefill y 46,5× de cache; en modo solo Metal greedy baja a 74,7 tok/s (84,0 % de Standard).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017 Loop Bridge | 10,24 M (adaptador) | no disponible | Loop recurrente cross-pass sobre modelo base congelado | MIT (adaptador) | Hugging Face, 0 descargas |
| DeepSeek-V4.1-Flash-1017 (base) | no disponible | no disponible | Transformer estandar con drafter `mtp.0` | Licencia DeepSeek | Hugging Face |
| Alternativas de adaptadores de razonamiento (tipo LoRA/DPO) | variable | variable | Ajuste fino supervisado o preferencias | variable | no disponible |

No se dispone de datos publicos de otros adaptadores de profundidad recurrente comparables en la informacion proporcionada; la comparativa se limita al modelo base y a la categoria generica de adaptadores.

## Limitaciones y advertencias

- Dependencia de Hadal: el flujo nativo (`hadal download --loop-bridge`, `hadal config set loop_bridge local`) requiere un motor que aun no se ha publicado; fuera de Hadal hay que portar el formato manualmente.
- Modelo base no incluido: el adaptador no funciona por si solo; el rendimiento y los requisitos reales dependen de DeepSeek-V4.1-Flash-1017 y de su licencia, mas restrictiva que la MIT del adaptador.
- Sin datos de sesgo ni de alucinacion: la model card no reporta evaluaciones de sesgo, toxicidad ni tasas de alucinacion.
- Idiomas no declarados: no se especifica cobertura multilingue del adaptador ni del modelo base en la informacion disponible.
- Contexto no declarado: aunque las evaluaciones usan ventanas de 64k y 100k, no se documenta la longitud de contexto oficial del adaptador.
- Coste en decodificacion: en modo solo Metal greedy el throughput cae al 84,0 % del estandar (74,7 frente a 88,9 tok/s), por lo que el modo looped no siempre es mas rapido.
- Reproducibilidad limitada: los benchmarks se midieron con `hadal serve`, no disponible publicamente; los resultados pueden no replicarse en otros motores.
- Madurez: 0 descargas y 0 likes, creado en diciembre de 2026; sin validacion independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/dev7a/DeepSeek-V4.1-Flash-1017-Loop-Bridge
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Licencia del modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017/blob/main/LICENSE
- Documentacion de porte (`PORTING.md`): https://huggingface.co/dev7a/DeepSeek-V4.1-Flash-1017-Loop-Bridge/blob/main/PORTING.md
- Modulo de referencia (`reference_loop_bridge.py`): https://huggingface.co/dev7a/DeepSeek-V4.1-Flash-1017-Loop-Bridge/blob/main/reference_loop_bridge.py
- Licencia del adaptador: https://huggingface.co/dev7a/DeepSeek-V4.1-Flash-1017-Loop-Bridge/blob/main/LICENSE
