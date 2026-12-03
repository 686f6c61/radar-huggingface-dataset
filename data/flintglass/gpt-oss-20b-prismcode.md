# flintglass/GPT-OSS-20B-PrismCode

## Resumen

GPT-OSS-20B-PrismCode es un ajuste fino (fine-tuning) del modelo `openai/gpt-oss-20b` de OpenAI, desarrollado por el usuario flintglass. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 20.914.757.184 parametros totales y aproximadamente 3.600 millones de parametros activos por token. PrismCode se especializa en generacion de codigo Python, y su entrenamiento se ha realizado exclusivamente mediante RLVR (Reinforcement Learning with Verifiable Rewards) sobre ejecucion real de tests unitarios, sin SFT sintetico ni destilacion de modelos propietarios.

El problema que aborda es la mejora de la correccion funcional del codigo generado en tareas de programacion competitiva y funciones aisladas, medida con los conjuntos estrictos de EvalPlus (HumanEval+ y MBPP+). Segun la model card, el ajuste incrementa la media micro de EvalPlus Strict del 79,15% al 81,18% y reduce el numero de tokens de salida en un 15% en MBPP+, manteniendo la licencia Apache-2.0 del modelo base.

Es relevante ahora porque demuestra que el RL con verificacion por ejecucion (sin datos sinteticos) puede mejorar un modelo MoE abierto de 21B en tareas de codigo con un coste de entrenamiento relativamente bajo (40 pasos de GRPO), y porque se distribuye en un formato compatible con `transformers` y con cuantizaciones GGUF publicadas aparte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), derivado de `openai/gpt-oss-20b` |
| Parametros totales | 20.914.757.184 (20,9B) |
| Parametros activos | ~3,6B por token (MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF `Q4_K_M` y `Q5_K_M` (repo separado); pesos nativos en BF16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16); GGUF en repo aparte |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del `openai/gpt-oss-20b`: un transformer con capas de mezcla de expertos, 21B parametros totales y aproximadamente 3,6B activos por token. El autor indica que los pesos se dequantizaron limpiamente de MXFP4 a BF16 nativo y que se fusionaron los 336 tensores LoRA (336/336) del modelo base. El formato de chat es Harmony, con etiquetas think y un parametro `reasoning_effort` que controla el esfuerzo de razonamiento (en la evaluacion se uso `"low"`).

El entrenamiento consistio en GRPO con PPO-clipped puramente on-policy: `r=32`, `alpha=32`, 40 pasos, `K=8` rollouts por prompt. La recompensa proviene de la ejecucion aislada de tests unitarios en subprocesos, sin sesgo hacia respuestas mas cortas. No se empleo SFT sintetico ni destilacion de modelos propietarios, lo que segun el autor evita fugas de datos (zero-leakage) en la evaluacion.

## Capacidades

- Generacion de codigo Python, especialmente funciones y problemas de programacion competitiva con tests unitarios.
- Razonamiento con modo de esfuerzo configurable (`reasoning_effort`), con etiquetas think en la salida.
- Formato de conversacion Harmony con tokens especiales como `<|return|>`.
- Capacidad multilingue limitada al ingles (unico idioma declarado).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Vision y audio: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de funciones Python con tests unitarios: el modelo se ha entrenado con recompensa basada en ejecucion de tests, por lo que es adecuado para producir funciones que deben pasar suites de pruebas estrictas, como las de EvalPlus.
- Asistencia en programacion competitiva: puede resolver problemas tipo HumanEval/MBPP con decodificacion greedy y pocos tokens de salida (media de 242-318 tokens en la evaluacion), lo que reduce coste por consulta.
- Generacion de codigo en pipelines de CI: al reducir un 15% los tokens de salida en MBPP+, encaja en flujos donde el coste de inferencia por tarea es critico.
- Prototipado de funciones con restricciones de complejidad: el prompt de ejemplo pide una solucion en O(n^2) tiempo y O(1) espacio, lo que sugiere uso en tareas con requisitos explicitos de eficiencia.
- Evaluacion comparativa de modelos de codigo: sirve como referencia de ajuste RLVR sobre un MoE abierto para reproducir o contrastar resultados en EvalPlus Strict.
- Despliegue local con cuantizacion: las versiones GGUF `Q4_K_M` y `Q5_K_M` permiten ejecutar el modelo en entornos con VRAM limitada mediante llama.cpp u Ollama, aunque el rendimiento exacto en esas cuantizaciones no esta documentado.
- Generacion de codigo en ingles para documentacion tecnica o tutoriales: el modelo solo declara soporte de ingles, por lo que es adecuado para contenido tecnico en ese idioma.

## Benchmarks y rendimiento

Resultados publicados en la model card, con decodificacion greedy (`temperature=0.0`, `reasoning_effort="low"`, parada Harmony `<|return|>`) sobre las suites estrictas de EvalPlus:

| Benchmark | Tareas | Base `openai/gpt-oss-20b` | PrismCode | Delta | Tokens medios (base -> PrismCode) |
|---|---:|---:|---:|---:|---:|
| HumanEval+ (EvalPlus Strict) | 164 | 88,41% (145/164) | 87,80% (144/164) | -0,61 pts | 331,8 -> 318,3 (-4%) |
| MBPP+ (EvalPlus Strict) | 378 | 75,13% (284/378) | 78,31% (296/378) | +3,18 pts | 284,2 -> 242,4 (-15%) |
| Media macro EvalPlus | 542 | 81,77% | 83,06% | +1,29 pts | no disponible |
| Media micro EvalPlus | 542 | 79,15% (429/542) | 81,18% (440/542) | +2,03 pts | no disponible |

No se han publicado en la informacion disponible resultados de MMLU, GSM8K ni de otros benchmarks fuera de EvalPlus.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 42 GB para los pesos (el repo ocupa 41,9 GB), mas memoria para el contexto y el runtime; se recomienda al menos 48 GB.
- VRAM estimada con GGUF `Q4_K_M`: no disponible de forma oficial; por tamano de pesos, en torno a 12-14 GB, aunque no esta confirmado en la informacion proporcionada.
- GPU recomendadas: A100 80 GB o H100 para BF16; para cuantizaciones GGUF, GPU consumer con 16-24 GB (por ejemplo, RTX 4090) podrian ser suficientes, sin datos oficiales de rendimiento.
- Cabe en GPU consumer: si, en principio con las cuantizaciones GGUF publicadas, aunque no hay mediciones publicadas.
- Opciones de despliegue: `transformers` (soporte nativo), llama.cpp u Ollama para los GGUF; vLLM y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `flintglass/GPT-OSS-20B-PrismCode` | 20,9B totales / ~3,6B activos | no disponible | Apache-2.0 | Hugging Face (safetensors y GGUF) | Ajuste RLVR en Python; 83,06% macro EvalPlus Strict |
| `openai/gpt-oss-20b` (base) | 20,9B totales / ~3,6B activos | no disponible | Apache-2.0 | Hugging Face | 81,77% macro EvalPlus Strict; sin ajuste especifico de codigo |
| `flintglass/GPT-OSS-20B-PrismAgent` | 20,9B totales / ~3,6B activos | no disponible | Apache-2.0 | Hugging Face | Ajuste orientado a agentes, misma familia Prism |
| `flintglass/GPT-OSS-20B-PrismSQL` | 20,9B totales / ~3,6B activos | no disponible | Apache-2.0 | Hugging Face | Ajuste orientado a SQL, misma familia Prism |

No se dispone de datos de benchmarks de los modelos PrismAgent y PrismSQL en la informacion proporcionada, por lo que la comparacion se limita a parametros y licencia.

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta verificado.
- Riesgo de alucinacion en codigo: aunque se entrena con verificacion por ejecucion, no hay garantia de que el codigo generado pase tests fuera de los conjuntos de evaluacion.
- El resultado en HumanEval+ empeora ligeramente respecto al base (-0,61 pts), por lo que la mejora no es uniforme en todas las tareas.
- La longitud de contexto no esta documentada, lo que dificulta planificar su uso en tareas con entradas largas.
- Los benchmarks publicados son unicamente de EvalPlus Strict; no hay datos de MMLU, GSM8K ni de tareas de agente.
- No hay informacion sobre sesgos conocidos ni sobre evaluaciones de seguridad.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion.
- El modelo tiene pocas descargas (229) y cero likes en el momento de la consulta, lo que indica validacion externa limitada.
- Las cuantizaciones GGUF estan en un repositorio separado y no se han publicado metricas de rendimiento para ellas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/GPT-OSS-20B-PrismCode
- Cuantizaciones GGUF: https://huggingface.co/flintglass/GPT-OSS-20B-PrismCode-GGUF
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Modelo hermano PrismAgent: https://huggingface.co/flintglass/GPT-OSS-20B-PrismAgent
- Modelo hermano PrismSQL: https://huggingface.co/flintglass/GPT-OSS-20B-PrismSQL
