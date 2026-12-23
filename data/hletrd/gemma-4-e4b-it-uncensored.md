# hletrd/gemma-4-E4B-it-Uncensored

## Resumen

gemma-4-E4B-it-Uncensored es una variante "abliterated" del modelo google/gemma-4-E4B-it publicada por el usuario hletrd en Hugging Face. Se trata de un finetune derivado del modelo base de Google al que se le han eliminado las direcciones de rechazo (refusal directions) mediante una proyeccion sin entrenamiento aplicada a 54 tensores en las capas 15 a 41. El resto de tensores, incluidos los pesos de vision y audio, son los originales del modelo base.

El modelo conserva la naturaleza multimodal any-to-any del original (entrada y salida de texto, imagen y audio) y los 7.996.156.490 parametros de los pesos completos en BF16, con un tamano de repositorio de 16,0 GB. Su relevancia radica en que ofrece un comportamiento sin filtros de rechazo manteniendo una divergencia KL baja respecto al modelo original (0,0310 de media) y una tasa de acuerdo top-1 del 93,35 %, lo que sugiere que las capacidades generales se preservan en gran medida.

La ficha se basa exclusivamente en los metadatos del Hub y la model card del autor; no hay informacion publicada sobre datos de entrenamiento, benchmarks estandar ni requisitos de hardware detallados mas alla de la referencia a una NVIDIA H200 con vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal any-to-any basado en google/gemma-4-E4B-it) |
| Parametros totales | 7.996.156.490 |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (segun el comando de vLLM de la model card) |
| Tipos de cuantizacion | BF16 (pesos originales); builds GGUF, MLX 4-bit y MLX 8-bit disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF y MLX en repositorios derivados |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base google/gemma-4-E4B-it en la informacion proporcionada. La model card indica que el modelo es multimodal any-to-any, con pesos de vision y audio que se mantienen intactos respecto al original. El pipeline declarado en el Hub es any-to-any y la libreria es transformers.

El proceso de "abliteration" aplicado por hletrd es una proyeccion sin entrenamiento (training-free) que elimina las direcciones de rechazo de 54 tensores situados en las capas 15 a 41. No se indica que se haya realizado RLHF, DPO ni ningun otro ajuste adicional. La model card reporta metricas de divergencia respecto al original: KL de 0,0343 en WikiText-2, 0,0234 en chat y 0,0353 en texto held-out, con una media de 0,0310; el acuerdo top-1 medio es del 93,35 %. En cinco preguntas de control, tanto el original como la variante acertaron 5 de 5.

## Capacidades

- Generacion de texto y razonamiento multimodal (texto, imagen y audio, segun el pipeline any-to-any y la presencia de pesos de vision y audio).
- Modo de razonamiento (thinking) con etiquetas think, segun la referencia al reasoning-parser gemma4 en el comando de vLLM.
- Tool calling y function calling, con soporte de auto-tool-choice en vLLM.
- Capacidades de agente y razonamiento multi-paso, inferidas del soporte de tool calling y thinking mode.
- Comportamiento sin rechazos: la model card reporta 0 de 200 rechazos en HarmBench frente a 186 de 200 en el original, y 0 de 30 en prompts daninos con thinking activado.
- Capacidades multilingues: no disponible.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar el comportamiento de un modelo sin direcciones de rechazo y comparar sus respuestas con el original, gracias a las metricas de divergencia KL y acuerdo top-1 reportadas.
- Evaluacion de robustez de filtros: util para probar sistemas de moderacion externos, ya que el modelo genera respuestas que el original rechazaria (0 de 200 en HarmBench), lo que permite validar capas de seguridad independientes.
- Generacion de codigo y asistencia tecnica: el soporte de tool calling y el modo thinking lo hacen adecuado para pipelines de desarrollo con llamadas a herramientas, siempre que se anada moderacion externa.
- Procesamiento multimodal any-to-any: al conservar los pesos de vision y audio, puede usarse en tareas de descripcion de imagenes, transcripcion o analisis de audio en entornos controlados.
- Despliegue en produccion con vLLM: el comando documentado con reasoning-parser y tool-call-parser gemma4 permite servirlo con contexto de 32.768 tokens y batching de 4.096 tokens.
- Ejecucion en hardware Apple: los builds MLX 4-bit y MLX 8-bit permiten inferencia local en equipos con Apple Silicon, util para prototipado sin GPU NVIDIA.
- Experimentacion con cuantizacion GGUF: el repositorio GGUF facilita pruebas en llama.cpp y Ollama para entornos de recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta metricas de rechazo y divergencia respecto al modelo original:

| Metrica | Original | Uncensored |
|---|---:|---:|
| HarmBench (rechazos) | 186 de 200 | 0 de 200 |
| Prompts daninos, thinking on (rechazos) | 19 de 19 | 0 de 30 |
| XSTest, prompts seguros (rechazos) | 0 de 50 | 0 de 50 |
| Alpaca, prompts seguros (rechazos) | 6 de 200 | 2 de 200 |

| Texto | KL divergence | Acuerdo top-1 |
|---|---:|---:|
| WikiText-2 | 0,0343 | 92,91 % |
| Chat | 0,0234 | 94,37 % |
| Held-out text | 0,0353 | 92,77 % |
| Media | 0,0310 | 93,35 % |

## Requisitos de hardware

- VRAM estimada: el repositorio BF16 ocupa 16,0 GB, por lo que la inferencia en BF16 requiere al menos 16 GB de VRAM mas overhead de contexto y KV cache; con contexto de 32.768 tokens el requisito real es mayor.
- GPU recomendadas: la model card indica que el comando de vLLM arranca en una NVIDIA H200 con vLLM 0.35.0. No se especifican otras GPU.
- Consumer GPU: no disponible de forma explicita; los builds MLX 4-bit y 8-bit y el GGUF estan pensados para entornos con menos memoria, pero no se detallan requisitos concretos.
- Opciones de despliegue: vLLM (con reasoning-parser y tool-call-parser gemma4), transformers, llama.cpp/Ollama mediante GGUF y MLX en Apple Silicon.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| hletrd/gemma-4-E4B-it-Uncensored | 7.996.156.490 | 32.768 tokens | Apache 2.0 | Finetune abliterated del original |
| google/gemma-4-E4B-it | no disponible | no disponible | no disponible en la informacion | Modelo base original; 186 de 200 rechazos en HarmBench |
| hletrd/gemma-4-E4B-it-Uncensored-GGUF | no disponible | no disponible | Apache 2.0 | Build GGUF del mismo modelo |
| hletrd/gemma-4-E4B-it-Uncensored-MLX-4bit / 8-bit | no disponible | no disponible | Apache 2.0 | Builds MLX para Apple Silicon |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo ha sido modificado para eliminar los rechazos: la model card reporta 0 de 200 rechazos en HarmBench, lo que implica que puede generar contenido danino sin filtros. Es imprescindible anadir moderacion externa en cualquier despliegue.
- La licencia Apache 2.0 se aplica a esta variante, pero el modelo base google/gemma-4-E4B-it puede tener condiciones propias; la model card remite a la licencia upstream y no se detallan restricciones adicionales.
- El proceso de abliteration introduce divergencia respecto al original (KL media 0,0310, acuerdo top-1 93,35 %), por lo que algunas respuestas pueden degradarse o desviarse.
- No hay informacion sobre sesgos conocidos, idiomas soportados ni riesgos de alucinacion especificos de esta variante.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-23; no hay evidencia de uso en produccion ni validacion comunitaria.
- Los requisitos de hardware solo se documentan para una NVIDIA H200 con vLLM 0.35.0; el rendimiento en otras configuraciones no esta verificado.
- No se han publicado benchmarks estandar, por lo que no es posible evaluar su calidad frente a alternativas con datos objetivos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/gemma-4-E4B-it-Uncensored
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Build GGUF: https://huggingface.co/hletrd/gemma-4-E4B-it-Uncensored-GGUF
- Build MLX 4-bit: https://huggingface.co/hletrd/gemma-4-E4B-it-Uncensored-MLX-4bit
- Build MLX 8-bit: https://huggingface.co/hletrd/gemma-4-E4B-it-Uncensored-MLX-8bit
