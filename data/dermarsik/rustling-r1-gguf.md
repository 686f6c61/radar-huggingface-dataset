# dermarsik/rustling-r1-gguf

## Resumen

Rustling R1 (GGUF) es una cuantización en formato GGUF de un modelo derivado de Qwen/Qwen3.5-2B mediante tres rondas de fine-tuning con LoRA, orientado a la aplicación local Rustling y especializado en respuestas en alemán. Lo publica el usuario dermarsik en Hugging Face y se distribuye bajo licencia Apache-2.0.

El modelo resuelve el caso de uso de un asistente conversacional en alemán que se ejecuta en local con llama.cpp, con respuestas directas (sin preguntas de aclaración innecesarias) y capacidad de citar fuentes de investigación con marcadores numéricos entre corchetes. Su relevancia radica en ofrecer un modelo pequeño (1.942.653.248 parámetros según metadatos del Hub, aproximadamente 1,94 mil millones) en cuantización Q4_K_M de unos 1,25 GiB, apto para equipos de consumo.

La información pública disponible es muy limitada: no se documentan datos de entrenamiento, benchmarks ni detalles de la arquitectura más allá del modelo base declarado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (derivado de Qwen/Qwen3.5-2B; arquitectura del base no documentada en la ficha) |
| Parametros totales | 1.942.653.248 (metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | Alemán (de) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B y se ha adaptado mediante LoRA en tres rondas de ajuste. La model card no detalla la arquitectura interna del modelo base (tipo de transformer, mecanismos de atención, longitud de contexto nativa) ni el número de tokens de entrenamiento, la composición del dataset o si se emplearon técnicas de alineación como RLHF o DPO.

El único artefacto de entrenamiento documentado es el procedimiento LoRA en tres rondas. El resultado se exporta a GGUF en cuantización Q4_K_M, con un tamaño de aproximadamente 1,25 GiB, pensado para su ejecución con llama.cpp y la aplicación Rustling. Se incluye además un archivo manifest.json para la gestión de actualizaciones y selección de modelos dentro de la app.

## Capacidades

- Generación de texto conversacional en alemán con respuestas naturales.
- Estilo de respuesta directo: ofrece consejos prácticos cotidianos sin formular preguntas de aclaración innecesarias.
- Citación de fuentes de investigación mediante marcadores numéricos del tipo [1], [2].
- Compatible con llama.cpp y con la aplicación local Rustling.
- Etiquetado en el Hub como "conversational" y "endpoints_compatible".
- No se documentan capacidades de código, matemáticas, visión, audio, tool calling ni razonamiento multi-paso.

## Casos de uso

- Asistente personal local en alemán: el modelo puede gestionar conversaciones cotidianas ejecutándose en un equipo de consumo gracias a su cuantización Q4_K_M de ~1,25 GiB, sin depender de servicios en la nube.
- Aplicación Rustling: es el caso de uso principal declarado; el GGUF y el manifest.json están preparados para integrarse en el selector de modelos de esa app.
- Resúmenes con citas de fuentes: los marcadores [1], [2] permiten construir respuestas que referencien documentos de investigación recuperados previamente, útil en flujos RAG simples.
- Consultas de consejos prácticos: al evitar preguntas de aclaración, encaja en interfaces de una sola interacción o en asistentes de voz donde la fricción conversacional es indeseable.
- Prototipado de chatbots en alemán: sirve como base ligera para experimentar con fine-tuning adicional o para evaluar pipelines de inferencia local con llama.cpp.
- Despliegue en entornos sin conectividad: al ser un GGUF de pequeño tamaño, puede distribuirse en equipos aislados o de recursos limitados donde no es viable un modelo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,25 GiB para los pesos en Q4_K_M, más la memoria del contexto y del runtime (no cuantificada en la documentación).
- GPU recomendadas: no disponible (no se especifican GPU concretas).
- Cabe en GPU de consumo: sí, por el tamaño de la cuantización; no se indica un modelo concreto de GPU.
- Opciones de despliegue: llama.cpp y la aplicación Rustling (documentados); el Hub lo marca como "endpoints_compatible".
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Rustling R1 (GGUF) | 1.942.653.248 | No disponible | Apache-2.0 | GGUF Q4_K_M | Fine-tuning LoRA de Qwen/Qwen3.5-2B en alemán |
| Qwen/Qwen3.5-2B | No disponible | No disponible | No disponible en la ficha | No disponible | Modelo base declarado |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No se proporcionan otros modelos en la información |

## Limitaciones y advertencias

- La documentación pública es mínima: no hay datos de entrenamiento, evaluación ni benchmarks, lo que impide verificar la calidad real del modelo.
- Modelo especializado exclusivamente en alemán (idioma declarado: de); el rendimiento en otros idiomas no está documentado.
- Riesgo de alucinación no evaluado; la capacidad de citar fuentes [1], [2] no garantiza que las referencias sean correctas si el contexto recuperado no las respalda.
- Longitud de contexto no disponible, lo que limita planificar usos con documentos largos.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta; no hay señales de adopción ni mantenimiento comunitario.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las obligaciones de atribución y el estado del modelo base Qwen/Qwen3.5-2B.
- Al ser una cuantización Q4_K_M, puede haber pérdida de precisión frente al modelo en precisión completa; no se documenta comparación alguna.

## Enlaces

- Hugging Face: https://huggingface.co/dermarsik/rustling-r1-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
