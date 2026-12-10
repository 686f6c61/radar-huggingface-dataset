# 7amidimo7/Qwen3.8-27B

## Resumen

Qwen3.8-27B es un modelo de lenguaje causal con codificador de visión publicado bajo el identificador `7amidimo7/Qwen3.8-27B` en Hugging Face. Según la model card, se presenta como la generación más capaz de la familia Qwen de modelos abiertos hasta la fecha, construida sobre la base arquitectónica de Qwen3.5 y orientada a tareas de programación, trabajo profesional, investigación y tareas agénticas de largo horizonte. El modelo es denso (no MoE), con 27 781 427 952 parámetros reales según los pesos en safetensors, y está pensado para despliegue en infraestructura propia.

Técnicamente destaca por una arquitectura híbrida que combina capas de atención lineal Gated DeltaNet con capas de atención con compuerta (Gated Attention), un contexto nativo de 262 144 tokens extensible hasta 1 000 000, y un entrenamiento con Multi-Token Prediction (MTP). Incorpora además comprensión nativa de imagen y vídeo, control flexible del modo de razonamiento y un entrenamiento de post-entrenamiento que incluye fases de pre-entrenamiento y post-entrenamiento.

La relevancia de esta ficha es doble: por un lado, documenta un modelo de 27B con capacidades multimodales y contexto muy largo que aspira a competir en tareas agénticas; por otro, conviene señalar que el repositorio tiene cero descargas y cero likes en el momento de la consulta, y que la model card incluye referencias a servicios y comparativas que no pueden verificarse de forma independiente. El tamaño del repositorio es de 55,6 GB, coherente con pesos en precisión alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido con codificador de visión; capas Gated DeltaNet (atención lineal) y Gated Attention |
| Parametros totales | 27 781 427 952 (27B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262 144 tokens nativo; extensible hasta 1 000 000 |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (compatible con Transformers, vLLM, SGLang, TokenSpeed) |

Otros datos técnicos declarados: dimensión oculta de 5120, embedding de tokens de 248 320 (con padding), 64 capas, layout oculto de 16 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)), 48 cabezas de atención lineal para V y 16 para QK con dimensión de cabeza 128, 24 cabezas de atención para Q y 4 para KV con dimensión de cabeza 256, dimensión de RoPE de 64, FFN con dimensión intermedia de 17 408 y salida LM de 248 320.

## Arquitectura y entrenamiento

El modelo es un transformer causal denso con un codificador de visión acoplado, lo que le permite procesar entradas de imagen y vídeo además de texto. La innovación arquitectónica principal es la combinación de capas de atención lineal Gated DeltaNet con capas de atención con compuerta en un patrón repetido (tres capas DeltaNet por cada capa de Gated Attention). Este diseño híbrido busca reducir el coste computacional y de memoria de la atención sobre secuencias muy largas, lo que explica el contexto nativo de 262 144 tokens y su extensibilidad hasta 1 000 000. El modelo incorpora además Multi-Token Prediction (MTP) entrenado con múltiples pasos, una técnica que puede acelerar la decodificación y que suele emplearse en estrategias de decodificación especulativa.

En cuanto al entrenamiento, la model card indica que el modelo ha pasado por fases de pre-entrenamiento y post-entrenamiento, pero no detalla el número de tokens, la composición del dataset ni si se emplearon RLHF, DPO u otras técnicas de alineación. Tampoco se especifican los datos de entrenamiento del codificador de visión. El control flexible del razonamiento (modo thinking activado por defecto, desactivable por petición, con `reasoning_effort` y `preserve_thinking`) sugiere un post-entrenamiento orientado a tareas de razonamiento y agentes, pero los detalles concretos no están disponibles.

## Capacidades

- Generación de texto y razonamiento con modo thinking activado por defecto, desactivable por petición y con profundidad de razonamiento ajustable mediante `reasoning_effort`.
- Retención del contexto de razonamiento de mensajes históricos mediante `preserve_thinking`.
- Comprensión nativa de imágenes y vídeos, incluyendo diagramas STEM, documentos y vídeos de hasta una hora de duración según la model card.
- Programación y tareas de ingeniería de software, con mejoras declaradas en coding y trabajo profesional.
- Ejecución agéntica: planificación autónoma y manejo de retroalimentación del entorno para completar tareas de extremo a extremo.
- Soporte de tool calling y function calling: la model card menciona herramientas integradas oficiales en la versión alojada, aunque no detalla el formato exacto en el modelo abierto.
- Razonamiento multi-paso y tareas de largo horizonte.
- Capacidades multilingües: no se especifican los idiomas soportados.
- Compatibilidad con harnesses y herramientas de desarrollo populares, según la model card.

## Casos de uso

- Automatización de tareas de terminal y agentes de código: el modelo puede integrarse en entornos de línea de comandos para ejecutar tareas de programación de varios pasos, con planificación autónoma y manejo de la retroalimentación del entorno, gracias a su orientación explícita a tareas agénticas.
- Asistencia en desarrollo de software en producción: con soporte declarado de tool calling y compatibilidad con vLLM y SGLang, puede conectarse a pipelines de CI/CD para revisión de código, generación de parches y ejecución de pruebas.
- Análisis de documentos técnicos y diagramas: su codificador de visión permite procesar documentos escaneados, diagramas STEM y figuras técnicas, lo que resulta útil en investigación y en tareas de extracción de información estructurada.
- Comprensión de vídeo de larga duración: la ventana de contexto de 262 144 tokens y el soporte de vídeos de hasta una hora permiten resumir, indexar o responder preguntas sobre grabaciones extensas, como sesiones de formación o reuniones.
- Investigación asistida: el modo thinking con profundidad ajustable y el contexto largo permiten analizar corpus extensos de artículos o informes y generar síntesis razonadas.
- Agentes de atención al cliente con contexto largo: la ventana de contexto y la retención de razonamiento histórico permiten gestionar conversaciones multi-turno con mucho historial acumulado sin perder coherencia.
- Despliegue en infraestructura propia con requisitos de soberanía de datos: la licencia Apache 2.0 y la compatibilidad con Transformers, vLLM, SGLang y TokenSpeed facilitan el despliegue on-premise sin dependencia de API externa.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa con los modelos Qwen3.6-27B, Qwen3.7-Plus, Muse Glimmer-30B y Opus4.6 Max, organizada por categorías como coding y tareas agénticas. Sin embargo, en la información proporcionada solo se han recuperado los encabezados y la estructura de la tabla, no los valores numéricos de las celdas. Por tanto, no es posible presentar resultados concretos sin inventar datos.

No se han publicado resultados de benchmarks verificables en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 27 781 427 952 parámetros, en FP16 se requieren aproximadamente 55,6 GB solo para pesos, más memoria para KV cache y activaciones. En cuantización de 8 bits, el peso se reduce a unos 28 GB; en 4 bits, a unos 14 GB. Estas cifras son estimaciones basadas en el número de parámetros, no datos publicados por el autor.
- GPU recomendadas: para FP16 se necesitan GPU con 80 GB de memoria, como A100 80GB, H100 80GB o H200. Para cuantizaciones de 8 y 4 bits podrían emplearse GPU de 48 GB o 24 GB, respectivamente, aunque el contexto largo eleva mucho el consumo de KV cache.
- Cabe en GPU de consumo: en cuantización de 4 bits podría caber en una RTX 4090 (24 GB), pero con contexto reducido; para aprovechar los 262 144 tokens de contexto se requiere hardware profesional o configuraciones multi-GPU.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed, según la model card. No se menciona compatibilidad con llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada. El uso de MTP y de atención lineal Gated DeltaNet sugiere ventajas en secuencias largas, pero no hay cifras publicadas.

## Comparativa con modelos similares

La model card incluye una comparativa propia con Qwen3.6-27B, Qwen3.7-Plus, Muse Glimmer-30B y Opus4.6 Max, pero los valores numéricos no están disponibles en la información recuperada. A continuación se comparan los datos estructurales conocidos.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.8-27B | 27B (denso) | 262 144 nativo, hasta 1 000 000 | Apache 2.0 | Pesos abiertos en HF |
| Qwen3.6-27B | 27B (no confirmado) | No disponible | No disponible | Mencionado en la model card |
| Qwen3.7-Plus | No disponible | No disponible | No disponible | Mencionado en la model card |
| Muse Glimmer-30B | 30B (no confirmado) | No disponible | No disponible | Mencionado en la model card |
| Opus4.6 Max | No disponible | No disponible | No disponible | Mencionado en la model card |

No se dispone de datos verificables de rendimiento, contexto ni licencia de los modelos comparados en la información proporcionada, por lo que la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- El repositorio presenta cero descargas y cero likes en el momento de la consulta, y fue creado y actualizado el mismo día (10 de diciembre de 2026), lo que sugiere una publicación muy reciente y sin validación comunitaria.
- La autoría del repositorio (`7amidimo7`) no coincide con el canal oficial de Qwen; la model card hace referencia a servicios y productos de Qwen, pero no se puede confirmar que se trate de una publicación oficial. Conviene verificar la procedencia antes de usarlo en producción.
- No se especifican los idiomas soportados, lo que impide garantizar un rendimiento adecuado en castellano u otros idiomas distintos del inglés.
- No se detallan los datos de entrenamiento, el número de tokens ni las técnicas de alineación (RLHF, DPO), lo que dificulta evaluar sesgos y riesgos de alucinación.
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente en tareas de razonamiento largo y en dominios especializados; no hay evaluaciones publicadas de fidelidad.
- El contexto extensible hasta 1 000 000 tokens se presenta como capacidad de la versión alojada en Qwen Cloud, no necesariamente del modelo abierto; el contexto nativo declarado es de 262 144 tokens.
- La licencia Apache 2.0 permite uso comercial, pero al no poder confirmarse la autoría oficial, la aplicabilidad de la licencia sobre estos pesos concretos es una incertidumbre a resolver.
- El tamaño del repositorio (55,6 GB) y el contexto largo implican requisitos de hardware elevados; el despliegue en GPU de consumo queda limitado a cuantizaciones agresivas y contextos reducidos.
- No se dispone de información sobre cuantizaciones oficiales (GGUF, AWQ, GPTQ), lo que puede complicar el despliegue en entornos con recursos limitados.

## Enlaces

- Hugging Face: https://huggingface.co/7amidimo7/Qwen3.8-27B
- Qwen Cloud (referenciado en la model card): https://www.qwencloud.com
- Overview de Qwen3.8-27B en Qwen Cloud (referenciado en la model card): https://www.qwencloud.com/models/qwen3.8-27b
