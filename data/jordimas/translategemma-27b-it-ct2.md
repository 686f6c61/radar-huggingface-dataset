# jordimas/translategemma-27b-it-ct2

## Resumen

TranslateGemma 27B IT CT2 es la conversión a CTranslate2 del modelo google/translategemma-27b-it, un modelo especializado en traducción automática desarrollado por Google y basado en la familia Gemma 3. Esta versión, publicada por el usuario jordimas, mantiene únicamente el modelo de texto (los pesos de visión no se incluyen) y aplica una cuantización bfloat16 para su uso con el motor de inferencia CTranslate2.

El modelo resuelve la tarea de traducción multilingüe con un pipeline dedicado (`translation`) que acepta códigos de idioma de origen y destino en el prompt. Su relevancia radica en que ofrece una alternativa de despliegue optimizada para producción: CTranslate2 permite ejecutar el modelo con menor huella de memoria y mayor eficiencia que un stack estándar de transformers, manteniendo la calidad de traducción del modelo original de 27B parámetros.

La conversión está pensada para desarrolladores que necesitan integrar traducción de alta calidad en servicios propios con latencia controlada, y se distribuye bajo la licencia Gemma, lo que condiciona su uso comercial a los términos del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 3, modelo de traducción; detalles exactos no disponibles) |
| Parametros totales | 27B (según nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat16 (única incluida en esta conversión) |
| Idiomas soportados | Multilingüe (códigos de idioma de origen y destino en el prompt; lista completa no disponible) |
| Licencia | Gemma |
| Formato de pesos | CTranslate2 (repo de 108.1 GB) |

## Arquitectura y entrenamiento

El modelo base google/translategemma-27b-it pertenece a la familia Gemma 3 de Google y está especializado en traducción automática. Esta conversión a CTranslate2 transforma los pesos originales a formato bfloat16 mediante `ct2-transformers-converter` (CTranslate2 4.9.4, transformers 5.27.1), conservando únicamente el componente de texto e incluyendo los ficheros de tokenizador, plantilla de chat y configuración de generación.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas más allá de la propia cuantización bfloat16 y la optimización de inferencia que aporta CTranslate2.

## Capacidades

- Traducción de texto entre idiomas mediante códigos de idioma de origen y destino en el mensaje del usuario.
- Soporte multilingüe (el modelo base está etiquetado como multilingüe; la lista concreta de idiomas no está disponible).
- Generación de texto con plantilla de chat (`apply_chat_template`).
- Decodificación greedy (`sampling_topk=1`) documentada en el ejemplo de uso.
- Capacidades de visión: no incluidas en esta conversión (los pesos de visión se excluyen explícitamente).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.

## Casos de uso

- Traducción de documentación técnica: el modelo acepta texto con códigos de idioma de origen y destino, por lo que puede integrarse en pipelines que traduzcan manuales o documentación de forma por lotes mediante `generate_batch`.
- Localización de contenido web: con CTranslate2 se puede desplegar un servicio de traducción con menor huella de memoria que un stack estándar, adecuado para traducir artículos o fichas de producto bajo demanda.
- Traducción en atención al cliente: el modelo puede traducir mensajes entrantes y salientes en conversaciones multilingües, usando la plantilla de chat para estructurar cada turno.
- Procesamiento de corpus multilingües para investigación: la evaluación publicada sobre FLORES-200 (en-uk) permite usar el modelo como referencia en experimentos de traducción automática.
- Subtitulado y transcripción traducida: integrado en pipelines de post-procesado de audio, puede traducir transcripciones a otros idiomas antes de generar subtítulos.
- Traducción de correos y comunicaciones internas: desplegado en un servidor propio con CTranslate2, permite traducir comunicaciones corporativas sin enviar datos a servicios externos.
- Evaluación comparativa de motores de inferencia: al ser una conversión a CTranslate2, sirve para medir throughput y latencia frente a otras implementaciones del mismo modelo base.

## Benchmarks y rendimiento

Evaluación publicada en la model card sobre FLORES-200 devtest, en-uk, primeras 400 frases, decodificación greedy:

| Benchmark | Metrica | Valor |
|---|---|---|
| FLORES-200 devtest (en-uk, 400 frases, greedy) | BLEU | 21.05 |
| FLORES-200 devtest (en-uk, 400 frases, greedy) | chrF | 53.64 |

No se han publicado en la información disponible resultados de benchmarks adicionales ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con pesos bfloat16 y 27B parámetros, el modelo completo requiere del orden de decenas de GB de memoria, aunque la cuantización bfloat16 y CTranslate2 reducen el consumo frente a precisión completa.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño del modelo, se orienta a GPU de datacenter (A100, H100) o GPUs de gama alta con suficiente VRAM.
- ¿Cabe en consumer GPU?: no disponible; con 27B parámetros en bfloat16 es improbable que quepa en GPUs de consumo estándar sin cuantización adicional.
- Opciones de despliegue: CTranslate2 (documentado en la model card), con ejemplo de uso mediante `ctranslate2.Generator` y `device="auto"`, `compute_type="auto"`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| jordimas/translategemma-27b-it-ct2 | 27B | no disponible | Gemma | Hugging Face (CTranslate2) |
| google/translategemma-27b-it (base) | 27B | no disponible | Gemma | Hugging Face (transformers) |
| Otros modelos de traducción de tamaño similar | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de modelos alternativos en la información proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Esta conversión solo incluye el modelo de texto; las capacidades de visión del modelo base no están disponibles.
- La licencia Gemma impone restricciones y obligaciones específicas para uso comercial; es necesario revisar los términos del modelo base google/translategemma-27b-it.
- El modelo está especializado en traducción; no está orientado a otras tareas de generación general.
- La lista completa de idiomas soportados no está documentada en la información disponible.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada, pero aplicables por herencia del modelo base.
- La evaluación publicada se limita a un único par de idiomas (en-uk) y 400 frases, por lo que el rendimiento en otros pares no está verificado.
- El repositorio ocupa 108.1 GB, lo que exige espacio de almacenamiento considerable para su descarga y despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/jordimas/translategemma-27b-it-ct2
- Modelo base: https://huggingface.co/google/translategemma-27b-it
- CTranslate2 (repositorio): https://github.com/OpenNMT/CTranslate2
