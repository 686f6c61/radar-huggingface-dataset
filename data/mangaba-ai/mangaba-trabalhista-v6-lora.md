# mangaba-ai/Mangaba-Trabalhista-v6-LoRA

## Resumen

Mangaba-Trabalhista-v6-LoRA es un adaptador LoRA (PEFT) desarrollado por mangaba-ai que especializa al modelo base Qwen3.6-35B-A3B en derecho laboral brasileño (CLT y legislación trabajista vigente). Se publica como adaptador ligero (repositorio de 0,1 GB) en lugar de un modelo completo, lo que permite servirlo junto al modelo base en la misma GPU mediante vLLM y seleccionarlo por petición.

El adaptador se entrena sobre 4.842 pares pregunta-respuesta del subconjunto `trabalhista` del dataset Mangaba-Leis-QA (4,8 M tokens, 1 época, 74 pasos) y está pensado para combinarse con una capa de recuperación jurídica (Mangaba-Embed-Juridico y Mangaba-Rerank-Juridico). La licencia Apache 2.0 facilita su integración en productos comerciales.

Su interés radica en el enfoque de "especialistas sectoriales" servidos sobre un único modelo base: se obtiene una mejora medible en precisión jurídica (95% de contenido ≥ 4 frente al 82% del sistema de producción en el test del autor) sin duplicar el coste de inferencia de un segundo modelo grande.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre modelo base Qwen3.6-35B-A3B (transformer MoE con atención linear y especialista compartido) |
| Parametros totales | No disponibles para el adaptador; el modelo base es de 35B totales |
| Parametros activos | 3B activos en el modelo base (MoE) |
| Longitud de contexto | Secuencias de entrenamiento de hasta 3.072 tokens; ventana del modelo base no disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Portugués (pt, pt-br) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA, librería PEFT) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 16, alpha 32 y dropout 0,05 aplicado a las capas de atención, atención linear y al experto compartido del MoE del modelo base Qwen3.6-35B-A3B. El entrenamiento se realizó con AdamW, learning rate 1e-4 sobre el subconjunto `trabalhista` del dataset Mangaba-Leis-QA: 4.842 pares pregunta-respuesta, 4,8 M tokens, 1 época y 74 pasos, con secuencias de hasta 3.072 tokens, en una DGX Spark durante las madrugadas del 16 y 17 de diciembre de 2026.

No se indica en la información disponible si hubo RLHF, DPO u otras fases de alineamiento adicionales. El adaptador no se sirve como modelo independiente: requiere el modelo base y se carga dinámicamente (por ejemplo, con `--enable-lora` y `--max-lora-rank 16` en vLLM) seleccionándolo por el nombre del módulo en la petición.

## Capacidades

- Generación de texto especializada en derecho laboral brasileño (CLT y legislación trabajista vigente).
- Respuesta a preguntas sobre artículos concretos de la legislación, con citación del artículo correcto (98% de acierto en el test del autor con la misma búsqueda que producción).
- Mejor rendimiento cuando se le proporcionan en el prompt los fragmentos de ley recuperados por un pipeline de RAG jurídico (Mangaba-Embed-Juridico + Mangaba-Rerank-Juridico).
- Integración con el modelo base Qwen3.6-35B-A3B, con soporte heredado de las capacidades del base (no detalladas en la información disponible).
- Multilingüe: no disponible; el adaptador está orientado a portugués.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Asistencia jurídica laboral interna: integrado en un portal de RRHH, el modelo responde consultas de empleados y responsables sobre vacaciones, jornada, rescisão o CLT, aportando los artículos aplicables y reduciendo el volumen de consultas al departamento legal.
- RAG sobre normativa laboral: combinado con Mangaba-Embed-Juridico y Mangaba-Rerank-Juridico, se usa para construir un buscador que devuelve respuestas fundadas en fragmentos de ley recuperados, con citación del artículo correcto.
- Soporte a despachos y asesorías: ayuda a abogados laboralistas a redactar borradores de respuestas a reclamaciones o a localizar rápidamente artículos de la CLT relevantes para un caso concreto.
- Atención al cliente en empresas: primera línea de respuesta a preguntas frecuentes sobre derechos laborales en canales de mensajería, escalando a un humano cuando la consulta requiere interpretación de convenios colectivos o litigios.
- Formación corporativa: generación de explicaciones sobre la normativa laboral para materiales de onboarding o cuestionarios de cumplimiento, a partir de fragmentos de ley.
- Clasificación y análisis documental: apoyo al etiquetado y resumen de documentos laborales internos (contratos, notificaciones, comunicados) con referencia normativa, integrándolo en pipelines de compliance.
- Autoservicio para gestorías: asistente que responde a dudas sobre cálculo o interpretación de cláusulas de la CLT en aplicaciones de nómina de terceros, sin sustituir la validación de un profesional.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 60 preguntas de test sobre artículos de la legislación laboral, evaluados con mangaba-titan como juez (nota de 1 a 5 para contenido).

| Sistema | Contenido ≥ 4 | Nota media | Cita el artículo correcto |
|---|---|---|---|
| Producción (titan + búsqueda jurídica afinada) | 82% | 4,47 | 97% |
| Trabajista v6 (adaptador) | 95% | 4,83 | 95% |

Segunda ronda, 19/12/2026, con la misma búsqueda de producción para ambos sistemas, mismas 60 preguntas y mismo juez:

| Misma búsqueda (19/12) | Contenido ≥ 4 | Nota media | Cita el artículo correcto |
|---|---|---|---|
| Producción | 83% | 4,50 | 97% |
| Trabajista v6 + búsqueda de producción | 93% | 4,77 | 98% |

Velocidad medida en una GPU DGX Spark con 1 usuario: 87 tokens/s con el adaptador y 103 tokens/s sin él.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; depende del modelo base Qwen3.6-35B-A3B (35B totales, 3B activos) y del método de cuantización empleado. El adaptador en sí ocupa 0,1 GB en disco.
- GPU: el entrenamiento y la evaluación del autor se realizaron en una DGX Spark. No se especifican GPU mínimas para inferencia.
- Consumo en GPU de consumo: no disponible; los 35B del modelo base lo sitúan previsiblemente fuera de GPU de consumo sin cuantización agresiva, aunque no hay datos publicados que lo confirmen.
- Despliegue: vLLM es el método documentado, activando LoRA con `--enable-lora --max-lora-rank 16 --lora-modules trabalhista=<id>` y sirviendo el adaptador con `"model": "trabalhista"` en la petición. Otros motores (llama.cpp, Ollama, TGI) no se mencionan en la información disponible.
- Latencia y throughput: 87 tokens/s con adaptador frente a 103 tokens/s sin él, en DGX Spark con un usuario (pérdida aproximada del 15% en rendimiento por la sobrecarga del LoRA).

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Mangaba-Trabalhista-v6-LoRA | Adaptador LoRA sobre Qwen3.6-35B-A3B | Base 35B / 3B activos | 3.072 tokens en entrenamiento | 93-95% contenido ≥ 4 en test interno de 60 preguntas | Apache 2.0 | Hugging Face (57 descargas) |
| Qwen3.6-35B-A3B (base) | Modelo MoE completo | 35B / 3B activos | No disponible | Referencia para el adaptador; 103 tokens/s sin adaptador en DGX Spark | Apache 2.0 | Hugging Face |
| Sistemas jurídicos portugueses comparables | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre alternativas específicas de modelos jurídicos en portugués comparables dentro del material proporcionado.

## Limitaciones y advertencias

- El propio autor advierte que el modelo no sustituye la orientación de un abogado; debe tratarse como asistente de bajo nivel de riesgo jurídico y no como fuente de verdad normativa.
- Especializado en la legislación laboral brasileña y en portugués (pt-br); no se debe asumir rendimiento en otros idiomas o jurisdicciones.
- El adaptador solo funciona con el modelo base Qwen3.6-35B-A3B; no es un modelo autónomo.
- Los resultados de evaluación provienen de un test interno de 60 preguntas con un juez basado en el propio ecosistema del autor (mangaba-titan), lo que puede introducir sesgo de evaluación; no hay validación externa publicada.
- Riesgo de alucinación en artículos o jurisprudencia no cubiertos por los fragmentos recuperados; el rendimiento baja del 95% al 93% cuando se usa la búsqueda de producción en lugar de los fragmentos ya recuperados, y la citación correcta pasó del 95% al 98% según la ronda.
- Licencia Apache 2.0 sin restricciones adicionales documentadas para uso comercial, aunque debe verificarse el cumplimiento de las condiciones de licencia del modelo base y del dataset.
- En producción se recomienda combinar el adaptador con el pipeline de RAG jurídico; su uso sin recuperación de fragmentos no está evaluado en la información disponible.
- Pérdida de rendimiento del ~15% (87 frente a 103 tokens/s) al servir el adaptador con vLLM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Trabalhista-v6-LoRA
- Dataset Mangaba-Leis-QA: https://huggingface.co/datasets/mangaba-ai/Mangaba-Leis-QA
- Modelo de embeddings jurídicos: https://huggingface.co/mangaba-ai/Mangaba-Embed-Juridico
- Modelo de reranking jurídico: https://huggingface.co/mangaba-ai/Mangaba-Rerank-Juridico
- Colección Especialistas sectoriales: https://huggingface.co/collections/mangaba-ai/mangaba-ai-especialistas-setoriais-8b-6b0c19d1294d30cac4a10c8a
- Sitio del autor: https://www.mangaba.ia.br
- Perfil del autor en Hugging Face: https://huggingface.co/mangaba-ai
