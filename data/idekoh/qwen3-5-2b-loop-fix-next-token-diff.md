# idekoh/Qwen3.5-2B-loop-fix-next-token-diff

## Resumen

Qwen3.5-2B-loop-fix-next-token-diff es un modelo derivado de Qwen/Qwen3.5-2B publicado por el usuario idekoh, entrenado durante 300 pasos sobre la "diferencia de siguiente token" (next-token diff) generada al aplicar una edicion de pesos tipo loop-fix sobre el modelo Qwen3.5-0.8B. En lugar de transferir los pesos editados del modelo pequeno, el entrenamiento destila el efecto de esa edicion en las predicciones de siguiente token sobre texto plano, de modo que el modelo de 2B aprende el cambio de comportamiento sin necesitar los pesos del 0.8B.

La relevancia de esta ficha radica en que documenta una tecnica de edicion de modelos por destilacion de diferencias de prediccion, aplicada a un modelo de ~1.88 mil millones de parametros con licencia Apache-2.0. El autor reporta mejoras sustanciales en MATH-500 y en benchmarks de codigo (HumanEval+, MBPP+) respecto al modelo base Qwen3.5-2B, lo que convierte a este modelo en un caso de estudio de transferencia de ediciones de pesos entre escalas.

El modelo se distribuye en formato safetensors con arquitectura qwen3_5_text, un tamano de repositorio de 3.8 GB y 28 descargas en el momento de la consulta. La informacion disponible sobre contexto, cuantizaciones e idiomas es limitada, por lo que varios campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5_text (transformer decoder-only, segun tag del Hub; detalles internos no disponibles) |
| Parametros totales | 1.881.825.088 (~1.88B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no indicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (la edicion subyacente es CC BY 4.0) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B y se entrena durante 300 pasos sobre el dataset idekoh/next-token-diffs, concretamente sobre el archivo `files/loop_random_text`. Ese dataset registra como una edicion de pesos aplicada a Qwen3.5-0.8B (un "loop fix" generado por GPT-6 Astra, documentado en el repositorio RikiyaT/lm_understand-logs bajo CC BY 4.0) altera las predicciones de siguiente token del modelo de 0.8B sobre texto plano. El modelo de 2B aprende esa diferencia de predicciones, es decir, se distila el efecto de la edicion sin transferir los pesos del modelo pequeno.

La innovacion tecnica es el propio mecanismo de transferencia: en vez de copiar pesos o aplicar ediciones directas, se usa la diferencia de distribuciones de siguiente token como senal de entrenamiento supervisado. El autor indica que este es el primero de dos entrenamientos descritos en el blog post "You Can Move Weight Edits from a Tiny LLM to Models up to 64x Bigger"; el segundo entrenamiento obtiene 87.60% en MATH-500, y el post reporta la media de ambos (87.5%). No se dispone de informacion sobre el dataset de preentrenamiento original, el uso de RLHF/DPO ni detalles de la funcion de perdida mas alla de lo indicado.

## Capacidades

- Generacion de texto autoregresiva en el dominio del modelo base Qwen3.5-2B.
- Razonamiento matematico: el autor reporta mejoras notables en MATH-500 respecto al base (87.45% frente a 67.7% con presence penalty 1.5, y 86.2% frente a 45.4% sin presence penalty).
- Generacion de codigo: mejoras reportadas en HumanEval+ (68.3% frente a 57.6%) y MBPP+ (61.0% frente a 52.3%).
- Capacidades heredadas del modelo base Qwen3.5-2B (tool calling, agentes, multilingue): no verificadas de forma independiente en la informacion disponible; deben asumirse solo en la medida en que el modelo base las soporte y el entrenamiento de 300 pasos no las degrade.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion proporcionada.

## Casos de uso

- Evaluacion de tecnicas de edicion de modelos: el modelo sirve como referencia reproducible para investigar si una edicion de pesos aplicada a un modelo pequeno (0.8B) puede transferirse a uno mas grande (2B) mediante destilacion de diferencias de siguiente token, sin acceso a los pesos del pequeno.
- Razonamiento matematico en entornos con recursos limitados: con ~1.88B de parametros y mejoras reportadas en MATH-500, es candidato para resolver problemas matematicos en GPUs de consumo o en entornos con VRAM restringida, donde modelos de mayor tamano no caben.
- Asistencia de programacion ligera: las mejoras en HumanEval+ y MBPP+ lo hacen util para autocompletado o generacion de funciones en IDE y pipelines de revision, siempre que se valide en el dominio concreto de codigo del usuario.
- Investigacion sobre destilacion de comportamiento: el dataset idekoh/next-token-diffs y el repositorio de codigo permiten reproducir el pipeline y extenderlo a otras ediciones o escalas, por ejemplo transferir ediciones de 0.8B a modelos de hasta 64x mas grandes segun el titulo del post.
- Fine-tuning posterior con LoRA/QLoRA: al ser un modelo de ~1.88B con licencia Apache-2.0 y pesos safetensors, es adecuado como base para ajustes especificos de dominio en una sola GPU de 24 GB.
- Servicio de inferencia en produccion con vLLM o TGI: el tamano permite desplegar el modelo en una GPU A10G/L4/4090 con throughput razonable, aunque no se han publicado cifras de latencia ni throughput en la informacion disponible.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card, comparando con Qwen3.5-2B:

| Benchmark | Qwen3.5-2B | Este modelo |
|---|---|---|
| MATH-500 (temp 0.6, presence penalty 1.5, 4 muestras, 32.768 tokens) | 67.7% | 87.45% |
| MATH-500 sin presence penalty | 45.4% | 86.2% |
| HumanEval+ | 57.6% | 68.3% |
| MBPP+ | 52.3% | 61.0% |

El segundo entrenamiento descrito en el blog obtiene 87.60% en MATH-500; el post reporta la media de los dos entrenamientos, 87.5%. No se han publicado en la informacion disponible resultados de MMLU, GSM8K ni otros benchmarks adicionales.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3.8 GB en bfloat16 (coincide con el tamano del repo de 3.8 GB); en cuantizacion de 8 bits rondaria los 2 GB y en 4 bits alrededor de 1.2-1.5 GB, aunque el autor no publica cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bfloat16 con margen para el contexto; A100, H100, L40S, A10G, L4, RTX 4090, RTX 3090 y RTX 4080 son adecuadas.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090 en bfloat16; en GPUs de 8 GB seria recomendable cuantizar.
- Opciones de despliegue: transformers (ejemplo oficial en la model card con `AutoModelForCausalLM` y `torch_dtype="bfloat16"`), vLLM, TGI y llama.cpp/Ollama si se generan cuantizaciones GGUF (no publicadas por el autor).
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MATH-500 | HumanEval+ | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.5-2B (base) | ~1.88B | no disponible | 67.7% (con presence penalty) | 57.6% | Apache-2.0 | Hugging Face |
| Qwen3.5-2B-loop-fix-next-token-diff | ~1.88B | no disponible | 87.45% | 68.3% | Apache-2.0 | Hugging Face |
| Qwen3.5-0.8B | no disponible | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La comparativa se limita a la familia Qwen3.5 porque la informacion proporcionada no incluye datos de otros modelos de tamano similar. El modelo de 0.8B aparece como origen de la edicion transferida, pero no se dispone de sus puntuaciones en los benchmarks reportados.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; al derivar de Qwen3.5-2B hereda los del modelo base, que no se detallan en la informacion disponible.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad ni de tasas de alucinacion; el entrenamiento de 300 pasos sobre diferencias de siguiente token podria alterar comportamientos fuera del dominio del dataset de edicion.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan disponibles en la informacion proporcionada; no deben asumirse sin consultar la model card del modelo base Qwen3.5-2B.
- Restricciones de licencia: los pesos se publican bajo Apache-2.0, pero la edicion subyacente (loop fix de GPT-6 Astra) es CC BY 4.0 y requiere atribucion a Ide, Takehi, Minesawa, Takezaki, Fukuhara, Kataoka y Satoh (2026) segun la cita de la model card.
- Caveats para produccion: el modelo tiene 28 descargas y 0 likes en el momento de la consulta, sin pipeline declarado ni evaluaciones independientes; las mejoras reportadas proceden del propio autor y no han sido replicadas externamente. El entrenamiento de solo 300 pasos sugiere un ajuste acotado que conviene validar en el dominio de uso antes de desplegarlo.
- No se han publicado cuantizaciones oficiales ni resultados de latencia/throughput, lo que complica la planificacion de despliegues en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/idekoh/Qwen3.5-2B-loop-fix-next-token-diff
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de diferencias de siguiente token: https://huggingface.co/datasets/idekoh/next-token-diffs
- Blog post del autor: https://kohsukeide.github.io/blog/posts/weight-edit-files/
- Repositorio de codigo: https://github.com/KohsukeIde/next-token-diffs
- Repositorio de la edicion original (loop fix): https://github.com/RikiyaT/lm_understand-logs
- Blog "Sparks of Weight-Space Programming": https://rikiyat.github.io/blog/weight-space-programming/
