# freakyskittle/CYBER-FROST-3.8-110B-Latent-GGUF-pass2-private

## Resumen

CYBER-FROST-3.8-110B-Latent GGUF es una compilacion en formato GGUF del modelo de texto freakyskittle/CYBER-FROST-3.8-110B-Latent-BF16, a su vez una compresion de tipo latent-MoE agrupada del modelo Blackfrost-AI/CYBER-FROST-3.8-BF16. Lo publica el usuario freakyskittle en Hugging Face y su interes tecnico principal no esta en el modelo en si, sino en el formato de cuantizacion: introduce IQ2_VQ, un tipo GGML personalizado (id 70) que empaqueta 128 pesos en 38 bytes (2,375 bits por peso) codificado directamente desde los expertos en BF16 sin matriz de importancia.

El modelo cuenta con 106.479.616.896 parametros totales segun los safetensors del modelo base, una ventana de contexto declarada en los ejemplos de ejecucion de 4096 tokens y una arquitectura MoE con compuertas latentes agrupadas (8 grupos, longitud latente 1024). Esta pensado para ejecucion en hardware modesto mediante streaming desde disco: los expertos enrutados se mantienen en CPU o mapeados en memoria mientras las capas densas se aceleran en GPU o iGPU.

Es relevante ahora porque demuestra una via para servir modelos de mas de 100.000 millones de parametros en equipos con 24 GiB de RAM, a costa de una perdida de calidad medible (perplejidad de 8,867 frente a 8,064 en Q4_K_M sobre la misma muestra) y de una fiabilidad muy limitada en razonamiento y aritmetica. No es un modelo de produccion generalista, sino una pieza de investigacion sobre compresion extrema de MoE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con compuertas latentes agrupadas (latent-MoE, convencion Edge0 / qwen4exp) |
| Parametros totales | 106.479.616.896 (106,5 B) |
| Parametros activos | no disponible |
| Longitud de contexto | 4096 tokens en los ejemplos de ejecucion (maximo nativo no disponible) |
| Tipos de cuantizacion | Q4_K_M (63,4 GB) e IQ2_VQ personalizado (48,5 GB, 2,375 bpw); mezcla Q4_K / Q5_0 / Q8_0 / Q4_0 en el build Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 (heredada; campo `license: other` en la model card) |
| Formato de pesos | GGUF (dos ficheros); modelo base en BF16 safetensors |

## Arquitectura y entrenamiento

La arquitectura es un MoE con compuertas latentes agrupadas: cada capa expone tensores `ffn_latent_d.weight`, `ffn_latent_u.weight` y `ffn_latent_labels.weight` (F32 `[1, 512]`), con metadatos `qwen4exp.expert_latent_length = 1024` y `qwen4exp.expert_latent_group_count = 8`. Los expertos enrutados se comprimen mediante un ajuste latente (latent fit) cuyo error relativo MSE medio por capa del output enrutado es aproximadamente 0,30, segun la model card del BF16. Esta compilacion GGUF omite la torre de vision y la cabeza MTP presentes en el modelo original; es, por tanto, estrictamente texto.

No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La innovacion destacable es el tipo GGML IQ2_VQ (id 70), que reduce los expertos enrutados a 2,375 bits por peso codificados directamente desde BF16 sin matriz de importancia; todos los tensores no-experto del fichero IQ2 son byte-identicos al build Q4_K_M (verificado por el autor), de modo que ambos ficheros solo difieren en la precision de los expertos enrutados.

## Capacidades

- Generacion de texto conversacional multi-turno (tag `conversational`), con plantilla de chat propia aplicable mediante `--jinja`.
- Respuestas correctas a prompts factuales y explicativos cortos en ambos builds, segun el smoke test del autor.
- Razonamiento aritmetico y temporal: no fiable. El modelo falla 17 x 23 y sumas de horas, y con decodificacion greedy entra en bucles de repeticion.
- Tool calling / function calling: no evaluado.
- Uso como agente y razonamiento multi-paso: no evaluado y desaconsejado por los fallos de razonamiento observados.
- Capacidades multilingues: no disponibles.
- Vision: no incluida en esta compilacion (torre de vision omitida).
- Modo thinking: la plantilla de chat lo activa por defecto (etiquetas think), pero no hay evaluacion de su calidad.

## Casos de uso

- Investigacion sobre cuantizacion extrema de MoE: comparar IQ2_VQ frente a Q4_K_M sobre el mismo modelo para medir el coste real en perplejidad (8,867 frente a 8,064 en Wikitext-2) y en tamano de fichero (48,5 frente a 63,4 GB).
- Pruebas de streaming de modelos de mas de 100 B en equipos con 24 GiB de RAM: el modelo esta disenado para mapear expertos desde NVMe y mantener las capas densas en iGPU, lo que permite validar pipelines de inferencia con modelos mayores que la memoria disponible.
- Desarrollo y validacion de runtimes alternativos: sirve como caso de prueba para llama.cpp-bigmoe y oxidize-c, y para verificar la compatibilidad del tipo GGML id 70.
- Generacion de texto corto y explicativo en entornos con recursos muy limitados: respuestas factuales breves funcionan en ambos builds, con throughput de 7,6-7,7 tok/s de decodificacion en el fork con Vulkan y expertos en CPU.
- Benchmarking de perplejidad con decodificacion forzada por profesor: util para construir tablas comparativas de cuantizaciones sobre un modelo con error latente conocido.
- Demostraciones de inferencia local en portatiles con iGPU Radeon 680M o similar: el autor documenta ejecucion estable con 8 hilos y 23,8 GiB de RAM, lo que permite montar demos sin GPU dedicada.
- No recomendado para atencion al cliente, generacion de codigo en produccion, calculo aritmetico ni tareas de agentes, dado que el propio autor documenta fallos sistematicos en razonamiento y aritmetica.

## Benchmarks y rendimiento

Perplejidad con decodificacion forzada por profesor sobre 256 tokens fijos del test de Wikitext-2 (muestra de sanidad, no benchmark):

| Build | oxidize-c | fork |
|---|---:|---:|
| Q4_K_M | 8,064 | 8,222 |
| IQ2_VQ-experts | 8,867 | 8,913 |

Velocidad en AMD Ryzen 7 PRO 6850H (8C/16T, Radeon 680M, 23,8 GiB RAM, modelos mayores que RAM y streaming desde NVMe), `llama-batched-bench -npp 256 -ntg 32 -npl 1 -t 8 -ngl 99 -ot exps=CPU`:

| Modelo | Prefill tok/s | Decodificacion tok/s |
|---|---:|---:|
| CYBER-FROST-110B-Latent IQ2_VQ | 88-90 | 7,6-7,7 |
| Edge0-120B IQ2_VQ (referencia) | 75 | 7,2 |

Solo CPU, 32 tokens de prefill y 32 de decodificacion, 8 hilos:

| Modelo | Runtime | Prefill tok/s | Decodificacion tok/s |
|---|---|---:|---:|
| IQ2_VQ | fork (CPU) | ~10,4 | ~5,7 |
| IQ2_VQ | oxidize-c | ~7,8 | ~4,05 |
| Q4_K_M | oxidize-c | ~5 (16 hilos: ~8,5) | ~3,6 (16 hilos: ~3,8) |

Smoke test de razonamiento con la plantilla oficial (`--jinja`):

| Prompt | Q4_K_M, muestreo recomendado | IQ2_VQ, muestreo recomendado | Ambos, greedy |
|---|---|---|---|
| 17 x 23 (correcto: 391) | 237 (incorrecto) | 204 (incorrecto) | bucle de repeticion |
| 15:40 + 2 h 35 min (correcto: 18:15) | 18:35 (incorrecto) | bucle de repeticion | bucle de repeticion |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: Q4_K_M ocupa 63,4 GB en disco e IQ2_VQ 48,5 GB; ambos superan la memoria de la mayoria de equipos de consumo y requieren streaming desde NVMe o mmap de expertos.
- Configuracion de referencia del autor: 23,8 GiB de RAM, iGPU Radeon 680M para capas densas y expertos enrutados en CPU (`-ngl 99 -ot exps=CPU`), con `GGML_VK_DISABLE_ASYNC=1` y `GGML_VK_UMA_STREAM_READ=1`.
- GPU dedicadas: no hay datos publicados sobre A100, H100 o RTX 4090; el diseno prioriza ejecucion hibrida CPU/iGPU sobre GPU de gran VRAM.
- GPU de consumo: cabe parcialmente en tarjetas de 24 GB (RTX 4090) solo si se descargan los expertos a RAM o disco; no cabe completo en ninguna consumer GPU.
- Despliegue: llama.cpp-bigmoe (fork con soporte de latent MoE e IQ2_VQ, Vulkan o CPU) y oxidize-c de Zapdev-labs/oxidize (PR #84, CPU). llama.cpp estandar no puede cargar estos ficheros.
- Latencia y throughput: 88-90 tok/s de prefill y 7,6-7,7 tok/s de decodificacion en la configuracion hibrida; ~10,4 / ~5,7 tok/s en CPU con el fork y ~7,8 / ~4,05 tok/s con oxidize-c.
- Contexto practico: los ejemplos usan 4096 tokens en el fork y 2048 en oxidize-c.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Perplejidad (muestra) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| CYBER-FROST-3.8-110B-Latent IQ2_VQ | 106,5 B | 4096 (ejemplo) | IQ2_VQ 2,375 bpw, 48,5 GB | 8,867 | Qwen Community 1.0 | GGUF en HF, runtimes fork/oxidize-c |
| CYBER-FROST-3.8-110B-Latent Q4_K_M | 106,5 B | 4096 (ejemplo) | Q4_K_M, 63,4 GB | 8,064 | Qwen Community 1.0 | GGUF en HF, runtimes fork/oxidize-c |
| Edge0-120B IQ2_VQ | no disponible | no disponible | IQ2_VQ | no disponible | no disponible | Referencia citada por el autor; 75 tok/s prefill y 7,2 tok/s decode en el mismo equipo |

No hay datos de benchmarks estandar ni de modelos comparables adicionales en la informacion disponible.

## Limitaciones y advertencias

- Razonamiento y aritmetica no fiables: fallos documentados en multiplicaciones y sumas de tiempo, con bucles de repeticion en decodificacion greedy. El autor atribuye la causa al ajuste latente (MSE relativo ~0,30) y no al runtime.
- IQ2_VQ anade aproximadamente un 10% de perplejidad sobre Q4_K_M en la muestra de Wikitext-2, a cambio de un 23% menos de tamano y streaming mas rapido.
- Sin evaluacion de contexto largo, tool use ni tareas de seguridad; no hay datos sobre sesgos, alucinacion o comportamiento multilingue.
- La torre de vision y la cabeza MTP estan omitidas: no hay capacidades multimodales ni de prediccion multi-token.
- llama.cpp estandar no carga los ficheros; requiere el fork llama.cpp-bigmoe o oxidize-c, lo que limita el ecosistema de despliegue (sin vLLM, TGI, Ollama ni servidores estandar).
- Licencia Qwen Community License 1.0 heredada: revisar el texto en el repositorio BF16 antes de cualquier uso comercial; el campo de la model card declara `license: other`.
- Repositorio marcado como `private` en el identificador y con 0 likes; verificar disponibilidad y estabilidad antes de depender de el.
- El modelo base es una compresion de Blackfrost-AI/CYBER-FROST-3.8-BF16; los defectos de razonamiento pueden provenir de la cadena de compresion y no solo de la cuantizacion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/freakyskittle/CYBER-FROST-3.8-110B-Latent-GGUF-pass2-private
- Modelo base BF16: https://huggingface.co/freakyskittle/CYBER-FROST-3.8-110B-Latent-BF16
- Texto de licencia: https://huggingface.co/freakyskittle/CYBER-FROST-3.8-110B-Latent-BF16/blob/main/LICENSE
- Runtime oxidize-c (PR #84): https://github.com/Zapdev-labs/oxidize
- Modelo de origen citado: Blackfrost-AI/CYBER-FROST-3.8-BF16 (sin URL directa en la informacion disponible)
