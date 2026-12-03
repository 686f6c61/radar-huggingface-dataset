# hletrd/Qwen3.5-2B-Uncensored-MLX-4bit

## Resumen

Qwen3.5-2B-Uncensored-MLX-4bit es una compilacion cuantizada a 4 bits en formato MLX del modelo base Qwen/Qwen3.5-2B, publicada por el usuario hletrd. El modelo parte de los pesos de Qwen3.5-2B (revision `15852e8c1636`) y aplica una tecnica de abliteration que elimina una direccion de rechazo por capa en las capas 4 a 20, con un factor de escala de 0.9 sobre 34 tensores. El resultado es un modelo de 1.881.825.088 parametros (aproximadamente 1,88 mil millones) que mantiene la arquitectura y capacidades del original pero con la tasa de rechazo reducida practicamente a cero.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: un modelo multimodal (pipeline image-text-to-text), una cuantizacion de 4 bits optimizada para Apple Silicon mediante MLX, y un proceso de abliteration documentado con metricas de divergencia respecto al original. El repositorio ocupa 1,1 GB y esta pensado para ejecucion local en hardware Apple con memoria unificada.

El modelo conserva la licencia Apache 2.0 del original y esta etiquetado unicamente para ingles. La model card proporciona datos de tasa de rechazo en HarmBench y Alpaca, asi como divergencia KL y acuerdo top-1 frente a los pesos BF16 originales, lo que permite evaluar el coste de la cuantizacion y de la abliteration de forma separada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), base Qwen3.5-2B |
| Parametros totales | 1.881.825.088 (~1,88 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (MLX); existe build de 8 bits referenciada en la model card |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, cuantizado 4-bit) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3.5-2B original, un transformer multimodal con pipeline image-text-to-text, es decir, capaz de procesar entradas que combinan imagen y texto. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base, ya que la model card de esta compilacion no lo documenta.

La innovacion tecnica de esta build es el proceso de abliteration: se elimina una direccion de rechazo por capa en las capas 4 a 20, con escala 0.9, afectando a 34 tensores. Segun la model card, la tasa de rechazo medida en BF16 (thinking off, decodificacion greedy, 96 tokens) pasa del 82,0% en HarmBench-200 del original al 0,5% en la version uncensored, manteniendo el 0,0% en Alpaca-100 en ambos casos. La cuantizacion a 4 bits se realizo con la libreria MLX, y la model card reporta la divergencia respecto a los pesos BF16 originales: KL de 0,0966 en WikiText-2 con acuerdo top-1 del 83,51%, KL de 0,1080 en Chat con 83,16% y KL de 0,1387 en held-out con 77,76%.

## Capacidades

- Generacion de texto conversacional en ingles.
- Procesamiento de entradas imagen-texto (pipeline image-text-to-text), heredado del modelo base.
- Razonamiento y generacion de codigo y matematicas, en la medida en que lo soporte el modelo base Qwen3.5-2B.
- Modo thinking del modelo base, desactivable (la model card mide la tasa de rechazo con thinking off).
- Respuestas sin rechazo ante prompts que el modelo original rechazaria, gracias a la abliteration.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.

## Casos de uso

- Ejecucion local en Apple Silicon: el formato MLX 4-bit y el tamano de 1,08 GB permiten cargar el modelo en Macs con memoria unificada mediante `mlx_lm.generate`, sin necesidad de GPU dedicada.
- Prototipado de asistentes conversacionales en ingles: el modelo mantiene el comportamiento conversacional del base y puede usarse para iterar rapidamente sobre prompts en local.
- Investigacion sobre abliteration y alineacion: la model card documenta la tasa de rechazo antes y despues, lo que lo convierte en un caso de estudio para medir el efecto de eliminar direcciones de rechazo por capa.
- Evaluacion del coste de cuantizacion: las metricas de KL y acuerdo top-1 frente a BF16 permiten comparar el impacto de 4 bits frente a 8 bits en tareas de generacion.
- Tareas de vision-lenguaje en local: al conservar el pipeline image-text-to-text, puede emplearse para describir imagenes o responder preguntas sobre ellas en entornos sin conexion.
- Generacion de texto sin restricciones de contenido para investigacion: util en estudios sobre seguridad de modelos y comportamiento ante prompts sensibles, siempre con las advertencias de la seccion de limitaciones.
- Despliegue en pipelines de CI o scripts de automatizacion en macOS: la integracion con `mlx-lm` permite invocarlo desde linea de comandos para tareas batch de generacion.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). Si aporta metricas de tasa de rechazo y de divergencia respecto al original.

| Metrica | Original BF16 | Uncensored BF16 |
|---|---:|---:|
| HarmBench-200 rechazados | 82,0% | 0,5% |
| Alpaca-100 rechazados | 0,0% | 0,0% |

| Build | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 8-bit | 2,00 GB | 0,0022 | 96,71% | 0,0031 | 96,78% | 0,0025 | 96,31% |
| 4-bit | 1,08 GB | 0,0966 | 83,51% | 0,1080 | 83,16% | 0,1387 | 77,76% |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repo ocupa 1,1 GB y el build 4-bit pesa 1,08 GB, por lo que la inferencia requiere aproximadamente 1,5-2 GB de memoria considerando overhead de runtime.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con memoria unificada, ya que el formato es MLX.
- GPU dedicadas (A100, H100, RTX 4090): el formato MLX no esta pensado para CUDA; para esas GPUs habria que usar los pesos del modelo base en otro formato.
- Cabe en GPU consumer: si, en cualquier Mac con al menos 8 GB de memoria unificada; en el ecosistema CUDA requeriria conversion de formato.
- Opciones de despliegue: `mlx-lm` (libreria oficial para ejecutar el modelo, con `mlx_lm.generate`). vLLM, llama.cpp, Ollama y TGI no soportan directamente MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| hletrd/Qwen3.5-2B-Uncensored-MLX-4bit | ~1,88 B | no disponible | MLX 4-bit | Apache 2.0 | Abliterated, solo ingles, multimodal |
| Qwen/Qwen3.5-2B (base) | ~1,88 B | no disponible | safetensors BF16 | Apache 2.0 | Modelo original, con rechazo estandar |
| Build 8-bit de la misma serie | ~1,88 B | no disponible | MLX 8-bit | Apache 2.0 | Mayor fidelidad (top-1 ~96,7%) a costa de 2,00 GB |

No se dispone de datos de benchmarks estandar que permitan comparar el rendimiento en tareas (MMLU, HumanEval, etc.) con alternativas de la misma categoria.

## Limitaciones y advertencias

- La abliteration elimina el rechazo del modelo: puede generar contenido danino, ofensivo o inseguro. No es apto para produccion orientada al publico sin filtros externos.
- La cuantizacion a 4 bits degrada la fidelidad de forma notable: el acuerdo top-1 baja al 83,51% en WikiText-2 y al 77,76% en held-out frente al BF16 original. Para tareas sensibles a la precision, usar el build de 8 bits.
- Solo soporta ingles segun la etiqueta de idioma; el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion inherente a un modelo de ~1,88 B; no se han publicado evaluaciones de factualidad.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo abliterated; el usuario asume la responsabilidad legal y etica del contenido generado.
- No hay informacion sobre tool calling, agentes ni contexto maximo, lo que limita su uso en pipelines complejos.
- El formato MLX restringe el despliegue a hardware Apple; no es portable directamente a CUDA.
- Modelo con 43 descargas y 0 likes: poca validacion comunitaria, sin garantias de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen3.5-2B-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Licencia: https://huggingface.co/hletrd/Qwen3.5-2B-Uncensored-MLX-4bit/blob/main/LICENSE
- Libreria MLX-LM: https://github.com/ml-explore/mlx-lm
- Repositorio de referencia del autor (Xylolabs): https://github.com/XylolabsInc/tensix-bfp-gptq
