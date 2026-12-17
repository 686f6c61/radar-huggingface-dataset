# DuongDuong23/viet-hate

## Resumen

VietHateLens es un ajuste fino de Qwen/Qwen3-4B, desarrollado por DuongDuong23, especializado en generar explicaciones breves en vietnamita sobre comentarios clasificados como discurso de odio. El modelo no realiza la clasificación por si mismo: recibe un comentario, un objetivo (individuo, grupos, religion/credo, raza/etnia o politica), una severidad asignada y evidencias textuales literales, y produce una justificacion en vietnamita de esa etiqueta. Esta disenado para integrarse en un pipeline mayor junto a un clasificador PhoBERT y un extractor de evidencias MGRE, que no forman parte de este repositorio.

El modelo se distribuye con pesos completos en cinco shards de Safetensors (4.022.468.096 parametros, 8,1 GB de repositorio), no como adaptador LoRA, bajo licencia Apache 2.0. Su relevancia practica radica en cubrir la capa de explicabilidad de sistemas de moderacion de contenido en vietnamita, un idioma con menos recursos que el ingles en este tipo de tareas. El ajuste se realizo con un limite de secuencia de 1.024 tokens y el autor documenta una verificacion de ejecucion en una GPU RTX 3050 Laptop con 4 GB de VRAM usando cuantizacion NF4 de 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-4B) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens en ajuste fino y en el demo local (el modelo base Qwen3-4B soporta contextos mayores, pero el ajuste se limito a 1.024) |
| Tipos de cuantizacion | NF4 4-bit (bitsandbytes) usada por el helper de inferencia; pesos subidos en formato flotante original |
| Idiomas soportados | vietnamita (vi) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (cinco shards) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B, un transformer decoder-only de 4.000 millones de parametros con soporte nativo de modo de razonamiento (etiquetas think) y capacidades conversacionales. El ajuste fino se orienta a una tarea concreta de generacion de explicaciones condicionadas: la entrada incluye comentario, objetivo de la agresion, severidad suministrada y fragmentos de evidencia copiados literalmente del comentario. La supervision cubre las etiquetas CLEAN, OFFENSIVE y HATE; las explicaciones para NORMAL no estan soportadas por los datos de entrenamiento descritos.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La generacion recomendada desactiva el modo de razonamiento (`enable_thinking=False`), usa decodificacion greedy, penalizacion de repeticion de 1,05 y un maximo de 256 tokens generados. El autor indica que el demo local rechaza prompts de mas de 1.024 tokens en lugar de truncar contenido silenciosamente.

## Capacidades

- Generacion de explicaciones breves en vietnamita para comentarios etiquetados como CLEAN, OFFENSIVE o HATE.
- Condicionamiento explicito por objetivo (individuo, grupos, religion/credo, raza/etnia, politica), severidad y evidencias literales.
- Generacion de texto conversacional heredada de Qwen3-4B, aunque el ajuste esta orientado a la tarea de explicacion.
- Modo de razonamiento disponible en el modelo base, desactivado por defecto en el flujo recomendado de inferencia.
- Integracion con `text-generation-inference` y endpoints compatibles segun los metadatos del Hub.
- No realiza clasificacion ni extraccion de evidencias: depende de componentes externos (PhoBERT y MGRE) para esas funciones.

## Casos de uso

- Moderacion de contenido en vietnamita con trazabilidad: el modelo genera una justificacion legible de por que un comentario se etiqueto como ofensivo o de odio, facilitando la revision por moderadores humanos en plataformas con comunidades vietnamitas.
- Auditoria de decisiones de clasificadores: al recibir la etiqueta y la evidencia del pipeline PhoBERT/MGRE, VietHateLens produce una explicacion que permite detectar falsos positivos o justificaciones incoherentes antes de aplicar sanciones.
- Sistemas de apelacion: cuando un usuario impugna una sancion, el modelo puede generar un resumen explicativo de la evidencia que sustento la decision, agilizando la revision del caso.
- Investigacion en NLP vietnamita: como componente de explicabilidad en estudios sobre discurso de odio, permitiendo analizar que patrones linguisticos activan las etiquetas de severidad.
- Formacion de moderadores: generacion de ejemplos explicados a partir de casos etiquetados para construir material de capacitacion sobre criterios de severidad y objetivos de agresion.
- Pipeline de anotacion asistida: integrado en herramientas de etiquetado donde el anotador recibe una propuesta de explicacion que puede aceptar o corregir, reduciendo el tiempo de documentacion de cada caso.
- Despliegue en entornos con recursos limitados: gracias a la cuantizacion NF4 4-bit, el modelo puede ejecutarse en GPUs consumer de 4 GB de VRAM (verificado por el autor en una RTX 3050 Laptop), lo que permite prototipos locales sin infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que la model card no afirma puntuaciones de evaluacion y que la verificacion de ejecucion realizada (43 segundos para la primera peticion con carga de pesos y 49 tokens generados en una RTX 3050 Laptop con 4 GB de VRAM) es una comprobacion de funcionamiento, no un benchmark.

## Requisitos de hardware

- VRAM estimada: aproximadamente 3-4 GB con cuantizacion NF4 4-bit (verificado en RTX 3050 Laptop de 4 GB); en precision completa (bf16/fp16) se requeririan alrededor de 8-9 GB para pesos mas overhead de activaciones.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM para cuantizacion 4-bit; RTX 3050 Laptop, RTX 3060, RTX 4060, RTX 4090, A100 o H100 para inferencia en mayor precision o mayor throughput.
- Cabe en GPU consumer: si, en GPUs con 4 GB o mas de VRAM usando NF4; en GPUs de 8 GB o mas puede ejecutarse en precision media.
- Opciones de despliegue: `transformers==4.56.2` con `accelerate`, `bitsandbytes==0.47.0` y `safetensors` (flujo documentado por el autor); compatible con `text-generation-inference` segun los metadatos del Hub; no se documentan recetas para llama.cpp, Ollama o vLLM en la informacion disponible.
- Latencia y throughput: primera peticion de aproximadamente 43 segundos incluyendo verificacion de pesos y carga del modelo, con 49 tokens generados en una RTX 3050 Laptop; no hay datos de throughput sostenido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DuongDuong23/viet-hate | 4.022 M | 1.024 tokens (ajuste) | Explicacion de discurso de odio en vietnamita | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B (base) | 4.000 M aprox. | Mayor que 1.024 (segun model card del base) | Generacion de texto general, razonamiento | Apache 2.0 | Hugging Face |
| Clasificadores PhoBERT para hate speech en vietnamita | No disponible | No disponible | Clasificacion (no explicacion) | No disponible | No disponible |

La comparativa directa con alternativas especializadas en explicacion de discurso de odio en vietnamita no esta disponible en la informacion proporcionada. Frente al Qwen3-4B base, VietHateLens sacrifica generalidad a cambio de una tarea especifica condicionada por etiquetas y evidencias; frente a clasificadores PhoBERT, anade la capa de explicacion pero no sustituye la clasificacion.

## Limitaciones y advertencias

- Las explicaciones estan condicionadas por etiquetas y evidencias suministradas, que pueden ser erroneas; el modelo puede justificar una clasificacion incorrecta.
- El texto generado puede malinterpretar la intencion, exagerar conclusiones o reproducir literalmente lenguaje ofensivo presente en la evidencia.
- No constituye un veredicto revisado por humanos sobre un individuo.
- Las explicaciones para la etiqueta NORMAL no estan soportadas por la supervision de entrenamiento descrita.
- El limite de 1.024 tokens del ajuste restringe la longitud de los comentarios y evidencias procesables; el demo local rechaza prompts mayores.
- El exito de ejecucion no establece calidad de las explicaciones; no hay evaluaciones publicadas.
- Requiere componentes externos (clasificador PhoBERT y extractor MGRE) para funcionar en el pipeline completo; estos no estan incluidos en el repositorio.
- Es un repositorio de modelo, no un Space ni un endpoint de inferencia alojado; subir el modelo no inicia un servicio GPU de pago.
- La licencia Apache 2.0 permite uso comercial, pero debe preservarse la licencia y atribucion de Qwen/Qwen3-4B al redistribuir los pesos.
- El modelo solo esta entrenado para vietnamita; no hay soporte multilingue documentado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/DuongDuong23/viet-hate
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
