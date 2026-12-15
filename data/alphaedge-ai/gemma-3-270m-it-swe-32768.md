# alphaedge-ai/gemma-3-270m-it-swe-32768

## Resumen

`alphaedge-ai/gemma-3-270m-it-swe-32768` es una version recortada (trimmed) del modelo `google/gemma-3-270m-it` de Google, optimizada especificamente para sueco mediante reduccion del vocabulario. El proceso de trimming elimina los tokens del vocabulario que no son frecuentes en el idioma objetivo, lo que reduce drasticamente el numero de parametros del modelo y su huella en memoria sin necesidad de reentrenar los pesos del transformer.

El resultado es un modelo de 121.297.536 parametros (frente a los 268.098.176 del original, una reduccion del 54,76%) con un vocabulario de 32.768 tokens (frente a 262.144, un 87,50% menos). Al conservar la arquitectura y los pesos del modelo base y solo recortar la matriz de embeddings, el modelo mantiene un comportamiento cercano al original en sueco, pero degrada su rendimiento en otros idiomas. Es relevante para despliegues en entornos con recursos muy limitados donde solo se necesita generacion de texto en sueco y se quiere minimizar el consumo de memoria y el tamano del repositorio (0,2 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (gemma3_text), derivada de google/gemma-3-270m-it |
| Parametros totales | 121.297.536 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, `torch_dtype="auto"`) |
| Idiomas soportados | sueco (sv) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `gemma3_text` del modelo base `google/gemma-3-270m-it` de Google. No se ha realizado un entrenamiento desde cero ni un fine-tuning completo: la intervencion consiste en aplicar la tecnica de trimming descrita en el blog de Hugging Face "Introduction to Trimming", que reduce el vocabulario del tokenizer y recorta las filas correspondientes de la matriz de embeddings (y de la capa de salida LM head). El resto de pesos del transformer se mantienen intactos.

La seleccion de tokens a conservar se realizo mediante mineria sobre 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, orientados al sueco. Se conservaron los 32.768 tokens mas relevantes para ese idioma y se eliminaron los restantes. El modelo base procede de la familia Gemma 3 de Google, cuyo informe tecnico es el arXiv 2503.19786.

## Capacidades

- Generacion de texto conversacional en sueco, con plantilla de chat (`apply_chat_template`) heredada del modelo instruct original.
- Razonamiento basico y respuesta a instrucciones en sueco, limitado por el tamano reducido del modelo (270M en el original, 121M tras el trimming).
- Generacion de codigo y matematicas basicas, aunque sin garantias de calidad en un modelo de este tamano.
- Capacidad multilingue muy limitada: el vocabulario recortado elimina tokens de otros idiomas, por lo que el rendimiento fuera del sueco sera pobre.
- No se documenta soporte de tool calling, function calling, agentes ni modos de razonamiento extendido en la informacion disponible.
- No se documentan capacidades de vision ni audio (el modelo es `gemma3_text`, solo texto).

## Casos de uso

- Generacion de texto en sueco en dispositivos con recursos muy limitados: el modelo ocupa 0,2 GB en disco y 121M de parametros, por lo que puede ejecutarse en CPU o en GPUs de gama baja para tareas de generacion de texto breve en sueco.
- Prototipado rapido de asistentes conversacionales en sueco: la plantilla de chat permite integrarlo con `transformers` en pocas lineas para validar flujos de conversacion antes de escalar a modelos mayores.
- Clasificacion y etiquetado de texto sueco en pipelines ligeros: al ser un modelo pequeno, puede usarse para tareas de generacion corta o completado en procesos por lotes con bajo coste de memoria.
- Educacion e investigacion sobre tecnicas de trimming: sirve como caso practico para estudiar el impacto de la reduccion de vocabulario en el rendimiento y el tamano del modelo.
- Despliegue en entornos con restricciones de almacenamiento: el repositorio de 0,2 GB facilita su inclusion en contenedores o imagenes con espacio limitado.
- Generacion de texto offline en aplicaciones de escritorio o moviles para usuarios suecohablantes, donde no se requiere cobertura multilingue ni razonamiento complejo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 121M de parametros, en precision FP16 requiere aproximadamente 0,25 GB de VRAM; en cuantizacion de 8 bits, alrededor de 0,12 GB; en 4 bits, alrededor de 0,06 GB (estimaciones teoricas a partir del numero de parametros, no publicadas por el autor).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es mas que suficiente; tambien puede ejecutarse en CPU.
- Cabe en cualquier GPU consumer y en la mayoria de dispositivos con poca memoria.
- Opciones de despliegue: `transformers` (documentado en la model card), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), y potencialmente llama.cpp u Ollama si se convierte a GGUF (no documentado por el autor).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/gemma-3-270m-it-swe-32768 | 121.297.536 | 32.768 | no disponible | gemma | Hugging Face |
| google/gemma-3-270m-it | 268.098.176 | 262.144 | no disponible | gemma | Hugging Face |
| Otros modelos trimmed de la misma familia | no disponible | no disponible | no disponible | gemma | no disponible |

La comparativa principal es frente al modelo base original: el trimmed reduce parametros un 54,76% y vocabulario un 87,50%, a cambio de perder cobertura multilingue y mantener un rendimiento similar solo en sueco.

## Limitaciones y advertencias

- El rendimiento fuera del sueco sera pobre, ya que se eliminaron tokens no frecuentes en ese idioma del vocabulario.
- Al ser un modelo de 121M de parametros, la calidad de generacion, el razonamiento y la coherencia en respuestas largas son limitados en comparacion con modelos de mayor tamano.
- Riesgo de alucinacion presente, como en cualquier modelo de lenguaje de este tamano; no se han publicado evaluaciones de fiabilidad.
- La licencia Gemma Terms of Use impone restricciones de uso comercial y obligaciones de atribucion; es necesario revisar los terminos antes de desplegar en produccion.
- El modelo no esta afiliado ni respaldado por Google, segun indica la model card.
- No se documenta la longitud de contexto soportada ni tipos de cuantizacion probados.
- No se documentan capacidades de tool calling, agentes ni vision.
- El numero de descargas (39) y likes (0) indica un uso muy limitado y poca validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-270m-it-swe-32768
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog "Introduction to Trimming": https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Informe tecnico Gemma 3 (arXiv): https://arxiv.org/abs/2503.19786
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
