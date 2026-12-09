# cyankiwi/Spark-X2.5-4B-AWQ-FP8

## Resumen

Spark-X2.5-4B-AWQ-FP8 es una cuantización del modelo base XHToken/Spark-X2.5-4B, publicada por el usuario cyankiwi (plataforma cyan.kiwi, especializada en inferencia de modelos abiertos). El modelo original es un LLM compacto de propósito general desarrollado por XHToken (familia SparkLLM), diseñado para tareas cotidianas como conversación, escritura, traducción, razonamiento, código, uso de herramientas y flujos agénticos. Esta versión concreta aplica cuantización AWQ (Activation-aware Weight Quantization) combinada con FP8, reduciendo el peso del repositorio a 4,45 GB frente a los aproximadamente 8 GB que ocuparían los pesos en BF16.

La relevancia de esta ficha reside en que permite desplegar un modelo de 4.112 millones de parámetros con ventana de contexto nativa de hasta 1M de tokens en hardware más modesto, manteniendo la arquitectura híbrida de atención del original: una capa de atención completa por cada tres de atención de ventana deslizante. Esa combinación reduce el coste computacional asociado al contexto largo, que es precisamente donde los modelos de este tamaño suelen quedarse cortos.

El modelo está pensado para entornos de producción con requisitos de latencia ajustados y para integración en arneses agénticos populares (Codex, Claude Code, OpenClaw, Hermes). La licencia Apache 2.0 facilita su uso comercial, aunque conviene verificar el rendimiento tras la cuantización, ya que el autor no publica métricas comparativas en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención completa + atención de ventana deslizante (1 capa full-attention por cada 3 sliding-window) |
| Parametros totales | 4.112.079.360 (4,11 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 1.000.000 tokens (contexto nativo) |
| Tipos de cuantizacion | AWQ + FP8 (compressed-tensors); el modelo base admite otras cuantizaciones no detalladas |
| Idiomas soportados | Más de 200 idiomas (según model card del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), compatible con transformers |
| Tamano del repositorio | 4,45 GB |
| Version de la cuantizacion | cyankiwi 26.05.01 |
| Dataset de calibracion | cyankiwi/calibration (STEM and Agentic) |
| Libreria | transformers (custom_code) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura transformer híbrida que intercala una capa de atención completa con tres capas de atención de ventana deslizante. Este diseño reduce de forma sustancial el coste computacional de la atención en contextos largos, permitiendo sostener una ventana nativa de hasta 1M de tokens sin el crecimiento cuadrático típico de la atención densa. El entrenamiento se realizó sobre clústeres Huawei Ascend, e incluyó técnicas de aprendizaje por refuerzo a gran escala y post-entrenamiento con MOPD, orientadas a reforzar razonamiento, código, comportamiento agéntico y seguimiento de instrucciones. No se especifica en la información disponible el número exacto de tokens de entrenamiento ni la composición detallada del dataset.

Esta publicación concreta no reentrena el modelo: aplica cuantización AWQ con calibración sobre un dataset propio de cyan.kiwi orientado a STEM y tareas agénticas, y almacena los pesos en formato compressed-tensors con precisión FP8. La elección del dataset de calibración es relevante porque condiciona la fidelidad de la cuantización en dominios técnicos y de uso de herramientas, que son justamente los casos de uso declarados del modelo. No se documentan en la información disponible innovaciones adicionales como decodificación especulativa o atención lineal más allá del esquema híbrido descrito.

## Capacidades

- Generación de texto conversacional multi-turno con contexto muy largo (hasta 1M tokens).
- Razonamiento y resolución de problemas de varios pasos.
- Generación y edición de código en tareas cotidianas de programación.
- Uso de herramientas y function calling, con integración en arneses agénticos (Codex, Claude Code, OpenClaw, Hermes).
- Flujos agénticos: planificación, ejecución de acciones y seguimiento de instrucciones complejas.
- Traducción y capacidades multilingües en más de 200 idiomas.
- Escritura asistida y tareas de redacción general.
- Compatibilidad con frameworks de fine-tuning como LLaMA-Factory para personalización posterior.
- No se documenta soporte de visión, audio ni modo de razonamiento explícito con etiquetas think en la información disponible.

## Casos de uso

- Atención al cliente automatizada: el modelo puede mantener conversaciones multi-turno con historial extenso gracias a su ventana de hasta 1M tokens, lo que permite adjuntar documentación de producto o transcripciones completas sin truncar.
- Análisis de repositorios y codebases: con contexto largo puede recibir varios ficheros de código simultáneamente y responder preguntas de arquitectura, dependencias o refactorizaciones, apoyándose en su entrenamiento específico en código.
- Agentes de automatización de tareas: integrado en arneses como Claude Code o Codex, puede ejecutar planes de varios pasos con tool calling para consultar APIs, modificar ficheros o lanzar comandos.
- Traducción y localización multilingüe: su cobertura de más de 200 idiomas lo hace adecuado para pipelines de traducción de documentación técnica o atención multilingüe.
- Generación de documentación técnica: a partir de código fuente o especificaciones extensas, puede redactar guías y referencias de API manteniendo coherencia a lo largo de documentos largos.
- Asistente de investigación sobre corpus extensos: ingestión de papers o informes completos dentro del contexto para resumen, extracción de datos y comparación entre fuentes.
- Despliegue en hardware modesto: al ocupar 4,45 GB en esta cuantización, puede ejecutarse en GPUs de consumo para prototipado, demos y entornos de desarrollo con presupuesto limitado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del modelo base menciona una comparativa gráfica (model-benchmark-comparison.svg) y afirma un rendimiento líder entre modelos de tamaño comparable en código, flujos agénticos, razonamiento y seguimiento de instrucciones, pero no se proporcionan cifras numéricas en el texto disponible. Tampoco se documentan métricas específicas de la versión cuantizada AWQ-FP8, por lo que no es posible estimar la degradación introducida por la cuantización.

## Requisitos de hardware

- VRAM estimada: aproximadamente 4,5-5 GB para los pesos en AWQ-FP8, más overhead de activaciones y caché KV; con contexto muy largo la caché KV crece de forma significativa y puede superar con holgura el tamaño de los pesos.
- GPUs recomendadas: A100, H100 o L40S para despliegues con contexto largo y concurrencia; RTX 4090, RTX 4080 o RTX 3090 para inferencia de un solo usuario con contextos moderados.
- GPU de consumo: sí cabe en GPUs con 8 GB o más de VRAM para contextos cortos o medios; para explotar el 1M de tokens se requiere hardware con mucha memoria y soporte de atención eficiente.
- Opciones de despliegue: vLLM, SGLang, llama.cpp, MLX, Ollama y LM Studio según la model card del modelo base; esta versión concreta está empaquetada para transformers con compressed-tensors, por lo que conviene verificar el soporte del runtime elegido para AWQ-FP8.
- Plataformas de hardware mencionadas: NVIDIA, Huawei Ascend, Hygon y HOUMO.AI.
- Latencia y throughput: no disponibles. La model card del modelo base afirma mejoras en TTFT y TOPT frente a modelos de tamaño similar, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Spark-X2.5-4B (AWQ-FP8) | 4,11 B | 1M tokens | Apache 2.0 | Hugging Face (esta ficha) | Cuantizado por cyankiwi; calibración STEM/agéntica |
| Spark-X2.5-1.7B | 1,7 B (aprox.) | 1M tokens | Apache 2.0 | Hugging Face (XHToken) | Versión menor de la misma familia; menor coste, menor capacidad |
| Modelos densos de 3-4 B de propósito general | 3-4 B | 32K-128K típicamente | Variable | Amplia | Contexto muy inferior; sin datos comparativos de rendimiento en la información disponible |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa con alternativas concretas; la comparativa se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- No se han publicado evaluaciones de la versión cuantizada: la degradación de calidad respecto al modelo base en AWQ-FP8 es desconocida y debe validarse en el dominio de uso previsto.
- Riesgo de alucinación inherente a los LLM de 4B parámetros; en tareas de razonamiento complejo o datos factuales conviene verificar las salidas.
- Sesgos: no se documenta en la información disponible ningún análisis de sesgos del modelo base ni de la cuantización.
- Contexto largo: aunque la ventana nativa es de 1M tokens, el rendimiento efectivo en contextos muy extensos no está cuantificado y la caché KV puede agotar la memoria disponible en GPUs de consumo.
- Idiomas: se declaran más de 200 idiomas, pero no se especifica la calidad por idioma; el castellano no cuenta con evaluación publicada en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero al ser una cuantización de terceros conviene revisar los términos del modelo base y del formato compressed-tensors.
- Dependencia de custom_code en transformers: puede requerir versiones específicas de la librería y no estar soportado aún en todos los runtimes de inferencia.
- Repositorio con pocas descargas (31) y sin likes: ecosistema de validación limitado, menor probabilidad de que los problemas estén documentados por la comunidad.

## Enlaces

- Modelo cuantizado en Hugging Face: https://huggingface.co/cyankiwi/Spark-X2.5-4B-AWQ-FP8
- Modelo base: https://huggingface.co/XHToken/Spark-X2.5-4B
- Perfil del autor en Hugging Face: https://huggingface.co/cyankiwi
- Organización en ModelScope: https://www.modelscope.ai/organization/cyankiwi
- Web de cyan.kiwi: https://cyan.kiwi/
- Dataset de calibración: https://huggingface.co/datasets/cyankiwi/calibration
- X (Twitter): https://x.com/cyankiwi_ai
- Reddit: https://www.reddit.com/r/cyankiwi/
- Slack de SparkLLM: https://join.slack.com/t/tokenspark/shared_invite/zt-432qf8l2f-5~dLyXv8uETr0P0UuC07nw
- Discord de SparkLLM: https://discord.gg/kTDE2Hg8aw
- YouTube de SparkLLM: https://www.youtube.com/@SparkLLM
- dev.to de SparkLLM: https://dev.to/sparkllm
- Bluesky de SparkLLM: https://bsky.app/profile/sparkllm.bsky.social
- X de SparkLLM: https://x.com/sparkllm
- Zhihu de SparkLLM: https://www.zhihu.com/people/zhiikz7qh7m
