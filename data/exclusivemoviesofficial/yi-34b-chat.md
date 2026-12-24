# ExclusiveMoviesOfficial/Yi-34B-Chat

## Resumen

Yi-34B-Chat es la variante conversacional del modelo Yi-34B, desarrollado por 01.AI, un LLM denso de tipo transformer con 34.388.917.248 parametros entrenado desde cero sobre un corpus multilingue de 3 billones (3T) de tokens. Esta pensado para generacion de texto y dialogo, con enfasis en razonamiento, comprension lectora y conocimiento general, y soporte bilingue chino-ingles.

Este repositorio concreto (`ExclusiveMoviesOfficial/Yi-34B-Chat`) es una republicacion de los pesos originales de `01-ai/Yi-34B-Chat` en la revision `cf02cb50f2a03dead2fe205766a1c5598a90bf80`, realizada por EXCLUSIVE MOVIES LTD. Segun la propia model card, los 23 archivos comparados por sha256 y hashes de LFS son identicos byte a byte a los del repositorio fuente, salvo la propia tarjeta; no se ha realizado entrenamiento, ajuste fino ni evaluacion alguna por parte de esa organizacion.

La relevancia de este modelo radica en que Yi-34B-Chat es uno de los modelos densos abiertos de ~34B con licencia Apache 2.0 y ventana de contexto larga (200.000 tokens en la version base, segun la documentacion de 01.AI), lo que lo hace util para pipelines de razonamiento y conversacion de largo alcance sin depender de APIs propietarias. Los pesos pesan unos 68,8 GB en safetensors (aproximadamente 10,3 GB por shard en fp16, con ~9 shards), por lo que su despliegue en produccion requiere cuantizacion o GPUs de 80 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso causal (Llama-compatible) |
| Parametros totales | 34.388.917.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (documentada por el autor original en 200.000 tokens para la serie Yi-34B) |
| Tipos de cuantizacion | no disponible en la info del Hub; mencionadas en la model card las secciones estandar de cuantizacion de llama.cpp/GGUF (INT4/INT8, AWQ, GPTQ en formatos comunitarios) |
| Idiomas soportados | no disponible en metadatos del Hub; la model card del autor original lo describe como bilingue chino-ingles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 68,8 GB |
| Pipeline | text-generation |
| Descargas / likes | 112 / 0 |
| Fecha de creacion / actualizacion | 2026-12-06 / 2026-12-23 |

## Arquitectura y entrenamiento

Yi-34B-Chat es un transformer denso de tipo decoder-only con 34.388.917.248 parametros, disenado con arquitectura compatible con la familia Llama (`model_type: llama`), lo que permite su carga en herramientas estandar como vLLM, llama.cpp, Ollama o Text Generation Inference. Es un modelo denso, no mezcla de expertos, por lo que todos los parametros se activan en cada token.

Segun la model card de 01.AI, los modelos Yi se entrenaron desde cero sobre un corpus multilingue de 3T de tokens y la variante Chat incorpora una fase de alineacion conversacional (SFT y optimizacion de preferencias). El informe tecnico de Yi (arXiv:2403.04652) detalla el regimen de entrenamiento, la obtencion de la longitud de contexto larga mediante extrapolacion de RoPE y las estrategias de ajuste de la version chat. Esta ficha no dispone de datos verificados sobre la composicion del dataset, el numero exacto de tokens de SFT/RLHF ni el uso de DPO o RLHF, por lo que esos extremos se dejan como no disponibles.

## Capacidades

- Generacion de texto y dialogo multi-turno en modo conversacional, con plantilla de chat propia de la serie Yi.
- Razonamiento, comprension lectora y conocimiento general; la model card original cita resultados competitivos en benchmarks de razonamiento y en AlpacaEval (posicion 2 en su momento, por detras de GPT-4 Turbo).
- Soporte de codigo y matematicas en el uso general del modelo, segun su informe tecnico.
- Capacidades bilingues chino-ingles inherentes al diseno de la serie Yi.
- Soporte de generacion condicionada a contexto largo, habilitando tareas sobre documentos extensos.
- Disponibilidad de etiquetas think opcionales en variantes de la familia Yi (no confirmado para este checkpoint concreto; la model card no las explicita).
- No se ha documentado soporte de vision, audio, tool calling ni agentes en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno en chino e ingles con un contexto muy amplio, permitiendo mantener el historial completo de una incidencia sin recortes agresivos, gracias a su ventana de contexto extendida de la familia Yi.
- Asistente interno sobre documentacion tecnica: para consultar manuales o bases de conocimiento extensas en un solo prompt, aprovechando la capacidad de manejar contextos muy largos y el razonamiento sobre material en ingles y chino.
- Generacion y revision de codigo en entornos de desarrollo: aunque no se documenta tool calling, el modelo puede usarse para sugerencias, explicaciones y correccion de fragmentos de codigo integrado en herramientas de desarrollo mediante inferencias puntuales.
- Analisis y resumen de informes largos: procesamiento de articulos, contratos o informes de decenas de miles de tokens, extrayendo conclusions y resumiendo en un modelo open-weights sin dependencia de APIs propietarias.
- Traduccion chino-ingles en pipelines de contenido: util para localizar documentacion tecnica o contenidos editoriales entre ambos idiomas.
- Base para ajuste fino (LoRA/QLoRA): al ser Apache 2.0 y compatible con Llama, se puede adaptar a dominios concretos (legal, salud, soporte) mediante fine-tuning en GPUs de 80 GB o inferencia cuantizada para prototipado.
- Evaluacion de agentes y sistemas de razonamiento en investigacion: uso como modelo de referencia en benchmarks academicos, dado su tamano permitido en configuraciones multi-GPU y su licencia permisiva.

## Benchmarks y rendimiento

La informacion proporcionada incluye las referencias de la model card original a resultados en AlpacaEval (posicion 2 en su momento, por detras de GPT-4 Turbo y por delante de GPT-4, Mixtral y Claude, segun texto de la tarjeta) y menciones a benchmarks de la serie Yi; sin embargo, no se aportan cifras concretas verificables tabla por tabla (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Memoria de video recomendada para inferencia en fp16/bf16: aproximadamente 69 GB solo para pesos, mas overhead de activaciones y KV cache; se recomienda un nodo con 2x A100/H100 de 80 GB o equivalente.
- Cuantizacion de 8 bits (INT8): ~34-36 GB de VRAM; cabe en una A100 40 GB o 2x RTX 4090 con tensor parallelism.
- Cuantizacion de 4 bits (INT4/GGUF): ~18-20 GB de VRAM; cabe en una RTX 4090 24 GB, RTX A6000 48 GB o Mac con 32 GB de memoria unificada o superior.
- GPU recomendadas: A100 80 GB, H100 80 GB, H200 para despliegue fp16; 2x RTX 4090 24 GB o una RTX 6000 Ada para 4-8 bits; 1x RTX 4090 24 GB con cuantizacion 4-bit para un solo usuario.
- Opciones de despliegue: vLLM, Text Generation Inference (TGI), llama.cpp, Ollama (formatos GGUF comunitarios), ademas de las herramientas listadas en la model card original (pip, docker, conda-lock, Web demo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependen fuertemente de la cuantizacion y el hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Yi-34B-Chat (01.AI) | 34,4B denso | 200K (familia) | Apache 2.0 | Hub / ModelScope / WiseModel | Bilingue chino-ingles; segundo en AlpacaEval en su lanzamiento |
| Yi-34B-Base (01.AI) | 34,4B denso | 200K (familia) | Apache 2.0 | Hub / ModelScope | Version base sin alineacion conversacional |
| Llama-2-70B-Chat (Meta) | 70B denso | 4K | Llama 2 Community License | Hub / AWS / Azure | Mayor tamano, no Apache 2.0, contexto corto |
| Mixtral-8x7B-Instruct (Mistral AI) | 46,7B totales, ~12,9B activos | 32K | Apache 2.0 | Hub / la Plateforme | MoE; mas rapido en inferencia, menor contexto que Yi |
| Qwen-72B-Chat | 72,7B denso | 32K | Apache 2.0 | Hub / ModelScope | Bilingue chino-ingles, mayor tamano |

Las cifras de rendimiento comparadas no estan disponibles en la informacion proporcionada; solo se dispone de la afirmacion de la model card original sobre la posicion en AlpacaEval.

## Limitaciones y advertencias

- Este repositorio es una copia exacta de terceros (`ExclusiveMoviesOfficial`) y no cuenta con soporte, trazabilidad de publicacion oficial ni mantenimiento por parte de 01.AI; para produccion se recomienda descargar los pesos desde el repositorio original `01-ai/Yi-34B-Chat`.
- El modelo puede alucinar hechos, especialmente en dominios especializados no presentes en su corpus de entrenamiento.
- Sesgos linguisticos y culturales propios de un modelo entrenado principalmente en chino e ingles; el rendimiento en castellano no esta documentado en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los avisos de la model card original sobre uso responsable y las limitaciones del modelo.
- La longitud de contexto efectiva real puede degradarse en tareas de recuperacion sobre posiciones muy alejadas del inicio del prompt, incluso si la ventana nominal es grande.
- No se documenta soporte oficial de tool calling ni de funcionamiento como agente autonomo; implementaciones en produccion que requieran function calling deberian validar el comportamiento con prompts y wrappers adecuados.
- El tamano del checkpoint (68,8 GB) hace inviable su uso sin cuantizacion en GPUs de consumo; el uso en dispositivos con poca memoria exige formatos GGUF/AWQ/GPTQ particulares y verificar su calidad.
- La model card original no garantiza un comportamiento libre de contenido nocivo; deben aplicarse filtros y politicas de moderacion en aplicaciones de cara al usuario.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/ExclusiveMoviesOfficial/Yi-34B-Chat
- Hugging Face (autor original): https://huggingface.co/01-ai/Yi-34B-Chat
- Organizacion 01.AI en Hugging Face: https://huggingface.co/01-ai
- Repositorio GitHub: https://github.com/01-ai/Yi
- Informe tecnico Yi (arXiv:2403.04652): https://arxiv.org/abs/2403.04652
- Model card original (referencia): https://huggingface.co/01-ai/Yi-34B-Chat/blob/main/README.md
- ModelScope: https://www.modelscope.cn/organization/01ai/
- WiseModel: https://wisemodel.cn/organization/01.AI
- Discusion GitHub: https://github.com/01-ai/Yi/discussions
- Discord de 01.AI: https://discord.gg/hYUwWddeAu
- Referencias arXiv adicionales citadas en la model card: arXiv:2311.16502 y arXiv:2401.11944
