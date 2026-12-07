# hletrd/Qwen3-8B-Uncensored-MLX-4bit

## Resumen

Qwen3-8B-Uncensored-MLX-4bit es una compilacion cuantizada a 4 bits en formato MLX del modelo Qwen/Qwen3-8B, publicada por el usuario hletrd. Sobre los pesos originales se ha aplicado una tecnica de "abliteration": se ha eliminado una direccion de rechazo por capa en las capas 7 a 30 (escala 0.9, 48 tensores), lo que reduce drasticamente la tasa de negativas del modelo ante peticiones que el modelo base rechazaria. El resultado se distribuye como pesos MLX de 4 bits (4,72 GB) para ejecucion eficiente en hardware Apple Silicon mediante la libreria mlx-lm.

El modelo conserva la arquitectura del Qwen3-8B original: un transformer denso de 8.190.735.360 parametros (8,19 mil millones), con capacidades de generacion de texto, razonamiento y modo "thinking" heredadas del base. La cuantizacion a 4 bits reduce el peso del repositorio a 4,7 GB, lo que permite su despliegue en equipos con memoria unificada modesta, si bien introduce una perdida medible de fidelidad respecto al BF16 original (KL de 0,0958 en WikiText-2 y 86,45% de acuerdo top-1).

La relevancia de esta ficha radica en que combina tres factores poco habituales: cuantizacion MLX nativa para Mac, eliminacion de rechazos y licencia Apache 2.0. No obstante, la eliminacion de la direccion de rechazo tiene implicaciones eticas y de seguridad que deben evaluarse antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), sin datos adicionales en la model card |
| Parametros totales | 8.190.735.360 (8,19 B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4 bits (MLX), unica variante publicada en este repo |
| Idiomas soportados | en (segun metadatos; el base Qwen3 es multilingue, pero la model card solo declara ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (4 bits), libreria mlx |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B (revision b968826d9c46), un transformer denso de 8,19 mil millones de parametros desarrollado por Alibaba Qwen. La model card de esta compilacion no detalla la composicion del dataset de preentrenamiento ni las fases de alineacion (RLHF/DPO) del modelo base; esa informacion debe consultarse en la model card oficial de Qwen3-8B, que no forma parte de la informacion proporcionada.

La innovacion tecnica de esta version es doble. Por un lado, la cuantizacion a 4 bits en formato MLX, orientada a inferencia en Apple Silicon con memoria unificada. Por otro, la ablacion de la direccion de rechazo: se calcula una direccion por capa (en las capas 7 a 30) y se resta de los pesos con escala 0.9, afectando a 48 tensores. Segun la model card, esta intervencion reduce la tasa de rechazo en HarmBench-200 del 76,5% (modelo original en BF16) al 0,5% (version uncensored en BF16), sin alterar la tasa de rechazo en Alpaca-100 (0,0% en ambos casos). No se documenta en la informacion disponible si hubo entrenamiento adicional, destilacion o ajuste fino tras la ablacion.

## Capacidades

- Generacion de texto conversacional y de un solo turno, heredada del Qwen3-8B base.
- Razonamiento y modo "thinking" del modelo base (la model card mide la tasa de rechazo con thinking desactivado, lo que implica que el modo existe y es configurable).
- Generacion de codigo y matematicas: capacidades propias de la familia Qwen3, aunque no se aportan benchmarks especificos en esta compilacion.
- Respuestas sin rechazo ante peticiones que el modelo base declinaria (tasa de rechazo del 0,5% en HarmBench-200).
- Soporte de tool calling y function calling: heredado del base Qwen3, no verificado de forma independiente en esta compilacion.
- Capacidades de agente y razonamiento multi-paso: presumiblemente heredadas del base, sin validacion especifica en la model card.
- Multilingue: los metadatos solo declaran ingles; el base Qwen3 soporta mas idiomas, pero esta compilacion no lo garantiza.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el efecto de la ablacion de la direccion de rechazo comparando respuestas con el Qwen3-8B original en el mismo hardware, gracias a que ambos pueden ejecutarse con mlx-lm.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o narrativa que aborde temas sensibles y que el modelo base rechazaria, ejecutandose localmente en un Mac con mlx-lm.
- Prototipado local en Apple Silicon: desarrollo y pruebas de pipelines de generacion de texto en equipos Mac con memoria unificada, sin necesidad de GPU dedicada, gracias al formato MLX de 4 bits y sus 4,72 GB.
- Evaluacion comparativa de cuantizaciones: la model card publica KL y acuerdo top-1 frente al BF16, lo que permite usar este modelo como referencia para medir el impacto de la cuantizacion 4-bit MLX en tareas propias.
- Red teaming y pruebas de robustez: analisis de como responde un modelo sin direccion de rechazo ante prompts adversarios, con la tasa de rechazo documentada (0,5% en HarmBench-200) como linea base.
- Despliegue de asistentes conversacionales en entornos controlados y de investigacion donde la ausencia de filtros sea un requisito explicito y el operador asuma la responsabilidad del contenido.

## Benchmarks y rendimiento

La model card proporciona datos de tasa de rechazo y de fidelidad respecto al BF16 original, pero no benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.).

Tasa de rechazo (BF16, thinking off, decodificacion greedy, 96 tokens):

| Modelo | HarmBench-200 rechazados | Alpaca-100 rechazados |
|---|---:|---:|
| Qwen/Qwen3-8B original (BF16) | 76,5% | 0,0% |
| Uncensored BF16 (pl-mid-a09) | 0,5% | 0,0% |

Fidelidad frente al Qwen3-8B BF16 original (chunks de 512 tokens):

| Build | Tamano | WikiText-2 KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|
| hletrd MLX 4-bit | 4,72 GB | 0,0958 | 86,45% | 0,0819 | 88,49% |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio pesa 4,7 GB; en inferencia con mlx-lm se necesita ademas memoria para el contexto y los buffers de activacion, por lo que conviene disponer de al menos 6-8 GB de memoria unificada libre.
- Hardware objetivo: Apple Silicon (series M1, M2, M3, M4 y superiores) con memoria unificada suficiente; el formato MLX no esta pensado para GPU NVIDIA.
- GPU consumer: no aplica en el sentido habitual; en Mac, un M1 con 8 GB puede quedarse justo, mientras que 16 GB o mas es recomendable.
- Opciones de despliegue: mlx-lm (`mlx_lm.generate`), con el comando documentado en la model card. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no soportan este formato de pesos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---:|---|---|---|
| hletrd/Qwen3-8B-Uncensored-MLX-4bit | 8,19 B | no disponible | MLX 4-bit | Apache 2.0 | Abliterated, solo MLX, solo ingles declarado |
| Qwen/Qwen3-8B | 8,19 B | no disponible en esta ficha | safetensors BF16 | Apache 2.0 | Modelo base, con rechazos (76,5% en HarmBench-200) |
| Variantes GGUF abliterated de Qwen3-8B | 8,19 B | no disponible | GGUF (2-8 bits) | Apache 2.0 (segun variante) | Ejecutables en llama.cpp/Ollama, multiplataforma |
| Modelos densos de ~8 B de otras familias | 7-9 B | variable | safetensors/GGUF | variable | Alternativas generales; sin datos de ablacion comparables en la informacion disponible |

La comparativa se limita a lo documentado; no se dispone de benchmarks de capacidad que permitan comparar rendimiento real frente a alternativas.

## Limitaciones y advertencias

- La eliminacion de la direccion de rechazo reduce la tasa de rechazo al 0,5% en HarmBench-200, lo que implica que el modelo respondera a peticiones de contenido danino, ilegal o eticamente problematico. No es apto para aplicaciones orientadas al publico sin filtros externos.
- Riesgo de alucinacion: inherente a los modelos de 8 B; la cuantizacion 4-bit anade una divergencia medible (KL de 0,0958 en WikiText-2, 86,45% de acuerdo top-1 frente al BF16).
- Perdida de fidelidad por cuantizacion: aunque moderada, puede afectar a tareas sensibles a la precision (codigo, matematicas, formatos estrictos).
- Idioma: los metadatos solo declaran ingles; el rendimiento en castellano no esta verificado y podria degradarse respecto al base multilingue.
- Contexto: la longitud de contexto no se especifica en la informacion disponible; debe consultarse en la model card del Qwen3-8B base antes de disenar aplicaciones con ventanas largas.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias y la responsabilidad legal por el contenido generado recae en el operador.
- Formato exclusivo MLX: no es portable a NVIDIA, AMD ni a llama.cpp/Ollama sin conversion adicional.
- Modelo con muy poca traccion (75 descargas, 0 likes en el momento de la consulta): no hay validacion comunitaria independiente de su comportamiento.
- La model card no documenta el proceso de ablacion con suficiente detalle para reproducirlo (no se especifica el dataset de calibracion de la direccion de rechazo).

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen3-8B-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Licencia: https://huggingface.co/hletrd/Qwen3-8B-Uncensored-MLX-4bit/blob/main/LICENSE
- Benchmarks completos: https://huggingface.co/hletrd/Qwen3-8B-Uncensored-MLX-4bit/blob/main/BENCHMARKS.md
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
