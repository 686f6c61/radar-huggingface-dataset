# flintglass/PrismTool-Clean-9B-GGUF

## Resumen

PrismTool-Clean-9B-GGUF es la distribucion en formato GGUF del modelo PrismTool-Clean-9B, desarrollado por Flintglass Labs. Se trata de un modelo de lenguaje de 8.953.803.264 parametros (aproximadamente 9B) afinado especificamente para function calling, uso de herramientas (tool use) y abstencion controlada, es decir, la capacidad de no invocar una herramienta cuando no es apropiado hacerlo. El modelo base es Qwen/Qwen3.5-9B, sobre el que se ha realizado un ajuste fino supervisado orientado a producir llamadas a funciones en JSON valido y a abstenerse correctamente.

La relevancia de este lanzamiento reside en su enfoque en la limpieza de datos: el autor indica que el entrenamiento se realizo estrictamente sobre el corpus flintglass/PrismTool-Clean-Corpus, con licencia Apache-2.0 y sin datos de Salesforce xLAM, lo que simplifica la trazabilidad y el cumplimiento de licencias para uso comercial. El modelo se distribuye bajo licencia Apache-2.0, lo que permite uso comercial sin restricciones adicionales.

Este repositorio concreto contiene unicamente las cuantizaciones GGUF verificadas (Q4_K_M, Q5_K_M y Q8_0) generadas para su uso con llama.cpp. Los pesos completos en BF16 estan disponibles en el repositorio del modelo base. El modelo esta orientado al ingles y su pipeline es text-generation con soporte conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-9B), no disponible el detalle exacto de capas y dimensiones |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q8_0 (GGUF); pesos BF16 en el repositorio base |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (este repositorio); safetensors/BF16 en el modelo base |
| Tamano del repositorio | 21.7 GB |
| Modelo base | flintglass/PrismTool-Clean-9B (a su vez basado en Qwen/Qwen3.5-9B) |
| Dataset de entrenamiento | flintglass/PrismTool-Clean-Corpus (100% Apache-2.0, sin Salesforce xLAM) |

## Arquitectura y entrenamiento

La arquitectura es un transformer derivado de Qwen/Qwen3.5-9B, con aproximadamente 8.95 mil millones de parametros. El modelo se ha sometido a un ajuste fino supervisado (SFT) especifico para tareas de function calling y abstencion, entrenado exclusivamente sobre el corpus flintglass/PrismTool-Clean-Corpus, que el autor describe como 100% Apache-2.0 y libre de datos de Salesforce xLAM. No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre la composicion detallada del dataset.

El checkpoint seleccionado corresponde a la epoca 3, elegido estrictamente sobre el conjunto de validacion (n = 500, con exactitud de validacion del 100.00%). La evaluacion reportada se realizo sobre el modelo BF16 fusionado (merged) antes de la cuantizacion GGUF, con decodificacion greedy identica (temperature=0.0, max_tokens=512, enable_thinking=False). El autor indica que la cuantizacion Q4_K_M supero una prueba de humo (smoke test) en vivo con llama-cli. No se detalla si hubo fases de RLHF o DPO, ni innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles.
- Function calling y tool use: produce llamadas a herramientas en JSON valido, con una tasa de JSON valido del 100.00% en la evaluacion reportada.
- Abstencion controlada: capacidad de no invocar herramientas cuando la peticion no lo requiere, con una exactitud de abstencion del 99.45% en test.
- Razonamiento multi-paso orientado a agentes: el modelo esta etiquetado para uso en agentes y flujos de varios pasos.
- Salida estructurada en JSON para integracion en pipelines.
- Modo de pensamiento (thinking) desactivable: la evaluacion se realizo con enable_thinking=False, lo que sugiere soporte de etiquetas think en el modelo base.
- Capacidades multilingues: limitadas al ingles segun la model card.
- No se declaran capacidades de vision, audio ni otras modalidades.

## Casos de uso

- Orquestacion de agentes con herramientas: el modelo puede decidir cuando invocar una funcion y cuando abstenerse, lo que lo hace adecuado para agentes que deben evitar llamadas innecesarias o erroneas a APIs externas.
- Backend de function calling en asistentes: integrado mediante llama.cpp, puede generar llamadas a funciones en JSON valido para asistentes conversacionales que consultan bases de datos o servicios.
- Automatizacion de flujos con salida estructurada: su tasa de JSON valido del 100.00% en la evaluacion lo hace apto para pipelines que parsean respuestas del modelo de forma automatica.
- Despliegue en entornos con recursos limitados: las cuantizaciones Q4_K_M y Q5_K_M reducen el peso del modelo para ejecucion en hardware de consumo mediante llama.cpp u Ollama.
- Sistemas de atencion al cliente con abstencion: el modelo puede decidir no escalar a una herramienta cuando la consulta no lo requiere, reduciendo falsos positivos en la invocacion de funciones.
- Prototipado rapido de agentes en local: al distribuirse en GGUF y con licencia Apache-2.0, permite experimentar sin coste de licencia ni dependencia de APIs en la nube.
- Evaluacion de pipelines de tool calling: sirve como modelo de referencia para comparar la calidad de invocacion de herramientas en sistemas propios.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre el modelo BF16 fusionado, evaluacion en test (n = 500) con decodificacion greedy identica (temperature=0.0, max_tokens=512, enable_thinking=False):

| Modelo | Overall Exact | Tool Call Exact | Abstention Exact | JSON valido | Tokens medios |
|---|---:|---:|---:|---:|---:|
| Qwen/Qwen3.5-9B (base) | 90.80% | 91.85% | 88.95% | 98.40% | 114.9 |
| PrismTool-Clean-9B | 99.40% | 99.37% | 99.45% | 100.00% | 72.8 |
| Delta vs base | +8.60 pts | +7.52 pts | +10.50 pts | +1.60 pts | -42.1 (-36.6%) |

Baselines de referencia no afinados (API OpenRouter, n = 500, JSON guardados):

| Modelo | Overall Exact | Tool Call Exact | Abstention Exact | JSON valido |
|---|---:|---:|---:|---:|
| Gemma-4-31B-IT (referencia) | 100.00% | 100.00% | 100.00% | 100.00% |
| GPT-OSS-120B (referencia) | 98.80% | 99.06% | 98.34% | 100.00% |
| Qwen3.8-27B (referencia) | 98.00% | 99.06% | 96.13% | 99.80% |
| DeepSeek-V3.2 (referencia) | 95.80% | 99.37% | 89.50% | 100.00% |
| Qwen3.6-35B-A3B (referencia) | 93.60% | 94.04% | 92.82% | 96.40% |

Nota: el autor indica que Gemma-4-31B-IT genero y GPT-OSS-120B verifico a ciegas el corpus. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de aproximadamente 9B, las cuantizaciones Q4_K_M, Q5_K_M y Q8_0 implican consumos crecientes, aunque el autor no publica cifras concretas.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: probable con cuantizaciones Q4_K_M y Q5_K_M mediante llama.cpp, aunque no se confirma en la model card.
- Opciones de despliegue: llama.cpp (verificado con llama-cli en el caso de Q4_K_M), y por extension Ollama u otros runners compatibles con GGUF. No se mencionan vLLM ni TGI para este repositorio GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Overall Exact (test propio) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismTool-Clean-9B | ~9B | no disponible | 99.40% | Apache-2.0 | GGUF y BF16 en Hugging Face |
| Qwen/Qwen3.5-9B (base) | ~9B | no disponible | 90.80% | no disponible | Hugging Face |
| Qwen3.8-27B | 27B | no disponible | 98.00% | no disponible | Referencia via OpenRouter |
| DeepSeek-V3.2 | no disponible | no disponible | 95.80% | no disponible | Referencia via OpenRouter |

La comparacion se basa en la metrica Overall Exact del propio conjunto de test del autor (n = 500), por lo que no es directamente extrapolable a otros benchmarks. No se dispone de datos de contexto ni de otros benchmarks para una comparacion mas completa.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de ingles; su rendimiento en castellano u otros idiomas no esta evaluado.
- Sesgos: no se documentan sesgos conocidos, pero al derivar de Qwen3.5-9B puede heredar sesgos del modelo base.
- Alucinacion: no se reportan tasas de alucinacion; el enfoque en abstencion reduce el riesgo de invocaciones erroneas, pero no garantiza correccion factual.
- Contexto: la longitud de contexto no esta disponible en la informacion proporcionada, lo que impide planificar su uso en conversaciones largas.
- Evaluacion limitada: los resultados se basan en un conjunto de test sintetico (n = 500) en cuatro dominios, no en benchmarks estandar de la comunidad.
- Licencia: Apache-2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base Qwen3.5-9B y del corpus utilizado.
- Cuantizacion: los benchmarks se midieron sobre BF16; el rendimiento de las cuantizaciones GGUF puede diferir, y solo Q4_K_M se verifico con una prueba de humo.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni validacion independiente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/PrismTool-Clean-9B-GGUF
- Modelo base (BF16): https://huggingface.co/flintglass/PrismTool-Clean-9B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismTool-Clean-Corpus
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-9B
