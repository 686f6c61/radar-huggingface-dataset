# Jond4242/Qwen3.8-27B

## Resumen

Qwen3.8-27B es un modelo de lenguaje causal con codificador de visión, publicado en el Hub de Hugging Face bajo el identificador `Jond4242/Qwen3.8-27B`. La model card se presenta como la generación Qwen3.8 de la familia abierta Qwen, construida sobre la base arquitectónica de Qwen3.5, y describe un modelo denso de 27B parámetros orientado a programación, trabajo profesional, investigación y tareas agénticas de largo horizonte. El repositorio contiene pesos en formato Transformers (safetensors) con 27.781.427.952 parámetros según los metadatos del Hub y un tamaño total de 55,6 GB.

El modelo combina atención lineal (Gated DeltaNet) con atención con compuerta (Gated Attention) en un layout híbrido de 64 capas, e incorpora Multi-Token Prediction (MTP) entrenado en varios pasos. Declara una longitud de contexto nativa de 262.144 tokens, extensible hasta 1.000.000, y soporte nativo de comprensión de imagen y vídeo. La licencia declarada es Apache 2.0.

Conviene señalar que la ficha se redacta a partir de la información disponible en el Hub: el repositorio no registra descargas ni likes, los idiomas no están declarados y la model card está truncada, por lo que varios datos de benchmarks y detalles de entrenamiento no están disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido con codificador de visión; layout 16 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)) |
| Parametros totales | 27.781.427.952 (27B según la model card) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos, extensible hasta 1.000.000 |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato Hugging Face Transformers) |

Datos adicionales de arquitectura declarados en la model card: dimensión oculta de 5120, 64 capas, embedding de tokens de 248.320 (con padding), dimensión intermedia de la FFN de 17.408, 48 cabezas de atención lineal para V y 16 para QK con dimensión de cabeza 128 en Gated DeltaNet, y 24 cabezas de atención para Q y 4 para KV con dimensión de cabeza 256 y dimensión de RoPE de 64 en Gated Attention.

## Arquitectura y entrenamiento

La arquitectura es un transformer causal denso con codificador de visión, que alterna bloques de Gated DeltaNet (atención lineal) y Gated Attention (atención con compuerta) en un patrón de tres bloques de atención lineal por cada bloque de atención con compuerta, repetido 16 veces. Este diseño híbrido busca reducir el coste de atención en contextos largos manteniendo capacidad de recuperación precisa. El modelo incluye Multi-Token Prediction (MTP) entrenado con múltiples pasos, una técnica habitualmente asociada a decodificación especulativa y a un mejor aprovechamiento del cómputo en inferencia.

La model card indica que el modelo ha pasado por pre-entrenamiento y post-entrenamiento, pero no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF, DPO u otras técnicas de alineación. Tampoco se especifican los datos de entrenamiento del codificador de visión ni el procedimiento de adaptación multimodal. Las mejoras declaradas se centran en ejecución agéntica (planificación autónoma y manejo de retroalimentación del entorno), control flexible del razonamiento (modo de pensamiento activado por defecto, desactivable por petición, con `reasoning_effort` para ajustar profundidad y `preserve_thinking` para retener contexto de razonamiento de mensajes previos) y comprensión de imagen y vídeo, incluyendo vídeos de hasta una hora.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de pensamiento activado por defecto y control de profundidad mediante `reasoning_effort`.
- Programación y tareas de terminal agénticas, con planificación autónoma y manejo de retroalimentación del entorno.
- Comprensión nativa de imagen y vídeo: diagramas STEM, documentos y vídeos de hasta una hora de duración.
- Capacidades multimodales de entrada image-text-to-text (pipeline declarado en el Hub).
- Soporte de razonamiento con contexto histórico preservado mediante `preserve_thinking`.
- Compatibilidad declarada con Hugging Face Transformers, vLLM, SGLang y TokenSpeed.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistente de programación en terminal: el modelo está orientado a tareas agénticas de terminal y puede integrarse en flujos donde ejecuta comandos, interpreta la salida y corrige errores de forma iterativa, aprovechando su planificación autónoma y el manejo de retroalimentación del entorno.
- Análisis de documentos técnicos con imágenes: gracias al codificador de visión nativo, puede procesar diagramas STEM, figuras de papers y documentos escaneados junto con texto, lo que lo hace adecuado para extracción de información estructurada en informes técnicos.
- Revisión de vídeos largos: con soporte declarado para vídeos de hasta una hora, puede resumir reuniones grabadas, extraer acciones y localizar eventos concretos en material audiovisual.
- Agentes de investigación de largo horizonte: su contexto nativo de 262.144 tokens (extensible a 1.000.000) permite mantener el estado de tareas multi-paso con muchos documentos intermedios sin truncar el historial.
- Generación de código en pipelines de CI/CD: al ser compatible con vLLM y SGLang, puede desplegarse como servicio de inferencia para revisión de pull requests, generación de tests o explicación de fallos, con el modo de pensamiento desactivable para reducir latencia en tareas simples.
- Atención al cliente multimodal: puede gestionar conversaciones multi-turno con imágenes adjuntas (capturas de pantalla, fotos de productos) manteniendo contexto largo, lo que resulta útil en soporte técnico.
- Automatización de trabajo profesional con herramientas: la model card menciona compatibilidad con harnesses y herramientas de desarrollo populares, lo que facilita su integración en entornos de agentes existentes.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa de rendimiento con las columnas Qwen3.8-27B, Qwen3.6-27B, Qwen3.7-Plus, Muse Glimmer-30B y Opus4.6 Max, organizada por categorías (la primera visible es "Coding", con la fila "Agentic terminal coding / Terminal Bench 2.1 (Terminus)"). Sin embargo, el contenido de la tabla está truncado en la información disponible: no se muestran los valores numéricos de ninguna fila, por lo que no es posible reproducir resultados concretos.

No se han publicado resultados de benchmarks completos en la información disponible. No se inventan cifras.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (BF16): aproximadamente 55,6 GB de pesos, por lo que se necesita al menos 64 GB de VRAM para cargar el modelo sin cuantizar, más margen para la caché KV.
- Con cuantización a 8 bits: en torno a 28-30 GB de VRAM, viable en una única GPU de 40 GB o 48 GB.
- Con cuantización a 4 bits: en torno a 15-18 GB de VRAM, lo que permitiría ejecutarlo en GPUs de consumo de 24 GB (RTX 4090, RTX 3090) siempre que la cuantización esté disponible; los tipos de cuantización soportados no están disponibles en la información proporcionada.
- GPUs recomendadas para producción: A100 80 GB, H100 80 GB o H200 para precisión completa y contextos largos; L40S o A6000 para cuantización a 8 bits.
- Opciones de despliegue declaradas: Hugging Face Transformers, vLLM, SGLang y TokenSpeed. No se menciona soporte de llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible. La presencia de MTP (Multi-Token Prediction) sugiere soporte para decodificación especulativa, pero no se publican cifras.
- Nota sobre contexto largo: con 262.144 tokens nativos y extensión a 1.000.000, la caché KV puede dominar el consumo de memoria en contextos muy largos; no se dispone de datos sobre el tamaño de la caché KV ni sobre técnicas de compresión aplicadas.

## Comparativa con modelos similares

La model card incluye una comparativa con Qwen3.6-27B, Qwen3.7-Plus, Muse Glimmer-30B y Opus4.6 Max, pero los valores de la tabla están truncados. A continuación se recoge únicamente lo que puede inferirse de la información disponible:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.8-27B | 27B (denso) | 262.144 nativos, hasta 1.000.000 | Apache 2.0 | Pesos en Hugging Face (repo `Jond4242/Qwen3.8-27B`) |
| Qwen3.6-27B | No disponible | No disponible | No disponible | Mencionado como generación anterior en la model card |
| Qwen3.7-Plus | No disponible | No disponible | No disponible | Mencionado en la tabla comparativa |
| Muse Glimmer-30B | 30B (según nombre) | No disponible | No disponible | Mencionado en la tabla comparativa |
| Opus4.6 Max | No disponible | No disponible | No disponible | Mencionado en la tabla comparativa |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no se publican evaluaciones de fidelidad ni tasas de alucinación; en tareas agénticas de largo horizonte el riesgo de acumulación de errores es relevante y conviene supervisar la ejecución.
- Limitaciones de contexto: aunque el contexto nativo es de 262.144 tokens, la extensión a 1.000.000 se declara como capacidad extensible y no se detalla el método ni la degradación esperada en contextos muy largos.
- Idiomas: no se declara la lista de idiomas soportados, lo que impide garantizar calidad en castellano u otras lenguas distintas del inglés.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar los términos de los componentes multimodales y de los pesos derivados, que no se detallan en la información disponible.
- Repositorio de terceros: el modelo está publicado bajo el espacio `Jond4242`, no en la organización oficial de Qwen, y registra 0 descargas y 0 likes. La model card referencia un servicio en la nube de Qwen, pero la procedencia de estos pesos concretos no está verificada en la información proporcionada.
- Model card truncada: los benchmarks y parte de la documentación están incompletos en la información disponible, por lo que no deben asumirse resultados no verificados.
- Modo de pensamiento activado por defecto: incrementa el consumo de tokens y la latencia; en producción conviene desactivarlo por petición o ajustar `reasoning_effort` según la tarea.
- Compatibilidad: aunque se declara compatibilidad con Transformers, vLLM, SGLang y TokenSpeed, no se especifican versiones mínimas ni requisitos de configuración.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Jond4242/Qwen3.8-27B
- Servicio en la nube mencionado en la model card: https://www.qwencloud.com
- Página del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen3.8-27b
- Paper, blog oficial, repositorio de código y demos: no disponibles en la información proporcionada.
