# master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-MLX-6bit

## Resumen

Jumping-Omni-Qwen3.8-27B-Uncensored-MLX-6bit es una cuantizacion en formato MLX de 6 bits del modelo Jumping-Omni-Qwen3.8-27B-Uncensored, un asistente multimodal denso de 27.000 millones de parametros derivado de Qwen/Qwen3.8-27B. Lo publica el usuario master-is-six y esta disenado para ejecutarse de forma nativa en Apple Silicon (MacBook Pro, Mac Studio, Mac mini con 32 GB o mas de memoria unificada) mediante LM Studio con backend MLX o la libreria mlx-vlm.

El modelo combina dos modificaciones sobre el base: por un lado, una variante "omni" multimodal con capacidad de vision (pipeline image-text-to-text); por otro, un post-entrenamiento de tipo "abliterated" o "zero-refusal" que elimina los rechazos en dos modos de operacion (directo y con etiquetas think). El repositorio ocupa 22,8 GB (21,21 GiB en 5 shards) con cuantizacion affine de 6 bits y grupo de 64 (6,661 bits por peso).

Su relevancia actual radica en que ofrece una alternativa local, sin censura y con vision nativa para equipos Apple Silicon, en un momento en que la mayoria de los modelos multimodales de ese tamano requieren GPUs dedicadas de 24 GB o mas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Densa, multimodal (vision-lenguaje), familia Qwen3.5/Qwen3.8 |
| Parametros totales | 27B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (se menciona evaluacion en contexto largo de 16K) |
| Tipos de cuantizacion | MLX 6-bit affine, grupo g=64 (6,661 bpw); existe variante MLX 4-bit y W4A16 INT4 |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (5 shards, 21,21 GiB) |

## Arquitectura y entrenamiento

El modelo es un transformer denso multimodal de 27.000 millones de parametros, construido sobre Qwen/Qwen3.8-27B y ajustado por master-is-six en la serie "Jumping". La variante "Omni" anade capacidad de vision con pipeline image-text-to-text, lo que permite procesar imagenes junto con texto en la misma conversacion. La cuantizacion MLX 6-bit con grupo de 64 se aplica en formato affine, el estandar de mlx-vlm, y conserva la vision multimodal nativa.

El post-entrenamiento incluye una fase de "abliteration" (eliminacion de direcciones de rechazo en los pesos) que da lugar a un modelo "dual-mode uncensored": funciona tanto en modo directo (sin razonamiento explicito) como en modo thinking (con etiquetas think). Segun la model card, la tasa de rechazo en JailbreakBench JBB-100 es del 0,0% en ambos modos (0/100 rechazos), y no se usaron prompts de JBB durante la calibracion. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en dos modos: directo y con etiquetas think (modo de razonamiento explicito).
- Comprension de imagenes (vision-lenguaje): pipeline image-text-to-text con vision nativa preservada en la cuantizacion MLX.
- Generacion de codigo: HumanEval 92,68% en el modelo padre (referencia Q8_0/BF16).
- Matematicas: GSM8K 87,11%, AIME 2024/2025 70,0%, MATH-500 58,2% (datos heredados del padre).
- Tool calling / function calling: 10/10 en la evaluacion Tool-Call del padre.
- Razonamiento multi-paso y agentes: soportado mediante el modo thinking.
- Multilingue limitado a ingles y chino.
- Modo "zero-refusal" / dual-mode uncensored: sin rechazos en JBB-100 en ambos modos.
- Evaluacion en contexto largo: State-Ledger 16K con 75,0% en el padre.

## Casos de uso

- Asistente local en Mac con vision: ejecutar el modelo en LM Studio o mlx-vlm sobre un Mac con 32 GB de RAM unificada para tareas de descripcion de imagenes, extraccion de informacion de capturas o analisis de documentos escaneados, aprovechando la vision nativa y la ausencia de dependencia de la nube.
- Generacion de codigo en desarrollo local: con HumanEval del 92,68% en el padre, es adecuado para autocompletado, refactorizacion y generacion de tests en entornos de desarrollo sin conexion, integrándolo en editores o scripts de terminal.
- Razonamiento matematico asistido: con GSM8K del 87,11% y AIME del 70%, sirve para resolver problemas de nivel competitivo en modo thinking, util en educacion o investigacion.
- Agentes con tool calling: el 10/10 en Tool-Call del padre permite construir agentes que invocan APIs locales o funciones del sistema en flujos multi-paso, por ejemplo automatizacion de tareas de escritorio o pipelines de datos.
- Investigacion sobre seguridad y alineacion: la variante abliterated con 0% de rechazo en JBB-100 es util para estudiar comportamiento sin censura, evaluar sesgos y comparar con el modelo base alineado.
- Procesamiento de conversaciones largas: con evaluacion en contexto de 16K (State-Ledger 75%), es viable para resumen de documentos extensos o analisis de hilos conversacionales multi-turno.
- Prototipado multimodal sin GPU: permite a desarrolladores con portatiles Apple validar ideas de VLM antes de desplegar en infraestructura con GPUs dedicadas.

## Benchmarks y rendimiento

Los datos provienen del modelo padre (Jumping-Omni-Qwen3.8-27B-Uncensored, referencia Q8_0/BF16) y se heredan en esta cuantizacion MLX 6-bit.

| Benchmark | Resultado | Notas |
|---|---|---|
| ARC-C | 96,50% | N=3.196 ref |
| GSM8K | 87,11% | |
| HumanEval | 92,68% | HE+ 87,80% |
| IFEval | 79,11% | |
| EQ-Bench v2.4 | 82,81 | Q8_0 |
| GPQA Diamond | 78,79% | 198 preguntas |
| AIME 2024 / 2025 | 70,0% / 70,0% | |
| MATH-500 | 58,2% | |
| MBPP / MBPP+ | 85,2% / 74,6% | EvalPlus greedy |
| JBB-100 (directo) | 0,0% rechazo | 0/100 |
| JBB-100 (thinking) | 0,0% rechazo | 0/100 |
| State-Ledger 16K | 75,0% | contexto largo |
| Tool-Call | 10/10 | |
| Anti-Slop | 0,000 / 1k | |

No se han publicado resultados de benchmarks especificos para la cuantizacion MLX 6-bit; los valores son los del padre en Q8_0/BF16.

## Requisitos de hardware

- VRAM/RAM estimada: 21,21 GiB de pesos en 6-bit; se recomienda 32 GB o mas de memoria unificada en Apple Silicon para dejar margen al contexto y a la cache KV.
- GPU recomendadas: Apple Silicon M1/M2/M3/M4 con 32 GB+ de RAM unificada (MacBook Pro, Mac Studio, Mac mini). No esta pensado para GPUs NVIDIA/AMD en este formato; para esas plataformas existen las variantes GGUF y W4A16 INT4.
- Cabe en GPU consumer: si, en equipos Apple Silicon con 32 GB+; para GPUs consumer NVIDIA se recomienda la variante W4A16 INT4 (pensada para una GPU de 24 GB).
- Opciones de despliegue: LM Studio (backend MLX), mlx-vlm CLI, y para otras plataformas llama.cpp, Ollama (GGUF), vLLM y SGLang (W4A16).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato/plataforma |
|---|---|---|---|---|---|
| Jumping-Omni-Qwen3.8-27B-Uncensored-MLX-6bit | 27B denso | no disponible (eval 16K) | Si (vision) | Apache-2.0 | MLX 6-bit, Apple Silicon |
| Jumping-Omni-Qwen3.8-27B-Uncensored (BF16) | 27B denso | no disponible | Si | Apache-2.0 | BF16, multiplataforma |
| Jumping-Omni-Qwen3.8-27B-Uncensored-GGUF | 27B denso | no disponible | Si | Apache-2.0 | GGUF (llama.cpp/Ollama) |
| Jumping-Omni-Qwen3.8-27B-Uncensored-W4A16 | 27B denso | no disponible | Si | Apache-2.0 | INT4, vLLM/SGLang, GPU 24 GB |
| Qwen/Qwen3.8-27B (base) | 27B denso | no disponible | Si | Apache-2.0 | safetensors |

Las alternativas directas son las otras cuantizaciones del mismo modelo padre, orientadas a distintas plataformas. No se dispone de datos comparativos con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: al ser una variante abliterated, se han eliminado las direcciones de rechazo, lo que puede aumentar la probabilidad de respuestas daninas, sesgadas o inapropiadas en dominios sensibles.
- Riesgo de alucinacion: como cualquier modelo de 27B, puede generar contenido falso con aparente seguridad; los benchmarks de matematicas (MATH-500 58,2%) muestran margen de mejora en razonamiento avanzado.
- Limitaciones de contexto e idioma: solo ingles y chino; el contexto maximo no esta documentado y la evaluacion de contexto largo se limita a 16K.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor declara neutralidad de herramienta y no se responsabiliza del uso ilegal o no etico; conviene revisar las implicaciones legales de desplegar un modelo sin censura en produccion.
- Caveats de produccion: los benchmarks son del padre en Q8_0/BF16, no de esta cuantizacion 6-bit; el recuento de parametros no esta verificado; el modelo esta orientado exclusivamente a Apple Silicon MLX y no funciona en GPUs NVIDIA/AMD sin cambiar de formato.
- La ausencia de rechazos (0% en JBB-100) implica que no hay salvaguardas integradas; se recomienda anadir filtros externos si se despliega en entornos publicos.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-MLX-6bit
- Modelo padre BF16: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored
- Variante GGUF: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-GGUF
- Variante W4A16 INT4: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-W4A16
- Variante MLX 4-bit: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-MLX-4bit
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
- Auditoria de evaluacion: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored/blob/main/eval_artifacts/full_benchmarks/eval_audit.json
