# mmprotest/Muse-Glimmer-1.5-30B-Humanlike-Writer

## Resumen

Muse-Glimmer-1.5-30B-Humanlike-Writer es un ajuste fino (fine-tune) del modelo base OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, publicado por el usuario mmprotest en Hugging Face. Está especializado en generación de texto de estilo humano: correos, publicaciones para redes sociales, escritura creativa, reescritura y edición, con un enfoque explícito en producir borradores que suenen naturales y se puedan enviar sin retoques.

El modelo tiene 29.776.626.688 parámetros en precisión bf16, se distribuye en 12 shards de safetensors con un tamaño de repositorio de 59,6 GB y declara soporte para inglés como único idioma. Se presenta como un modelo "uncensored" orientado a inferencia local (vLLM, SGLang) y con una colección GGUF separada para despliegue en máquinas con menos memoria.

Su relevancia reside en que la model card incluye una evaluación comparativa propia frente a otro modelo de escritura (Hemmingway-1) sobre 100 briefs y 200 borradores puntuados por un revisor automático a ciegas, lo que permite evaluar su calidad de forma relativamente objetiva antes de desplegarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | muse_glimmer (transformer; familia Muse-Glimmer 1.5); detalles internos no disponibles |
| Parametros totales | 29.776.626.688 (aproximadamente 30B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de despliegue usa --max-model-len 4096 |
| Tipos de cuantizacion | bf16 (safetensors); GGUF con IQ4_XS recomendada y otras variantes en la coleccion GGUF |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (12 shards, bf16) y GGUF |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna mas alla de la etiqueta `muse_glimmer` y de la pertenencia a la familia Muse-Glimmer 1.5, cuyo modelo base es OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored. El modelo deriva de Meta (la guia de despliegue enlazada apunta a `meta-models/Muse-Glimmer-1.5-30B`), pero la ficha no proporciona numero de capas, dimensiones de atencion ni tipo de atencion (densa o dispersa).

El ajuste fino esta etiquetado como `distillation` y `fine-tuned` sobre el modelo base sin censura, orientado a tareas de escritura y conversacion. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. El despliegue en vLLM requiere un build con soporte para Muse Glimmer 1.5 y un parser de razonamiento (`--reasoning-parser muse_glimmer`), lo que indica que el modelo puede emitir etiquetas think internas, aunque la model card no describe su comportamiento en detalle.

## Capacidades

- Generacion de texto en ingles con estilo humano y conversacional.
- Redaccion de correos (email writing) y mensajes profesionales.
- Escritura para redes sociales: LinkedIn, Reddit y publicaciones de opinion.
- Escritura creativa, prosa, ficcion y storytelling.
- Edicion, reescritura y parafraseo de textos existentes, incluida la eliminacion de tono corporativo.
- Asistente de escritura conversacional con plantilla de chat incluida.
- Modo de razonamiento opcional (etiquetas think) gestionado mediante el parser `muse_glimmer` en vLLM.
- No se documentan capacidades de tool calling, function calling, agentes, vision ni audio en la informacion disponible, a pesar de la etiqueta `image-text-to-text` presente en los metadatos del Hub.

## Casos de uso

- Redaccion de correos profesionales: el modelo convierte un borrador o unos hechos sueltos en un correo listo para enviar; en la evaluacion del autor, 7 de 20 correos generados se puntuaron como listos para enviar sin cambios.
- Reescritura de publicaciones corporativas: elimina jerga y frases vacias en textos de LinkedIn y comunicados internos, produciendo versiones mas directas y naturales.
- Escritura creativa y ficcion: genera prosa y relatos con estilo menos rigido que los modelos genericos; en la evaluacion fue la categoria con mayor ventaja frente a Hemmingway-1 (3,35 frente a 2,15 sobre 6).
- Mensajes delicados o conversaciones dificiles: redaccion de negativas, feedback o mensajes sensibles con un tono cuidado, como el ejemplo de la model card sobre rechazar una peticion de trabajo gratuito.
- Gestion de mensajes para equipos: redaccion de mensajes de Slack o comunicacion interna con condiciones explicitas (fechas, limites, tono).
- Publicaciones de opinion para Reddit o foros: generacion de textos con un registro mas natural y menos anuncio publicitario.
- Asistente de escritura local: despliegue en estacion de trabajo o servidor propio mediante vLLM o SGLang para tareas de redaccion repetitivas sin dependencia de una API externa.

## Benchmarks y rendimiento

La model card del autor publica una evaluacion propia: 100 briefs de escritura nuevos, 200 borradores y una revision automatica a ciegas. Cada celda muestra la puntuacion media sobre 6 y el numero de borradores valorados como listos para usar sin cambios (voz y disponibilidad ponderan hasta 3 puntos cada una).

| Categoria de brief | Humanlike Writer | Hemmingway-1 |
|---|---:|---:|
| Email | 4,05 · 7/20 | 3,45 · 4/20 |
| LinkedIn | 3,95 · 3/20 | 3,35 · 2/20 |
| Reddit | 3,85 · 2/20 | 3,50 · 2/20 |
| Opinion | 3,70 · 1/20 | 3,05 · 2/20 |
| Creative writing | 3,35 · 0/20 | 2,15 · 1/20 |
| Todos los 100 briefs | 3,78 · 13/100 | 3,10 · 11/100 |

Resultados adicionales del mismo informe:

- Comparacion por pares: Humanlike Writer obtuvo 46 victorias, 30 empates y 24 derrotas frente a Hemmingway-1.
- Hemmingway-1 no devolvio borrador utilizable en 19 prompts y devolvio notas de proceso extensas en 4 mas.
- Sobre los 77 prompts restantes, Humanlike Writer obtuvo 25 victorias, 28 empates y 24 derrotas, con medias de 3,83 frente a 3,91 para Hemmingway-1.
- La mediana de longitud de los correos fue de 43 palabras para Humanlike Writer y 52,5 para Hemmingway-1.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La evaluacion anterior es propia del autor, automatizada y limitada a tareas de escritura, por lo que no equivale a una evaluacion independiente.

## Requisitos de hardware

- Pesos completos en bf16: aproximadamente 59,6 GB de descarga (12 shards); la inferencia en bf16 requiere del orden de 60 GB o mas de VRAM, dependiendo de la longitud de contexto y del overhead del servidor.
- Cuantizacion GGUF IQ4_XS recomendada por el autor para descargas locales mas pequenas; segun el tamano tipico de una cuantizacion de 4 bits para un modelo de 30B, se situaria en torno a 17-19 GB de VRAM o memoria unificada, aunque la model card no da cifras concretas.
- GPU recomendadas: no indicadas explicitamente en la model card. Para bf16 completo serian necesarias GPU de datacenter como A100 80 GB, H100 80 GB o repartir los shards entre varias GPU; para cuantizaciones GGUF de 4 bits, GPU de consumo de 24 GB (RTX 4090, RTX 3090) o memoria unificada de 32 GB o mas son las opciones mas realistas.
- Opciones de despliegue: vLLM con soporte de Muse Glimmer 1.5 (comando de la model card con `--max-model-len 4096` y `--reasoning-parser muse_glimmer`), SGLang (etiqueta en los metadatos), Transformers con plantilla de chat y llama.cpp u otros motores compatibles con GGUF para la coleccion cuantizada.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

La unica comparacion publicada corresponde al autor y se centra en calidad de escritura evaluada por un revisor automatico. No se dispone de comparativas con modelos de la misma categoria fuera de la informacion suministrada.

| Modelo | Parametros | Contexto | Resultado en evaluacion del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Humanlike-Writer | 29,78 B | no disponible (ejemplo con 4096) | 3,78/6 · 13/100 listos para usar | apache-2.0 | Hugging Face (safetensors y GGUF) |
| Hemmingway-1 | no disponible | no disponible | 3,10/6 · 11/100 listos para usar | no disponible | no disponible en esta ficha |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base citado) |

## Limitaciones y advertencias

- Idioma: el modelo declara soporte unicamente en ingles; el rendimiento en castellano no esta documentado.
- Sesgos: la model card no documenta una evaluacion de sesgos; al tratarse de un modelo derivado de una variante "uncensored", su comportamiento ante contenido sensible puede ser menos predictivo.
- Alucinacion: en la propia evaluacion del autor se advierte de que un borrador puede sonar convincente y aun asi requerir correccion factual; no hay datos de tasas de alucinacion.
- Censura y alineamiento: el ajuste sobre un modelo sin censura implica que el control de contenido es menor del habitual, lo que exige filtros propios en produccion.
- Licencia: apache-2.0, lo que permite uso comercial, pero el modelo base y sus datos de entrenamiento no se detallan, por lo que conviene revisar las condiciones del modelo base antes de un despliegue comercial.
- Capacidades no verificadas en la informacion disponible: no conviene asumir tool calling, agentes, vision ni soporte multimodal, pese a la etiqueta `image-text-to-text` de los metadatos; no hay pruebas que lo respalden.
- Evaluacion limitada: el benchmark publicado por el autor es automatico y se centra en tareas de escritura; no sustituye a evaluaciones independientes en calidad general, codigo o razonamiento.
- Longitud de contexto: no declarada; el ejemplo de despliegue limita la ventana a 4096 tokens, lo que restringe casos de uso con documentos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mmprotest/Muse-Glimmer-1.5-30B-Humanlike-Writer
- Coleccion GGUF: https://huggingface.co/mmprotest/Muse-Glimmer-1.5-30B-Humanlike-Writer-GGUF
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Guia de despliegue de Muse-Glimmer 1.5 (Meta): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Comparativas detalladas: https://huggingface.co/mmprotest/Muse-Glimmer-1.5-30B-Humanlike-Writer/blob/main/evaluation/comparisons.md
- Puntuaciones completas (CSV): https://huggingface.co/mmprotest/Muse-Glimmer-1.5-30B-Humanlike-Writer/resolve/main/evaluation/scorecard.csv
