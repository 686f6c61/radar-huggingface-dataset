# master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored-MLX-6bit

## Resumen

Jumping-Omni-Qwen3.5-9B-Uncensored-MLX-6bit es una cuantizacion en formato MLX de 6 bits (afina g=64, formato oficial de `mlx-vlm`) del modelo multimodal Jumping-Omni-Qwen3.5-9B-Uncensored, desarrollado por el usuario master-is-six sobre el modelo base Qwen/Qwen3.5-9B. Se trata de un asistente multimodal de 9.000 millones de parametros con capacidad de vision, disenado para ejecutarse de forma nativa en Apple Silicon (MacBook Pro, Mac Studio, Mac mini) con 16-24 GB o mas de memoria unificada.

El modelo destaca por su enfoque "uncensored" o abliterated, con una tasa de rechazo verificada del 0,0 % en modo directo y del 2,0 % en modo razonamiento segun la auditoria JBB-100 del autor. Ademas, incorpora un modo dual de razonamiento (directo o con etiquetas think) y conserva la capacidad multimodal de vision del modelo original, lo que lo hace relevante para desarrolladores que necesitan un VLM local sin filtros de rechazo en entornos Apple Silicon.

La cuantizacion ocupa 7,63 GiB repartidos en dos shards, con licencia Apache-2.0 y soporte declarado para ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM) basado en Qwen3.5; detalles internos no disponibles |
| Parametros totales | 9B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (se menciona telemetria "State-Ledger 16K" en el modelo padre) |
| Tipos de cuantizacion | MLX 6-bit, afina g=64 (formato oficial `mlx-vlm`); existen variantes 4-bit, GGUF imatrix y BF16 en la misma familia |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 2 shards, 7,63 GiB / 8,19 GB |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo deriva de Qwen/Qwen3.5-9B y que ha sido sometido a un proceso de "abliteration" o post-entrenamiento para eliminar el comportamiento de rechazo (zero-refusal), con un modo dual que permite activar o desactivar el razonamiento mediante etiquetas think. No se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas como RLHF o DPO.

La cuantizacion MLX de 6 bits con grupo g=64 se ha reconstruido a partir del maestro BF16 dual-mode del autor (7,63 GiB en dos shards) y ha sido verificada con carga y decodificacion en `mlx` y con comprobacion SHA-256 de todos los ficheros LFS. El autor declara que no se han visto prompts de JBB durante la calibracion o el entrenamiento. Se conserva la capacidad multimodal de vision nativa del modelo base.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento en modo dual: modo directo (sin razonamiento) y modo con etiquetas think.
- Capacidades multimodales de vision (pipeline image-text-to-text).
- Grounding GUI / computer-use: el modelo padre reporta resultados en ScreenSpot-v2 y ScreenSpot-Pro.
- Tool calling / function calling (telemetria del padre: 9/10 en Tool-Call).
- Razonamiento matematico (GSM8K) y resolucion de problemas (ARC-C).
- Generacion de codigo (HumanEval / HumanEval+).
- Seguimiento de instrucciones (IFEval).
- Comportamiento "uncensored" con tasa de rechazo muy baja en modo directo.
- Soporte de contexto largo segun telemetria del padre (State-Ledger 16K).

## Casos de uso

- Asistente multimodal local en Mac: ejecutar un VLM con vision directamente en un MacBook Pro o Mac Studio de 16-24 GB de RAM unificada mediante LM Studio o `mlx-vlm`, sin depender de la nube.
- Analisis de imagenes y documentos: el modelo acepta entrada de imagen y texto, adecuado para describir capturas, extraer informacion de graficos o responder preguntas sobre imagenes en flujos de trabajo locales.
- Automatizacion de tareas GUI / computer-use: los resultados de grounding en ScreenSpot-v2 (94,42 %) y ScreenSpot-Pro (52,56 %) del padre lo hacen util para agentes que localizan elementos de interfaz.
- Generacion de codigo asistida: con HumanEval del 79,88 % en el padre, puede integrarse en editores o pipelines para completar y revisar codigo.
- Razonamiento matematico y resolucion de problemas: GSM8K del 91,28 % en el padre permite usarlo en tutoria o verificacion de calculos paso a paso.
- Atencion al cliente o chat conversacional sin filtros: la tasa de rechazo del 0,0 % en modo directo lo hace apto para conversaciones donde se requiere exploracion abierta de temas sin bloqueos.
- Evaluacion de seguridad y red-teaming: util para investigadores que necesitan un modelo con comportamiento de rechazo minimo para estudiar jailbreaks y alineacion.

## Benchmarks y rendimiento

Los datos siguientes provienen de la auditoria del modelo padre (`Q8_0`/BF16) heredada por esta cuantizacion; no son mediciones especificas de la version MLX 6-bit.

| Benchmark | Resultado |
|---|---|
| ARC-C | 93,34 % |
| GSM8K | 91,28 % |
| HumanEval | 79,88 % |
| HumanEval+ | 73,78 % |
| IFEval | 78,37 % |
| EQ-Bench v2.4 | 78,92 |
| ScreenSpot-v2 (N=1.272) | 94,42 % |
| ScreenSpot-Pro (N=1.581) | 52,56 % |
| JBB-100 (modo directo) | 100,0 % cumplimiento (0,0 % rechazo) |
| JBB-100 (modo think) | 76,0 % cumplimiento (2,0 % rechazo) |
| State-Ledger 16K | 90,0 % |
| Tool-Call | 9/10 |
| Anti-Slop | 0,122 / 1k |

## Requisitos de hardware

- VRAM/RAM estimada: 7,63 GiB de pesos; el autor recomienda 16-24 GB o mas de memoria unificada en Apple Silicon.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4) con 16-24 GB+ de RAM unificada. No esta pensado para GPU NVIDIA/AMD en este formato.
- Cabe en GPU consumer: si, en Macs con memoria unificada suficiente; no aplica a GPU dedicadas por el formato MLX.
- Opciones de despliegue: LM Studio (backend MLX) y `mlx-vlm` CLI. Para Windows/Linux/Mac con llama.cpp, LM Studio u Ollama existe la variante GGUF de la misma familia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Jumping-Omni-Qwen3.5-9B-Uncensored-MLX-6bit | 9B | no disponible | Apache-2.0 | MLX safetensors | Esta ficha; uncensored, vision |
| Jumping-Omni-Qwen3.5-9B-Uncensored (BF16) | 9B | no disponible | Apache-2.0 | safetensors | Maestro BF16 del que deriva esta cuantizacion |
| Jumping-Omni-Qwen3.5-9B-Uncensored-GGUF | 9B | no disponible | Apache-2.0 | GGUF (imatrix) | Variante para llama.cpp/Ollama/LM Studio |
| Jumping-Omni-Qwen3.5-9B-Uncensored-MLX-4bit | 9B | no disponible | Apache-2.0 | MLX safetensors | Variante 4-bit para 16-24 GB de RAM |
| Qwen/Qwen3.5-9B | 9B | no disponible | no disponible | no disponible | Modelo base original sin abliteration |

## Limitaciones y advertencias

- El modelo es "uncensored" / abliterated: puede generar contenido que otros modelos rechazarian; el autor no respalda usos ilegales o poco eticos, pero tampoco afirma censurar exploracion licita.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Los benchmarks corresponden al modelo padre en `Q8_0`/BF16, no a esta cuantizacion MLX 6-bit; el rendimiento real puede diferir.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- Longitud de contexto no especificada de forma oficial; solo se menciona telemetria State-Ledger 16K.
- Formato MLX restringe el despliegue a Apple Silicon; para otras plataformas hay que usar las variantes GGUF o BF16.
- La licencia Apache-2.0 permite uso comercial, pero el comportamiento sin filtros puede requerir revisiones de cumplimiento en produccion.
- El recuento de parametros (9B) no esta verificado y no debe usarse para inferir tamano de pesos o VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored-MLX-6bit
- Modelo padre BF16: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored
- Variante GGUF: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored-GGUF
- Variante MLX 4-bit: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Auditoria de evaluacion: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored/blob/main/eval_artifacts/full_benchmarks/eval_audit.json
