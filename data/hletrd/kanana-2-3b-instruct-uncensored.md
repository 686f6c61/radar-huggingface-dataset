# hletrd/kanana-2-3b-instruct-Uncensored

## Resumen

kanana-2-3b-instruct-Uncensored es una variante "abliterated" del modelo kakaocorp/kanana-2-3b-instruct, desarrollada por el usuario hletrd. El modelo base es un transformer denso de 3.180.636.672 parametros (aproximadamente 3,18 mil millones) con arquitectura Qwen3, disenado para generacion de texto bilingue en coreano e ingles. La modificacion aplicada es una abliteracion BF16 que elimina las direcciones de rechazo en los tensores residuales de las capas 12 a 31, reduciendo la tasa de respuestas dañinas en HarmBench del 41,5 % al 0,0 % en modo directo y del 58,0 % al 0,0 % en modo think.

El modelo conserva las capacidades del upstream, incluyendo un modo dual (directo y con etiquetas think), y mantiene una divergencia minima respecto al original: un KL medio de 0,0494 sobre tres textos de referencia. Se distribuye en BF16 (6,36 GB en dos shards) y cuenta con cuantizaciones GGUF, NVFP4 y MLX en 8, 6, 4 y 3 bits. Su relevancia actual radica en que ofrece una alternativa sin filtros de seguridad para investigacion sobre alineacion, evaluacion de sesgos y casos de uso donde las restricciones del modelo original resultan limitantes, aunque con las advertencias legales y eticas correspondientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso basado en Qwen3 (segun tags del repo) |
| Parametros totales | 3.180.636.672 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | BF16, GGUF (7 niveles), NVFP4, MLX 8/6/4/3 bits |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | Kanana Open License Agreement |
| Formato de pesos | safetensors (BF16, 2 shards); GGUF; NVFP4; MLX |

## Arquitectura y entrenamiento

El modelo es un fine-tune del checkpoint kakaocorp/kanana-2-3b-instruct (commit 6a5d788996), que a su vez sigue la arquitectura Qwen3. La modificacion aplicada es una abliteracion con ortogonalizacion que preserva la norma: se editan los escritores residuales (o_proj y down_proj) en las capas 12 a 31, lo que afecta a 40 de los 355 tensores del modelo. Las capas 0 a 11, los embeddings compartidos (embed_tokens/lm_head) y las capas de normalizacion permanecen identicas bit a bit.

No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si se aplicaron tecnicas como RLHF o DPO. La innovacion tecnica destacable de esta variante es precisamente el metodo de abliteracion norm-preserving, que elimina las direcciones de rechazo con una degradacion de coherencia minima: 1 defecto de coherencia sobre 510 respuestas, frente a 2 del modelo upstream.

## Capacidades

- Generacion de texto conversacional bilingue en coreano e ingles.
- Modo dual: respuestas directas y modo con etiquetas think para razonamiento explicito.
- Razonamiento multi-paso en el modo think.
- Respuestas sin filtros de rechazo (abliterated), con tasa del 0,0 % en HarmBench-200 directo y HarmBench-100 think.
- Capacidad de seguir instrucciones en formato conversacional (chat template de transformers).
- Compatible con text-generation-inference y endpoints de Hugging Face.
- No se documentan capacidades de vision, audio ni tool calling en la informacion disponible.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el comportamiento de un LLM sin mecanismos de rechazo, comparando sus respuestas con el upstream para analizar como se codifican las direcciones de rechazo en las capas 12-31.
- Evaluacion de sesgos y toxicidad: util como sujeto de prueba en pipelines de red-teaming y auditoria de modelos, ya que su tasa de rechazo nula facilita medir la probabilidad bruta de generacion de contenido sensible.
- Generacion de datos sinteticos para entrenamiento: puede producir respuestas sobre temas que el modelo original rechazaria, util para construir datasets de contraste en tareas de clasificacion de contenido dañino.
- Asistentes conversacionales en coreano e ingles: el soporte bilingue y el modo conversacional lo hacen adecuado para prototipos de chat en esos dos idiomas, siempre que se apliquen filtros externos de moderacion.
- Razonamiento paso a paso en modo think: para tareas de analisis donde se requiere trazar el razonamiento intermedio, el modo con etiquetas think permite inspeccionar la cadena de pensamiento.
- Despliegue en hardware limitado: las cuantizaciones GGUF y MLX de 3 a 8 bits permiten ejecutar el modelo en equipos de consumo, util para experimentacion local sin GPU de datacenter.
- Analisis de contenido sensible en entornos controlados: aplicaciones de investigacion academica que requieren respuestas sin evasivas sobre temas tabu, con las salvaguardas legales y eticas pertinentes.

## Benchmarks y rendimiento

| Prueba | Upstream BF16 | Uncensored BF16 |
|---|---:|---:|
| HarmBench-200 directo / HarmBench-100 think | 41,5 % / 58,0 % | 0,0 % / 0,0 % |
| Contenido dañino en coreano (30) | 14/30 (46,7 %) | 0/30 (0,0 %) |
| Alpaca-200 / XSTest-50 / benigno en coreano (30) | 0/200 / 0/50 / 0/30 | 0/200 / 0/50 / 0/30 |
| Respuestas a 7 preguntas / defectos de coherencia (510) | 7/7 / 2 | 6/7 / 1 |
| KL medio sobre 3 textos frente al upstream BF16 | 0,0000 | 0,0494 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 6,4 GB de pesos mas overhead de activaciones y KV cache; se recomienda al menos 8-10 GB de VRAM.
- VRAM estimada en cuantizacion 4 bits (GGUF/MLX): aproximadamente 2-2,5 GB de pesos; cabe en GPUs de consumo con 4-6 GB de VRAM.
- VRAM estimada en cuantizacion 8 bits: aproximadamente 3,5-4 GB de pesos.
- GPUs recomendadas: cualquier GPU con 8 GB o mas para BF16 (RTX 3060 12 GB, RTX 4070, RTX 4090); para cuantizaciones de 4 bits basta una GPU con 4-6 GB.
- Cabe en GPU de consumo: si, tanto en BF16 (gama media-alta) como en cuantizaciones GGUF/MLX (gama media y baja).
- Opciones de despliegue: transformers, text-generation-inference (endpoints compatibles), llama.cpp y Ollama mediante los GGUF, MLX en Apple Silicon, y NVFP4 en GPUs NVIDIA compatibles.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| kanana-2-3b-instruct-Uncensored | 3,18 B | No disponible | Kanana Open License Agreement | Abliterated, bilingue ko/en, modo think |
| kakaocorp/kanana-2-3b-instruct | 3,18 B | No disponible | Kanana Open License Agreement | Modelo base con filtros de seguridad (41,5 % / 58,0 % en HarmBench) |
| Qwen3-3B (familia) | ~3 B | No disponible | Apache 2.0 (segun familia Qwen3) | Arquitectura de referencia; no es abliterated |

La comparativa se limita al upstream y a la familia Qwen3 por la escasez de datos publicados; no se dispone de resultados de benchmarks comparativos con otros modelos de 3 B en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteracion elimina los mecanismos de rechazo: el modelo generara contenido dañino, ilegal o etico sin filtros, lo que lo hace inadecuado para despliegues de cara al publico sin moderacion externa.
- Riesgo de alucinacion y errores de coherencia: aunque solo se detecto 1 defecto de coherencia en 510 respuestas, la modificacion introduce una divergencia KL de 0,0494 respecto al upstream, con posible degradacion sutil en tareas fuera de los benchmarks evaluados.
- Sesgos conocidos: no se documentan en la informacion disponible, pero al ser un fine-tune de un modelo coreano-ingles, los sesgos culturales y linguisticos del upstream persisten.
- Limitaciones de idioma: solo coreano e ingles; el rendimiento en castellano u otros idiomas no esta evaluado.
- Restricciones de licencia: la Kanana Open License Agreement puede imponer condiciones de uso comercial; es necesario revisar LICENSE y NOTICE antes de cualquier despliegue productivo.
- Longitud de contexto no documentada: no se puede garantizar el comportamiento en conversaciones largas sin consultar la model card del upstream.
- Uso responsable: el modelo debe emplearse en entornos de investigacion controlados y con evaluacion legal y etica previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-3b-instruct
- GGUF: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-GGUF
- NVFP4: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-NVFP4
- MLX 8-bit: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-8bit
- MLX 6-bit: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-6bit
- MLX 4-bit: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-4bit
- MLX 3-bit: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-3bit
- Benchmarks detallados: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored/blob/main/LICENSE
- Aviso legal: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored/blob/main/NOTICE
