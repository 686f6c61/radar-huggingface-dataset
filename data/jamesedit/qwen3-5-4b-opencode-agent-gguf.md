# jamesedit/qwen3.5-4b-opencode-agent-GGUF

## Resumen

Qwen3.5-4B OpenCode Agent (Round 5) es un ajuste fino QLoRA bilingue (ingles y tailandes) del modelo base Qwen/Qwen3.5-4B, empaquetado en formato GGUF cuantizado en 4 bits (Q4_K_M, 2,62 GiB) por el autor jamesedit. El modelo esta disenado especificamente para actuar como agente de programacion sobre el entorno OpenCode, con soporte de 8 herramientas (read, glob, grep, edit, write, bash, websearch, webfetch), y para generar codigo Remotion/React/TypeScript (.tsx) de forma concisa y rapida.

Su relevancia actual radica en que demuestra que un modelo de 4.326 millones de parametros, cuantizado en 4 bits, puede ejecutar tareas de agente multi-turno con tool calling de forma fiable en una GPU de portatil con 6 GB de VRAM (RTX 4050 Laptop) a contextos de 8k-16k tokens. Ademas, conserva intactos el proyector de vision (mmproj, F16, 641,27 MiB) y el bloque de decodificacion especulativa MTP de 15 tensores, lo que permite decodificacion especulativa local a 58-69 tok/s.

El modelo combina dos capacidades en un unico checkpoint de 4B: un agente de codigo OpenCode con 14/14 tareas superadas en la suite de evaluacion, y generacion de codigo TSX con una puntuacion de 0,733 (greedy) o 0,867 (Preset B) frente a 0,467 del modelo base sin ajustar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con vision projector (qwen3vl_merger) y bloque MTP de decodificacion especulativa (block_count = 33, nextn_predict_layers = 1) |
| Parametros totales | 4.326.350.848 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens (configuracion de evaluacion; contexto nativo del base no disponible) |
| Tipos de cuantizacion | Q4_K_M (GGUF, 2,62 GiB); mmproj en F16 (641,27 MiB) |
| Idiomas soportados | Ingles (en) y tailandes (th) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), 393 tensores incluyendo MTP |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer multimodal (pipeline image-text-to-text) con proyector de vision qwen3vl_merger. Sobre el se aplico un ajuste fino QLoRA desde una inicializacion limpia con lora_B a cero (Round 5), entrenado con 86 trayectorias reales multi-turno de OpenCode (48 en ingles y 38 en tailandes), 69 composiciones Remotion .tsx y 4 muestras de comportamiento de agente de programacion. El checkpoint resultante se cuantizo a Q4_K_M conservando el proyector de vision en F16 y los 15 tensores mtp.* del bloque de decodificacion especulativa.

La innovacion tecnica principal es la preservacion del bloque MTP (multi-token prediction) tras la cuantizacion, que permite decodificacion especulativa local con una mejora de throughput medible (58,4 tok/s en modo greedy, 61,4 tok/s con Preset B y hasta 68,7 tok/s con Preset C en RTX 4050 Laptop 6 GB). No se dispone de datos sobre el numero total de tokens de entrenamiento del modelo base, la composicion completa del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en ingles y tailandes.
- Generacion de codigo Remotion, React y TypeScript (.tsx) con exportaciones validas (100% en la suite de evaluacion).
- Tool calling / function calling con 8 herramientas de OpenCode: read, glob, grep, edit, write, bash, websearch y webfetch.
- Comportamiento de agente multi-turno con verificacion post-mutacion (lectura de verificacion tras edit/write en 3 de 4 casos).
- Anti-alucinacion: rechazo honesto cuando archivos o simbolos no existen.
- Busqueda web y fetch con respuestas fundamentadas en resultados.
- Capacidades de vision (proyector mmproj F16 intacto, pipeline image-text-to-text).
- Decodificacion especulativa mediante bloque MTP de 15 tensores.
- Modo thinking desactivable (enable_thinking = false en evaluacion).
- Repuestas bilingues: 3 de 5 prompts en tailandes respondidos en tailandes.

## Casos de uso

- Agente de programacion en OpenCode: el modelo ejecuta tareas multi-turno con las 8 herramientas (read, glob, grep, edit, write, bash, websearch, webfetch), con 14/14 tareas superadas y verificacion post-edicion, adecuado para asistentes de codigo integrados en el IDE.
- Generacion de codigo Remotion/React/TypeScript: produce composiciones .tsx concisas y con exportaciones validas (100% en evaluacion), util para pipelines de generacion de video programatico con Remotion.
- Automatizacion de edicion de archivos en repositorios: el modelo lee directamente rutas conocidas sin globs redundantes (4/4) y verifica sus mutaciones, lo que reduce pasos y latencia en tareas de refactorizacion.
- Atencion al cliente bilingue en tailandes e ingles: soporta conversaciones multi-turno con contexto de 16.384 tokens y respuestas en tailandes en 3 de 5 prompts evaluados.
- Busqueda y extraccion de informacion web: combina websearch y webfetch con respuestas fundamentadas, util para agentes de investigacion que necesitan citar fuentes.
- Despliegue local en portatiles con GPU de 6 GB: el GGUF Q4_K_M de 2,62 GiB cabe en RTX 4050 Laptop 6 GB a contextos de 8k-16k con 58-69 tok/s, adecuado para entornos sin acceso a la nube.
- Procesamiento de imagenes con texto: el proyector de vision F16 permite tareas image-text-to-text, como describir capturas o extraer texto de imagenes en flujos de agente.

## Benchmarks y rendimiento

Evaluacion en Q4_K_M GGUF, LM Studio OpenAI-compatible server, context_length = 16384, --gpu max en RTX 4050 Laptop 6 GB.

| Benchmark | Metrica | Stock Qwen3.5-4B | Remotion-tooluse (previo) | Round 5 (este) |
|---|---|---|---|---|
| 14-Task OpenCode Agent | Pass rate | 14/14 (100%) | 9/14 (64,3%) | 14/14 (100%) |
| | Tiempo total | 137,9 s | 181,3 s | 141,2 s |
| | Pasos / tool calls | 34 / 20 | 56 / 42 | 38 / 24 |
| | Direct read en rutas conocidas | 1/4 | 4/4 | 4/4 |
| | Verificacion post-mutacion | 0/4 | 1/4 | 3/4 |
| | Respuesta en tailandes (5 prompts) | 5/5 | 0/5 | 3/5 |
| Held-Out Remotion TSX | Score global (15 checks) | 0,467 (7/15) | 0,800 (12/15) | 0,733 (11/15) |
| | exports | 0,20 (1/5) | 1,00 (5/5) | 1,00 (5/5) |
| | closes | 0,20 (1/5) | 0,40 (2/5) | 0,40 (2/5) |
| | no_loop | 1,00 (5/5) | 1,00 (5/5) | 0,80 (4/5) |
| | Prompts que alcanzan cap de 3072 tokens | 4/5 | 1/5 | 1/5 |
| | Tokens / tiempo / velocidad | 14.240 tok / 209,6 s / 67,9 tok/s | 7.019 tok / 112,7 s / 62,3 tok/s | 5.588 tok / 95,7 s / 58,4 tok/s |

Con Preset B anti-loop: 60,3 s / 3.702 tokens / score 0,867 / 0/5 length caps. Velocidad de decodificacion local: 58,4 tok/s (greedy), 61,4 tok/s (Preset B), hasta 68,7 tok/s (Preset C).

## Requisitos de hardware

- VRAM estimada: 2,62 GiB para el GGUF Q4_K_M mas 641,27 MiB del proyector mmproj F16; cabe en 6 GB de VRAM con contexto de 8k-16k.
- GPU recomendadas: RTX 4050 Laptop 6 GB (medido), y por extension cualquier GPU consumer con 6 GB o mas (RTX 3060, RTX 4060, RTX 4070, etc.).
- Cabe en GPU consumer: si, en GPUs de 6 GB o superiores.
- Opciones de despliegue: llama.cpp, LM Studio (OpenAI-compatible server), y por compatibilidad GGUF con Ollama y vLLM.
- Latencia y throughput: 58,4 tok/s greedy, 61,4 tok/s Preset B, 68,7 tok/s Preset C en RTX 4050 Laptop 6 GB; 141,2 s para 14 tareas de agente; 95,7 s para 5 prompts TSX (greedy).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento OpenCode | Rendimiento TSX | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.5-4B OpenCode Agent Round 5 (este) | 4,326B | 16.384 | 14/14 (100%) | 0,733 greedy / 0,867 Preset B | Apache 2.0 | GGUF en HF |
| Qwen/Qwen3.5-4B (stock) | 4,326B | 16.384 | 14/14 (100%) | 0,467 | Apache 2.0 | HF |
| qwen3.5-4b-remotion-tooluse (previo) | 4,326B | 16.384 | 9/14 (64,3%) | 0,800 | Apache 2.0 | HF |

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado sesgos especificos en la informacion disponible; al ser un ajuste sobre Qwen3.5-4B hereda los del modelo base.
- Riesgo de alucinacion: el modelo base stock misinterpreto example.com en la tarea t14 (afirmo falsamente que no habia etiqueta h1); Round 5 corrige este caso pero no hay garantia general.
- Limitaciones de contexto o idioma: el tailandes solo se respondio en 3 de 5 prompts (t07 y t09 respondieron en ingles); el soporte bilingue no es completo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero es necesario verificar las condiciones del modelo base Qwen3.5-4B.
- Caveats para produccion: el modelo esta especializado en el esquema de 8 herramientas de OpenCode y en Remotion TSX; su rendimiento fuera de esos dominios no esta evaluado. La evaluacion se realizo con temperature = 0, repeat_penalty = 1,15 y enable_thinking = false; otros parametros pueden alterar los resultados. El bloque MTP requiere soporte de decodificacion especulativa en el runtime (llama.cpp/LM Studio) para aprovecharse.

## Enlaces

- Hugging Face: https://huggingface.co/jamesedit/qwen3.5-4b-opencode-agent-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
