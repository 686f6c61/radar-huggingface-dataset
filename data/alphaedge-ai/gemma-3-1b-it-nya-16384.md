# alphaedge-ai/gemma-3-1b-it-nya-16384

## Resumen

`alphaedge-ai/gemma-3-1b-it-nya-16384` es una version recortada (trimmed) del modelo instructivo `google/gemma-3-1b-it` de Google, especializada en chichewa (codigo ISO `ny`). El autor, `alphaedge-ai`, aplica la tecnica de trimming de vocabulario descrita por Loick Bourdois en el blog de Hugging Face: reduce el vocabulario original de 262.144 tokens a 16.384 tokens, seleccionando los tokens mas relevantes para el idioma objetivo mediante mineria sobre el dataset `lbourdois/fineweb-2-trimming`.

El resultado es un modelo un 28,31% mas pequeno en parametros (716.770.432 frente a 999.885.952 del original) y con una huella de memoria notablemente inferior, manteniendo la arquitectura base de Gemma 3 1B. Es relevante para despliegues en entornos con recursos limitados donde solo se necesita generacion de texto en chichewa, ya que elimina el coste de almacenar y procesar un vocabulario multilingue masivo que no se va a utilizar.

Al tratarse de una poda de vocabulario y no de un reentrenamiento completo, el modelo hereda las capacidades conversacionales del Gemma 3 1B instructivo, pero su rendimiento fuera del chichewa se degrada de forma significativa porque los tokens de otros idiomas han sido eliminados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 3, `gemma3_text`) |
| Parametros totales | 716.770.432 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion posterior via herramientas estandar) |
| Idiomas soportados | chichewa (`ny`) |
| Licencia | Gemma Terms of Use (`gemma`) |
| Formato de pesos | safetensors |

Datos adicionales del repositorio: tamano del repo 1,4 GB, 65 descargas, 0 likes, creado el 2026-03-04 y actualizado el 2026-12-15.

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-3-1b-it`, un transformer decoder-only de la familia Gemma 3 con 999.885.952 parametros y un vocabulario de 262.144 tokens. Sobre esa base se aplica trimming de vocabulario: se minan 97.692 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens mas frecuentes y relevantes en chichewa, y se conserva un subconjunto de 16.384 tokens (una reduccion del 93,75%). Los embeddings de entrada y la matriz de salida se recortan en consecuencia, lo que explica la reduccion del 28,31% en parametros totales.

No se ha realizado un reentrenamiento completo del modelo tras el recorte; la model card indica que el modelo recortado "deberia comportarse de forma similar al original" con solo 16.384 tokens, pero advierte de que puede no funcionar bien en otros idiomas. No se dispone de informacion sobre el proceso de post-entrenamiento (RLHF, DPO) especifico de esta variante, mas alla de lo heredado del modelo base instructivo.

## Capacidades

- Generacion de texto conversacional en chichewa, con plantilla de chat (`apply_chat_template`).
- Hereda el formato instructivo del modelo base `gemma-3-1b-it`.
- Generacion de texto autoregresiva estandar via `transformers`.
- Compatible con text-generation-inference y endpoints compatibles (segun tags del Hub).
- Capacidades multilingues: limitadas al chichewa; el resto de idiomas se degrada por la eliminacion de tokens.
- No hay informacion disponible sobre tool calling, function calling, modo thinking, vision o audio en esta variante (el modelo base Gemma 3 1B es texto, pero la model card no lo detalla).

## Casos de uso

- Generacion de texto en chichewa para aplicaciones locales: el modelo permite producir respuestas conversacionales en chichewa con una huella de memoria reducida, adecuado para despliegues en dispositivos con poca RAM o VRAM.
- Chatbots de atencion al cliente en chichewa: al conservar la plantilla de chat del modelo instructivo, puede gestionar conversaciones multi-turno en ese idioma, aunque la longitud de contexto no esta documentada.
- Traduccion y redaccion asistida en chichewa: util para generar borradores o reformular textos en chichewa en entornos con recursos limitados.
- Despliegue en edge o movil: con 716M de parametros y pesos safetensors, es viable en GPUs consumer y en CPU con cuantizacion, ideal para aplicaciones offline en regiones donde se habla chichewa.
- Investigacion sobre trimming de vocabulario: sirve como caso de estudio reproducible de la tecnica de trimming aplicada a un idioma de bajos recursos, con dataset y metodologia documentados.
- Fine-tuning ligero especifico de dominio: al ser un modelo pequeno y con vocabulario reducido, es adecuado como base para ajuste fino en tareas concretas en chichewa (clasificacion, resumen, generacion de respuestas).
- Prototipado rapido de pipelines de generacion de texto: su bajo coste de carga y su compatibilidad con `transformers` y TGI facilitan pruebas en entornos de desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2 GB en fp16/bf16 (716M parametros); menos de 1 GB con cuantizacion de 4 bits.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100, H100 son suficientes y sobradas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna; tambien es viable en CPU.
- Opciones de despliegue: `transformers`, text-generation-inference (TGI), endpoints compatibles; no se documenta soporte explicito de llama.cpp u Ollama, aunque al ser safetensors se puede convertir a GGUF con herramientas externas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/gemma-3-1b-it-nya-16384` | 716.770.432 | 16.384 | no disponible | Gemma Terms of Use | Hugging Face |
| `google/gemma-3-1b-it` | 999.885.952 | 262.144 | no disponible | Gemma Terms of Use | Hugging Face |
| Otras variantes trimmed de Gemma 3 1B | no disponible | no disponible | no disponible | Gemma Terms of Use | Hugging Face |

La comparativa principal es frente al modelo base: la variante trimmed reduce un 28,31% los parametros y un 93,75% el vocabulario, a cambio de perder cobertura multilingue fuera del chichewa.

## Limitaciones y advertencias

- Rendimiento degradado fuera del chichewa: los tokens de otros idiomas fueron eliminados, por lo que el modelo no es adecuado para tareas multilingues.
- Riesgo de alucinacion: como cualquier modelo de 1B parametros, puede generar contenido incorrecto o inventado; no se han publicado evaluaciones especificas.
- Sesgos conocidos: no disponibles; hereda los del modelo base Gemma 3 1B.
- Longitud de contexto: no documentada en la model card; no asumir valores del modelo base sin verificacion.
- Restricciones de licencia: uso sujeto a los Gemma Terms of Use; el modelo no esta afiliado ni respaldado por Google.
- Caveat de produccion: al ser una poda de vocabulario sin reentrenamiento completo, el comportamiento puede diferir del original en tareas complejas; se recomienda evaluar en el dominio concreto antes de desplegar.
- Repositorio con muy poca traccion (65 descargas, 0 likes) y sin benchmarks publicados; validar calidad de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-1b-it-nya-16384
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper Gemma 3: https://arxiv.org/abs/2503.19786
- Terminos de uso Gemma: https://ai.google.dev/gemma/terms
