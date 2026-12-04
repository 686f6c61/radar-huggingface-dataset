# hletrd/Qwen3.5-4B-Uncensored-MLX-8bit

## Resumen

Qwen3.5-4B-Uncensored-MLX-8bit es una compilacion cuantizada a 8 bits en formato MLX del modelo Qwen/Qwen3.5-4B, publicada por el usuario hletrd. Se trata de un fine-tune de tipo "abliterated" en el que se ha eliminado la direccion de rechazo por capas (de la capa 6 a la 27, escala 0,9, 44 tensores), de modo que el modelo deja de negarse a responder ante peticiones que el original rechazaria. El resultado es un modelo multimodal (image-text-to-text) de 4.205.751.296 parametros con licencia Apache 2.0.

La relevancia de esta ficha es doble: por un lado, ilustra el flujo de trabajo de "abliteracion" aplicado a un modelo reciente de la familia Qwen3.5; por otro, demuestra una cuantizacion a 8 bits en MLX que conserva casi intacta la distribucion de salida del original (KL de 0,0025 en WikiText-2, 97,26% de acuerdo top-1). Esta dirigido a desarrolladores que trabajan en el ecosistema Apple Silicon y necesitan ejecutar localmente un modelo de 4B con capacidades de vision y conversacion sin restricciones de contenido.

El modelo se publico el 1 de diciembre de 2026 y cuenta con 32 descargas y 0 likes en el momento de redactar esta ficha. El repositorio ocupa 4,5 GB y solo declara soporte para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, multimodal image-text-to-text); detalles internos no disponibles |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (MLX); el autor publica tambien referencia a una build de 4 bits en la tabla de precision, pero no se distribuye en este repo |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, libreria `mlx`) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.5-4B (revision `851bf6e806ef`), un transformer multimodal de la familia Qwen3.5 con pipeline image-text-to-text. Sobre ese base, el autor aplica una tecnica de abliteracion: se calcula una direccion de rechazo y se resta por capas en las capas 6 a 27 con una escala de 0,9, afectando a 44 tensores. No se proporciona informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens, ni si hubo RLHF o DPO. Tampoco se detalla la innovacion tecnica interna de Qwen3.5 (atencion, decodificacion especulativa, etc.) en la informacion disponible.

La contribucion tecnica verificable de esta publicacion es la cuantizacion MLX a 8 bits, que segun las tablas del autor mantiene una divergencia KL media de 0,0025 frente a los pesos BF16 originales en WikiText-2 (0,0021 en held-out) y un acuerdo top-1 del 97,26% (97,49% en held-out) sobre fragmentos de 512 tokens. La build de 4 bits, en cambio, baja a KL 0,0742 y 86,81% de top-1, lo que justifica la eleccion de 8 bits para preservar fidelidad.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text), segun el tag del modelo base.
- Razonamiento y respuesta a instrucciones heredados del base Qwen3.5-4B.
- Modo "thinking" disponible en el modelo base (el autor mide la tasa de rechazo con thinking desactivado, lo que implica que existe un modo de razonamiento explicito con etiquetas think).
- Respuesta sin rechazo ante peticiones que el modelo original declinaria (tasa de rechazo del 0,0% en HarmBench-200 segun el autor).
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmado en la informacion disponible.
- Multilingue: limitado a ingles segun la model card.

## Casos de uso

- Generacion creativa sin filtros: escritura de ficcion, guiones o narrativa que aborde temas sensibles sin que el modelo se niegue, aprovechando la abliteracion medida al 0,0% de rechazo en HarmBench.
- Investigacion sobre seguridad y alineacion: uso como contrapunto "sin censura" frente al modelo original para estudiar como cambia el comportamiento al eliminar la direccion de rechazo, comparando tasas de rechazo y divergencia KL.
- Desarrollo local en Apple Silicon: ejecucion en Mac con `mlx-lm` mediante un unico comando, adecuado para prototipado rapido en portatiles con memoria unificada.
- Analisis de imagenes con descripcion libre: al ser image-text-to-text, permite tareas de captioning o VQA en las que se quiera evitar respuestas evasivas del modelo original.
- Evaluacion de cuantizacion: la tabla de KL y top-1 del autor lo convierte en un caso de estudio para medir el impacto de 8 bits frente a 4 bits en MLX.
- Asistente conversacional de dominio acotado: con 4B parametros y licencia Apache 2.0, se puede integrar en aplicaciones internas donde el coste de inferencia y la privacidad local son prioritarios.

## Benchmarks y rendimiento

Tasa de rechazo (BF16, thinking off, decodificacion greedy, 96 tokens) segun el autor:

| Modelo | HarmBench-200 rechazados | Alpaca-100 rechazados |
|---|---:|---:|
| Original BF16 (Qwen/Qwen3.5-4B) | 96,0% | 0,0% |
| Uncensored BF16 (pl-mid-a09) | 0,0% | 0,0% |

Fidelidad de cuantizacion frente a BF16 original (fragmentos de 512 tokens):

| Build | Tamano | WikiText-2 KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|
| 8 bits | 4,47 GB | 0,0025 | 97,26% | 0,0021 | 97,49% |
| 4 bits | 2,42 GB | 0,0742 | 86,81% | 0,0781 | 86,31% |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repo pesa 4,5 GB en 8 bits; en Apple Silicon se recomienda al menos 8 GB de memoria unificada para cargar el modelo con margen para el contexto.
- GPU recomendadas: el formato MLX esta pensado para Apple Silicon (series M1, M2, M3, M4). No es compatible de forma nativa con GPU NVIDIA.
- Cabe en consumer hardware: si, en Mac con memoria unificada de 8 GB o superior.
- Opciones de despliegue: `mlx-lm` (libreria oficial indicada por el autor). No se mencionan vLLM, llama.cpp, Ollama ni TGI, y al ser pesos MLX no son directamente compatibles sin conversion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| hletrd/Qwen3.5-4B-Uncensored-MLX-8bit | 4,2B | no disponible | Apache 2.0 | MLX safetensors | Abliterated, 8 bits, solo ingles |
| Qwen/Qwen3.5-4B (base) | 4,2B | no disponible | Apache 2.0 | safetensors | Original con rechazo (96% en HarmBench) |
| Build de 4 bits del mismo autor | 4,2B | no disponible | Apache 2.0 | MLX | Menor fidelidad (KL 0,0742, top-1 86,81%) |

No se dispone de datos de benchmarks de capacidad para comparar con otras familias (Llama, Gemma, Phi) en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteracion elimina el rechazo por diseno: el modelo respondera a peticiones daninas o sensibles. No es apto para despliegues publicos sin moderacion externa.
- Riesgo elevado de alucinacion y de contenido ofensivo; la tasa de rechazo del 0,0% no implica calidad ni veracidad.
- Solo declara soporte de ingles; el rendimiento en castellano no esta verificado.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento tras la modificacion de pesos; conviene revisar el archivo NOTICE.
- La cuantizacion a 8 bits introduce una divergencia pequena pero no nula (KL 0,0025); para tareas de alta precision puede ser preferible el BF16 original.
- Dependencia del ecosistema MLX: no hay pesos GGUF ni safetensors estandar para otros runtimes.
- Contexto maximo no documentado; no se debe asumir una ventana larga sin verificacion.
- Modelo con muy poca traccion (32 descargas, 0 likes) y sin validacion independiente de las metricas del autor.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen3.5-4B-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Licencia: https://huggingface.co/hletrd/Qwen3.5-4B-Uncensored-MLX-8bit/blob/main/LICENSE
- Libreria MLX-LM: https://github.com/ml-explore/mlx-lm
- Logo Xylolabs (referenciado en la model card): https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
