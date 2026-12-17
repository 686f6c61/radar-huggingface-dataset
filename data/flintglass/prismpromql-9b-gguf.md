# flintglass/PrismPromQL-9B-GGUF

## Resumen

PrismPromQL-9B-GGUF es la cuantización Q4_K_M en formato GGUF del modelo flintglass/PrismPromQL-9B, un fine-tuning de Qwen/Qwen3.5-9B (8.953.803.264 parámetros) especializado en la generación y validación de consultas PromQL para Prometheus y sistemas de observabilidad. Lo desarrolla el usuario flintglass y está pensado para inferencia local inmediata en Ollama, llama.cpp y LM Studio, con licencia Apache-2.0 y soporte únicamente de inglés.

Su relevancia radica en el enfoque de verificación por ejecución: el modelo se ha ajustado sobre el corpus flintglass/PrismPromQL-Hard-Corpus y se evalúa con un conjunto de prueba de 500 casos ("PrismPromQL hard_test") en el que se comprueba que la consulta generada sea PromQL válido según el parser de Rust promql-parser y que se ejecute correctamente contra un TSDB (4/4 TSDB Exec Pass). Según la model card, el ajuste eleva All-Pass@1 del 27,60 % del modelo base Qwen/Qwen3.5-9B al 83,80 %, con un 99,60 % de PromQL válido.

El repositorio ocupa 5,7 GB y contiene un único archivo GGUF Q4_K_M derivado del modelo fusionado en BF16 antes de la cuantización. No se han publicado datos sobre longitud de contexto, arquitectura interna detallada ni otros formatos de cuantización en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: Qwen/Qwen3.5-9B; familia transformer, detalle no especificado) |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (única cuantización publicada en este repo) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base flintglass/PrismPromQL-9B se distribuye por separado |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Qwen/Qwen3.5-9B más allá de su naturaleza transformer y su tamaño de ~9B parámetros. PrismPromQL-9B se obtiene por fine-tuning de ese modelo base sobre el dataset flintglass/PrismPromQL-Hard-Corpus, un corpus orientado a consultas PromQL difíciles con verificación por ejecución. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La innovación técnica destacable es el pipeline de evaluación "execution-verified": las consultas generadas se validan sintácticamente con el parser de Rust promql-parser y se ejecutan contra un TSDB real, midiendo All-Pass@1, porcentaje de PromQL válido y 4/4 TSDB Exec Pass. La cuantización Q4_K_M se aplica tras fusionar el modelo en BF16, y los resultados reportados en la model card corresponden a esa versión cuantizada. No se mencionan técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de consultas PromQL para Prometheus, incluyendo agregaciones, funciones de rate, histogramas y selectores de métricas.
- Razonamiento orientado a SRE y observabilidad: interpretación de descripciones en lenguaje natural para producir consultas ejecutables.
- Verificación implícita de sintaxis: el modelo está ajustado para producir PromQL válido según promql-parser (99,60 % en el conjunto de prueba reportado).
- Capacidad conversacional (etiqueta "conversational" en el Hub).
- Compatibilidad con endpoints (etiqueta "endpoints_compatible") y despliegue en llama.cpp, Ollama y LM Studio.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Generación de consultas PromQL en asistentes para SRE: el modelo traduce descripciones como "p99 de latencia por servicio en 5m" a PromQL ejecutable, con una tasa de validez sintáctica del 99,60 % en el conjunto de prueba, lo que reduce iteraciones manuales en dashboards y alertas.
- Construcción de reglas de alerta: integrado en un pipeline que recibe la definición de un SLO y genera expresiones PromQL para reglas de alerting, aprovechando la verificación contra TSDB para filtrar consultas que no devuelven datos.
- Autocompletado y revisión en editores de configuración de Prometheus: el modelo puede corregir o completar consultas existentes en ficheros de reglas y Grafana, al estar ajustado sobre consultas difíciles y validado con parser.
- Automatización de runbooks: en un flujo de respuesta a incidentes, el modelo convierte pasos descritos en texto en consultas de diagnóstico para métricas de CPU, memoria, errores HTTP o latencia.
- Generación de consultas en pipelines de CI/CD: validar que las consultas incluidas en cambios de configuración son PromQL válido antes de desplegar, usando el modelo como generador y el parser como verificador.
- Despliegue local en entornos aislados: al ser un GGUF Q4_K_M de ~5,7 GB, puede ejecutarse en estaciones de trabajo de SRE sin conexión a servicios externos, útil en entornos con restricciones de red o datos sensibles de infraestructura.
- Evaluación comparativa de consultas: usar el modelo para generar varias alternativas de una misma consulta y comparar su ejecución contra el TSDB para elegir la más eficiente.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre PrismPromQL hard_test (n=500, BF16 fusionado antes de la cuantización Q4_K_M):

| Modelo | All-Pass@1 | Valid PromQL | 4/4 Exec Pass | Snapshot Pass | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| PrismPromQL-9B (9B) | 83,80 % | 99,60 % | 83,80 % | 84,60 % | 54,6 |
| Gemma-4-31B-IT (Frontier) | 68,00 % | 96,40 % | 68,00 % | 69,45 % | 61,6 |
| Qwen3.8-27B (Frontier) | 56,20 % | 86,40 % | 56,20 % | 56,90 % | 56,4 |
| Qwen3.6-35B-A3B (Frontier) | 54,80 % | 78,80 % | 54,80 % | 55,85 % | 55,6 |
| DeepSeek-V3.2 (Frontier) | 47,40 % | 87,60 % | 47,40 % | 49,10 % | 61,8 |
| GPT-OSS-120B (Frontier) | 42,80 % | 51,00 % | 42,80 % | 43,10 % | 423,1 |
| Qwen/Qwen3.5-9B (Base) | 27,60 % | 71,40 % | 27,60 % | 28,50 % | 61,3 |

La model card indica una mejora de All-Pass@1 de 27,60 % a 83,80 % (+56,20 puntos) respecto al modelo base. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio GGUF Q4_K_M ocupa 5,7 GB, por lo que se necesita aproximadamente 6-7 GB de VRAM o memoria unificada para cargar los pesos, más overhead de contexto KV (no especificado).
- GPU recomendadas: no se indican GPU concretas en la información disponible. Por tamaño, el modelo cabe en GPUs consumer de gama alta con 8-12 GB o más (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090) y en GPUs de datacenter como A100 o H100.
- Cabe en GPU consumer: sí, al ser un GGUF Q4_K_M de ~5,7 GB es viable en GPUs consumer con al menos 8 GB de VRAM, así como en CPU con llama.cpp.
- Opciones de despliegue: Ollama (`ollama run hf.co/flintglass/PrismPromQL-9B-GGUF:Q4_K_M`), llama.cpp (`llama-cli -hf flintglass/PrismPromQL-9B-GGUF -hff PrismPromQL-9B-Q4_K_M.gguf`) y LM Studio. vLLM y TGI no se mencionan para este formato GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | All-Pass@1 (hard_test) | Valid PromQL | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| PrismPromQL-9B-GGUF | ~9B | no disponible | 83,80 % | 99,60 % | Apache-2.0 | GGUF en Hugging Face; base en flintglass/PrismPromQL-9B |
| Qwen/Qwen3.5-9B (base) | ~9B | no disponible | 27,60 % | 71,40 % | no disponible en la ficha | Hugging Face |
| Gemma-4-31B-IT | 31B | no disponible | 68,00 % | 96,40 % | no disponible en la ficha | citado como frontier en la model card |
| Qwen3.8-27B | 27B | no disponible | 56,20 % | 86,40 % | no disponible en la ficha | citado como frontier en la model card |
| DeepSeek-V3.2 | no disponible | no disponible | 47,40 % | 87,60 % | no disponible en la ficha | citado como frontier en la model card |

La comparativa se limita a la tarea específica de PromQL del conjunto hard_test; no hay datos de benchmarks generales para comparar capacidades fuera de ese dominio.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; al estar entrenado solo en inglés y sobre un corpus específico de PromQL, su comportamiento fuera de ese dominio no está caracterizado.
- Riesgo de alucinación: aunque el 99,60 % de las consultas son PromQL válido según el parser, un 16,20 % no supera el 4/4 TSDB Exec Pass, es decir, pueden ser sintácticamente correctas pero no devolver resultados esperados contra el TSDB.
- Limitaciones de contexto o idioma: solo inglés; la longitud de contexto no está especificada en la información disponible.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución y avisos; no se indican restricciones adicionales en la model card.
- Caveats para producción: los resultados reportados (n=500) proceden de un conjunto de prueba propio del autor, no de un benchmark independiente; conviene validar el modelo con consultas reales del entorno antes de desplegarlo en pipelines críticos. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- Solo se publica la cuantización Q4_K_M en este repositorio; si se necesita mayor precisión (por ejemplo, BF16 o Q8_0) debe acudirse al modelo base flintglass/PrismPromQL-9B.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/PrismPromQL-9B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismPromQL-9B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismPromQL-Hard-Corpus
- Modelo base original de Qwen: https://huggingface.co/Qwen/Qwen3.5-9B (referenciado en la model card)
