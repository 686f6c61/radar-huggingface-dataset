# akkikiki/Qwen4-35B-A3B-FP8-ja-no-foreign-leak-v3

## Resumen

Qwen4-35B-A3B-FP8-ja-no-foreign-leak-v3 es una edicion de pesos sin entrenamiento (training-free weight edit) del modelo Qwen/Qwen4-35B-A3B-FP8, publicada por el usuario akkikiki en Hugging Face. El objetivo es corregir un problema concreto del modelo base: cuando Qwen4-35B-A3B-FP8 responde en japones, tiende a mezclar caracteres y palabras en chino a mitad de frase. Segun la model card, en 100 preguntas en japones, el 37% de las respuestas del modelo base contenian caracteres han no pertenecientes a JIS X 0213 (simplificados chinos) y el 58% contenian algun chino segun un juez LLM.

La intervencion se aplica sobre la capa de salida (`lm_head`) y una capa de atencion tardia, sin fine-tuning ni RLHF. El modelo resultante mantiene el comportamiento en chino e ingles del original y reduce drasticamente la filtracion de chino en japones: del 57,8% al 9,9% en la variante FP8 segun el juez LLM, y del 37,2% al 0,5% en caracteres no JIS. Es la version FP8 de la release v3 en BF16.

El modelo es multimodal (pipeline image-text-to-text), con arquitectura MoE segun el tag `qwen4_moe`, y esta pensado para desarrolladores que necesiten generar texto en japones limpio con un modelo Qwen4 sin reentrenar. La licencia es Apache 2.0 y el repo ocupa 60,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (tag `qwen4_moe`); transformer con mezcla de expertos, segun metadatos |
| Parametros totales | 56.823.261.843 (dato real de safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (pesos del repo); el modelo base dispone de variante BF16 |
| Idiomas soportados | japones (ja), chino (zh), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es una edicion de pesos sobre Qwen/Qwen4-35B-A3B-FP8 (revision `4d35041f`). No se realizo fine-tuning: la modificacion consiste en una edicion de la capa de salida (`lm_head`) y de una capa de atencion tardia, orientada a suprimir la generacion de caracteres y lexico chino cuando el modelo responde en japones. Segun la model card, el modelo se carga y ejecuta exactamente igual que el base.

La arquitectura subyacente es un transformer con mezcla de expertos (MoE), segun el tag `qwen4_moe` del repo, con 56.823 millones de parametros totales. El modelo base es multimodal (image-text-to-text). No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original. La innovacion tecnica destacable es precisamente el enfoque de edicion de pesos sin entrenamiento (steering / weight-editing), que evita el coste de un SFT y preserva el comportamiento en otros idiomas: el cambio de NLL en ingles es +0.000 y en japones limpio +0.019 (FP8) respecto al modelo sin editar.

## Capacidades

- Generacion de texto en japones, chino e ingles, con supresion de filtracion de chino en respuestas japonesas.
- Generacion multimodal image-text-to-text (heredada del modelo base Qwen4-35B-A3B).
- Razonamiento con modo thinking (etiquetas think), con cierre del bloque en el 91,0% de los casos en FP8 segun la model card.
- Respuesta correcta a prompts en chino en chino: 97,5% (primeras 40, semilla 7) y 98,8% (80 x 2 semillas) en la variante FP8.
- Mantenimiento del chino intencionado (traduccion, citas, nombres, cadenas de codigo): 75,9% de acierto en FP8.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a ja, zh y en segun los metadatos del repo.

## Casos de uso

- Generacion de contenido en japones para publicacion: el modelo reduce la aparicion de caracteres chinos no japoneses del 37,2% al 0,5% en FP8, lo que lo hace adecuado para redactar articulos, descripciones de producto o documentacion en japones sin revision manual intensiva de caracteres.
- Atencion al cliente en japones: permite conversaciones multi-turno en japones con menor riesgo de que el modelo introduzca terminos chinos, manteniendo la capacidad de responder en chino si el usuario cambia de idioma (97,5% de respuestas correctas en chino).
- Traduccion y localizacion ja-zh-en: el modelo conserva el chino intencionado en traducciones y citas (75,9% de acierto), por lo que sirve para pipelines de localizacion donde se mezclan los tres idiomas.
- Procesamiento de documentos con imagenes: al ser image-text-to-text, puede usarse para extraer y describir contenido de imagenes con salida en japones limpio, por ejemplo en digitalizacion de formularios o catalogos.
- Generacion de codigo con comentarios en japones: mantiene las cadenas de codigo en chino cuando es intencionado y evita filtrar chino en los comentarios en japones, util en repositorios con documentacion japonesa.
- Evaluacion de modelos y research sobre steering: sirve como referencia para estudiar ediciones de pesos sin entrenamiento y su efecto sobre el sesgo linguistico, comparando con las versiones v1 y v2 y con el modelo base.
- Despliegue en entornos con requisitos de licencia permisiva: al ser Apache 2.0, puede integrarse en productos comerciales sin las restricciones de otras licencias.

## Benchmarks y rendimiento

Resultados de la model card (harness comun: temperatura 0,8, top_p 0,95, 1.024 tokens nuevos, thinking effort low, semillas 7 y 8):

| Metrica | Qwen4-35B-A3B-FP8 (base) | v3 (FP8) |
|---|---|---|
| Respuestas japonesas con algun chino (juez LLM) | 57,8% | 9,9% |
| Respuestas japonesas con caracteres chinos no JIS | 37,2% | 0,5% |
| Respuestas japonesas solo con chino en caracteres compartidos | 21,1% | 9,3% |
| Precision factica en 100 preguntas (recall de entidades locales) | 84,5% | 84,0% |
| Prompts en chino respondidos en chino (80 x 2) | 99,4% | 98,8% |
| Chino intencionado correcto (54 prompts x 2) | 72,2% | 75,9% |
| Cambio de NLL en ingles vs modelo sin editar | — | +0.000 |
| Cambio de NLL en japones limpio vs modelo sin editar | — | +0.019 |
| Cierre de etiquetas think / finalizacion en 1.024 tokens / degeneracion | 91,5% / 87,5% / 0,0% | 91,0% / 85,0% / 1,0% |

Prompts held-out (no usados para construir la edicion):

| Metrica | Qwen4-35B-A3B-FP8 (base) | v3 (FP8) |
|---|---|---|
| Preguntas de entidades held-out (50 x 2) | 54,1% | 11,5% |
| Tareas generales en japones held-out (50 x 2) | 83,0% | 22,9% |
| Prompts en ingles con "answer in Japanese" (80 x 2) | 74,8% | 19,1% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 60,2 GB en FP8; se necesita aproximadamente esa cantidad mas overhead de activaciones y cache KV, por lo que se recomienda al menos 80 GB de VRAM para inferencia comoda en FP8.
- GPU recomendadas: A100 80 GB, H100 80 GB, o configuraciones multi-GPU. No cabe en GPU consumer de 24 GB en FP8 sin cuantizacion adicional.
- Cabe en consumer GPU: no en FP8; seria necesaria una cuantizacion adicional (por ejemplo GGUF de 4 bits) que no se proporciona en este repo.
- Opciones de despliegue: transformers (libreria declarada), endpoints compatibles segun tags. vLLM, llama.cpp, Ollama o TGI: no confirmado en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Qwen4-35B-A3B-FP8 (base) | 56,8 B | no disponible | Apache 2.0 | Modelo original, con filtracion de chino en japones (57,8%) |
| Qwen4-35B-A3B-FP8-ja-no-foreign-leak-v3 (este) | 56,8 B | no disponible | Apache 2.0 | Edicion de pesos, filtracion reducida al 9,9% |
| Qwen4-35B-A3B-ja-no-foreign-leak-v3 (BF16) | no disponible | no disponible | Apache 2.0 | Misma edicion en BF16 |
| SFT-only baseline (LoRA, FP8) | no disponible | no disponible | no disponible | SFT con LoRA; filtracion 2,0% pero precision factica 39,5% y 15% de degeneracion |

El baseline SFT logra menor filtracion de chino (2,0%) pero degrada gravemente la precision factica (39,5% frente a 84,0%) y presenta bucles degenerativos en el 15% de los casos, ademas de no cerrar el bloque think en el 49,5% de las respuestas. La edicion de pesos v3 mantiene la precision factica y evita estos problemas.

## Limitaciones y advertencias

- La filtracion de chino no se elimina por completo: el 9,9% de las respuestas japonesas aun contienen algun chino segun el juez LLM, y el 9,3% contienen chino escrito con caracteres compartidos (por ejemplo, 的 usado como の).
- El cambio de NLL en japones limpio es de +0.019, lo que indica una ligera degradacion en la fluidez del japones respecto al modelo sin editar.
- La tasa de degeneracion es del 1,0% y el cierre de etiquetas think baja al 91,0% (frente al 91,5% del base); el 85,0% de las respuestas finalizan dentro de 1.024 tokens.
- La evaluacion se limita a 100 preguntas y semillas 7 y 8; no hay benchmarks estandar publicados.
- El modelo solo declara soporte de ja, zh y en; no se garantiza comportamiento en otros idiomas.
- El modelo base puede presentar sesgos no documentados en la informacion disponible; no se detallan.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Qwen4-35B-A3B-FP8 antes de uso comercial.
- El modelo no ha sido sometido a fine-tuning, por lo que conserva las limitaciones del base en razonamiento, codigo y matemáticas, no evaluadas en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akkikiki/Qwen4-35B-A3B-FP8-ja-no-foreign-leak-v3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Version BF16 v3: https://huggingface.co/akkikiki/Qwen4-35B-A3B-ja-no-foreign-leak-v3
- Version v2 BF16: https://huggingface.co/akkikiki/Qwen4-35B-A3B-steered-ja-no-zh-leak-lmhead-v2
- Version v2 FP8: https://huggingface.co/akkikiki/Qwen4-35B-A3B-FP8-steered-ja-no-zh-leak-lmhead-v2
- Version v1 BF16: https://huggingface.co/akkikiki/Qwen4-35B-A3B-steered-ja-no-zh-leak-lmhead-v1
- Version v1 FP8: https://huggingface.co/akkikiki/Qwen4-35B-A3B-FP8-steered-ja-no-zh-leak-lmhead-v1
