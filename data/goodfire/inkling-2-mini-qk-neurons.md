# Goodfire/Inkling-2-Mini-QK-Neurons

## Resumen

Inkling-2-Mini-QK-Neurons es una variante interpretable de `thinkingmachines/Inkling-2-Mini` publicada por Goodfire, en la que las proyecciones lineales de query (Q) y key (K) de las 24 capas fisicas del modelo se sustituyen por neuronas de atencion ReLU dispersas obtenidas mediante Split-Sign ICA (2x por cabeza). El resto de pesos (embeddings, proyecciones V/O, convoluciones de clave, sesgos posicionales, sinks de atencion, normas y los 128 expertos MoE por capa) permanece congelado y sin modificar.

El objetivo no es mejorar el rendimiento, sino exponer la atencion como una suma sobre pares de neuronas Q/K activas, lo que permite analizar mecanicistamente que cabezas y neuronas participan en cada calculo. El modelo conserva la arquitectura de bucle de 3 pasadas de Inkling (48 llamadas logicas sobre 24 capas fisicas) y mantiene un comportamiento casi identico al original: KL de fidelidad entre 0.04 y 0.10 y resultados identicos en la mayoria de pruebas de contexto largo.

Es relevante ahora porque demuestra que se puede instrumentar un modelo MoE de 26.000 millones de parametros con un sobrecoste de parametros inferior al 1% y sin penalizacion en la cache KV, abriendo la puerta a auditoria y depuracion de atencion en modelos de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucle de 3 pasadas (inkling2_loop), MoE, atencion con neuronas Q/K ReLU dispersas |
| Parametros totales | 26.0B (texto, modelo base); Q+K ampliados de 226.5M a 478.3M (+251.9M) |
| Parametros activos | 2.18B no-embedding (modelo base); +11.5% por las neuronas Q/K |
| Longitud de contexto | Hasta 32k evaluado (pos_offset hasta 28.672 en entrenamiento) |
| Tipos de cuantizacion | 8-bit (modelopt) en el repo; bfloat16 en `qk_neurons.safetensors` |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (shards base + `qk_neurons.safetensors`, 956.7 MB) |

## Arquitectura y entrenamiento

El modelo parte de Inkling-2-Mini: 24 capas fisicas con un bucle intermedio de 3 pasadas que genera 48 llamadas logicas, 128 expertos MoE por capa, 24 cabezas de query y 8 de key (GQA 3:1, `head_dim = 128`), convolucion de clave corta (`sconv`, kernel 4), `ScaledL2Clip`/`LogScale`, sesgo posicional relativo y sinks de atencion aprendidos. Goodfire sustituye `q_proj.linear` y `k_proj.linear` en cada capa fisica por `QKNeuronProjection`: 256 neuronas ReLU por cabeza (6.144 neuronas Q y 2.048 K por capa; 196.608 fisicas / 393.216 logicas en total). La salida se proyecta de vuelta a los 128 dimensiones originales antes de la cache, por lo que el coste en KV-cache y en puntuaciones de atencion es del 0%.

El entrenamiento tiene dos fases. La inicializacion usa copias positivas y negativas de direcciones FastICA blanqueadas (2 x 128 = 256 neuronas ReLU por cabeza). La fase 1 es local, con 100M de tokens por capa en las 24 capas fisicas (`rate_cap = 0.07`, agrupando visitas en las 3 pasadas de L6..L17). La fase 2 es destilacion extremo a extremo con el backbone congelado sobre 2.4B de tokens (1.0B base, 400M de contexto largo de 4k con `pos_offset <= 28.672` y 1.0B de continuacion nativa amplia, incluidos 464M de trazas on-policy de Inkling-2-Mini decontaminadas), con penalizacion de tasa de disparo por lotes globales mediante straight-through y actualizaciones `NorMuonH` por cabeza. La dispersion resultante es alta: 98.8% de neuronas Q y 100.0% de K vivas, con tasa media de disparo del 4.64% (Q) y 5.68% (K), es decir, unas 12 neuronas Q y 14-15 K activas de 256 por cabeza y token; el 2.9-3.4% de las neuronas concentra el 90% de la masa L1 escrita.

## Capacidades

- Generacion de texto conversacional con plantilla de chat y parametro `reasoning_effort` (etiquetas think).
- Razonamiento aritmetico y matematico (GSM8K, MATH-500) y resolucion de problemas multi-paso.
- Recuperacion en contexto largo: passkey y tareas RULER (MK-NIAH, MV-NIAH, VT-4hop) hasta 32k tokens.
- Interpretabilidad mecanicista: activaciones Q/K por neurona accesibles mediante hooks (`q_proj.linear.relu`), con 3 tensores por pasada en las capas en bucle L6..L17.
- Descomposicion exacta de cada producto escalar de atencion en sumas sobre pares (neurona Q, neurona K) activos.
- Integracion con vLLM mediante el paquete `inkling_tga2x_vllm` y con Transformers (`AutoModelForCausalLM`, requiere soporte de `inkling2_loop`).
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Auditoria de atencion en produccion: los hooks sobre `q_proj.linear.relu` y `k_proj.linear.relu` permiten registrar que neuronas Q/K disparan en cada token y reconstruir que pares contribuyen a cada puntuacion de atencion, util para depurar comportamientos anomalos en modelos desplegados.
- Investigacion en interpretabilidad mecanicista: la descomposicion `q · k = sum_{a,b} z^Q_a z^K_b <d^Q_a, d^K_b>` facilita identificar circuitos de atencion y neuronas asociadas a tareas concretas (recuperacion de passkey, copia, seguimiento de entidades).
- Deteccion de circuitos de contexto largo: con resultados identicos al original en passkey y RULER hasta 32k, se puede estudiar que neuronas Q/K sostienen la recuperacion a larga distancia sin perder fidelidad.
- Destilacion y compresion guiada por interpretabilidad: al conocer que el 2.9-3.4% de las neuronas concentra el 90% de la masa L1, se pueden priorizar podas o cuantizaciones sobre neuronas poco activas.
- Generacion de codigo y matematicas en pipelines internos: el modelo mantiene GSM8K en 95.00% y MATH-500 en 92% (a 4k), suficiente para asistentes de calculo y verificacion en entornos de desarrollo.
- Analisis de trazas de razonamiento (on-policy CoT): la KL de 0.1043 en HoldoutTrace indica que el modelo reproduce razonamientos del original, lo que permite estudiar que neuronas se activan durante cadenas de pensamiento.
- Despliegue en servidores con vLLM: el sobrecoste de parametros es inferior al 1% y la cache KV no crece, por lo que puede sustituir al modelo base en infraestructura existente con `tensor_parallel_size=1`.

## Benchmarks y rendimiento

| Categoria | Benchmark | Original | QK-Neurons | Delta |
|---|---|---:|---:|---:|
| Fidelidad (KL) | Base KL (512 / 1k / 4k) | 0 | 0.0536 / 0.0394 / 0.0620 | — |
| Fidelidad (KL) | Long-Ctx KL (8k / 16k / 32k) | 0 | 0.0739 / 0.0514 / 0.0702 | — |
| Fidelidad (KL) | HoldoutTrace KL (on-policy CoT) | 0 | 0.1043 | — |
| Contexto largo | Passkey (4k / 8k / 16k / 32k) | 100% | 100 / 100 / 100 / 100% | 0.0 |
| Contexto largo | RULER MK-NIAH (8k / 16k / 32k) | 100 / 100 / 100% | 100 / 100 / 100% | 0.0 |
| Contexto largo | RULER MV-NIAH (8k / 16k / 32k) | 100 / 100 / 100% | 100 / 100 / 100% | 0.0 |
| Contexto largo | RULER VT-4hop (8k / 16k / 32k) | 100 / 100 / 100% | 100 / 100 / 100% | 0.0 |
| Contexto largo | RULER CWE Direct (8k / 16k / 32k) | 100 / 100 / 100% | 85.4 / 89.6 / 81.2% (media 85.4%) | -14.6 |
| Matematicas | GSM8K @ 16k | 95.38% | 95.00% | -0.38 |
| Matematicas | MATH-500 @ 4k / 16k | 95.20% / 97.60% | 92% (dato truncado en la model card) | no disponible |

## Requisitos de hardware

- VRAM estimada: el repo ocupa 21.1 GB en safetensors; en bfloat16 el modelo completo (26.0B de parametros de texto) requiere aproximadamente 52 GB de pesos mas cache KV, por lo que no cabe en GPUs de consumo de 24 GB sin cuantizacion. La variante 8-bit (modelopt) reduce los pesos a unos 26 GB, aun por encima de una RTX 4090.
- GPU recomendadas: A100 80 GB o H100 80 GB para bfloat16; en 8-bit, A100 40 GB o L40S 48 GB con margen limitado para contexto largo.
- Consumer GPU: no cabe en RTX 4090 (24 GB) en bfloat16 ni en 8-bit; solo seria viable con cuantizaciones de 4 bits no publicadas en el repo.
- Despliegue: Transformers con `trust_remote_code=True` y soporte de `inkling2_loop`; vLLM mediante `inkling_tga2x_vllm.install(...)` antes de construir `LLM`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El sobrecoste de computo lineal por token es del +11.5% sobre los parametros activos no-embedding, repartido en las 48 llamadas en bucle; la cache KV no aumenta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Goodfire/Inkling-2-Mini-QK-Neurons | 26.0B totales / 2.18B activos (+11.5%) | 32k | apache-2.0 | Neuronas Q/K ReLU dispersas; interpretabilidad |
| thinkingmachines/Inkling-2-Mini | 26.0B totales / 2.18B activos | 32k | apache-2.0 (segun el modelo derivado) | Modelo base original, sin neuronas Q/K |
| Alternativas de interpretabilidad (p. ej. transcoders o SAE sobre MoE) | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion |

La comparativa directa mas solida es con el propio modelo base: mismo tamano, mismo contexto y misma licencia, con una perdida de fidelidad KL de 0.04-0.10 y una caida de 14.6 puntos en RULER CWE Direct, a cambio de activaciones Q/K explicitas y dispersas.

## Limitaciones y advertencias

- La fidelidad no es exacta: KL de hasta 0.1043 en trazas de razonamiento on-policy y de 0.0702 en contexto de 32k; no es una copia bit a bit del original.
- Caida notable en RULER CWE Direct (85.4% de media frente a 100%), lo que sugiere peor desempeno en tareas de razonamiento sobre palabras clave en contexto largo.
- MATH-500 baja de 95.20% a 92% a 4k; el dato a 16k esta truncado en la model card y no se puede verificar.
- Requiere una version de `transformers` con soporte de `inkling2_loop` y `trust_remote_code=True`, lo que anade dependencia de codigo remoto en produccion.
- El despliegue en vLLM depende del paquete externo `inkling_tga2x_vllm`, no incluido en el repo.
- No se declaran idiomas soportados ni capacidades de tool calling en la informacion disponible.
- El modelo esta pensado para investigacion en interpretabilidad; su uso como sustituto directo del base en produccion debe validarse tarea por tarea.
- La licencia apache-2.0 permite uso comercial, pero el modelo base y el codigo remoto deben revisarse por separado.
- Riesgo de alucinacion y sesgos: no disponibles en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/Goodfire/Inkling-2-Mini-QK-Neurons
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada.
