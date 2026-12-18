# flintglass/PrismPromQL-4B-GGUF

## Resumen

PrismPromQL-4B-GGUF es la cuantizacion GGUF en formato Q4_K_M de PrismPromQL-4B, un modelo de 4.205 millones de parametros derivado de Qwen/Qwen3.5-4B y ajustado por el autor flintglass sobre el corpus flintglass/PrismPromQL-Hard-Corpus. Su proposito es especializar un modelo pequeno en la generacion de consultas PromQL correctas y ejecutables contra Prometheus, un dominio donde los modelos generalistas de frontera fallan con frecuencia.

El modelo se distribuye como archivo GGUF autonomo para inferencia local inmediata en Ollama, llama.cpp y LM Studio, con licencia Apache-2.0 y soporte exclusivo de ingles. Su relevancia radica en el salto de rendimiento reportado en la tarea hard_test (n=500): pasa de un 22,60% de All-Pass@1 en el modelo base Qwen3.5-4B a un 80,60%, superando en esa metrica a modelos de frontera mucho mayores como Gemma-4-31B-IT (68,00%) o DeepSeek-V3.2 (47,40%).

La ficha cubre la version cuantizada Q4_K_M; los datos de arquitectura y entrenamiento provienen del modelo base Qwen3.5-4B y del proceso de ajuste descrito en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.5-4B; detalles especificos no disponibles) |
| Parametros totales | 4.205.751.296 (aproximadamente 4,2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer denso de aproximadamente 4,2B de parametros, y se ajusta sobre el dataset flintglass/PrismPromQL-Hard-Corpus. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; esos datos figuran como no disponibles.

La innovacion principal es el enfoque de verificacion por ejecucion: las consultas PromQL generadas se validan con el parser de Rust promql-parser y se ejecutan contra un TSDB, de modo que el ajuste optimiza la correccion sintactica y semantica de las consultas, no solo su plausibilidad textual. La cuantizacion Q4_K_M se aplico tras fusionar los pesos en BF16, y los resultados reportados corresponden a ese proceso. El repositorio ocupa 2,7 GB.

## Capacidades

- Generacion de consultas PromQL para Prometheus, con verificacion sintactica (99,40% de PromQL valido segun promql-parser).
- Ejecucion correcta contra TSDB en el 80,60% de los casos (4/4 Exec Pass en hard_test).
- Razonamiento de dominio SRE y observabilidad: agregaciones, ventanas temporales, percentiles, filtros por etiquetas.
- Formato conversacional (tag conversational en el Hub).
- Compatibilidad con endpoints (tag endpoints_compatible).
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponibles en la informacion proporcionada.
- Capacidades multilingues: solo ingles.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Generacion asistida de alertas en Prometheus: el modelo traduce descripciones en lenguaje natural ("p99 de latencia por servicio en 5m") a PromQL valido y ejecutable, reduciendo el ciclo de prueba y error en la definicion de reglas de alerta.
- Copiloto en paneles de Grafana: integrado via Ollama o llama.cpp, sugiere consultas PromQL para construir paneles a partir de preguntas del operador, con la ventaja de que el 99,40% de las consultas generadas pasan el parser.
- Automatizacion de runbooks SRE: en pipelines de incidentes, el modelo genera consultas de diagnostico (tasas de error, saturacion, latencia) que se ejecutan automaticamente contra el TSDB para poblar informes post-incidente.
- Validacion en CI/CD de reglas de monitorizacion: como paso previo al despliegue de recording rules y alert rules, el modelo puede reescribir o corregir consultas mal formadas antes de que lleguen a produccion.
- Formacion de equipos de desarrollo: al ejecutarse localmente en hardware consumer con Q4_K_M, sirve como tutor interactivo de PromQL sin coste de API ni envio de datos de infraestructura a terceros.
- Migracion entre sistemas de metricas: el modelo puede traducir expresiones de otros lenguajes de consulta o adaptar PromQL entre entornos (por ejemplo, renombrado de metricas y etiquetas) manteniendo la validez sintactica.
- Analisis offline de metricas: en entornos air-gapped, el GGUF permite generar consultas localmente sin conexion, algo relevante para infraestructura critica.

## Benchmarks y rendimiento

Resultados reportados en PrismPromQL hard_test (n=500), con pesos BF16 fusionados antes de la cuantizacion Q4_K_M:

| Modelo | All-Pass@1 | Valid PromQL | 4/4 Exec Pass | Snapshot Pass | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| PrismPromQL-4B (4B) | 80,60% | 99,40% | 80,60% | 81,60% | 54,3 |
| Gemma-4-31B-IT (frontera) | 68,00% | 96,40% | 68,00% | 69,45% | 61,6 |
| Qwen3.8-27B (frontera) | 56,20% | 86,40% | 56,20% | 56,90% | 56,4 |
| Qwen3.6-35B-A3B (frontera) | 54,80% | 78,80% | 54,80% | 55,85% | 55,6 |
| DeepSeek-V3.2 (frontera) | 47,40% | 87,60% | 47,40% | 49,10% | 61,8 |
| GPT-OSS-120B (frontera) | 42,80% | 51,00% | 42,80% | 43,10% | 423,1 |
| Qwen/Qwen3.5-4B (base) | 22,60% | 54,00% | 22,60% | 22,95% | 66,5 |

La mejora frente al modelo base es de +58,00 puntos en All-Pass@1. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,5-3 GB para el archivo Q4_K_M, mas el espacio de contexto KV; el repositorio completo ocupa 2,7 GB.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; funciona en RTX 3060, RTX 4060, RTX 4090, A100 o H100 sin problemas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna con 4 GB o mas, y tambien en CPU via llama.cpp.
- Opciones de despliegue: Ollama (`ollama run hf.co/flintglass/PrismPromQL-4B-GGUF:Q4_K_M`), llama.cpp (`llama-cli`), LM Studio, y servidores compatibles con endpoints (tag endpoints_compatible).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-Pass@1 (hard_test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismPromQL-4B-GGUF | 4,2B | no disponible | 80,60% | Apache-2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.5-4B (base) | 4,2B | no disponible | 22,60% | no disponible | Hugging Face |
| Gemma-4-31B-IT | 31B | no disponible | 68,00% | no disponible | no disponible |
| DeepSeek-V3.2 | no disponible | no disponible | 47,40% | no disponible | no disponible |
| GPT-OSS-120B | 120B | no disponible | 42,80% | no disponible | no disponible |

La comparativa se limita a la tarea PromQL de hard_test; en esa metrica el modelo de 4,2B supera a alternativas de frontera de 27B a 120B parametros, con un consumo medio de tokens menor (54,3 frente a 61,6-423,1).

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al estar especializado en PromQL, su comportamiento fuera de dominio no esta evaluado.
- Riesgo de alucinacion: aunque el 99,40% de las consultas pasan el parser, un 19,40% no supera la ejecucion 4/4 en el TSDB, por lo que la validacion en produccion sigue siendo necesaria.
- Limitaciones de contexto: la longitud de contexto no esta documentada; el rendimiento en consultas que requieran esquemas de metricas extensos no esta medido.
- Idioma: solo ingles; las descripciones en castellano pueden degradar la calidad de la consulta generada.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se recomienda revisar las obligaciones de atribucion y las condiciones del modelo base Qwen3.5-4B, cuya licencia no se detalla en la informacion disponible.
- Caveat de produccion: los benchmarks se reportaron con pesos BF16 fusionados antes de la cuantizacion Q4_K_M; el rendimiento exacto del archivo cuantizado puede diferir ligeramente.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que indica una validacion comunitaria practicamente inexistente.

## Enlaces

- Modelo GGUF: https://huggingface.co/flintglass/PrismPromQL-4B-GGUF
- Modelo base ajustado: https://huggingface.co/flintglass/PrismPromQL-4B
- Dataset de ajuste: https://huggingface.co/datasets/flintglass/PrismPromQL-Hard-Corpus
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-4B
