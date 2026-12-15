# headroomlabs/LeanQwen-35B-A3B-GGUF

## Resumen

LeanQwen-35B-A3B es un ajuste fino (fine-tune) del modelo Qwen4-35B-A3B de Qwen, desarrollado por Headroom (headroomlabs) para resolver tareas de agente de programación (coding-agent) con menos turnos y menos razonamiento. El ajuste se realizó mediante un LoRA de rango 16 aplicado sobre las proyecciones de atención, atención lineal y expertos compartidos, que posteriormente se fusionó en los pesos base en fp32 antes de la cuantización. Los expertos enrutados, el router, los embeddings y la cabeza de salida (LM head) permanecen sin cambios respecto al modelo base.

El repositorio contiene únicamente cuantizaciones GGUF para llama.cpp y runtimes compatibles, en formato solo texto: la torre de visión del modelo base no está incluida. Se ofrecen tres cuantizaciones: Q4_K_M (36,1 GB), Q8_0 en dos partes (60,0 GB) e IQ4_NL con matriz de importancia (35,8 GB). El modelo está publicado bajo licencia Apache-2.0, la misma que el modelo base.

Su relevancia radica en que, según las mediciones del autor sobre 80 tareas de corrección de errores con el agente OpenCode, el ajuste reduce el coste por tarea un 33 % y el coste por tarea resuelta un 35 %, con una tasa de resolución estadísticamente equivalente (76,3 % frente a 73,6 %), lo que lo convierte en una alternativa más económica para pipelines de agentes de programación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención lineal (derivada de Qwen4-35B-A3B); no se detalla la arquitectura completa en la información disponible |
| Parametros totales | 56.376.690.560 (metadatos del Hub) |
| Parametros activos | No disponible (el nombre indica 35B-A3B, pero no se confirma en la información proporcionada) |
| Longitud de contexto | No disponible en la model card; los ejemplos de uso emplean `-c 32768` |
| Tipos de cuantizacion | Q4_K_M, Q8_0, IQ4_NL (con imatrix) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); Q8_0 dividido en dos partes con `llama-gguf-split` |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) con componentes de atención lineal (tensores `ssm_*`), expertos compartidos (`*_shexp`) y tensores de hiperconexión (`hc_*`). El ajuste fino se realizó con un LoRA de rango 16 sobre las proyecciones de atención, atención lineal y expertos compartidos, entrenado con ejecuciones de agente resueltas generadas por profesores Qwen4 y DeepSeek V4. El LoRA se fusionó en los pesos base en fp32 antes de la cuantización; los expertos enrutados, el router, los embeddings y la LM head no se modificaron.

La cuantización IQ4_NL se generó con una matriz de importancia (imatrix) calculada sobre la cuantización Q8_0 con aproximadamente 430 000 tokens: texto general (un conjunto público de calibración más WikiText-2 train) y 150 conversaciones de agente de programación renderizadas con la plantilla de chat de Qwen4. El 99,95 % de las ranuras de expertos enrutados recibió datos de calibración. En esta cuantización, los expertos enrutados se mantienen en IQ4_NL ponderado por la imatrix, mientras que las proyecciones de atención y atención lineal, el experto compartido, los tensores de hiperconexión, las proyecciones de embedding por capa, el embedding de tokens y la cabeza de salida se conservan en Q8_0; el router MoE y las normas permanecen en F32. Las estadísticas de activación se publican como `LeanQwen-35B-A3B.imatrix.gguf`, aunque el texto de calibración no se publica.

## Capacidades

- Generación de texto conversacional con plantilla de chat de Qwen4 incluida en el GGUF.
- Razonamiento con modo de pensamiento (etiquetas think), compatible con `--reasoning-format deepseek` en llama.cpp.
- Resolución de tareas de agente de programación: corrección de errores, edición de código y uso de herramientas en bucles multi-turno.
- Soporte de tool calling y function calling a través de la plantilla Jinja (`--jinja`) y endpoints compatibles con OpenAI.
- Ejecución de agentes con menos turnos y menos tokens de razonamiento que el modelo base (reducción del 21 % en llamadas al modelo y del 48 % en tokens de pensamiento según las mediciones del autor).
- Capacidades multilingües: no disponibles (no se especifican idiomas soportados).
- Sin capacidades de visión ni audio: los archivos son solo texto y no incluyen la torre de visión del modelo base.

## Casos de uso

- Agentes de programación autónomos en CI/CD: el modelo puede integrarse en pipelines que corrigen errores o aplican cambios de código mediante tool calling, con un coste por tarea resuelta un 35 % inferior al del modelo base según las mediciones del autor.
- Asistentes de revisión de código en producción: gracias a la reducción del 41 % en tokens generados totales y del 43 % en tokens de entrada, resulta adecuado para revisiones frecuentes donde el coste por invocación es crítico.
- Automatización de corrección de bugs con OpenCode u otros agentes compatibles: el ajuste se entrenó específicamente con ejecuciones de agente resueltas, por lo que encaja en flujos de trabajo que invocan herramientas y editan archivos.
- Despliegue local en estaciones de trabajo con GPU de consumo: la cuantización Q4_K_M (36,1 GB) o IQ4_NL (35,8 GB) permite ejecutar el modelo con llama.cpp u Ollama sin depender de APIs externas.
- Servidores de inferencia compatibles con OpenAI: llama-server expone un endpoint `/v1` que permite sustituir llamadas a la API de Qwen4 en aplicaciones existentes sin cambiar el código cliente.
- Entornos con requisitos de soberanía de datos: al ser Apache-2.0 y ejecutarse en local, el modelo es apto para organizaciones que no pueden enviar código a servicios en la nube.
- Evaluación comparativa de cuantizaciones: el repositorio publica métricas de perplejidad y divergencia KL frente a Q8_0, lo que facilita elegir entre Q4_K_M e IQ4_NL según el presupuesto de memoria y la precisión requerida.

## Benchmarks y rendimiento

Resultados del autor sobre 80 tareas de corrección de errores con el agente OpenCode, un intento por tarea, medidos con el modelo base en bf16 y el LoRA sin fusionar servido con vLLM (no con los archivos GGUF de este repositorio):

| Métrica (media por tarea) | Qwen4-35B-A3B | LeanQwen-35B-A3B | Cambio |
|---|---|---|---|
| Tareas resueltas | 73,6 % | 76,3 % | dentro del ruido (IC 95 % de la ratio: 0,96–1,13x) |
| Llamadas al modelo | 41,5 | 33,0 | −21 % |
| Tokens de pensamiento | 25,0K | 12,9K | −48 % |
| Tokens de salida visibles | 8,8K | 7,0K | −20 % |
| Tokens generados totales | 33,8K | 19,9K | −41 % |
| Tokens de entrada | 3,0M | 1,7M | −43 % |
| Coste por tarea | 0,0266 $ | 0,0179 $ | −33 % |
| Coste por tarea resuelta | 0,0361 $ | 0,0235 $ | −35 % (IC 95 %: −25 % a −43 %) |
| Tiempo por tarea (media) | 10,7 min | 7,9 min | −26 % |
| Tiempo por tarea (p90) | 25,7 min | 15,7 min | −39 % |

Costes calculados con precios alojados de Qwen4: 0,06 $/M de entrada, 0,003 $/M de entrada en caché y 0,36 $/M de salida. La latencia se midió en 50 de las tareas, en los mismos servidores y con el ajuste bajo una carga aproximadamente 2x mayor.

Métricas de cuantización con `llama-perplexity` (contexto 512) sobre unos 25 000 tokens retenidos por conjunto:

| Cuantización | Tamaño | PPL WikiText-2 test | PPL tareas de agente retenidas | Mismo token top vs Q8_0 (wiki / agente) | KLD percentil 99 (wiki / agente) |
|---|---|---|---|---|---|
| Q8_0 | 60,0 GB | 6,543 | 3,066 | — | — |
| Q4_K_M | 36,1 GB | 6,695 (+2,3 %) | 3,159 (+3,0 %) | 85,8 % / 90,9 % | 1,19 / 0,76 |
| IQ4_NL (imatrix) | 35,8 GB | 6,614 (+1,1 %) | 3,079 (+0,4 %) | 90,1 % / 94,7 % | 0,57 / 0,30 |

El autor advierte de que el conjunto de agente procede de tareas retenidas de la calibración pero se parece a las conversaciones de calibración, por lo que parte de la ventaja de IQ4_NL en ese conjunto puede deberse al dominio de calibración.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 36 GB para Q4_K_M (36,1 GB) e IQ4_NL (35,8 GB), y 60 GB para Q8_0 (60,0 GB), más el margen para el contexto KV.
- GPU recomendadas: A100 40/80 GB, H100, GPU con 48 GB o más para Q8_0; para Q4_K_M e IQ4_NL se requiere una GPU de 40 GB o superior o bien configuraciones con descarga parcial a CPU.
- GPU de consumo: no cabe en GPUs de 24 GB (RTX 4090, RTX 3090) sin descarga de capas a CPU o memoria del sistema; el autor recomienda packs Basalt (NVFP4 y MXFP8) para GPUs Blackwell (RTX 50, RTX PRO Blackwell, DGX Spark), que decodifican más rápido.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`), Ollama, LM Studio y runtimes compatibles con GGUF. El autor indica que en Blackwell es preferible el repositorio Basalt.
- Latencia y throughput: no se publican cifras de tokens por segundo para los GGUF; el autor solo indica que hizo una prueba básica (smoke test) de Q4_K_M con llama.cpp.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LeanQwen-35B-A3B (este) | 56,38B totales (metadatos Hub); nombre indica 35B-A3B | No disponible (ejemplos con 32768) | Apache-2.0 | GGUF en Hugging Face; packs Basalt aparte | Ajuste para agentes de programación; 76,3 % de tareas resueltas, 0,0235 $ por tarea resuelta |
| Qwen4-35B-A3B (base) | No disponible en la información proporcionada | No disponible | Apache-2.0 | Hugging Face | Modelo base; 73,6 % de tareas resueltas, 0,0361 $ por tarea resuelta; incluye torre de visión |
| DeepSeek V4 | No disponible | No disponible | No disponible | No disponible | Usado como profesor para generar ejecuciones de agente; sin datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- Las tareas del benchmark proceden de un único código base y con un intento por tarea; la diferencia en tasa de resolución está dentro del ruido estadístico.
- Las cuantizaciones GGUF no se reevaluaron en el benchmark; solo se hizo una prueba básica de Q4_K_M con llama.cpp.
- Los archivos son solo texto: no hay entrada de imagen ni vídeo, a diferencia del modelo base.
- El ajuste está orientado a programación agéntica; el comportamiento en otras tareas no se ha medido.
- Parte de la ventaja de IQ4_NL en el conjunto de agente puede deberse a la similitud con el dominio de calibración.
- El texto de calibración de la imatrix no se publica, lo que limita la reproducibilidad de la cuantización.
- La cuantización Q8_0 está dividida en dos partes y debe descargarse la carpeta completa, apuntando llama.cpp a la primera parte.
- La plantilla de chat se lee del GGUF; en versiones de Ollama que no la apliquen hay que añadir manualmente la plantilla de Qwen4.
- No se especifican sesgos conocidos ni idiomas soportados en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/headroomlabs/LeanQwen-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Packs Basalt (NVFP4 y MXFP8): https://huggingface.co/headroomlabs/LeanQwen-35B-A3B-Basalt
- Herramienta Basalt: https://github.com/jesdga95/basalt
- Estadísticas de activación (imatrix): https://huggingface.co/headroomlabs/LeanQwen-35B-A3B-GGUF/blob/main/LeanQwen-35B-A3B.imatrix.gguf
