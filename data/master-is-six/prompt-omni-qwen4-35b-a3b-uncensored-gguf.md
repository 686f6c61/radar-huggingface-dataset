# master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Prompt-Omni-Qwen4-35B-A3B-Uncensored-GGUF es una cuantización GGUF del modelo Prompt-Omni-Qwen4-35B-A3B-Uncensored, publicado por el usuario master-is-six. Se trata de un derivado del modelo base Qwen/Qwen4-35B-A3B, una arquitectura MoE (mixture of experts) con 35B parametros totales y 3B activos por token, sobre el que se ha aplicado un proceso de abliteration de baja distorsion combinado con post-entrenamiento especifico orientado a la compilacion de prompts para generadores de imagen (Krea, MOSS, NovelAI V5, Anima) y a la conformidad creativa sin restricciones.

El modelo resuelve un nicho muy concreto: actuar como compilador y refinador de prompts para pipelines de generacion de imagen, ademas de mantener capacidades generales de razonamiento, matematicas y codigo del modelo base. La publicacion incluye cuantizaciones Q4_K_M y Q8_0, una variante mixta de precision (DP-29GB) generada mediante programacion dinamica sobre los 882 tensores del modelo, y una familia de "troncos modulares" NoPLE que separan la tabla de embeddings por capa (PLE) para reducir el uso de VRAM.

Es relevante ahora porque demuestra un patron de despliegue practico para modelos MoE grandes en hardware de consumo: la tabla PLE puede alojarse en RAM del host mediante `-ot per_layer_token_embd=CPU`, permitiendo ejecutar un modelo de 55.500 millones de parametros en GPUs de 16-24 GB. El repo tiene 13.327 descargas y una licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4exp), con atencion, SSM, shared experts y Hyper-Connections |
| Parametros totales | 55.518.065.792 (55,5B) |
| Parametros activos | 3B (variante A3B) |
| Longitud de contexto | 32.768 tokens (valor usado en el ejemplo de llama-server; no se declara un maximo oficial) |
| Tipos de cuantizacion | Q4_K_M, Q8_0, DP-29GB (mixta), NoPLE-IQ4_XS, NoPLE-DP-10GB, NoPLE-Q4_K_M, PLE-IQ4_NL, PLE-Q8_0 |
| Idiomas soportados | en, zh (segun etiquetas de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo mixture of experts con 55,5B parametros totales y 3B activos por token. La model card menciona componentes especificos: tensores de atencion, SSM (state space model), shared experts, Hyper-Connection y una tabla de embeddings por capa (PLE, per-layer embeddings) que ocupa aproximadamente 20B parametros. Esta tabla PLE es la que se puede externalizar a RAM del host en las variantes NoPLE, lo que reduce drasticamente la VRAM necesaria. El modelo se distribuye con la arquitectura nativa `qwen4exp` en llama.cpp.

Sobre el post-entrenamiento: el autor declara un proceso de abliteration de baja distorsion (que afirma superar a los metodos convencionales con minima perdida de capacidades) seguido de SFT especializado en arquitectura de prompts multilingue (Cinema/Anime/Layout) y una alineacion "anti-slop". No se especifican el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se uso RLHF o DPO. La cuantizacion DP-29GB se genero mediante una mochila de eleccion multiple (Multiple-Choice Knapsack DP) sobre los 882 tensores, protegiendo 2,75 GiB de tensores criticos (Hyper-Connection, atencion, SSM, shared experts y salida) a Q5_K/Q6_K.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Compilacion y refinamiento de prompts para generadores de imagen: Krea 2, MOSS Anime, Anima y NovelAI V5.
- Razonamiento general y resolucion de problemas (ARC-Challenge, GSM8K).
- Generacion de codigo (HumanEval pass@1).
- Capacidades multilingues limitadas a ingles y chino.
- Modo "uncensored"/abliterated: sin rechazos de seguridad en contenido creativo.
- Pipeline declarado como image-text-to-text, aunque las capacidades de vision multimodal (mmproj) se remiten a la variante Jumping-Omni, no a este repo.
- Compatibilidad con endpoints y despliegue via llama.cpp, LM Studio y Ollama.
- Soporte de tool calling y agentes: no declarado explicitamente en la informacion disponible.

## Casos de uso

- Compilacion de prompts para generacion de imagen: el modelo transforma descripciones en lenguaje natural en prompts estructurados optimizados para Krea 2, MOSS Anime, Anima o NovelAI V5, con una tasa de aprobacion declarada del 95-100% en las suites del autor. Es el caso de uso central del modelo.
- Refinamiento iterativo de prompts en estudios de arte digital: dado un prompt base y una imagen de referencia descrita, el modelo genera variaciones que respetan el estilo y el layout solicitados, gracias al SFT especifico en Cinema/Anime/Layout.
- Asistencia creativa sin restricciones: escritura de ficcion, guiones y descripciones visuales sin filtros de seguridad, adecuado para prototipado creativo profesional donde el modelo base rechazaria contenido.
- Razonamiento y matematicas en produccion: con un 95,9% en ARC-Challenge y un 89,99% en GSM8K declarados, puede usarse para tareas de QA y resolucion de problemas aritmeticos en pipelines automatizados.
- Generacion de codigo asistida: con un 77,44% de pass@1 en HumanEval, sirve para autocompletado y generacion de funciones en entornos de desarrollo, desplegado via llama-server con API compatible con OpenAI.
- Despliegue en hardware de consumo: las variantes NoPLE con `-ot per_layer_token_embd=CPU` permiten ejecutar el modelo en GPUs de 16-24 GB, habilitando prototipado local de un MoE de 55,5B sin infraestructura de datacenter.
- Traduccion y contenido bilingue en y zh: para equipos que trabajan con contenido creativo en ingles y chino.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Benchmark | Resultado |
|---|---|
| Parent pe_eval_60 (5 modos de generacion de imagen) | 90,0 |
| Parent Krea 2 / MOSS Anime (pe_eval_60) | 100,0 |
| Parent Anima prompt pass rate (pe_eval_60) | 95,0 |
| Parent NovelAI V5 eval (20) | 85,0 |
| Parent Creative Compliance (30) | 100,0 |
| ARC-Challenge (100%, N=1.172) | 95,9 |
| GSM8K (100%, N=1.319) | 89,99 |
| HumanEval pass@1 (60) | 77,44 |
| Parent Public Macro Average (260) | 94,56 |
| Q4_K_M velocidad de generacion (tok/s, Blackwell) | 76,1 |

## Requisitos de hardware

- VRAM estimada: Q4_K_M ocupa 33,07 GiB en disco; DP-29GB ocupa 28,52 GiB; NoPLE-IQ4_XS 17,67 GiB; NoPLE-DP-10GB 18,06 GiB; NoPLE-Q4_K_M 19,96 GiB. Con la tabla PLE en RAM del host se liberan 10-20 GB de VRAM.
- RAM del host: al menos 32 GB recomendados para alojar la tabla PLE (PLE-IQ4_NL 10,73 GiB o PLE-Q8_0 20,27 GiB).
- GPU recomendadas: el autor menciona GPUs Blackwell (RTX 50xx) para las pruebas de velocidad; con las variantes NoPLE cabe en GPUs de 16-24 GB (RTX 4080/4090, RTX 5080/5090). Para Q8_0 completo se necesita una GPU de 80 GB (A100/H100).
- Cabe en GPU de consumo: si, en las variantes NoPLE (16-24 GB) y DP-29GB.
- Opciones de despliegue: llama.cpp (llama-server, llama-cli), LM Studio, Ollama (`ollama run hf.co/...:Q4_K_M`).
- Latencia y throughput: 76,1 tok/s en Q4_K_M sobre GPU Blackwell, segun el autor. No hay datos de latencia por token ni de throughput en otras GPUs.
- Advertencia: no descargar el repo completo (309,9 GB); descargar un solo archivo GGUF. No cargar `*.imatrix.gguf` como modelo (es un archivo de metadatos de calibracion).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Prompt-Omni-Qwen4-35B-A3B-Uncensored-GGUF | 55,5B totales / 3B activos | 32.768 (usado) | Apache 2.0 | Especializado en compilacion de prompts de imagen, abliterated |
| Qwen/Qwen4-35B-A3B (base) | 55,5B totales / 3B activos | no disponible | Apache 2.0 | Modelo base sin post-entrenamiento especifico ni abliteration |
| master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-GGUF | 55,5B totales / 3B activos | no disponible | Apache 2.0 | Variante flagship del mismo autor con vision multimodal (mmproj) y soporte MTP |
| master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-Strata | 55,5B totales / 3B activos | no disponible | Apache 2.0 | Variante optimizada para GPUs de 6 GB o mas |

No se dispone de datos de benchmark comparables de terceros para establecer una comparacion cuantitativa con otros modelos de la misma categoria.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y estan marcados como no verificados; no deben tratarse como resultados independientes.
- El proceso de abliteration elimina los rechazos de seguridad: el modelo puede generar contenido sensible o inapropiado sin filtros. No apto para aplicaciones orientadas al publico sin moderacion adicional.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de factualidad.
- Idiomas limitados a ingles y chino; el castellano no esta declarado como idioma soportado.
- El pipeline declarado es image-text-to-text, pero la vision multimodal (mmproj) no esta incluida en este repo; se remite a la variante Jumping-Omni.
- La longitud de contexto de 32.768 tokens es el valor usado en el ejemplo de despliegue, no un maximo oficial declarado.
- El repo ocupa 309,9 GB; es imprescindible descargar selectivamente un unico archivo GGUF.
- Las variantes NoPLE requieren el shard PLE compartido y el flag `-ot per_layer_token_embd=CPU`; sin el, se produce OOM en GPUs de 16-24 GB.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado recae en el desplegador.

## Enlaces

- Repo Hugging Face: https://huggingface.co/master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base no cuantizado: https://huggingface.co/master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Shard PLE compartido: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Shared-Engram-PLE
- Variante flagship con vision: https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-GGUF
- Variante para 6 GB: https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-Strata
- Dataset de benchmarks del autor: https://huggingface.co/datasets/master-is-six/Qwen4-Showstopper-and-ComputerUse-Bench
