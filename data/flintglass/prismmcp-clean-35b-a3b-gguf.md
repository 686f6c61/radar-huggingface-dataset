# flintglass/PrismMCP-Clean-35B-A3B-GGUF

## Resumen

PrismMCP-Clean-35B-A3B es un modelo de lenguaje especializado en agentes y function calling, desarrollado por Flintglass Labs mediante ajuste fino supervisado sobre Qwen3.6-35B-A3B. Su propósito es mejorar la fiabilidad de los flujos multi-turno de agentes que interactúan con servidores MCP (Model Context Protocol): encadenamiento de herramientas, recuperación de errores, síntesis de JSON estructurado y abstención con aclaración cuando falta información. El modelo base es un transformer de tipo Mixture of Experts con 35.505.251.456 parámetros totales y aproximadamente 3.000 millones de parámetros activos por token (denominación A3B).

La versión publicada en este repositorio es una cuantización GGUF verificada de los pesos BF16 originales, orientada a inferencia con llama.cpp. Incluye tres niveles de cuantización (Q4_K_M, Q5_K_M y Q6_K) y mantiene la licencia Apache-2.0, sin componentes derivados de Salesforce xLAM según declara el autor.

La relevancia actual reside en que el ajuste se centra en habilidades de orquestación de herramientas medibles y verificables de forma determinista, con una ganancia reportada de +7,78 puntos en tasa de éxito multi-turno frente al modelo base bajo decodificación greedy idéntica, junto con una reducción del 21,6% en tokens generados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), base Qwen3.6-35B-A3B |
| Parámetros totales | 35.505.251.456 |
| Parámetros activos | aproximadamente 3.000 millones (denominación A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_M, Q5_K_M, Q6_K (GGUF); pesos BF16 en el modelo base |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (este repositorio); safetensors BF16 en el modelo base |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del modelo base Qwen3.6-35B-A3B, un transformer con mezcla de expertos en el que solo se activan alrededor de 3.000 millones de parámetros por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamaño total. Sobre esa base, Flintglass Labs aplicó un ajuste fino supervisado orientado a tareas de agente, utilizando el corpus propio flintglass/PrismMCP-Agent-Corpus.

El entrenamiento se organiza en torno a cinco habilidades MCP: abstención y aclaración, recuperación de errores y reintentos, cadenas de herramientas multi-paso, despacho paralelo de herramientas y síntesis de JSON estructurado. El checkpoint de la época 2 fue seleccionado exclusivamente sobre el conjunto de validación (512 pasos, con tasa de acierto que pasa del 40,62% al 51,17%). La evaluación final se realizó una sola vez sobre el conjunto de test (1.144 pasos en 469 trayectorias) con decodificación greedy determinista (temperatura 0,0, max_tokens 384, modo de pensamiento desactivado) y verificación determinista de llamadas a herramientas mediante verify_tool_calls(). No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés con soporte de formato de chat.
- Llamada a funciones y herramientas (function calling) con salida estructurada verificable.
- Cadenas de múltiples pasos con varias herramientas encadenadas y dependencias entre resultados.
- Despacho paralelo de herramientas en una misma turno.
- Recuperación de errores y reintentos ante fallos de herramientas o respuestas inválidas.
- Abstención y solicitud de aclaración cuando la petición es ambigua o falta información.
- Síntesis de JSON estructurado a partir de resultados de herramientas.
- Razonamiento multi-paso orientado a agentes; el modo de pensamiento está desactivado en la configuración de evaluación reportada.
- Capacidades multilingües limitadas al inglés según la model card.
- No se declaran capacidades de visión, audio ni otras modalidades.

## Casos de uso

- Orquestación de agentes MCP en producción: el modelo puede gestionar conversaciones multi-turno con servidores MCP, encadenando herramientas y validando la estructura de cada llamada, gracias a su entrenamiento específico en cadenas multi-paso y síntesis de JSON.
- Integración en asistentes de desarrollo con function calling: adecuado para pipelines donde el modelo debe invocar herramientas de compilación, consulta de repositorios o ejecución de tests, con recuperación de errores y reintentos ante fallos transitorios.
- Automatización de flujos de atención al cliente con herramientas: permite decidir cuándo consultar un sistema externo, cuándo pedir aclaración al usuario y cuándo abstenerse, reduciendo respuestas inventadas en escenarios de información incompleta.
- Enrutamiento y despacho paralelo de tareas: útil en sistemas que deben lanzar varias consultas simultáneas (por ejemplo, búsquedas en catálogos o APIs independientes) y consolidar los resultados en una respuesta estructurada.
- Extracción y normalización de datos: la habilidad de síntesis de JSON estructurado facilita convertir respuestas heterogéneas de herramientas en objetos validables por esquema antes de persistirlos.
- Despliegue en entornos con recursos limitados: al ser un MoE con unos 3.000 millones de parámetros activos y estar disponible en GGUF Q4_K_M, puede ejecutarse con llama.cpp en hardware de gama media, lo que lo hace viable para prototipos y servicios de baja latencia.
- Evaluación y benchmarking de agentes: sirve como referencia para medir tasas de éxito en tareas MCP con verificación determinista de llamadas a herramientas.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre el conjunto de test (n = 1.144 pasos, 469 trayectorias), con decodificación greedy idéntica (temperatura 0,0, max_tokens 384, modo de pensamiento desactivado). Las puntuaciones se midieron sobre el modelo sin cuantizar.

| Modelo | Modo de evaluación | Aciertos / Total | Tasa de éxito | Tokens medios |
|---|---|---:|---:|---:|
| Qwen/Qwen3.6-35B-A3B (base) | Greedy idéntico (max=384) | 576 / 1144 | 50,35% | 94,3 |
| flintglass/PrismMCP-Clean-35B-A3B | Greedy idéntico (max=384) | 665 / 1144 | 58,13% | 73,9 |
| Delta frente al base | — | +89 | +7,78 pts | -20,4 (-21,6%) |

Desglose por habilidad MCP (n = 1.144):

| Habilidad MCP | Pasos | Tasa base | Modelo ajustado | Delta |
|---|---:|---:|---:|---:|
| abstention_clarification | 131 | 90,08% | 97,71% | +7,63 pts |
| error_recovery_retry | 267 | 47,19% | 57,30% | +10,11 pts |
| multi_step_tool_chain | 333 | 53,75% | 59,16% | +5,41 pts |
| parallel_tool_dispatch | 152 | 40,13% | 42,76% | +2,63 pts |
| structured_json_synthesis | 261 | 35,25% | 46,74% | +11,49 pts |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, un MoE de 35.500 millones de parámetros en Q4_K_M ocupa en disco del orden de 20-22 GB, por lo que la memoria necesaria para cargar los pesos se sitúa en ese rango; el cálculo activo por token es mucho menor al activarse unos 3.000 millones de parámetros.
- GPU recomendadas: no especificadas por el autor. Por tamaño de pesos, una GPU con 24 GB (RTX 4090, A10G, L4 en configuraciones mayores) puede alojar cuantizaciones Q4_K_M; para Q6_K o BF16 se requieren GPUs de 40-80 GB (A100, H100).
- Cabe en GPU de consumo: sí, previsiblemente en Q4_K_M con GPUs de 24 GB; Q6_K requiere más memoria. No confirmado por el autor.
- Opciones de despliegue: llama.cpp (verificado con llama-cli en Q4_K_M) y cualquier runtime compatible con GGUF (Ollama, LM Studio, servidores basados en llama.cpp). Para los pesos BF16 sería necesario vLLM o TGI, no verificados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismMCP-Clean-35B-A3B (este) | 35,5B totales / ~3B activos | no disponible | Agentes MCP y function calling | Apache-2.0 | GGUF y BF16 en Hugging Face |
| Qwen/Qwen3.6-35B-A3B (base) | 35,5B totales / ~3B activos | no disponible | Propósito general | no disponible en la información | Hugging Face |
| Alternativas de agentes de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa disponible se limita al modelo base, sobre el que el ajuste mejora 7,78 puntos en tasa de éxito multi-turno y reduce un 21,6% los tokens generados. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al derivar de un modelo base de propósito general, puede heredar sesgos de sus datos de preentrenamiento.
- Riesgo de alucinación: persiste, especialmente en la síntesis de JSON estructurado, donde la tasa de éxito es del 46,74% y aún quedan más de la mitad de pasos sin resolver correctamente.
- Limitaciones de idioma: el modelo está declarado únicamente para inglés; el rendimiento en castellano u otros idiomas no está evaluado.
- Contexto: la longitud de contexto no se especifica en la información disponible, lo que impide garantizar conversaciones multi-turno de gran longitud.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.6-35B-A3B, cuya licencia no se detalla en la información proporcionada.
- Las puntuaciones reportadas se midieron sobre el modelo sin cuantizar; el rendimiento de las versiones GGUF puede diferir, y solo Q4_K_M ha pasado una prueba de humo con llama-cli.
- El conjunto de evaluación es propio (PrismMCP-Agent), por lo que los resultados no son directamente comparables con benchmarks públicos de agentes.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/PrismMCP-Clean-35B-A3B-GGUF
- Modelo base BF16: https://huggingface.co/flintglass/PrismMCP-Clean-35B-A3B
- Modelo base original: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismMCP-Agent-Corpus
