# antirez/mistral-5-nano-gguf

## Resumen

Conversión a GGUF del modelo NemoChonk-Nano-95B-A7B-Preview de Mistral, publicada por el desarrollador Salvatore Sanfilippo (antirez) para su runtime DwarfStar (ds4). Se trata de un modelo multimodal de tipo image-text-to-text con arquitectura MoE de 98.492.739.295 parámetros totales y, según el nombre del checkpoint base, aproximadamente 7.000 millones de parámetros activos (95B-A7B). El objetivo de esta publicación no es el modelo en sí, sino ofrecer pesos cuantizados listos para ejecutarse en DwarfStar con soporte de visión y predictor MTP integrados en un único archivo.

La relevancia práctica reside en que permite ejecutar un modelo MoE de casi 100.000 millones de parámetros en equipos con 64-128 GB de memoria unificada (por ejemplo, Macs con Apple Silicon) gracias a cuantizaciones agresivas (MXFP4, Q2_K, IQ2_XXS) que reducen el archivo a entre 33,76 GiB y 54,49 GiB incluyendo el codificador de imagen. Cada GGUF incluye el modelo de lenguaje, su predictor MTP y el codificador de imagen BF16, sin necesidad de un proyector separado.

La publicación tiene 0 descargas y 1 like en el momento de la consulta, con fecha de creación de 2026-12-18, y se distribuye bajo la licencia Mistral 5 Ecosystem Open-Weight License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (según nomenclatura 95B-A7B del modelo base); arquitectura interna detallada no disponible |
| Parametros totales | 98.492.739.295 |
| Parametros activos | ~7B (inferido de la nomenclatura A7B; no confirmado en la información) |
| Longitud de contexto | No disponible (el ejemplo de ejecución usa `--ctx 8192`) |
| Tipos de cuantizacion | Q8_0 para proyecciones densas; MXFP4, Q2_K, IQ2_XXS para expertos enrutados (combinaciones MXFP4, MXFP4-Q2_K, IQ2_XXS-Q2_K, Q2_K) |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | GGUF (layout de archivo único de DwarfStar con visión y MTP) |

## Arquitectura y entrenamiento

El modelo base es mistralai/NemoChonk-Nano-95B-A7B-Preview, un modelo multimodal image-text-to-text con arquitectura de mezcla de expertos (MoE), a juzgar por el sufijo "A7B" y la descripción de "expertos enrutados" en la model card. Las proyecciones densas se cuantizan a Q8_0 y los expertos enrutados a formatos de menor precisión (MXFP4, Q2_K, IQ2_XXS). La conversión incluye un predictor MTP (multi-token prediction) que puede activarse con la bandera `--mtp` para decodificación especulativa, y un codificador de imagen BF16 embebido en el mismo archivo GGUF.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detalla la arquitectura interna del transformer (número de capas, dimensión, número de expertos). Las proyecciones de dos bits "up" se calibraron sobre texto y código, y la model card advierte que la cuantización a dos bits de las proyecciones up penaliza más a Nano que a Flash.

## Capacidades

- Generación de texto y razonamiento (modelo de lenguaje de 95B-A7B).
- Procesamiento de imagen y texto (pipeline image-text-to-text), con codificador de imagen BF16 incluido en el archivo.
- Decodificación especulativa mediante predictor MTP integrado (bandera `--mtp`).
- Ejecución en un único archivo GGUF sin proyector separado.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Modo de razonamiento extendido (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: los archivos de 33,76-54,49 GiB permiten ejecutar un MoE de ~95B parámetros en equipos con 64-128 GB de memoria unificada usando DwarfStar, sin depender de GPU dedicadas.
- Análisis de imágenes con descripción textual: gracias al codificador de imagen BF16 embebido, se puede pasar una fotografía con `--image photo.jpg` y obtener descripciones, respuestas a preguntas visuales o extracción de información.
- Prototipado de agentes con decodificación especulativa: el predictor MTP integrado permite experimentar con generación acelerada en local antes de desplegar en infraestructura mayor.
- Evaluación de cuantizaciones agresivas: los cuatro archivos con distintos niveles de cuantización (MXFP4, MXFP4-Q2_K, IQ2_XXS-Q2_K, Q2_K) permiten medir el impacto de la precisión en la calidad de salida para texto y código.
- Investigación en modelos MoE de gran escala: útil para estudiar el comportamiento de expertos enrutados cuantizados a 2-4 bits en tareas de lenguaje e imagen.
- Desarrollo y pruebas de DwarfStar (ds4): estos GGUF sirven como referencia para validar el soporte de visión y MTP del runtime de antirez.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: entre 33,76 GiB (IQ2_XXS-Q2_K) y 54,49 GiB (MXFP4) para el archivo con visión incluida; el repo completo ocupa 183,3 GB.
- Recomendación del autor: MXFP4 para máquinas con 128 GB; MXFP4-Q2_K (45,66 GiB) para Macs de 64 GB.
- GPU recomendadas: no especificadas en la información; el runtime DwarfStar se compila para la GPU del usuario.
- Cabe en GPU de consumo: no confirmado; los tamaños de archivo exceden la VRAM de GPUs de consumo típicas (24 GB), por lo que el caso realista es memoria unificada de 64-128 GB o GPUs de datacenter.
- Opciones de despliegue: DwarfStar (ds4) con soporte de visión Mistral 5; otros lectores GGUF no están probados según la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| antirez/mistral-5-nano-gguf (esta ficha) | 98,49B totales (~7B activos) | No disponible | Mistral 5 Ecosystem Open-Weight License | GGUF para DwarfStar |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | ~95B totales (~7B activos) | No disponible | No disponible | Pesos originales en Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- La cuantización a dos bits de las proyecciones up degrada más a Nano que a Flash, según advierte el autor; la calidad puede resentirse en los archivos Q2_K e IQ2_XXS.
- Soporte en lectores GGUF distintos de DwarfStar no está probado; el layout de archivo único con visión y MTP es específico de ds4.
- Licencia "mistral-5-ecosystem-open-weight-license": es necesario revisar los términos del archivo LICENSE.md antes de uso comercial; no es una licencia permisiva estándar.
- Idiomas soportados no documentados.
- Longitud de contexto máxima no documentada (el ejemplo usa 8192 tokens).
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- Publicación con 0 descargas y 1 like: ecosistema de usuarios muy reducido, lo que implica poca validación comunitaria.
- El modelo es una preview del modelo base, no una versión final.

## Enlaces

- Hugging Face: https://huggingface.co/antirez/mistral-5-nano-gguf
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio DwarfStar: https://github.com/antirez/ds4
- Licencia: LICENSE.md (referenciado en la model card del repositorio)
