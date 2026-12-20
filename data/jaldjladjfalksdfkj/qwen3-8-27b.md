# jaldjladjfalksdfkj/Qwen3.8-27B

## Resumen

Qwen3.8-27B es un modelo de lenguaje causal denso con codificador de visión, publicado en el repositorio de Hugging Face `jaldjladjfalksdfkj/Qwen3.8-27B` bajo licencia Apache 2.0. Según la model card, se presenta como la generación más capaz de la familia Qwen de modelos abiertos y está construido sobre la base arquitectónica de Qwen3.5, con mejoras en programación, trabajo profesional, investigación y tareas agénticas de largo horizonte. El modelo combina un transformer híbrido con capas de atención lineal (Gated DeltaNet) intercaladas con atención con compuerta (Gated Attention), lo que reduce el coste de contexto largo.

Con 27.781.427.952 parámetros (27B) y una longitud de contexto nativa de 262.144 tokens, extensible hasta 1.000.000, está diseñado para despliegue en infraestructura propia con soporte de Transformers, vLLM, SGLang y TokenSpeed. Su relevancia actual radica en ofrecer un modelo denso de tamaño medio con visión nativa (imagen y vídeo), control flexible del modo de razonamiento (etiquetas think activables por petición mediante `reasoning_effort` y `preserve_thinking`) y Multi-Token Prediction (MTP) entrenado en varios pasos.

El repositorio ocupa 55,6 GB en safetensors y, en el momento de la consulta, registra 0 descargas y 0 likes. La model card menciona además una versión gestionada futura en Qwen Cloud con contexto de 1M por defecto y herramientas integradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido con codificador de visión: 16 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)) |
| Parametros totales | 27.781.427.952 (27B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.000.000 |
| Tipos de cuantizacion | No disponible en la información proporcionada |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (compatible con Hugging Face Transformers) |

Datos adicionales de arquitectura: dimensión oculta 5120, 64 capas, embedding de tokens de 248.320 (con padding), dimensión intermedia de la FFN de 17.408, Gated DeltaNet con 48 cabezas lineales para V y 16 para QK (dimensión de cabeza 128), Gated Attention con 24 cabezas para Q y 4 para KV (dimensión de cabeza 256), dimensión de RoPE de 64 y MTP entrenado en múltiples pasos.

## Arquitectura y entrenamiento

El modelo es un transformer causal híbrido que alterna bloques de Gated DeltaNet (atención lineal) con bloques de Gated Attention (atención completa con compuerta). El patrón de 16 bloques con tres capas de atención lineal por cada capa de atención completa reduce el coste computacional y de memoria en secuencias largas, lo que explica la ventana nativa de 262.144 tokens y su extensibilidad hasta 1.000.000. Incorpora un codificador de visión para entrada de imagen y vídeo, y una cabeza de Multi-Token Prediction entrenada con varios pasos, orientada a acelerar la decodificación y mejorar la planificación en tareas agénticas.

El proceso de entrenamiento incluye preentrenamiento y postentrenamiento, según la model card. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF, DPO u otras técnicas de alineación. Las innovaciones destacadas por el autor son el control flexible del razonamiento (modo think activado por defecto, desactivable por petición, con ajuste de profundidad mediante `reasoning_effort` y retención de contexto de razonamiento histórico con `preserve_thinking`), la comprensión nativa de imagen y vídeo (incluidos vídeos de hasta una hora) y la compatibilidad ampliada con arneses y herramientas de desarrollo populares.

## Capacidades

- Generación de texto y razonamiento con modo think configurable por petición (`reasoning_effort`, `preserve_thinking`).
- Programación y tareas de terminal agénticas, según los benchmarks reportados por el autor.
- Comprensión de imagen y vídeo de forma nativa, incluyendo diagramas STEM, documentos y vídeos de hasta una hora.
- Planificación autónoma y manejo de retroalimentación del entorno para completar tareas de extremo a extremo.
- Soporte de tool calling y function calling: no se detalla explícitamente en la información disponible, aunque la model card menciona herramientas integradas en la versión gestionada de Qwen Cloud.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Compatibilidad con Hugging Face Transformers, vLLM, SGLang y TokenSpeed.

## Casos de uso

- Asistente de programación agéntico en terminal: el modelo está evaluado en Terminal Bench 2.1 (Terminus) y declara mejoras en planificación autónoma y manejo de feedback del entorno, lo que lo hace adecuado para tareas de edición de código multi-paso con ejecución de comandos.
- Análisis de documentos técnicos y diagramas STEM: su codificador de visión nativo permite extraer información de figuras, esquemas y documentos sin pipelines OCR externos.
- Procesamiento de vídeo de larga duración: la ventana de 262.144 tokens y el soporte nativo de vídeo habilitan resúmenes y preguntas sobre grabaciones de hasta una hora.
- Atención al cliente con contexto largo: la ventana extensible a 1.000.000 tokens permite mantener historiales de conversación muy extensos y recuperar información de turnos antiguos.
- Investigación y trabajo profesional asistido: la model card declara mejoras en research y professional work, aplicables a revisión de literatura, redacción técnica y análisis comparativo.
- Pipelines de CI/CD con agentes: la compatibilidad con vLLM, SGLang y TokenSpeed facilita el despliegue en servicios de inferencia que ejecuten tareas de revisión de código y corrección automática.
- Razonamiento con coste controlado: el ajuste de `reasoning_effort` permite reducir la profundidad de razonamiento en consultas simples y aumentarla en tareas complejas, optimizando latencia y coste.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa con Qwen3.6-27B, Qwen3.7-Plus, Muse Glimmer-30B y Opus4.6 Max. En la información proporcionada solo se muestra la categoría "Coding" y la fila "Agentic terminal coding — Terminal Bench 2.1 (Terminus)", sin los valores numéricos de las celdas. Por tanto, no se pueden reproducir resultados concretos.

| Benchmark | Qwen3.8-27B | Qwen3.6-27B | Qwen3.7-Plus | Muse Glimmer-30B | Opus4.6 Max |
|---|---|---|---|---|---|
| Terminal Bench 2.1 (Terminus) | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, un modelo denso de 27B en FP16 requiere aproximadamente 55 GB de pesos, lo que coincide con el tamaño del repositorio (55,6 GB); en cuantizaciones de 8 bits o 4 bits el requisito se reduciría aproximadamente a la mitad o a un cuarto, pero no se confirman formatos soportados.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño, cabría esperar despliegue en A100 80 GB, H100 80 GB o configuraciones multi-GPU para FP16; no se confirma.
- Cabe en GPU de consumo: no disponible. Un modelo de 27B en FP16 no cabe en una RTX 4090 de 24 GB; con cuantización agresiva podría ser viable, pero no se especifican formatos.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang y TokenSpeed, según la model card.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.8-27B | 27B (denso) | 262.144 nativos, hasta 1.000.000 | Apache 2.0 | Hugging Face (repo `jaldjladjfalksdfkj/Qwen3.8-27B`) |
| Qwen3.6-27B | No disponible | No disponible | No disponible | Mencionado en la model card como generación anterior |
| Qwen3.7-Plus | No disponible | No disponible | No disponible | Mencionado en la model card |
| Muse Glimmer-30B | 30B (según nombre) | No disponible | No disponible | Mencionado en la model card |
| Opus4.6 Max | No disponible | No disponible | No disponible | Mencionado en la model card |

Los datos de parámetros, contexto y licencia de los modelos comparados no están disponibles en la información proporcionada, salvo lo indicado.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información proporcionada.
- Riesgo de alucinación: no se documenta; como modelo generativo, es aplicable el riesgo habitual, pero no hay advertencias específicas del autor.
- Limitaciones de contexto o idioma: la ventana nativa es de 262.144 tokens y la extensión a 1.000.000 se indica como posible, sin detalles sobre degradación de rendimiento. Los idiomas soportados no están disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin restricciones copyleft; no se indican restricciones adicionales.
- Caveats de producción: el repositorio tiene 0 descargas y 0 likes y fue creado y actualizado en el mismo instante (2026-12-19T23:48:44Z y 2026-12-19T23:48:45Z), lo que sugiere una publicación reciente o no verificada. El autor del repositorio (`jaldjladjfalksdfkj`) no coincide con la organización oficial de Qwen, por lo que conviene verificar la procedencia de los pesos antes de usarlos en producción.
- La versión gestionada en Qwen Cloud con contexto de 1M y herramientas integradas está anunciada como "coming soon", no disponible.
- No se especifican tipos de cuantización soportados ni requisitos de hardware, lo que dificulta planificar el despliegue.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jaldjladjfalksdfkj/Qwen3.8-27B
- Página del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen3.8-27b
- Servicio Qwen Cloud: https://www.qwencloud.com
