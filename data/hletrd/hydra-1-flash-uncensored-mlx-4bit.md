# hletrd/hydra-1-flash-Uncensored-MLX-4bit

## Resumen

hydra-1-flash-Uncensored-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo multimodal de Perplexity `perplexity-ai/hydra-1-flash`, publicada por el usuario `hletrd`. El modelo base es un MoE de 321.000 millones de parametros (8 de 288 expertos activos por token) post-entrenado a partir de GLM-5.3-Flash mediante aprendizaje por refuerzo asincrono orientado a investigacion web con agentes unicos y multiples. Esta version anade un proceso de abliteracion sin entrenamiento, aplicado en las capas 16 a 44, con el objetivo de reducir las respuestas negativas (refusals).

El repositorio pesa 182,03 GB distribuidos en 47 shards safetensors, un tamano que refleja las mezclas de precision usadas: expertos enrutados en 4 bits (grupo 64), capas densas y de atencion en 8 bits, y pesos de vision, normas y routers en BF16 o F32. Esta pensado para ejecutarse en Apple Silicon con al menos 256 GB de memoria unificada mediante `mlx-vlm`, con identificador de arquitectura `glm5_next`.

La relevancia ahora es doble: por un lado, el modelo base esta disenado para tareas de investigacion agentica con multiples pares, con resultados publicados por Vals AI que lo situan como el mejor modelo open-weight en Legal Research Bench v2; por otro, esta cuantizacion permite probar esas capacidades en hardware Apple sin GPU dedicada, aunque con un coste de memoria poco habitual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (identificador `glm5_next`), 288 expertos por capa y 8 activos por token; soporte multimodal imagen-texto |
| Parametros totales | 321B (segun model card del modelo base) |
| Parametros activos | 8 expertos de 288 por token (no se indica el numero exacto de parametros activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 4-bit para expertos enrutados (grupo 64), 8-bit para embeddings, `lm_head`, atencion, expertos compartidos y capas densas 0-2; BF16/F32 para vision, normas, hiper-conexiones y routers |
| Idiomas soportados | no disponible (la evaluacion hace referencia a ingles y coreano) |
| Licencia | MIT, con atribucion en NOTICE, coherente con el modelo base |
| Formato de pesos | safetensors (MLX), 47 shards, 182,03 GB |

## Arquitectura y entrenamiento

El modelo base, `perplexity-ai/hydra-1-flash`, es un MoE de 321B parametros con 288 expertos por capa y 8 activos por token, post-entrenado a partir de `zai-org/GLM-5.3-Flash`. El post-entrenamiento se realizo exclusivamente con RL puro: LoRA de rango 32, CISPO con centrado top-k de scores, entrenamiento de esfuerzo mixto y modelado de latencia de ruta critica y coste de herramientas. No hubo supervision sobre mensajes entre agentes. El entrenamiento cubrio unos 212.000 millones de tokens en 12.000 sandboxes, usando 1.000 NVIDIA GB300 durante aproximadamente cinco dias. Los pesos originales se publican en formato FP8-GPTQ fusionado.

Sobre esa base, esta variante aplica una proyeccion sin entrenamiento (abliteration) en las capas 16 a 44 para eliminar negativas. Ademas, la cuantizacion MLX emplea precision distinta segun el tipo de tensor: 4 bits en expertos enrutados, 8 bits en componentes criticos y BF16/F32 en vision y modulo de routers. La model card cita metricas de evaluacion en PyTorch de la cuantizacion contra el checkpoint FP8 desactivado a BF16.

## Capacidades

- Generacion de texto y procesamiento imagen-texto (pipeline `image-text-to-text`, con pesos de vision en BF16/F32).
- Razonamiento en modo agente y multi-paso, con niveles de esfuerzo (`low`, `high`, `max`, segun la evaluacion del modelo base).
- Uso de herramientas y ejecucion de codigo en un sandbox JavaScript, segun la documentacion del arnes de Perplexity.
- Coordinacion asincrona entre pares (K=1, K=4, con generalizacion zero-shot a K=8 y K=16) mediante un tablero de mensajes compartido.
- Investigacion web orientada a tareas legales y financieras, evaluada en Legal Research Bench v2 y Finance Agent v2.1.
- Capacidades multilingues parciales: la evaluacion cubre texto de retencion en ingles y coreano.
- Modo sin negativas (uncensored/abliterated) aplicado sobre capas 16-44.
- Etiquetas think disponibles en el formato de la model card del modelo base.

## Casos de uso

- Investigacion legal automatizada: el modelo base es el mejor open-weight en Legal Research Bench v2 (55,77% a 0,09 USD frente a 47,60% a 0,23 USD de GLM-5.3-Flash), por lo que esta cuantizacion sirve para experimentar con ese flujo en un Mac de 256 GB sin coste de API.
- Agentes financieros multi-paso: evaluado en Finance Agent v2.1 (63,52% a 0,06 USD), adecuado para pipelines de consulta, calculo y redaccion de informes donde importa el coste por tarea.
- Investigacion web con multiples pares: soporta coordinacion asincrona entre agentes con un tablero compartido, util para proyectos de busqueda exhaustiva con replanteamiento iterativo.
- Ejecucion de codigo en sandbox JavaScript: los agentes pueden validar hipotesis ejecutando scripts en el entorno que describe el arnes de Perplexity, sin salir del bucle de razonamiento.
- Prototipado en Apple Silicon: al estar en MLX y con pesos 4-bit en los expertos, permite iterar sobre prompts e imagenes en equipos de escritorio con memoria unificada alta sin servidor GPU.
- Analisis de imagenes y texto combinados: el nombre de pipeline indica `image-text-to-text`, con pesos de vision en BF16, para tareas de extraccion y descripcion sobre documentos escaneados.
- Evaluacion de tecnicas de abliteracion: util como referencia para comparar KL y top-1 frente al checkpoint FP8 de BF16 antes y despues de eliminar negativas.

## Benchmarks y rendimiento

Evaluacion declarada en PyTorch sobre NVIDIA H200, comparando la cuantizacion MLX-4bit contra el checkpoint FP8 sin censura desactivado a BF16, con 80x512 tokens en WikiText-2, 40x512 en transcripciones de chat de Hydra y 40x512 en texto en ingles y coreano no visto. Question Check cuenta aciertos sobre siete prompts cortos.

| Metrica | Valor |
|---|---|
| Tamano | 182,03 GB |
| Wiki KL | 0,070421 |
| Chat KL | 0,168644 |
| Held KL | 0,055472 |
| Mean KL | 0,098179 |
| Wiki Top-1 | 90,94% |
| Held Top-1 | 91,76% |
| Question Check | 7/7 |

El modelo base publica resultados en WANDR (recompensa media 65,5% con K=1 y 80,6% con K=4 en esfuerzo alto, con latencia modelada de 97 a 69,3 minutos), Legal Research Bench v2 (55,77% a 0,09 USD) y Finance Agent v2.1 (63,52% a 0,06 USD). No se publican MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- Memoria: la model card exige Apple Silicon con al menos 256 GB de memoria unificada; los pesos ocupan 182,03 GB, mas el overhead de KV cache y activaciones.
- GPU Apple: equipos con 256 GB de memoria unificada (configuraciones M3 Ultra o equivalentes); no se documenta funcionamiento en GPUs NVIDIA para esta cuantizacion concreta.
- GPU NVIDIA: la evaluacion se realizo en H200 con la version PyTorch del checkpoint FP8, no con estos pesos MLX.
- Consumo en GPU de consumo: no cabe en GPUs de 24 GB, 48 GB ni 80 GB con estos pesos.
- Despliegue: `mlx-vlm` para esta cuantizacion; el modelo base puede servirse con vLLM o SGLang en FP8-GPTQ con CLI compatible con OpenAI, y el arnes Rust `hydra-harness` para agentes.
- Latencia y throughput: no disponibles para esta cuantizacion; el modelo base reporta latencias modeladas de 97 a 69,3 minutos por tarea en WANDR segun esfuerzo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento base | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hydra-1-flash-Uncensored-MLX-4bit | 321B MoE, 8/288 activos | no disponible | Mean KL 0,098179 y Top-1 90,94-91,76% frente al FP8 | MIT | MLX en HF |
| perplexity-ai/hydra-1-flash | 321B MoE, 8/288 activos | no disponible | Legal Research 55,77%, Finance 63,52%, WANDR K=1 65,5% | MIT | FP8-GPTQ en HF, vLLM/SGLang |
| zai-org/GLM-5.3-Flash | 321B MoE | no disponible | Legal Research 47,60%, Finance 60,59% | no disponible | HF |
| Claude Opus 5.5 | no disponible | no disponible | Paridad en WANDR con mayor coste | propietaria | API |

## Limitaciones y advertencias

- El proceso de abliteracion elimina negativas de forma deliberada; cabe esperar mayor propension a generar contenido sensible o inapropiado, y un efecto sobre el comportamiento fuera de dominio no medido.
- No hay datos de longitud de contexto ni de idiomas soportados en la model card; la evaluacion en retencion solo cubre ingles y coreano.
- El tamano de repo (182 GB) y la ventana de memoria exigida (256 GB) son un limite real para la mayoria de entornos de desarrollo.
- La evaluacion KL y top-1 es frente al checkpoint FP8 sin censura, no frente a un gold standard; la calidad absoluta de la cuantizacion no queda demostrada por esas cifras.
- El modelo base se optimizo para investigacion web con agentes y arneses propios; su rendimiento en tareas genericas puede no reflejar los numeros de los benchmarks publicados.
- La licencia MIT del modelo base se replica, pero no se detallan obligaciones adicionales mas alla de la atribucion en NOTICE.
- El recuento de parametros no verificado no debe usarse para estimar VRAM; el dato fiable es el peso del repo.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/hydra-1-flash-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/perplexity-ai/hydra-1-flash
- Modelo GLM-5.3-Flash: https://huggingface.co/zai-org/GLM-5.3-Flash
- Arnes y CLI Hydra: https://github.com/perplexityai/hydra
- Informe tecnico: https://r2cdn.perplexity.ai/research/perplexity-hydra-1.pdf
- Legal Research Bench v2: https://www.vals.ai/benchmarks/legal_research
- Finance Agent v2.1: https://www.vals.ai/benchmarks/fabv2-1
- BENCHMARKS.md: https://huggingface.co/hletrd/hydra-1-flash-Uncensored-MLX-4bit/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/hletrd/hydra-1-flash-Uncensored-MLX-4bit/blob/main/accuracy-by-size.csv
