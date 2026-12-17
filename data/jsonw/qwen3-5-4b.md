# jsonw/Qwen3.5-4B

## Resumen

Qwen3.5-4B es un modelo de lenguaje causal multimodal (texto e imagen) desarrollado por el equipo Qwen de Alibaba, publicado en el repositorio `jsonw/Qwen3.5-4B` como fine-tune del modelo base `Qwen/Qwen3.5-4B-Base`. El modelo combina un codificador de visión con un backbone de lenguaje de 4B de parámetros y 32 capas, con una ventana de contexto nativa de 262.144 tokens extensible hasta 1.010.000 tokens.

La relevancia de esta ficha radica en su arquitectura híbrida: alterna capas de Gated DeltaNet (atención lineal) con capas de Gated Attention (atención completa) en un patrón de 8 bloques de tres capas DeltaNet por cada capa de atención completa, lo que reduce el coste computacional en inferencia de contextos largos. Además, el modelo está entrenado con fusión temprana de tokens multimodales, lo que le permite procesar imagen y texto de forma conjunta sin un pipeline separado.

El modelo se distribuye bajo licencia Apache 2.0 y en formato safetensors compatible con Transformers, vLLM, SGLang y KTransformers. El repositorio ocupa 9,3 GB y los pesos completos suman 4.659.865.088 parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con Gated DeltaNet (atención lineal) y Gated Attention, más codificador de visión |
| Parametros totales | 4.659.865.088 |
| Parametros activos | No disponible (no se indica que sea MoE en la arquitectura del modelo; la model card menciona MoE disperso como característica de la familia, pero no confirma configuración MoE para esta variante) |
| Longitud de contexto | 262.144 tokens nativos, extensible hasta 1.010.000 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | 201 idiomas y dialectos (según la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Dimension oculta | 2560 |
| Numero de capas | 32 |
| Layout oculto | 8 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)) |
| Cabezas de atencion lineal (DeltaNet) | 32 para V, 16 para QK; dimensión de cabeza 128 |
| Cabezas de atencion completa (Gated Attention) | 16 para Q, 4 para KV; dimensión de cabeza 256; RoPE dim 64 |
| Dimension intermedia FFN | 9216 |
| Embedding de tokens | 248.320 (padded, atado a la salida LM) |
| MTP | Entrenado con multi-steps |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo emplea un Transformer híbrido con dos tipos de capas de atención intercaladas: Gated DeltaNet, una forma de atención lineal con 32 cabezas para V y 16 para QK (dimensión de cabeza 128), y Gated Attention completa con 16 cabezas para Q y 4 para KV (dimensión de cabeza 256, RoPE de 64 dimensiones). El patrón de repetición es de 8 bloques que contienen tres capas DeltaNet seguidas de una capa de atención completa, cada una con su FFN de dimensión intermedia 9216. El modelo incorpora un codificador de visión y se entrenó con fusión temprana de tokens multimodales, lo que permite paridad cross-generacional con Qwen3 y supera a Qwen3-VL en benchmarks de razonamiento, código, agentes y comprensión visual.

El entrenamiento incluye pre-entrenamiento y post-entrenamiento, con RL escalado a entornos de millones de agentes y distribuciones de tareas progresivamente complejas. La model card menciona infraestructura de entrenamiento multimodal con cerca del 100% de eficiencia respecto al entrenamiento solo de texto, y frameworks de RL asíncronos para scaffolds de agentes a gran escala. El modelo está entrenado con MTP (multi-token prediction) en multi-steps. No se especifica el número total de tokens de entrenamiento ni la composición del dataset en la información disponible.

## Capacidades

- Generación de texto y razonamiento multimodal (texto e imagen) con fusión temprana.
- Comprensión visual: el modelo procesa imágenes junto con texto en el mismo espacio de tokens.
- Razonamiento, código y matemáticas, con paridad respecto a Qwen3 y mejora sobre Qwen3-VL según la model card.
- Capacidades de agentes y razonamiento multi-paso, entrenado con RL en entornos multi-agente.
- Soporte multilingüe en 201 idiomas y dialectos.
- Contexto largo: 262.144 tokens nativos, extensible hasta 1.010.000 tokens.
- MTP (multi-token prediction) entrenado en multi-steps, lo que puede habilitar decodificación especulativa.
- Compatibilidad con tool calling / function calling: no se detalla explícitamente en la información disponible, aunque la model card menciona capacidades de agentes.
- Modo thinking: no se menciona explícitamente en la información disponible para esta variante.

## Casos de uso

- Atención al cliente multimodal: el modelo puede gestionar conversaciones multi-turno con imágenes adjuntas (capturas, documentos escaneados) gracias a su codificador de visión y a una ventana de 262.144 tokens que permite mantener historiales largos sin truncar.
- Análisis de documentos extensos con imágenes: procesar informes de cientos de páginas con gráficos y tablas, aprovechando el contexto extensible hasta 1.010.000 tokens para razonar sobre el documento completo en una sola pasada.
- Generación de código en producción: integrar el modelo en pipelines de CI/CD para revisión de código, generación de tests y explicación de diffs, con soporte de agentes multi-paso para tareas de refactorización.
- Agentes autónomos de navegación web: el modelo fue entrenado con RL en entornos multi-agente, lo que lo hace adecuado para tareas de planificación y ejecución de pasos con observaciones visuales de pantalla.
- Asistentes de accesibilidad: describir imágenes, leer documentos y responder preguntas sobre contenido visual para usuarios con discapacidad visual, con soporte de 201 idiomas.
- Extracción de información estructurada de formularios e imágenes: convertir documentos escaneados en JSON o tablas mediante prompts multimodales, aprovechando la fusión temprana de tokens.
- Razonamiento matemático y STEM asistido: resolver problemas con contexto largo (enunciados extensos, series de datos) y capacidades de razonamiento reforzadas por RL.
- Despliegue en entornos con recursos limitados: al ser un modelo de 4B con atención lineal híbrida, puede servir en GPUs de consumo para inferencia de contexto largo con menor coste que un transformer denso equivalente.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa con GPT-OSS-120B, GPT-OSS-20B, Qwen3-Next-80B-A3B-Thinking, Qwen3-30BA3B-Thinking-2507, Qwen3.5-9B y Qwen3.5-4B. Los datos disponibles en la información proporcionada son parciales (la tabla aparece truncada). Los valores confirmados para Qwen3.5-4B son:

| Benchmark | Qwen3.5-4B | Qwen3.5-9B | Qwen3-30BA3B-Thinking-2507 | Qwen3-Next-80B-A3B-Thinking | GPT-OSS-20B | GPT-OSS-120B |
|---|---|---|---|---|---|---|
| MMLU-Pro | 79.1 | 82.5 | 80.9 | 82.7 | 74.8 | 80.8 |
| MMLU-Redux | No disponible (tabla truncada) | No disponible | 91.4 | 92.5 | 87.8 | 91.0 |

No se han publicado en la información disponible el resto de resultados de benchmarks (código, matemáticas, visión, agentes) para Qwen3.5-4B. La model card referencia una figura externa con resultados de benchmarks de la familia small-size, pero los valores numéricos no están incluidos en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 9,3 GB en precisión completa (el repo pesa 9,3 GB en safetensors). En cuantización de 8 bits, alrededor de 5 GB; en 4 bits, alrededor de 2,5-3 GB (estimación basada en el tamaño de parámetros; no se proporcionan cifras oficiales de cuantización).
- GPU recomendadas: para precisión completa, una GPU con 16 GB o más (RTX 4090, A100 40GB, H100). Para cuantización 4 bits, cabe en GPUs de consumo con 8 GB (RTX 3060 Ti, RTX 4060 Ti) siempre que se use un runtime compatible.
- Cabe en consumer GPU: sí, en cuantización 4 u 8 bits en GPUs de 8-16 GB. En precisión completa requiere al menos 12-16 GB, por lo que una RTX 4090 (24 GB) es adecuada.
- Opciones de despliegue: Transformers, vLLM, SGLang, KTransformers (según la model card). No se menciona compatibilidad con llama.cpp u Ollama en la información disponible.
- Latencia y throughput estimados: no disponibles. La arquitectura híbrida con Gated DeltaNet está diseñada para alto throughput y baja latencia en contextos largos, pero no se proporcionan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B | 4,66B | 262.144 (ext. 1.010.000) | 79.1 | Apache 2.0 | Hugging Face (jsonw/Qwen3.5-4B) |
| Qwen3.5-9B | 9B (aprox.) | No disponible | 82.5 | Apache 2.0 (según familia) | Hugging Face |
| Qwen3-30BA3B-Thinking-2507 | 30B (A3B MoE) | No disponible | 80.9 | Apache 2.0 (según familia) | Hugging Face |
| GPT-OSS-20B | 20B (aprox.) | No disponible | 74.8 | No disponible | No disponible |

Qwen3.5-4B ofrece un rendimiento en MMLU-Pro (79.1) superior a GPT-OSS-20B (74.8) con una cuarta parte de los parámetros, y se acerca a Qwen3-30BA3B-Thinking-2507 (80.9) pese a ser 6,5 veces menor. Frente a Qwen3.5-9B (82.5) queda 3,4 puntos por debajo, lo que es coherente con la diferencia de tamaño. La ventaja diferencial de Qwen3.5-4B es su contexto nativo de 262.144 tokens y su naturaleza multimodal con fusión temprana, que los modelos comparados de la tabla no detallan en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada. Al estar entrenado en 201 idiomas, el rendimiento puede variar significativamente entre idiomas de bajos recursos.
- Riesgo de alucinación: no se cuantifica en la información disponible. Como todo modelo de lenguaje, puede generar contenido plausible pero incorrecto, especialmente en tareas de conocimiento factual y con contextos muy largos.
- Limitaciones de contexto o idioma: aunque el contexto nativo es de 262.144 tokens, el rendimiento efectivo en ventanas extremas (hasta 1.010.000 tokens) no está documentado con benchmarks en la información disponible. El soporte de 201 idiomas no implica calidad uniforme.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución. No se identifican restricciones adicionales en la información disponible.
- Caveats para producción: el repositorio es un fine-tune de `jsonw` (no el modelo oficial de Qwen), con 0 descargas y 0 likes en el momento de la consulta; conviene verificar la procedencia y los cambios respecto al modelo base antes de desplegarlo. La model card no documenta el proceso de fine-tuning ni los datos utilizados. No se proporcionan cifras de cuantización oficiales ni benchmarks de visión, agentes o código para esta variante concreta.
- La arquitectura híbrida con Gated DeltaNet puede requerir versiones recientes de los runtimes (Transformers, vLLM, SGLang) para un soporte correcto; no se especifican versiones mínimas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jsonw/Qwen3.5-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Figura de benchmarks (small size): https://qianwen-res.oss-accelerate-overseas.aliyuncs.com/Qwen3.5/Figures/qwen3.5_small_size_score.png
- Logo: https://qianwen-res.oss-accelerate.aliyuncs.com/logo_qwen3.5.png
