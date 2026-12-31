# IteraCompute/IteraCoder-2B-v6-FP8

## Resumen

IteraCoder-2B-v6-FP8 es la versión cuantizada en FP8 con bloques de 128x128 del modelo IteraCompute/IteraCoder-2B-v6, un modelo de 2.274.069.824 parámetros (~2,27 B) derivado a su vez de Qwen/Qwen3.5-2B y ajustado por IteraCompute para tareas de programación, uso de herramientas (*tool use*) y conversación multimodal (pipeline `image-text-to-text`). El repositorio ocupa 3,2 GB y la tarjeta del autor reporta un peso FP8 de 2,96 GiB, es decir, un 30,1% menos que el checkpoint BF16 del que parte, con un SQNR medio de pesos de 31,55 dB.

El modelo está orientado a entornos con presupuesto de cómputo y memoria reducidos: su tamaño lo hace desplegable en GPUs de gama consumidor y su cuantización FP8 busca mantener la fidelidad numérica suficiente para tareas de generación de código y llamadas a funciones. La tarjeta documenta resultados en EvalPlus HumanEval+ (51,80% frente a 42,70% del base Qwen3.5-2B) y BFCL v3 (83,63% frente a 83,39%), además de una reducción del 73,1% en la longitud media del razonamiento emitido entre etiquetas think.

La relevancia inmediata del lanzamiento es doble: por un lado, ofrece una alternativa de código abierto bajo licencia Apache 2.0 para agentes de programación en local; por otro, publica artefactos reproducibles (benchmarks de terceros, código de evaluación y despliegue con vLLM/SGLang) que permiten auditar las cifras. El modelo se publicó el 31 de diciembre de 2026 y, en el momento de redactar esta ficha, no registra descargas ni interacciones en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3.5; pipeline `image-text-to-text`), con módulo de visión y MTP (multi-token prediction) según la tarjeta del autor |
| Parametros totales | 2.274.069.824 (~2,27 B) |
| Parametros activos | No aplica (no es un modelo MoE según la información disponible) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | FP8 con cuantización por bloques [128x128]; módulos de visión y MTP mantenidos en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (biblioteca `transformers`; compatible con vLLM y SGLang) |

## Arquitectura y entrenamiento

La tarjeta describe el modelo como una cuantización oficial FP8 con granularidad de bloque [128x128] del checkpoint IteraCompute/IteraCoder-2B-v6, que a su vez parte de Qwen/Qwen3.5-2B. La arquitectura subyacente es la de la familia Qwen3.5, un transformer multimodal que acepta imágenes y texto y que incorpora un módulo de visión y cabezas de predicción multi-token (MTP) según los artefactos citados en el ecosistema del autor. En la versión FP8, los componentes de visión y MTP se conservan en BF16 mientras que la parte de lenguaje se cuantiza, lo que explica que el checkpoint resultante (2,96 GiB) sea mayor que la mitad exacta de un modelo de 2,27 B en BF16.

En cuanto al entrenamiento del modelo padre, la tarjeta del autor y los repositorios enlazados mencionan una pipeline de tres etapas basada en SFT, ORPO y KL-RLVR para el ajuste a código y uso de herramientas. No se publican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni detalles del proceso de alineación más allá de los nombres de esas tres fases. La evaluación del checkpoint cuantizado se realizó ejecutando el modelo padre en BF16 con decodificación voraz (do_sample=False, max_new_tokens=4096) sobre una NVIDIA A100-SXM4-80GB, de modo que las cifras de rendimiento corresponden al padre de precisión completa y no a una medición directa sobre los pesos FP8.

## Capacidades

- Generación de código y resolución de problemas de programación: mejorada respecto al base Qwen3.5-2B según los resultados de EvalPlus HumanEval y HumanEval+ publicados.
- Tool calling y function calling: evaluado en BFCL v3 con un AST de 83,63% global, con rendimiento especialmente alto en el subconjunto de irrelevancia (88,8%, +10 puntos sobre el base).
- Modo de razonamiento explícito: el modelo emite razonamiento entre etiquetas think antes de la respuesta, con cierre de las mismas en el 95,7% de los casos en HumanEval+ (frente al 57,9% del base) y un 99,9% en BFCL v3.
- Capacidades de agente y razonamiento multi-paso, inferidas de la evaluación en splits `multiple` y `parallel_multiple` de BFCL v3 y del soporte de tool calling.
- Capacidades multimodales de entrada (imagen y texto), dado el pipeline `image-text-to-text` declarado y la presencia de un módulo de visión conservado en BF16.
- Conversación multi-turno y generación de texto general de propósito conversacional, según las etiquetas del Hub.
- Idiomas soportados: no disponible en la información proporcionada.

## Casos de uso

- Asistente de programación en local para desarrolladores: con 2,27 B de parámetros y pesos FP8 de 2,96 GiB, cabe en GPUs de consumo y puede responder sobre autocompletado, generación de tests y corrección de errores sin enviar el código a un servicio externo, usando su resultado del 51,80% en EvalPlus HumanEval+ como referencia de calidad en tareas de resolución de código.
- Agentes que invocan herramientas: su 83,63% en BFCL v3 lo sitúa como candidato para clientes de MCP o herramientas internas, donde la corrección sintáctica de la llamada a función importa más que la generación libre.
- Pipelines de CI/CD con revisión de código multimodal: al aceptar imagen y texto, puede analizar capturas de pantalla, diagramas o errores renderizados junto con el código, integrándose como paso de verificación en flujos automatizados.
- Enrutamiento y filtro de llamadas a herramientas en entornos con presupuesto restringido: el 88,8% en el split de irrelevancia de BFCL v3 indica una capacidad razonable para decidir cuándo no se debe invocar ninguna herramienta, útil en agentes que deben evitar llamadas espurias.
- Despliegue en GPU de consumo o nodos de borde: el modelo se sirve con `vllm serve IteraCompute/IteraCoder-2B-v6-FP8 --dtype bfloat16 --gpu-memory-utilization 0.90`, lo que simplifica aplicaciones de escritorio o portátiles de desarrollo.
- Prototipado de asistentes conversacionales con razonamiento visible: quien necesite auditar el razonamiento del modelo puede explotar la alta tasa de cierre de etiquetas think (95,7-99,9%) para registrar trazas limpias.
- Evaluación comparativa reproducible: al publicar los JSONL de envío a los leaderboards y el harness de EvalPlus/BFCL, sirve como línea base para comparativas internas frente a otros modelos de 2-4 B en tareas de código y tool use.

## Benchmarks y rendimiento

Los resultados que siguen provienen de la tarjeta del autor y se midieron sobre el checkpoint BF16 IteraCompute/IteraCoder-2B-v6 en una NVIDIA A100-SXM4-80GB, con decodificación voraz y 4096 tokens máximo. No se ofrecen mediciones específicas del checkpoint FP8 salvo el SQNR de pesos (31,55 dB) y la reducción de tamaño (30,1% respecto a BF16).

| Benchmark (conjunto upstream) | Tareas | Qwen/Qwen3.5-2B (base) | IteraCoder-2B-v6 (padre BF16) | Delta |
|---|---:|---:|---:|---:|
| EvalPlus HumanEval+ | 164 | 42,70% | 51,80% | +9,10 pp |
| EvalPlus HumanEval | 164 | 43,90% | 55,50% | +11,60 pp |
| BFCL v3 Tool-Use (AST) | 1240 | 83,39% | 83,63% | +0,24 pp |

| Split de BFCL v3 | Base | Padre BF16 | Delta |
|---|---:|---:|---:|
| simple | 86,8% | 83,2% | -3,5 pp |
| multiple | 90,5% | 88,5% | -2,0 pp |
| parallel | 80,5% | 80,0% | -0,5 pp |
| parallel_multiple | 78,0% | 77,0% | -1,0 pp |
| irrelevance | 78,8% | 88,8% | +10,0 pp |

| Métrica de razonamiento | Base | Padre BF16 |
|---|---:|---:|
| Longitud media entre etiquetas think (HumanEval+) | 2128,5 tokens | 572,7 tokens (-73,1%) |
| Cierre de etiquetas think (HumanEval+) | 57,9% | 95,7% |
| Longitud media entre etiquetas think (BFCL v3) | 167,0 tokens | 93,4 tokens (-44,1%) |
| Cierre de etiquetas think (BFCL v3) | 99,7% | 99,9% |

No se han publicado en la información disponible resultados de benchmarks del propio checkpoint FP8, ni datos de MMLU, GSM8K o LiveCodeBench para esta versión.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos FP8 ocupan 2,96 GiB; con activaciones y caché KV a 4096 tokens de generación, una estimación razonable se sitúa en 5-7 GB de VRAM total dependiendo de la longitud de contexto elegida (la longitud máxima del modelo no está publicada).
- GPU recomendadas: el autor valida vLLM sobre NVIDIA A100-SXM4-80GB; para FP8 nativo se recomiendan GPUs con soporte de ese formato (H100, H200, Blackwell) o Ampere/Ada con emulación. El comando publicado usa `--dtype bfloat16` junto al checkpoint FP8, lo que sugiere compatibilidad con la descompresión a bf16 en placas sin FP8 nativo.
- GPU de consumo: por tamaño de pesos, cabe en GPUs de 8 GB o más (RTX 3060 Ti/4060 Ti 8 GB en adelante) si se respeta la cuantización y se limita el contexto. Con un par de tarjetas de 12-16 GB se obtiene margen para contextos más largos.
- Opciones de despliegue: vLLM (comando oficial en la tarjeta), SGLang (etiqueta explícita en el Hub), `transformers` para carga directa. La librabilidad con llama.cpp/Ollama no está documentada para este checkpoint en la información disponible.
- Latencia y throughput: no disponibles. La tarjeta solo reporta reducción del 30,1% en bytes de pesos y las cifras de velocidad implícitas en la reducción de tokens de razonamiento (la firma del autor anuncia 1,22x-1,95x para versiones hermanas, no para esta).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Code/Tool benchmark | Cuantización | Licencia | Formato |
|---|---|---|---|---|---|---|
| IteraCoder-2B-v6-FP8 (este) | 2,27 B | No disponible | HumanEval+ 51,80%; BFCL v3 83,63% (padre BF16) | FP8 bloques [128x128] | Apache 2.0 | Safetensors + vLLM/SGLang |
| Qwen/Qwen3.5-2B (base) | ~2 B | No disponible en esta información | HumanEval+ 42,70%; BFCL v3 83,39% | BF16 | Apache 2.0 | Safetensors |
| IteraCoder-4B-v4 (hermano del autor) | ~4 B | No disponible | "100% tight-budget tool-use" (sin cifras EvalPlus en la información) | BF16/FP8/GGUF 2,62 GiB | Apache 2.0 | Safetensors + GGUF |
| IteraCoder-9B-v3 (hermano del autor) | ~9 B | No disponible | "100% tight-budget tool-use" | BF16/FP8/GGUF 5,43 GiB | Apache 2.0 | Safetensors + GGUF |

No se dispone de otras alternativas comparables (por ejemplo Mistral 7B, CodeLlama 7B u otros modelos de 2 B) con resultados publicados en esta misma información; cualquier comparación numérica con ellos requeriría datos adicionales.

## Limitaciones y advertencias

- Los benchmarks publicados corresponden al checkpoint padre en BF16; no hay mediciones independientes del checkpoint FP8, aunque el SQNR de pesos de 31,55 dB indica una degradación numérica acotada.
- El split `simple` y otros splits de BFCL v3 pierden entre 0,5 y 3,5 puntos porcentuales respecto al base, lo que sugiere regresiones localizadas en tool calling sencillo tras el ajuste del padre.
- No se documentan sesgos conocidos, idiomas soportados ni composición del dataset de entrenamiento, lo que impide evaluar riesgos de sesgo lingüístico o cultural.
- El modelo presenta un modo de razonamiento que puede emitir etiquetas think largas; la reducción documentada en el padre (a 572,7 tokens medios en HumanEval+) alivia este coste, pero no existe medición equivalente en FP8.
- La licencia Apache 2.0 permite uso comercial, aunque el autor remite a sus métodos de cuantización y herramientas de pipeline; conviene revisar las condiciones de los repositorios `iteracoder-4b-adaptive` y `qwen4-35b-a3b-quant` si se usan activamente.
- No se publica la longitud de contexto del modelo: cualquier aplicación de contexto largo debe validarse empíricamente antes de producción.
- La ficha del Hub no tiene descargas ni likes en el momento de la redacción, lo que hace recomendable un período de pruebas internas antes de adoptarlo en producción.
- Al ser un modelo de 2,27 B, su rendimiento en tareas de razonamiento complejo o matemáticas avanzadas se presume limitado por capacidad; no hay datos de MMLU o GSM8K en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/IteraCoder-2B-v6-FP8
- Checkpoint padre BF16: https://huggingface.co/IteraCompute/IteraCoder-2B-v6
- Modelo base subyacente: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio con el harness de evaluación y la pipeline SFT + ORPO + KL-RLVR: https://github.com/IteraCompute/iteracoder-4b-adaptive
- Repositorio del cuantizador FP8/NVFP4/MXFP4: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Repositorio de Agent Skills y MCP: https://github.com/IteraCompute/agent-skills-mcp
- Plataforma API de IteraCompute: https://iteracompute.com/
- Catálogo de modelos: https://iteracompute.com/models/
- Documentación de la API: https://iteracompute.com/docs.html
- Asistente de escritorio IteraBot: https://iteracompute.com/harness/
- Releases de IteraBot: https://github.com/IteraCompute/IteraBot-Releases
- Modelo hermano IteraCoder-27B-v4: https://huggingface.co/IteraCompute/IteraCoder-27B-v4
- Modelo hermano IteraCoder-9B-v3: https://huggingface.co/IteraCompute/IteraCoder-9B-v3
- Modelo hermano IteraCoder-4B-v4: https://huggingface.co/IteraCompute/IteraCoder-4B-v4
- Perfil del autor en Hugging Face: https://huggingface.co/IteraCompute
