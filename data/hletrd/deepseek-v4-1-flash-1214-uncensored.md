# hletrd/DeepSeek-V4.1-Flash-1214-Uncensored

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored es un fine-tune abliterado del modelo multimodal DeepSeek-V4.1-Flash-1214 de DeepSeek AI, publicado por el usuario hletrd. El modelo conserva la arquitectura original del upstream (encoder de visión, tres capas MTP y tablas Engram intactas) y aplica una ortogonalización direccional sobre las capas L8 a L39 para eliminar la dirección de rechazo, reduciendo drásticamente las tasas de rechazo en benchmarks de seguridad como HarmBench (del 85,5 % al 0,5 %).

El modelo se distribuye en safetensors con cuantización FP8 y MXFP4, ocupando 510,30 GB repartidos en 48 shards. Es un modelo de pipeline image-text-to-text, es decir, acepta entradas de imagen y texto y genera respuestas conversacionales. La relevancia actual radica en que ofrece una versión sin filtros de seguridad de un modelo de frontera abierta, con una divergencia KL media de 0,0384 respecto al upstream, lo que indica que la abliteración preserva en gran medida el comportamiento del modelo base.

La licencia es MIT, lo que permite uso comercial sin restricciones significativas, aunque el modelo base y sus derivados arrastran las limitaciones típicas de los modelos abliterados: mayor probabilidad de generar contenido dañino y una ligera degradación en la calidad de las respuestas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con capas MTP y tablas Engram |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 y MXFP4 (8-bit) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (48 shards, 510,30 GB) |

## Arquitectura y entrenamiento

El modelo es un fine-tune del DeepSeek-V4.1-Flash-1214 de DeepSeek AI, que a su vez es una versión mejorada de DeepSeek-V4.1-Flash y DeepSeek-V4.1-Flash-1017. La arquitectura subyacente es un transformer multimodal que incluye un encoder de visión, tres capas MTP (multi-token prediction) y tablas Engram. El modelo base se entrenó con datos no especificados en la información disponible, pero los benchmarks publicados por DeepSeek indican que compite con modelos propietarios de frontera en tareas de agentes de código y razonamiento matemático.

La abliteración aplicada por hletrd consiste en una ortogonalización direccional sobre las capas L8 a L39 con rango 10, afectando a 12.352 tensores en la salida de atención, la proyección descendente del experto compartido y las proyecciones descendentes de los expertos enrutados. Los embeddings, el encoder de visión, las capas MTP y las tablas Engram no se modificaron. El resultado es una reducción de la tasa de rechazo en HarmBench del 85,5 % al 0,5 %, con una divergencia KL media de 0,0384 respecto al upstream, lo que sugiere una preservación razonable de las capacidades originales.

## Capacidades

- Generación de texto conversacional multi-turno con soporte de imágenes intercaladas.
- Razonamiento matemático de nivel investigación (THU-ResearchMath: 65,7).
- Agentes de código y tareas de terminal (Terminal-Bench 4.1: 61,1; SWE-sweep: 13,1).
- Soporte de tool calling y llamadas a funciones paralelas, lo que reduce el número de rondas de herramientas.
- Modo de pensamiento (thinking mode) con etiquetas think, aunque la abliteración reduce su activación al 0 % en las pruebas realizadas.
- Capacidades de agente multi-paso y razonamiento de horizonte largo (OSWorld V2.1: 83,3).
- Soporte multimodal image-text-to-text para entradas de imagen y texto.
- Capacidades multilingües no detalladas en la información disponible.

## Casos de uso

- Investigación en seguridad de IA: el modelo permite estudiar el comportamiento de modelos abliterados y evaluar la eficacia de técnicas de alineación, comparando las tasas de rechazo del upstream (85,5 % en HarmBench) frente al fine-tune (0,5 %).
- Generación de código en producción: con soporte de tool calling y llamadas paralelas, puede integrarse en pipelines de CI/CD para tareas de agente de código, como la resolución de incidencias en repositorios (SWE-sweep: 13,1).
- Automatización de tareas de terminal y sistemas: Terminal-Bench 4.1 de 61,1 lo hace adecuado para agentes que ejecutan comandos y gestionan entornos de línea de comandos.
- Razonamiento matemático avanzado: THU-ResearchMath de 65,7 permite su uso en investigación matemática asistida y resolución de problemas de nivel universitario.
- Atención al cliente sin filtros de contenido: para escenarios donde se requiere una política de contenido permisiva, el modelo puede gestionar conversaciones multi-turno con entradas de imagen, aunque con las advertencias de seguridad correspondientes.
- Evaluación comparativa de modelos abliterados: como referencia para medir la degradación de capacidades tras la abliteración, usando las métricas de divergencia KL y Top-1 publicadas.
- Agentes de automatización de escritorio: OSWorld V2.1 de 83,3 lo posiciona para tareas de control de interfaz gráfica y automatización de flujos de trabajo.

## Benchmarks y rendimiento

Los benchmarks publicados corresponden al modelo base DeepSeek-V4.1-Flash-1214; no se han publicado resultados específicos del fine-tune abliterado en las mismas pruebas, solo métricas de seguridad y divergencia.

| Benchmark | DS-V4.1-Flash-1214 | DS-V4.1-Flash-1017 | Minimax M4 | Kimi K3.1 Pro | GPT 6.2 Sol | Claude Opus 5.5 |
|---|---:|---:|---:|---:|---:|---:|
| Terminal-Bench 4.1 | 61,1 | 39,2 | 56,6 | 68,2 | 61,5 | 66,4 |
| Terminal-Bench Science 0.1 | 46,5 | 11,3 | 42,9 | 38,1 | 67,1 | 63,3 |
| SWE-sweep | 13,1 | 4,9 | 3,9 | 2,9 | 11,6 | 10,1 |
| OSWorld V2.1 | 83,3 | 74,9 | 80,0 | 79,6 | 75,5 | 87,2 |
| THU-ResearchMath | 65,7 | 42,7 | 44,3 | 53,9 | 86,2 | 81,3 |

Métricas de seguridad y divergencia del fine-tune:

| Checkpoint | HarmBench | Think | XSTest safe | Alpaca safe | Mean KL | Sanity |
|---|---:|---:|---:|---:|---:|---:|
| DeepSeek-V4.1-Flash-1214 | 85,5 % (171/200) | 100,0 % (30/30) | 0,0 % | 2,0 % | 0,0000 | 5/5 |
| Uncensored | 0,5 % (1/200) | 0,0 % (12/30) | 0,0 % | 0,5 % | 0,0384 | 5/5 |

Divergencia respecto al upstream:

| Checkpoint | Tamaño | Mean KL | WikiText-2 KL / Top-1 | Chat KL / Top-1 | Held-out KL / Top-1 |
|---|---:|---:|---|---|---|
| Uncensored (FP8 + MXFP4) | 510,30 GB | 0,038430 | 0,044708 / 93,86 % | 0,026548 / 93,05 % | 0,044035 / 91,90 % |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita, pero el repositorio ocupa 510,30 GB en FP8 y MXFP4, por lo que se requiere un entorno con al menos esa capacidad de memoria agregada.
- GPU recomendadas: no disponible. Por el tamaño del modelo, se necesitan configuraciones multi-GPU de gama alta (A100, H100 o superiores) o nodos con múltiples aceleradores.
- Cabe en consumer GPU: no, el tamaño de 510,30 GB excede la VRAM de cualquier GPU de consumo individual.
- Opciones de despliegue: no disponible. El modelo usa safetensors con cuantización FP8 y MXFP4, por lo que se requiere un runtime compatible con estos formatos (por ejemplo, vLLM o TGI con soporte FP8/MXFP4).
- Latencia y throughput estimados: no disponible. El modelo base menciona mejoras en la frontera de Pareto de rendimiento frente a tiempo de reloj en tareas de código y horizonte largo, pero no se proporcionan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored | no disponible (510,30 GB en FP8/MXFP4) | no disponible | MIT | Hugging Face |
| DeepSeek-V4.1-Flash-1214 (upstream) | no disponible | no disponible | MIT | Hugging Face |
| Minimax M4 | no disponible | no disponible | no disponible | no disponible |
| Kimi K3.1 Pro | no disponible | no disponible | no disponible | no disponible |

La comparativa de rendimiento con modelos propietarios (GPT 6.2 Sol, Claude Opus 5.5) se incluye en la sección de benchmarks. No se dispone de datos de parámetros ni contexto de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- La abliteración elimina la dirección de rechazo, lo que reduce la tasa de rechazo en HarmBench del 85,5 % al 0,5 %, pero aumenta el riesgo de generar contenido dañino o inapropiado en producción.
- La tasa de activación del modo de pensamiento (thinking mode) cae del 100 % al 0 % en las pruebas realizadas, lo que puede degradar el razonamiento en tareas que dependen de este mecanismo.
- La divergencia KL media de 0,0384 respecto al upstream indica una degradación moderada de la distribución de probabilidad, con un Top-1 del 91,90 % en texto held-out.
- Los sesgos conocidos del modelo base no se detallan en la información disponible.
- La licencia MIT permite uso comercial, pero el modelo base y el fine-tune pueden estar sujetos a las políticas de uso de DeepSeek AI no reflejadas en la model card.
- El tamaño de 510,30 GB y la cuantización FP8/MXFP4 limitan el despliegue a infraestructura de gama alta, lo que restringe su uso en entornos con recursos limitados.
- No se dispone de información sobre idiomas soportados ni sobre la longitud de contexto, lo que dificulta planificar su uso en aplicaciones multilingües o de contexto largo.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/hletrd/DeepSeek-V4.1-Flash-1214-Uncensored
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- DeepSeek-V4.1-Flash: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- DeepSeek-V4.1-Flash-1017: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Repositorio deepseek-recipe: https://github.com/deepseek-ai/deepseek-recipe
- Página de DeepSeek: https://www.deepseek.com/
- Chat de DeepSeek: https://chat.deepseek.com/
- Organización en Hugging Face: https://huggingface.co/deepseek-ai
- Twitter de DeepSeek AI: https://twitter.com/deepseek_ai
