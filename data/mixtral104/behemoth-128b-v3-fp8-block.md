# Mixtral104/Behemoth-128B-v3-FP8-BLOCK

## Resumen

Behemoth-128B-v3-FP8-BLOCK es una cuantizacion en FP8 del modelo TheDrummer/Behemoth-128B-v3, un ajuste fino orientado a roleplay sobre mistralai/Mistral-Medium-3.5-128B. Lo publica el usuario Mixtral104 en Hugging Face y su proposito es reducir el peso del modelo original en BF16 (250 GB) a aproximadamente 128 GB, manteniendo la calidad de generacion dentro de los margenes esperados para FP8 E4M3. Con 125.025.988.608 parametros reales (segun los safetensors), es un modelo denso de gran tamano pensado para despliegues en hardware de datacenter.

La relevancia de esta version es practica: permite servir un modelo de 128B en una sola GPU Blackwell (B200 o B300) con vLLM, algo inviable con los pesos en BF16. La cuantizacion se ha realizado con llm-compressor y el formato compressed-tensors, con escalas de bloque de 128x128 en pesos y cuantizacion dinamica de activaciones en grupos de 128. El contexto maximo configurable es de 262.144 tokens, aunque en una B200 solo caben aproximadamente 110.000 tokens de contexto real por limitaciones de memoria para el KV-cache.

El modelo hereda la licencia Modified MIT del modelo base de Mistral AI, lo que impone restricciones comerciales a empresas con mas de 20 millones de dolares de ingresos mensuales globales. Es un modelo especializado en roleplay y conversacion creativa, no un modelo de proposito general, y su ecosistema de herramientas (function calling, agentes) no esta documentado en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Mistral-Medium-3.5-128B) |
| Parametros totales | 125.025.988.608 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens (maximo configurable); ~110.000 tokens en 1x B200, completo en 1x B300 |
| Tipos de cuantizacion | FP8 E4M3 con escalas de bloque 128x128 en pesos; activaciones FP8 dinamicas en grupos de 128; lm_head, embed_tokens y normas en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Modified MIT (herencia del modelo base Mistral AI) |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer denso de Mistral AI (Mistral-Medium-3.5-128B), sobre el que TheDrummer aplico un ajuste fino orientado a roleplay. La cuantizacion a FP8 se realizo con llm-compressor 0.15.0 (funcion `model_free_ptq`) y compressed-tensors 0.20.1, con esquema FP8_BLOCK. El proceso es data-free (round-to-nearest), sin conjunto de calibracion, y mantiene en BF16 el `lm_head`, los embeddings y todas las capas de normalizacion para preservar la estabilidad numerica.

El error relativo de pesos frente al BF16 original, medido en 9 matrices muestreadas (capas 0, 43 y 87; q_proj, o_proj, down_proj), se situa entre el 2,55% y el 2,71%, el nivel esperado para redondeo FP8 E4M3. No se dispone de informacion sobre el numero de tokens de entrenamiento del ajuste fino, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El template de chat proviene de Mistral Medium 3.5 (formato Mistral v7 Tekken) y el modo de razonamiento esta desactivado por defecto.

## Capacidades

- Generacion de texto conversacional y creativo, con enfasis en roleplay y personificacion de personajes.
- Conversaciones multi-turno con contexto muy largo (hasta 262.144 tokens en hardware suficiente).
- Generacion en formato de chat compatible con la API OpenAI de vLLM (`/v1/chat/completions` y `/v1/completions`).
- Soporte de prefix caching en vLLM, que acelera las respuestas sucesivas sobre un mismo contexto.
- Capacidades multilingues: no documentadas en la informacion disponible.
- Tool calling / function calling: no documentado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no documentadas; el autor del ajuste fino probo el modelo sin modo de razonamiento.
- Vision y audio: no disponibles.

## Casos de uso

- Roleplay y narrativa interactiva: el modelo esta ajustado especificamente para mantener personajes coherentes en conversaciones largas, y su contexto extendido permite conservar el historial completo de una partida o historia sin truncar.
- Chat de personajes con memoria a largo plazo: con 262.144 tokens de contexto en una B300, se puede mantener una sesion de roleplay de cientos de miles de tokens sin perder el hilo.
- Generacion creativa de ficcion: redaccion de relatos, dialogos y escenas con estilo consistente, aprovechando el ajuste fino sobre datos de escritura creativa.
- Prototipado de asistentes conversacionales especializados: desplegado con vLLM en una sola GPU Blackwell, sirve como backend de un asistente con personalidad definida mediante system prompt.
- Investigacion sobre cuantizacion: el repositorio documenta el error de pesos y las condiciones de despliegue, lo que lo convierte en un caso de estudio util para evaluar el impacto de FP8_BLOCK en modelos de 128B.
- Servicio de inferencia de bajo volumen: con `--max-num-seqs 4` esta pensado para uno o pocos usuarios simultaneos, adecuado para demos internas o entornos de investigacion.
- Evaluacion comparativa de ajustes finos: al ser una cuantizacion fiel del original, permite comparar el comportamiento del modelo BF16 frente a FP8 sin reentrenar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento medidos son los del despliegue con vLLM 0.32.0 (CUDA 13):

| Metrica | 1x B200 (183 GB) | 1x B300 (275 GB) |
|---|---|---|
| Pesos en memoria GPU | 120,5 GiB | 120,5 GiB |
| Espacio para KV-cache (BF16) | ~115.000 tokens | ~360.000 tokens |
| Contexto maximo que cabe | ~110.000 tokens | 262.144 tokens |
| Velocidad de generacion (un usuario) | ~43 tokens/s | ~43 tokens/s |
| Time to first token (chat corto) | ~0,5-1 s | ~0,5-1 s |
| Time to first token (chat nuevo de 28k tokens) | ~5 s | ~5 s |
| Time to first token (mismo chat con prefix caching) | ~1 s | ~1 s |

## Requisitos de hardware

- VRAM estimada: ~120,5 GiB solo para los pesos, mas el espacio necesario para el KV-cache.
- GPU recomendadas: una NVIDIA B200 (183 GB) o B300 (275 GB). Tambien deberia funcionar con 2x H100/H200 en tensor parallelism, aunque no fue probado por el autor.
- Una sola H200 (141 GB) deja muy poco margen para el KV-cache y no es recomendable para contextos largos.
- El computo FP8 requiere GPUs Ada, Hopper o Blackwell; GPUs anteriores no han sido probadas.
- Despliegue: vLLM 0.32.0 o superior (lee `quantization_config` de `config.json` automaticamente, sin flag `--quantization`). No se documentan opciones para llama.cpp u Ollama, dado el formato compressed-tensors.
- Comando de referencia: `vllm serve Mixtral104/Behemoth-128B-v3-FP8-BLOCK --served-model-name behemoth-128b-v3 --dtype bfloat16 --tokenizer-mode hf --max-model-len 262144 --max-num-seqs 4 --gpu-memory-utilization 0.92 --enable-prefix-caching`.
- Throughput: ~43 tokens/s por usuario en B200 y B300; `--max-num-seqs 4` esta pensado para pocos usuarios y reduce el tiempo de arranque (menos grafos CUDA). Aumentar el valor para servir a mas usuarios simultaneos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Behemoth-128B-v3-FP8-BLOCK | 125B (denso) | 262.144 | FP8_BLOCK | Modified MIT | Hugging Face (68 descargas) |
| TheDrummer/Behemoth-128B-v3 (BF16) | 128B (denso) | no disponible | BF16 | Apache-2.0 segun su card (el derivado sigue Modified MIT) | Hugging Face |
| mistralai/Mistral-Medium-3.5-128B | 128B (denso) | no disponible | BF16 | Modified MIT | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar el rendimiento cualitativo entre estos modelos. La diferencia principal entre las tres versiones es el formato de pesos y el ajuste fino: el original de Mistral es de proposito general, el de TheDrummer esta especializado en roleplay y este repositorio es la version cuantizada a FP8 de este ultimo.

## Limitaciones y advertencias

- Es un modelo especializado en roleplay; su rendimiento en tareas de codigo, matematicas o razonamiento formal no esta documentado y probablemente sea inferior al de modelos de proposito general del mismo tamano.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad factual.
- La cuantizacion FP8 introduce un error relativo de pesos del 2,55-2,71%; puede degradar ligeramente la calidad frente al BF16 original, especialmente en tareas sensibles a la precision numerica.
- Licencia Modified MIT: las empresas con mas de 20 millones de dolares de ingresos mensuales globales necesitan una licencia comercial de Mistral AI. La atribucion "2026 - Mistral AI" y el texto de la licencia deben conservarse en toda copia.
- Existe una discrepancia de licencias: la card del ajuste fino original indica Apache-2.0, pero este repositorio adopta la Modified MIT del modelo base porque sus condiciones se heredan a los derivados.
- El template de chat inserta el system prompt "Le Chat" de Mistral si la peticion no incluye uno; conviene enviar siempre un system message propio.
- El modo de razonamiento esta desactivado por defecto; no se documenta su comportamiento si se activa.
- `config.json` no declara dtype, por lo que es obligatorio pasar `--dtype bfloat16` a vLLM.
- vLLM emite un aviso inofensivo sobre la clave rope desconocida `llama_4_scaling_beta` heredada del modelo base.
- El repositorio tiene muy poca traccion (68 descargas, 1 like) y fue creado en noviembre de 2026; no hay validacion comunitaria extensa.
- No se documentan idiomas soportados ni capacidades de tool calling, lo que limita su uso en pipelines de agentes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Mixtral104/Behemoth-128B-v3-FP8-BLOCK
- Modelo base del ajuste fino: https://huggingface.co/TheDrummer/Behemoth-128B-v3
- Modelo original de Mistral AI: https://huggingface.co/mistralai/Mistral-Medium-3.5-128B
- Licencia del repositorio: https://huggingface.co/Mixtral104/Behemoth-128B-v3-FP8-BLOCK/blob/main/LICENSE
