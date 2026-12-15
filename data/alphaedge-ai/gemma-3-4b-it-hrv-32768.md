# alphaedge-ai/gemma-3-4b-it-hrv-32768

## Resumen

`alphaedge-ai/gemma-3-4b-it-hrv-32768` es una variante "trimmed" (podada en vocabulario) de `google/gemma-3-4b-it`, publicada por el usuario alphaedge-ai y optimizada para el idioma croata (`hr`). El proceso de trimming reduce el vocabulario original de 262.144 tokens a 32.768 tokens, lo que recorta el numero total de parametros en un 13,66% (de 4.300.079.472 a 3.712.713.072) y disminuye de forma significativa la huella de memoria del modelo.

La poda se realizo a partir de 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, eliminando los tokens poco frecuentes en croata. El resultado es un modelo mas ligero que deberia comportarse de forma similar al original en croata, pero que previsiblemente degrada su rendimiento en otros idiomas al haber perdido tokens de su vocabulario.

Es relevante porque ilustra una tecnica practica de reduccion de costes de despliegue para modelos multimodales pequenos (la familia Gemma 3 4B es image-text-to-text), manteniendo la licencia Gemma y la compatibilidad con `transformers` y `text-generation-inference`. El modelo base emplea una arquitectura transformer y la model card no detalla la longitud de contexto efectiva, aunque el nombre del repositorio sugiere 32.768 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de google/gemma-3-4b-it; multimodal image-text-to-text en el modelo base) |
| Parametros totales | 3.712.713.072 (modelo podado); 4.300.079.472 en el original |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (el nombre del repo indica 32768) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar via transformers) |
| Idiomas soportados | croata (`hr`) como idioma objetivo; otros idiomas no garantizados tras el trimming |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `google/gemma-3-4b-it`, un transformer multimodal de la familia Gemma 3 (informe tecnico arXiv:2503.19786). No se ha realizado un reentrenamiento completo: la modificacion consiste en un trimming de vocabulario que reduce el embedding y la capa de salida de 262.144 a 32.768 tokens, eliminando los tokens que no aparecen (o aparecen muy poco) en un corpus de mineria de 200.000 textos en croata extraidos de `lbourdois/fineweb-2-trimming`.

La reduccion de vocabulario supone un 87,50% menos de tokens en el vocabulario y un 13,66% menos de parametros totales. No se documentan en la model card datos sobre tokens de entrenamiento adicionales, RLHF/DPO ni innovaciones tecnicas propias mas alla del propio procedimiento de trimming descrito en el blog de Hugging Face "Introduction to Trimming".

## Capacidades

- Generacion de texto conversacional en croata, con plantilla de chat (`apply_chat_template`).
- Capacidad multimodal image-text-to-text heredada del modelo base Gemma 3 4B (el pipeline declarado en el Hub es `text-generation`, pero los tags incluyen `image-text-to-text`).
- Razonamiento y generacion de codigo y matematicas en la medida en que lo soporte el modelo base; no hay evaluacion especifica tras el trimming.
- Soporte de tool calling / function calling heredado de Gemma 3 instruct (no verificado en la model card).
- Capacidades de agente y razonamiento multi-paso heredadas del modelo base, sin validacion especifica.
- Multilingue limitado: el trimming elimina tokens poco usados en croata, por lo que el rendimiento en otros idiomas puede degradarse.
- No se mencionan modos especiales (thinking, audio) en la informacion disponible.

## Casos de uso

- Atencion al cliente en croata: el modelo puede gestionar conversaciones multi-turno en croata con una huella de memoria reducida, adecuado para despliegues con presupuesto de VRAM ajustado.
- Generacion de contenido editorial en croata: redaccion de articulos, resumenes y respuestas en croata aprovechando el vocabulario podado y la reduccion de parametros.
- Clasificacion y extraccion de informacion en croata: tareas de etiquetado, extraccion de entidades o resumen sobre documentos en croata, donde el vocabulario reducido cubre la mayoria de tokens frecuentes.
- Despliegue en entornos con GPU consumer: al reducir parametros y embeddings, el modelo cabe con mas holgura en GPUs de gama media para prototipado e inferencia local.
- Chatbot multimodal en croata: al heredar la naturaleza image-text-to-text del base, puede usarse para preguntas sobre imagenes con respuestas en croata (no verificado tras el trimming).
- Integracion en pipelines de `text-generation-inference`: el tag `endpoints_compatible` y `text-generation-inference` facilitan su despliegue en infraestructura de inferencia gestionada.
- Fine-tuning ligero sobre dominio croata: el menor tamano de vocabulario reduce el coste de adaptacion (LoRA, etc.) para dominios especificos en croata.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 7,4 GB de pesos (tamano del repo), por lo que se necesita del orden de 8-10 GB de VRAM incluyendo overhead de activaciones y KV cache.
- En cuantizacion de 8 bits: alrededor de 4 GB; en 4 bits: alrededor de 2-3 GB (estimacion basada en el numero de parametros; no confirmada por el autor).
- GPU recomendadas: A100, H100, L40S para produccion; RTX 4090, RTX 3090 y GPUs con 12-24 GB para inferencia local.
- Cabe en GPU consumer: si, en tarjetas con 8-12 GB o mas en fp16, y en tarjetas de 4-6 GB con cuantizacion.
- Opciones de despliegue: `transformers`, `text-generation-inference` (tags `endpoints_compatible` y `text-generation-inference`); no se documentan pesos GGUF para llama.cpp/Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/gemma-3-4b-it-hrv-32768 | 3,71 B | no disponible (nombre indica 32768) | croata | gemma | Podado, 13,66% mas pequeno que el base |
| google/gemma-3-4b-it | 4,30 B | no disponible en esta informacion | multilingue | gemma | Modelo base original, vocabulario 262.144 |
| Otros modelos podados de Gemma 3 4B | no disponible | no disponible | segun idioma | gemma | Variantes similares publicadas por la comunidad |

## Limitaciones y advertencias

- El trimming elimina tokens poco frecuentes en croata; el rendimiento en otros idiomas (incluido espanol) puede degradarse de forma notable.
- No hay benchmarks publicados que validen el rendimiento tras la poda; el autor afirma que "deberia" comportarse de forma similar al original en croata, sin evidencia cuantitativa.
- Riesgo de alucinacion inherente a los modelos de 4B, no evaluado tras el trimming.
- Sesgos heredados del modelo base Gemma 3 y de los datos de mineria (fineweb-2), no analizados en la model card.
- La licencia Gemma Terms of Use impone restricciones de uso comercial y requiere aceptar dichos terminos; el modelo no esta afiliado ni respaldado por Google.
- El pipeline declarado es `text-generation`, aunque los tags incluyen `image-text-to-text`; conviene verificar el soporte multimodal tras la poda.
- No se proporcionan pesos GGUF ni recetas de cuantizacion; el despliegue en llama.cpp/Ollama requeriria conversion propia.
- Repositorio con muy poca traccion (109 descargas, 0 likes) y sin validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-4b-it-hrv-32768
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog "Introduction to Trimming": https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Informe tecnico Gemma 3: https://arxiv.org/abs/2503.19786
- Terminos de uso Gemma: https://ai.google.dev/gemma/terms
