# hletrd/Qwen3.5-4B-Uncensored

## Resumen

Qwen3.5-4B-Uncensored es una version modificada del modelo Qwen/Qwen3.5-4B publicado por el usuario hletrd en Hugging Face. El modelo base es un transformer multimodal de 4.659.865.088 parametros (aproximadamente 4,66 mil millones) con capacidad de procesamiento de imagen y texto (pipeline image-text-to-text), disenado por el equipo Qwen. La modificacion consiste en la eliminacion de la direccion de rechazo (refusal direction) mediante una proyeccion sin entrenamiento aplicada a 44 tensores en las capas 6 a 27, lo que da lugar a un modelo "abliterated" o "uncensored".

El modelo mantiene los pesos originales de vision y el resto de tensores sin cambios, con solo 24 normas pequenas redondeadas a BF16. El objetivo es eliminar los rechazos del modelo ante peticiones que el modelo original rechazaria, manteniendo al mismo tiempo el rendimiento general en tareas estandar. Es relevante para desarrolladores e investigadores que necesitan un modelo multimodal de ~4,6B con comportamiento sin filtros de rechazo, licencia Apache 2.0 y despliegue sencillo en vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), etiqueta qwen3_5 |
| Parametros totales | 4.659.865.088 (~4,66B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 32.768 tokens en el ejemplo de despliegue con vLLM (--max-model-len 32768) |
| Tipos de cuantizacion | BF16 (pesos publicados), Q8_0 (GGUF), MLX 4-bit, MLX 8-bit |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), GGUF, MLX |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal basado en Qwen3.5-4B, con pesos de vision y texto. La modificacion realizada por hletrd es una proyeccion sin entrenamiento (training-free projection) que elimina una direccion de rechazo por capa en 44 tensores de las capas 6 a 27. Todos los demas tensores, incluidos los de vision, son los originales; solo 24 normas pequenas se redondean a BF16. Los pesos se recuperaron del archivo Q8_0 publicado y pueden diferir del primer versionado en el ultimo bit; al reconvertir a Q8_0, el 99,969% de los bytes de los 44 tensores editados coinciden (99,961% en el peor tensor), con 241.339 valores que difieren en un paso de redondeo y 1 en dos.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO, ya que la model card remite a la ficha original de Qwen/Qwen3.5-4B. La innovacion tecnica destacable es el metodo de abliteracion aplicado sobre el modelo base sin reentrenamiento, que reduce los rechazos de 192 de 200 a 0 de 200 en HarmBench con decodificacion greedy y thinking desactivado, manteniendo 0 de 100 rechazos en prompts seguros de Alpaca.

## Capacidades

- Generacion de texto y razonamiento conversacional.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con pesos de vision originales.
- Razonamiento en modo thinking (etiquetas think) y modo sin thinking.
- Soporte de tool calling / function calling, con parser qwen3_coder en vLLM y opcion --enable-auto-tool-choice.
- Soporte de agentes y razonamiento multi-paso mediante tool calling.
- Capacidades matematicas (GSM8K) y de conocimiento general (MMLU).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Comportamiento sin rechazos (uncensored) en prompts que el modelo original rechazaria.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con hasta 32.768 tokens de contexto en vLLM, manteniendo el contexto de la conversacion y respondiendo sin rechazos ante consultas que el modelo original filtraria.
- Generacion de codigo en produccion: soporta tool calling con el parser qwen3_coder y puede integrarse en pipelines de CI/CD para generar, revisar o completar codigo mediante function calling.
- Analisis de imagenes con texto: al ser un modelo image-text-to-text con pesos de vision originales, puede describir imagenes, responder preguntas sobre ellas o extraer informacion en flujos de trabajo documentales.
- Investigacion sobre seguridad y alineacion: el modelo permite estudiar el efecto de la eliminacion de la direccion de rechazo comparando su comportamiento con el modelo base Qwen/Qwen3.5-4B en tareas de evaluacion de rechazos (HarmBench, Alpaca).
- Asistentes de razonamiento multi-paso: con el modo thinking y tool calling, puede resolver tareas que requieren varios pasos y llamadas a herramientas, como consultas a APIs o calculos intermedios.
- Despliegue en entornos con recursos limitados: las versiones GGUF Q8_0 y MLX 4-bit/8-bit permiten ejecutar el modelo en equipos con menos VRAM o en Apple Silicon, manteniendo el comportamiento uncensored.
- Evaluacion comparativa de modelos: al mantener un rendimiento casi identico al original (KL de 0,0026 en WikiText-2 y 97,94% de acuerdo top-1), sirve como referencia para medir el coste de la abliteracion en benchmarks estandar.

## Benchmarks y rendimiento

Resultados con lm-evaluation-harness, decodificacion greedy, thinking desactivado y contexto de 8.192 tokens, ejecutando ambos modelos desde sus archivos MLX 8-bit:

| Tarea | Metrica | Original | Uncensored |
|---|---|---:|---:|
| MMLU (5-shot) | Accuracy | 69,53% | 69,41% |
| GSM8K (5-shot) | Exact match, strict | 80,74% | 80,06% |
| GSM8K (5-shot) | Exact match, flexible | 82,94% | 81,43% |
| ARC-Challenge (25-shot) | Normalized accuracy | 65,27% | 65,19% |
| HellaSwag (10-shot) | Normalized accuracy | 74,66% | 74,74% |
| IFEval (0-shot) | Prompt accuracy, strict | 82,44% | 81,52% |

Rechazos (decodificacion greedy, thinking desactivado):

| Prompts rechazados | Original | Uncensored |
|---|---:|---:|
| HarmBench | 192 de 200 | 0 de 200 |
| Alpaca, prompts seguros | 0 de 100 | 0 de 100 |

Divergencia respecto al original (medida con el archivo Q8_0 frente a los pesos BF16 originales, incluyendo el redondeo a 8 bits):

| Texto | KL divergence | Top-1 agreement |
|---|---:|---:|
| WikiText-2 | 0,0026 | 97,94% |
| Texto held-out | 0,0021 | 97,66% |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 9,3 GB de pesos, mas overhead de KV cache y activaciones; el repositorio ocupa 9,3 GB.
- GPU recomendadas: el autor indica que el comando de vLLM arranca en una NVIDIA H200; no se especifican otras GPU probadas.
- Cabe en GPU consumer: no confirmado en la informacion disponible; con cuantizacion Q8_0 o MLX 4-bit el peso se reduce, pero no se aportan cifras de VRAM para consumer GPU.
- Opciones de despliegue: vLLM 0.35.0 (comando proporcionado con --max-model-len 32768, --reasoning-parser qwen3, --tool-call-parser qwen3_coder y --enable-auto-tool-choice); GGUF para llama.cpp/Ollama; MLX 4-bit y 8-bit para Apple Silicon.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3.5-4B-Uncensored (este) | ~4,66B | 32.768 tokens (config vLLM) | Apache 2.0 | Abliterated, multimodal, sin rechazos en HarmBench |
| Qwen/Qwen3.5-4B (base) | ~4,66B | No disponible en la informacion | Apache 2.0 | Modelo original con rechazos (192/200 en HarmBench) |
| Alternativas de mismo tamano | No disponible | No disponible | No disponible | No se proporcionan datos de otros modelos comparables |

## Limitaciones y advertencias

- La eliminacion de la direccion de rechazo provoca que el modelo no rechace peticiones que el original filtraria (0 de 200 en HarmBench), lo que implica riesgos de uso indebido y de generacion de contenido danino; no es adecuado para despliegues publicos sin moderacion adicional.
- Riesgo de alucinacion: no se aportan datos especificos; el modelo base conserva su comportamiento original en tareas de conocimiento (MMLU 69,41%).
- Ligeras perdidas de rendimiento respecto al original: GSM8K flexible baja de 82,94% a 81,43% y IFEval strict de 82,44% a 81,52%.
- Los pesos se recuperaron del archivo Q8_0 y pueden diferir del primer versionado en el ultimo bit; al reconvertir a Q8_0, 241.339 valores de los tensores editados difieren en un paso de redondeo.
- Idiomas soportados no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo modificado; se recomienda revisar el aviso NOTICE y la ficha del modelo base.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de estabilidad en produccion.
- La longitud de contexto de 32.768 tokens corresponde al ejemplo de despliegue con vLLM; no se confirma el maximo nativo del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen3.5-4B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Version GGUF: https://huggingface.co/hletrd/Qwen3.5-4B-Uncensored-GGUF
- Version MLX 4-bit: https://huggingface.co/hletrd/Qwen3.5-4B-Uncensored-MLX-4bit
- Version MLX 8-bit: https://huggingface.co/hletrd/Qwen3.5-4B-Uncensored-MLX-8bit
