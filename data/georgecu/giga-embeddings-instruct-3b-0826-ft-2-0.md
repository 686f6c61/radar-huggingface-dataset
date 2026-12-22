# GeorgeCU/Giga-Embeddings-instruct-3B-0826-ft-2.0

## Resumen

Giga-Embeddings-instruct-3B-0826-ft-2.0 es un adaptador LoRA publicado por el usuario GeorgeCU sobre el modelo de embeddings ai-sage/Giga-Embeddings-instruct-3B-0826. Su propósito es la extracción de características (feature-extraction) para tareas de recuperación, clasificación, clustering y evaluación de similitud semántica (STS) en el dominio financiero y regulatorio, entrenado a partir de documentos públicos del Banco de Rusia organizados en 22 dominios temáticos.

El adaptador se ha entrenado con datos de pares pregunta-respuesta del Banco de Rusia, junto con conjuntos etiquetados para clasificación y clustering (6 112 / 774 / 695 muestras en train / validation / test), mezclando además datos de lenguaje general para preservar el rendimiento fuera del dominio financiero. El resultado es un adaptador de 33 030 144 parámetros (66,1 MB en BF16) que se aplica sobre la base de 3B de parámetros del modelo original.

La relevancia actual del modelo radica en su especialización vertical: cubre áreas como regulación bancaria, política monetaria, protección del consumidor financiero, seguridad de la información, infraestructura del mercado financiero, historiales de crédito, microfinanzas, sistema nacional de pagos, fondos de pensiones, prevención de blanqueo de capitales, mercado de valores, seguros y estabilidad financiera, entre otras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer (modelo base ai-sage/Giga-Embeddings-instruct-3B-0826) |
| Parametros totales | 33 030 144 parámetros en el adaptador LoRA (modelo base de 3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el entrenamiento usa datos en ruso del Banco de Rusia y datos generales) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adapter_model.safetensors, BF16) |

## Arquitectura y entrenamiento

El adaptador LoRA se aplica sobre las proyecciones `q_proj`, `k_proj`, `v_proj` y `o_proj` del modelo base, con rango `r = 64`, `alpha = 128` y dropout `0.05`. El entrenamiento se realizó en dos etapas en precisión BF16, usando la función de pérdida Cached Multiple Negatives Ranking Loss para las tareas de recuperación.

La primera etapa consistió en 1 época, 3 693 pasos, con tasa de aprendizaje `6e-5`, schedule coseno y warmup del 10 %, con un batch por dispositivo de 256 y mini-batch de 64. El checkpoint seleccionado fue el paso 2 772 según el MRR@10 de validación. La segunda etapa partió de ese checkpoint y ejecutó 800 pasos adicionales (aproximadamente 0,166 épocas) con tasa `3e-5`, warmup de 20 pasos, batch por dispositivo de 256 y mini-batch de 32. El mejor checkpoint de la segunda etapa fue el paso 300, con un MRR@10 de validación del 91,85 %.

Los datos de entrenamiento combinan pares pregunta-respuesta del Banco de Rusia distribuidos en 22 dominios temáticos, con conjuntos etiquetados para clasificación y clustering (6 112 muestras de entrenamiento, 774 de validación y 695 de test), y datos de lenguaje general mezclados para evitar el olvido catastrófico en tareas no financieras. No se especifica el número total de tokens de entrenamiento ni la composición exacta del dataset general.

## Capacidades

- Generación de embeddings para búsqueda semántica y recuperación de información en el dominio financiero y regulatorio ruso.
- Clasificación de textos por tema en 22 dominios del Banco de Rusia.
- Clustering de documentos por similitud semántica.
- Evaluación de similitud semántica entre textos (STS).
- Soporte de instrucciones para tareas de recuperación (modelo base "instruct").
- Capacidades multilingües: no disponibles explícitamente, aunque el modelo base está orientado al ruso.
- No se documenta soporte de tool calling, function calling, agentes ni modos de razonamiento.
- No se documenta soporte de visión ni audio.

## Casos de uso

- Búsqueda de normativa regulatoria: el modelo permite recuperar pasajes relevantes de documentos del Banco de Rusia ante consultas en lenguaje natural, gracias al entrenamiento con pares pregunta-respuesta del dominio.
- Clasificación automática de documentos regulatorios: puede asignar etiquetas temáticas (por ejemplo, política monetaria, seguros, mercado de valores) a documentos nuevos, usando el clasificador entrenado sobre las 22 categorías.
- Clustering de expedientes financieros: agrupa grandes volúmenes de documentos por similitud semántica para facilitar la exploración y el análisis exploratorio de corpus regulatorios.
- Sistemas de soporte a la decisión en cumplimiento normativo: permite localizar referencias concretas en normativa de prevención de blanqueo de capitales, protección del consumidor financiero o seguridad de la información.
- Búsqueda interna en entidades financieras: indexación de circulares, resoluciones y guías del banco central para uso de equipos de compliance y auditoría.
- Análisis de similitud entre documentos: comparación semántica entre borradores regulatorios o entre textos de distintas jurisdicciones para detectar solapamientos o divergencias.
- Filtrado y priorización de documentación en pipelines de ingesta: el modelo puede puntuar la relevancia de documentos entrantes respecto a consultas predefinidas antes de pasarlos a un sistema de revisión humana.

## Benchmarks y rendimiento

Los resultados detallados se presentan en la model card en forma de gráficas (imágenes), no como tablas numéricas. Los datos explícitamente disponibles son:

| Metrica | Valor |
|---|---|
| MRR@10 en validación (mejor checkpoint, etapa II, paso 300) | 91,85 % |
| Tamaño del adaptador LoRA | 33 030 144 parámetros, 66,1 MB (BF16) |
| Pasos de entrenamiento (etapa I) | 3 693 (1 época) |
| Pasos de entrenamiento (etapa II) | 800 (≈ 0,166 épocas) |

La model card incluye gráficas comparativas de MRR@10, ARI/V-measure y Weighted F1 por dominio entre la versión base y la versión con LoRA, así como resultados en ruso MTEB v1.1, pero los valores numéricos concretos de esas gráficas no están disponibles en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente. El adaptador LoRA ocupa 66,1 MB en BF16 y se aplica sobre un modelo base de 3B de parámetros, por lo que el requisito real vendrá determinado por el modelo base.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: depende del modelo base de 3B; no se especifica en la model card.
- Opciones de despliegue: la librería declarada es `peft`, lo que implica carga mediante la librería PEFT de Hugging Face sobre el modelo base. No se documentan opciones de despliegue adicionales (vLLM, llama.cpp, Ollama, TGI, etc.).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. El modelo base ai-sage/Giga-Embeddings-instruct-3B-0826 sería el punto de comparación natural, pero no se dispone de sus especificaciones detalladas (contexto, licencia, benchmarks) en la información proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido, lo que supone un riesgo para producción.
- Idiomas soportados no especificados: el entrenamiento se centra en ruso (documentos del Banco de Rusia) y datos generales; el rendimiento en castellano u otros idiomas no está documentado.
- Longitud de contexto no disponible: no se puede planificar el truncado de documentos largos sin consultar la documentación del modelo base.
- Sesgo de dominio: el adaptador está especializado en 22 dominios regulatorios rusos; su rendimiento fuera de ese dominio depende de la mezcla de datos generales, cuyo efecto no está cuantificado en el texto.
- Riesgo de alucinación: al tratarse de un modelo de embeddings, no genera texto, pero la calidad de la recuperación puede degradarse en consultas ambiguas o fuera de dominio.
- Dependencia del modelo base: el adaptador solo funciona junto con ai-sage/Giga-Embeddings-instruct-3B-0826; no es un modelo autónomo.
- Repositorio de tamaño reducido (0,1 GB) y con pocas descargas (385) y likes (5): la madurez y el mantenimiento del proyecto no están garantizados.
- No se documentan restricciones específicas de uso ni advertencias adicionales del autor más allá de las notas de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/GeorgeCU/Giga-Embeddings-instruct-3B-0826-ft-2.0
- Modelo base: https://huggingface.co/ai-sage/Giga-Embeddings-instruct-3B-0826
- Banco de Rusia (fuente de datos): https://www.cbr.ru/
- Contacto del autor: tebelev99@mail.ru
