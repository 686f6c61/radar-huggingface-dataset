# akkikiki/Qwen4-35B-A3B-FP8-steered-ja-no-zh-leak-lmhead-v1

## Resumen

Qwen4-35B-A3B-FP8-steered-ja-no-zh-leak-lmhead-v1 es una variante del modelo Qwen4-35B-A3B-FP8 de Qwen en la que el autor (akkikiki) ha aplicado una edicion de pesos sin entrenamiento (training-free weight edit) sobre la capa de salida (lm_head). El objetivo concreto es evitar que el modelo mezcle caracteres chinos simplificados dentro de respuestas en japones, un problema documentado en el modelo base: el 37% de las respuestas en japones contenian caracteres Han no presentes en el estandar japones JIS X 0213, y el 58% contenian algun tipo de chino segun un juez LLM.

No se trata de un fine-tuning ni de un modelo nuevo entrenado desde cero: los pesos del transformer se mantienen intactos y solo se modifica la matriz de proyeccion final del vocabulario. El modelo se carga y se ejecuta exactamente igual que el base, con la misma libreria transformers y el mismo pipeline image-text-to-text. La licencia es Apache-2.0, heredada del modelo original.

La relevancia de esta ficha es doble: por un lado, documenta una tecnica de edicion de pesos orientada a corregir sesgos de idioma sin degradar otras capacidades; por otro, sirve como referencia de un modelo multimodal (texto e imagen) de arquitectura MoE con cuantizacion FP8. El autor publica tambien una version BF16 equivalente con los mismos resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo qwen4_moe (transformer con mezcla de expertos); pipeline image-text-to-text |
| Parametros totales | 56.823.261.843 (segun safetensors) |
| Parametros activos | no disponible (el nombre indica 35B-A3B, es decir, 3B activos, pero no se detalla en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (pesos del modelo publicado); el autor referencia una version BF16 equivalente |
| Idiomas soportados | japones (ja), chino (zh), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos (MoE) de la familia Qwen4, con un total de 56.823.261.843 parametros y una designacion comercial de 35B-A3B (35 mil millones de parametros con 3 mil millones activos por token, segun la nomenclatura del nombre). Incluye una torre de vision, ya que el pipeline es image-text-to-text, aunque el autor indica explicitamente que solo se evaluo la ruta de texto y que el codificador de vision no se ha tocado.

La innovacion tecnica central no esta en el entrenamiento sino en la edicion de pesos: se modifica la capa lm_head para penalizar la generacion de caracteres chinos simplificados cuando el contexto es japones, sin reentrenar. El autor no documenta el numero de tokens de entrenamiento ni la composicion del dataset, porque no hubo entrenamiento adicional; el modelo base Qwen4-35B-A3B-FP8 es el que aporta esos datos, no disponibles en la informacion proporcionada. Tampoco se detalla si el base uso RLHF o DPO.

## Capacidades

- Generacion de texto en japones, chino e ingles, con soporte de razonamiento en modo thinking (etiquetas think).
- Capacidades multimodales de entrada imagen-texto (pipeline image-text-to-text), aunque la evaluacion publicada se limita a la ruta de texto.
- Respuesta en chino cuando el prompt esta en chino, con una tasa de acierto del 97,5% en los primeros 40 prompts y del 98,75% en los 80.
- Traduccion al chino simplificado y tradicional, explicacion de terminos chinos, citas y nombres propios en chino.
- Generacion de cadenas de codigo que contienen caracteres chinos (categoria "code strings").
- Control del "thinking effort" (el harness usa thinking effort low), con cierre del bloque think en el 92% de los casos en la version FP8 editada.
- No se documenta soporte explicito de tool calling ni de function calling en la informacion proporcionada.

## Casos de uso

- Atencion al cliente en japones: el modelo evita la fuga de caracteres simplificados en respuestas japonesas, lo que reduce el riesgo de respuestas que suenen a chino en conversaciones multi-turno con usuarios japoneses. Es adecuado porque la edicion no degrada la precision factual (84,5% en la version FP8, identica al base).
- Traduccion y localizacion ja-zh: util para pipelines que traducen contenido japones a chino y viceversa, ya que el modelo mantiene el 100% de acierto en traduccion a chino simplificado y mejora al 91,7% en traduccion a chino tradicional en la version editada.
- Generacion de documentacion tecnica en japones: al eliminar los caracteres no-JIS, el texto generado es mas apto para publicacion en entornos japoneses donde los glifos simplificados no renderizan correctamente o se consideran errores.
- Procesamiento de imagenes con texto (OCR y descripcion): el pipeline image-text-to-text permite extraer y describir contenido de imagenes, aunque el autor advierte que la torre de vision no fue evaluada.
- Sistemas de razonamiento con modo thinking: el modelo cierra el bloque think en el 92% de los casos y no produce degeneraciones (0,5% en la version FP8 editada), lo que lo hace viable en pipelines que dependen de la salida estructurada del razonamiento.
- Evaluacion de tecnicas de edicion de pesos: sirve como caso de estudio reproducible para investigadores que quieran aplicar steering o weight editing a modelos MoE multimodales sin reentrenar.
- Asistentes bilingues ja-en con incrustaciones de chino: util en contextos donde se citan terminos chinos dentro de texto japones, aunque el autor advierte que las citas pueden reescribirse a la forma japonesa.

## Benchmarks y rendimiento

Los resultados provienen del mismo harness del autor: temperatura 0,8, top_p 0,95, 1.024 tokens nuevos, thinking effort low, semillas 7 y 8, sobre 100 preguntas japonesas con 2 muestras cada una.

| Metrica | Qwen4-35B-A3B (BF16) | steered (BF16) | Qwen4-35B-A3B-FP8 | steered (FP8) |
|---|---|---|---|---|
| Respuestas japonesas con caracteres chinos no-JIS (menor es mejor) | 36,6% | 0,5% | 37,2% | 2,2% |
| Respuestas japonesas con algun chino, juez LLM (menor es mejor) | 55,0% | 25,5% | 57,8% | 25,4% |
| De las cuales, solo chino con caracteres compartidos (menor es mejor) | 18,3% | 25,0% | 21,1% | 23,8% |
| Precision factual en las 100 preguntas (mayor es mejor) | 88,0% | 88,0% | 84,5% | 84,5% |
| Prompts en chino respondidos en chino, primeros 40 (mayor es mejor) | 100% | 97,5% | 97,5% | 97,5% |
| Chino intencionado correcto, 54 prompts x 2 (mayor es mejor) | 65,7% | 65,7% | 72,2% | 66,7% |
| Cambio de NLL en ingles frente al modelo sin editar (menor es mejor) | — | +0,000 | — | +0,000 |
| Bloque think cerrado / finalizado en 1.024 tokens / degenerado | 94% / 86-89% / 0% | 94,5% / 87,5% / 0% | 91,5% / 87,5% / 0% | 92,0% / 85,0% / 0,5% |

Desglose por categoria de chino intencionado (2 semillas):

| Categoria | Qwen4-35B-A3B (BF16) | steered (BF16) | Qwen4-35B-A3B-FP8 | steered (FP8) |
|---|---|---|---|---|
| Traduccion a simplificado (24) | 100% | 100% | 100% | 100% |
| Traduccion a tradicional (12) | 75,0% | 83,3% | 75,0% | 91,7% |
| Explicar una palabra china (24) | 66,7% | 66,7% | 79,2% | 58,3% |
| Cita (12) | 25,0% | 33,3% | 50,0% | 50,0% |
| Nombre (12) | 16,7% | 16,7% | 41,7% | 25,0% |
| Cadenas de codigo (12) | 83,3% | 83,3% | 83,3% | 75,0% |
| Mixto (12) | 58,3% | 41,7% | 41,7% | 41,7% |

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 60,2 GB en safetensors FP8, por lo que se necesita al menos esa cifra mas overhead de activaciones y cache KV; en la practica, un nodo con 80 GB de VRAM es el minimo comodo para FP8.
- GPU recomendadas: H100 (80 GB) o A100 (80 GB) para FP8; multiples RTX 4090 (24 GB) requeririan tensor parallelism o cuantizacion adicional.
- No cabe en una unica GPU de consumo (RTX 4090, 24 GB) en FP8 sin cuantizacion adicional o sharding.
- Opciones de despliegue: transformers (libreria declarada); el tag endpoints_compatible sugiere compatibilidad con endpoints gestionados. No se documenta soporte explicito de vLLM, llama.cpp, Ollama o TGI en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-FP8 (base) | 56,8B totales | no disponible | Apache-2.0 | Modelo original sin edicion; 37,2% de fugas no-JIS en japones |
| Qwen4-35B-A3B-steered-ja-no-zh-leak-lmhead-v1 (BF16) | 56,8B totales | no disponible | Apache-2.0 | Version BF16 del mismo autor, mismos resultados con 0,5% de fugas no-JIS |
| Baseline SFT-only (LoRA, FP8) | no disponible | no disponible | no disponible | Fine-tuning con LoRA solo SFT; elimina casi toda la fuga (2,0%) pero rompe el thinking (49,5% de cierre) y baja la precision factual al 39,5% |

## Limitaciones y advertencias

- Los caracteres chinos compartidos con el japones no se eliminan: solo se corrigen las fugas de simplificados. Persisten usos como 的 en lugar de の, 之, 而, 也, 例如, 下列 o 角色, que suponen la mayor parte de la fuga restante detectada por el juez LLM (25,4% en la version FP8 editada).
- El chino citado dentro de texto japones puede reescribirse: el autor documenta que 新年快乐 paso a 新年快楽, y que en explicaciones de palabras chinas se escribio 削除 por 删除 y 報紙 por 报纸. El chino intencionado bajo del 72,2% al 66,7% en la version FP8 (diferencia pareada de -5,6 puntos, IC bootstrap del 95% [-13,0, +2,8]).
- Evaluaciones pequenas: 100 preguntas x 2 muestras y 54 prompts x 2. Las diferencias deben tratarse como estimaciones, no como garantias.
- Solo se evaluo la ruta de texto; el codificador de vision no se toco ni se valido.
- Riesgo de alucinacion no cuantificado en la informacion proporcionada; la precision factual se midio con una heuristica de palabras clave sobre entidades locales japonesas (84,5% en FP8).
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento en produccion ni sobre la calidad del chino incrustado.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akkikiki/Qwen4-35B-A3B-FP8-steered-ja-no-zh-leak-lmhead-v1
- Version BF16 equivalente: https://huggingface.co/akkikiki/Qwen4-35B-A3B-steered-ja-no-zh-leak-lmhead-v1
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- README en japones: https://huggingface.co/akkikiki/Qwen4-35B-A3B-FP8-steered-ja-no-zh-leak-lmhead-v1/blob/main/README_ja.md
