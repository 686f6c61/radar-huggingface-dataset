# AtomicChat/woodcock-drafter-qwen3-4b

## Resumen

Woodcock drafter para Qwen3-4B es un modelo borrador (*draft model*) de una sola capa disenado especificamente para decodificacion especulativa sobre Qwen/Qwen3-4B en el runtime Woodcock, desarrollado por AtomicChat (el equipo detras de la aplicacion Atomic Chat) y optimizado para Apple Silicon mediante MLX. No es un modelo de lenguaje autonomo: lee los estados ocultos internos de Qwen3-4B y predice los siguientes tokens, que el modelo objetivo verifica en una sola pasada. El resultado es exactamente el de Qwen3-4B, con identidad token a token en decodificacion greedy, pero generado entre 1,85x y 2,88x mas rapido segun el dominio.

El modelo tiene 914 millones de parametros, de los cuales 389 millones corresponden al embedding congelado de Qwen3, y se distribuye en bf16 (1,8 GB de repositorio). Su relevancia actual reside en que permite acelerar inferencia local de un modelo de 4B en hardware de consumo Apple sin alterar la salida ni requerir reentrenamiento del modelo objetivo.

La arquitectura sigue el estilo EAGLE-3, con fusion de tres capas del modelo objetivo, una capa decodificadora con la forma de Qwen3-4B y un cabezal LM truncado a 16.384 tokens (FR-Spec/VocabTrim) para abaratar cada paso de borrador. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borrador de decodificacion especulativa estilo EAGLE-3, una capa decodificadora, fusion de capas 2, 18 y 33 del objetivo con RMSNorm por capa, post-norm feedback (EAGLE-3.1) |
| Parametros totales | 914.245.376 (389M corresponden al embedding congelado de Qwen3) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (pesos publicados); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (entrenado con datos multilingues, sin lista explicita) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16), mas config.json, woodcock.json y vocab_counts.npz/.json |

## Arquitectura y entrenamiento

El borrador sigue el diseno EAGLE-3: fusiona los estados ocultos de tres capas del modelo objetivo (2, 18 y 33) aplicando RMSNorm por capa, y los pasa por una unica capa decodificadora con la misma forma que las de Qwen3-4B, con realimentacion post-norm al estilo EAGLE-3.1. El cabezal LM opera sobre el vocabulario completo, aunque en inferencia se puede restringir a los 16.384 tokens mas frecuentes generados por Qwen3-4B (FR-Spec, VocabTrim), lo que reduce el coste de cada paso de borrador sin alterar la verificacion, que siempre usa el vocabulario completo.

El entrenamiento emplea un objetivo de test en tiempo de entrenamiento con 4 pasos desenrollados, entropia cruzada con etiquetas suaves respecto a la distribucion de Qwen3-4B, pesos por paso de 0,8^k y perdida solo sobre tokens de respuesta. Los datos son 80.000 prompts (36k chat, 18k codigo, 14k matematicas, 12k multilingue) respondidos por el propio Qwen3-4B con T=0,7, top-p 0,8, top-k 20, maximo 512 tokens y plantilla de chat sin modo thinking, generando 31,2 millones de tokens de respuesta en una sola pasada. La optimizacion uso AdamW (beta 0,9/0,95), lr 1e-4, 200 pasos de calentamiento, decaimiento coseno, clip 0,5, unos 8k tokens por paso, 6.400 pasos, computo bf16 con pesos maestros fp32, sobre una H100 con backend MLX CUDA durante 1 h 55 min con pico de 55 GB.

## Capacidades

- Prediccion de tokens para decodificacion especulativa sobre Qwen3-4B: acelera la generacion sin modificar la distribucion de salida.
- Identidad de salida: en greedy la salida es token a token identica a Qwen3-4B; en muestreo reproduce su distribucion exacta.
- Aceleracion medida por dominio: matematicas 2,88x, codigo 2,33x, chat 1,85x, multilingue 1,86x.
- Longitud de cadena automatica: el runtime ajusta la longitud de borrador segun latencias medidas (media de 4,6 tokens de cadena, 3,02 tokens por ronda en el conjunto global).
- Cabezal truncado configurable: permite limitar el vocabulario del borrador a 16.384 tokens para reducir coste por paso.
- Acuerdo con el siguiente token del objetivo en datos reservados: 68,4%, 62,4%, 59,2% y 57,1% en los pasos 1 a 4.
- No soporta de forma nativa tool calling, agentes, vision ni audio: hereda unicamente lo que produzca el modelo objetivo.
- El modo thinking no estaba en los datos de entrenamiento; no se han medido aceleraciones en ese regimen.

## Casos de uso

- Aceleracion de inferencia local en Mac: desplegar Qwen3-4B con Woodcock y este borrador para obtener entre 1,85x y 2,88x mas tokens por segundo en Apple Silicon sin cambiar las respuestas.
- Generacion de codigo asistida en el editor: el dominio de codigo alcanza 2,33x (129,7 tok/s en M4 Max), lo que reduce la latencia percibida en autocompletado y generacion de funciones.
- Razonamiento matematico interactivo: con 2,88x de aceleracion (160,5 tok/s), resulta adecuado para sesiones de resolucion de problemas paso a paso donde la latencia importa.
- Chat multilingue de baja latencia: 1,86x en dominio multilingue permite conversaciones multi-turno mas fluidas en local, sin enviar datos a la nube.
- Despliegue offline y privado: al ejecutarse con Atomic Chat o Woodcock en el dispositivo, encaja en escenarios con requisitos de privacidad donde no se puede usar API externa.
- Evaluacion comparativa de tecnicas de decodificacion especulativa: sirve como referencia reproducible (datos, logs y benchmarks publicados) para investigar drafters EAGLE-3 en MLX.
- Prototipado de pipelines de generacion sobre Qwen3-4B: permite mantener el modelo objetivo y sustituir solo el borrador para medir ganancias de throughput.

## Benchmarks y rendimiento

Aceleracion medida en M4 Max (48 GB), MLX 0.32, bf16, batch 1, greedy, 256 tokens nuevos por prompt, 10 prompts por dominio, frente a `mlx-lm stream_generate`:

| Dominio | mlx-lm (tok/s) | Woodcock + drafter (tok/s) | Aceleracion | Tokens por ronda |
|---|---|---|---|---|
| Matematicas | 55,8 | 160,5 | 2,88x | 4,03 |
| Codigo | 55,6 | 129,7 | 2,33x | 3,17 |
| Chat | 55,2 | 102,3 | 1,85x | 2,45 |
| Multilingue | 56,0 | 104,3 | 1,86x | 2,41 |
| Global | 55,6 | 124,2 | 2,23x | 3,02 |

Acuerdo con el siguiente token de Qwen3-4B en datos reservados, por paso de borrador: 68,4%, 62,4%, 59,2% y 57,1%. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) porque el modelo no genera salida propia: la calidad es la de Qwen3-4B.

## Requisitos de hardware

- VRAM estimada: el borrador pesa 1,8 GB en bf16; debe sumarse al peso de Qwen3-4B en bf16 (unos 8 GB) para el total del sistema.
- Hardware objetivo: Apple Silicon con MLX; las mediciones publicadas son en un M4 Max de 48 GB.
- GPU de entrenamiento: una H100 con backend MLX CUDA, pico de 55 GB.
- Cabe en GPU de consumo Apple con memoria unificada suficiente (el ejemplo usa 48 GB, aunque el conjunto objetivo mas borrador ronda los 10 GB).
- Opciones de despliegue: runtime Woodcock (MIT) y la aplicacion Atomic Chat; no carga en `transformers`.
- Throughput de referencia: 124,2 tok/s global en M4 Max con Qwen3-4B, frente a 55,6 tok/s de mlx-lm.
- Latencia: requiere medir una vez las latencias de borrador y verificacion en la maquina (`scripts/time_draft_step.py`) para la politica de longitud de cadena automatica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Aceleracion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Woodcock drafter Qwen3-4B | 914M (389M embedding) | no disponible | 2,23x global en M4 Max | Apache-2.0 | Hugging Face, runtime Woodcock |
| Woodcock drafter Qwen3-1.7B | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face (hermano menor para Qwen3-1.7B) |
| Drafters EAGLE-3 genericos | variable | no disponible | no disponible | variable | Repositorios de investigacion |

No se dispone de datos publicados que permitan comparar directamente con otros drafters de la misma categoria en las mismas condiciones.

## Limitaciones y advertencias

- No es un modelo de lenguaje autonomo: no carga en `transformers` y solo funciona con el runtime Woodcock.
- El modo thinking (etiquetas think) no estaba en los datos de entrenamiento; no se han medido aceleraciones en ese regimen.
- En bf16, una pasada de verificacion por lotes puede resolver un empate casi exacto entre dos tokens de forma distinta a una pasada de un solo token, por lo que salidas greedy largas pueden divergir de la decodificacion bf16 simple en esos empates (identico en fp32).
- La aceleracion depende del dominio: el peor caso medido es chat con 1,85x.
- No se documentan sesgos especificos; al heredar la salida de Qwen3-4B, hereda tambien sus sesgos y riesgos de alucinacion.
- No hay lista explicita de idiomas soportados ni de contexto maximo.
- Licencia Apache-2.0 permite uso comercial; los pesos derivan de Qwen3-4B (tambien Apache-2.0) y el codigo de Woodcock es MIT; conviene revisar LICENSE y NOTICE.
- El repositorio tiene pocas descargas (64) y ningun like, por lo que la validacion comunitaria es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AtomicChat/woodcock-drafter-qwen3-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Dataset de entrenamiento y benchmarks: https://huggingface.co/datasets/AtomicChat/woodcock-training
- Hermano menor (Qwen3-1.7B): https://huggingface.co/AtomicChat/woodcock-drafter-qwen3-1.7b
- Runtime Woodcock: https://github.com/AtomicBot-ai/woodcock
- Aplicacion Atomic Chat: https://atomic.chat/
- Repositorio Atomic Chat en GitHub: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- X (Twitter): https://x.com/atomic_chat_hq
