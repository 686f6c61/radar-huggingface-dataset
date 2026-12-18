# flintglass/Gemma-4-E4B-PrismPromQL-GGUF

## Resumen

Gemma-4-E4B-PrismPromQL-GGUF es la cuantización en formato GGUF (Q4_K_M) del modelo flintglass/Gemma-4-E4B-PrismPromQL, un ajuste fino de google/gemma-4-e4b-it entrenado sobre el corpus flintglass/PrismPromQL-Hard-Corpus. El modelo está especializado en la generación de consultas PromQL (Prometheus Query Language) verificadas por ejecución, orientado a equipos de SRE, observabilidad y DevOps que necesitan traducir preguntas en lenguaje natural a consultas ejecutables contra un TSDB.

El ajuste parte de la familia Gemma 4 de Google (variante E4B instruct) y aplica un entrenamiento específico sobre 500 casos de prueba duros que elevan el All-Pass@1 del 17,80 % de la base al 81,20 % tras el ajuste y la cuantización Q4_K_M. La distribución en GGUF permite ejecución local inmediata en Ollama, llama.cpp y LM Studio sin necesidad de GPU de datacenter. El repositorio pesa 5,3 GB y declara 7.463.013.674 parámetros totales en los metadatos del Hub.

La relevancia actual radica en que un modelo pequeño (familia E4B) supera en la tarea específica a modelos frontera de 27B a 120B en la métrica All-Pass@1, lo que demuestra que el ajuste fino verificado por ejecución sobre un dominio estrecho puede compensar la diferencia de escala paramétrica.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: google/gemma-4-e4b-it; familia Gemma 4) |
| Parámetros totales | 7.463.013.674 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_M (GGUF) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a la familia Gemma 4 de Google, en su variante E4B instruct (google/gemma-4-e4b-it). No se detallan en la información disponible los detalles internos de la arquitectura (tipo de atención, número de capas, dimensión de embeddings ni si emplea técnicas híbridas o de atención lineal).

El entrenamiento del modelo base flintglass/Gemma-4-E4B-PrismPromQL se realizó sobre el dataset flintglass/PrismPromQL-Hard-Corpus, un corpus orientado a consultas PromQL verificadas por ejecución. La model card indica que el modelo fue evaluado sobre el conjunto PrismPromQL hard_test (n=500) con el modelo fusionado en BF16 antes de la cuantización Q4_K_M. No se especifican el número de tokens de entrenamiento, la composición exacta del dataset, ni si se emplearon técnicas de RLHF o DPO. La innovación destacable es el enfoque de verificación por ejecución: las consultas generadas se validan sintácticamente con el parser Rust promql-parser y se ejecutan contra un TSDB, lo que permite medir la tasa de consultas válidas y ejecutables, no solo la similitud textual.

## Capacidades

- Generación de consultas PromQL a partir de descripciones en lenguaje natural.
- Verificación sintáctica mediante el parser Rust promql-parser (98,80 % de consultas válidas).
- Ejecución contra TSDB: 81,20 % de casos con 4/4 ejecuciones correctas.
- Soporte conversacional (tag conversational en el Hub).
- Compatible con endpoints de inferencia (tag endpoints_compatible).
- Capacidad de tool calling / function calling: no disponible en la información.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información.
- Capacidades multilingües: limitado a inglés (tag language: en).
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Generación asistida de consultas PromQL en paneles de observabilidad: el modelo traduce preguntas como "latencia p99 por servicio en 5m" a PromQL ejecutable, con un 81,20 % de acierto All-Pass@1 en el conjunto de prueba, lo que reduce el tiempo de iteración de los SRE al construir alertas y dashboards.
- Autocompletado y corrección de consultas en editores de Prometheus: integrado vía llama.cpp u Ollama, el modelo puede validar sintácticamente las consultas del usuario (98,80 % de validez) y sugerir correcciones antes de enviarlas al TSDB.
- Alertas automáticas en pipelines de SRE: el modelo puede generar expresiones de alerta a partir de descripciones de incidentes, aprovechando la verificación por ejecución para evitar alertas que fallen al evaluarse contra el TSDB.
- Chatops en canales de operaciones: con soporte conversacional y despliegue local en Ollama, el modelo puede responder consultas de guardia sobre métricas sin enviar datos a servicios externos.
- Generación de consultas en herramientas de análisis de costes y capacidad: el modelo traduce preguntas sobre consumo de recursos a PromQL para su ejecución contra el TSDB.
- Evaluación y benchmarking de calidad de PromQL en pipelines de CI: el modelo puede actuar como generador de consultas de referencia en pruebas de regresión de reglas de alerta.
- Despliegue en entornos air-gapped: al ser GGUF Q4_K_M de 5,3 GB, puede ejecutarse en estaciones de trabajo sin GPU de datacenter, útil en entornos de operaciones con restricciones de conectividad.

## Benchmarks y rendimiento

Resultados sobre PrismPromQL hard_test (n=500, BF16 fusionado antes de la cuantización Q4_K_M):

| Modelo | All-Pass@1 | Valid PromQL | 4/4 Exec Pass | Snapshot Pass | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| Gemma-4-E4B-PrismPromQL (E4B) | 81,20 % | 98,80 % | 81,20 % | 82,05 % | 63,2 |
| Gemma-4-31B-IT (Frontier) | 68,00 % | 96,40 % | 68,00 % | 69,45 % | 61,6 |
| Qwen3.8-27B (Frontier) | 56,20 % | 86,40 % | 56,20 % | 56,90 % | 56,4 |
| Qwen3.6-35B-A3B (Frontier) | 54,80 % | 78,80 % | 54,80 % | 55,85 % | 55,6 |
| DeepSeek-V3.2 (Frontier) | 47,40 % | 87,60 % | 47,40 % | 49,10 % | 61,8 |
| GPT-OSS-120B (Frontier) | 42,80 % | 51,00 % | 42,80 % | 43,10 % | 423,1 |
| google/gemma-4-e4b-it (Base) | 17,80 % | 49,20 % | 17,80 % | 18,00 % | 112,2 |

La mejora declarada del ajuste es de +63,40 puntos en All-Pass@1 (17,80 % a 81,20 %) respecto al modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio GGUF Q4_K_M pesa 5,3 GB, por lo que la inferencia requiere aproximadamente 5,3 GB de memoria más overhead de contexto; no se dispone de cifra oficial de VRAM.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: el tamaño de 5,3 GB en Q4_K_M permite, en principio, ejecución en GPU de consumo con 8 GB o más de VRAM, aunque no se confirma en la documentación.
- Opciones de despliegue: Ollama (`ollama run hf.co/flintglass/Gemma-4-E4B-PrismPromQL-GGUF:Q4_K_M`), llama.cpp (`llama-cli -hf flintglass/Gemma-4-E4B-PrismPromQL-GGUF -hff Gemma-4-E4B-PrismPromQL-Q4_K_M.gguf`), LM Studio.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | All-Pass@1 (hard_test) | Valid PromQL | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Gemma-4-E4B-PrismPromQL-GGUF | 7.463.013.674 | 81,20 % | 98,80 % | apache-2.0 | Hugging Face (GGUF) |
| google/gemma-4-e4b-it (base) | no disponible | 17,80 % | 49,20 % | no disponible | Hugging Face |
| Gemma-4-31B-IT | no disponible | 68,00 % | 96,40 % | no disponible | no disponible |
| Qwen3.8-27B | no disponible | 56,20 % | 86,40 % | no disponible | no disponible |
| DeepSeek-V3.2 | no disponible | 47,40 % | 87,60 % | no disponible | no disponible |

La comparativa se limita a los resultados publicados por el autor en la model card; no se dispone de datos de parámetros, contexto ni licencia de los modelos frontera listados.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en PromQL; su rendimiento en tareas generales de lenguaje no se ha evaluado en la información disponible.
- Idioma limitado a inglés (tag language: en); no se garantiza soporte para consultas en castellano u otros idiomas.
- Riesgo de alucinación en consultas PromQL fuera de la distribución del corpus de entrenamiento; la tasa de validez sintáctica (98,80 %) no garantiza corrección semántica en todos los casos.
- La métrica All-Pass@1 del 81,20 % implica que aproximadamente 1 de cada 5 consultas no pasa la verificación completa en el conjunto de prueba.
- La licencia apache-2.0 permite uso comercial, pero el modelo base google/gemma-4-e4b-it puede tener términos adicionales que no se detallan en la información disponible; conviene verificar la licencia del modelo base antes de producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- No se dispone de información sobre sesgos, longitud de contexto efectiva ni comportamiento en producción.

## Enlaces

- Hugging Face: https://huggingface.co/flintglass/Gemma-4-E4B-PrismPromQL-GGUF
- Modelo base (ajustado): https://huggingface.co/flintglass/Gemma-4-E4B-PrismPromQL
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismPromQL-Hard-Corpus
- Modelo base original: google/gemma-4-e4b-it (referenciado en la model card, sin URL directa en la información disponible)
