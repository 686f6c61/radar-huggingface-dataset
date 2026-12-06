# cgarden0711/Qwen3.8-27B-kmpoa-L17-51-gate-t25

## Resumen

Qwen3.8-27B es un modelo de lenguaje causal con codificador de visión desarrollado por el equipo Qwen (Alibaba), publicado bajo licencia Apache 2.0. Se trata de un modelo denso de 27.781 millones de parámetros que continúa la saga Qwen3.5/Qwen3.6/Qwen3.8, orientado a tareas de codificación, trabajo profesional, investigación y agentes autónomos de largo horizonte. Su rasgo diferencial es que es un modelo nativo visión-lenguaje: entiende imágenes y vídeos (incluidos vídeos de hasta una hora) sin necesidad de adaptadores externos.

Arquitectura híbrida poco convencional: combina capas de atención lineal Gated DeltaNet con capas de atención con compuerta (Gated Attention) en un patrón repetido 16 veces, más un módulo de predicción multi-token (MTP). El contexto nativo es de 262.144 tokens, extensible hasta 1.000.000. Incluye control flexible de razonamiento mediante los parámetros `reasoning_effort` y `preserve_thinking`, con modo thinking activado por defecto.

El repositorio concreto analizado (`cgarden0711/Qwen3.8-27B-kmpoa-L17-51-gate-t25`) parece un checkpoint derivado o ajuste del modelo base, con 0 descargas y 0 likes en el momento de la consulta. La model card reproduce la del modelo original Qwen3.8-27B, por lo que los datos técnicos y benchmarks corresponden al modelo base, no necesariamente a esta variante concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido con vision encoder; 16 × (3 × Gated DeltaNet → FFN) → 1 × Gated Attention → FFN |
| Parametros totales | 27.781.427.952 (27B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativos, extensible hasta 1.000.000 |
| Tipos de cuantizacion | No disponible (formato safetensors en el repo; compatible con vLLM, SGLang, TokenSpeed) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Datos arquitectónicos adicionales: dimensión oculta 5.120; 64 capas; embedding de tokens 248.320 (con padding); FFN con dimensión intermedia 17.408; Gated DeltaNet con 48 cabezas lineales para V y 16 para QK, dimensión de cabeza 128; Gated Attention con 24 cabezas Q y 4 KV, dimensión de cabeza 256, RoPE de 64 dimensiones.

## Arquitectura y entrenamiento

El modelo es un transformer causal denso con un diseño híbrido de atención: la mayor parte de las capas usa Gated DeltaNet (atención lineal con compuerta), lo que reduce el coste computacional en contextos largos, mientras que una de cada cuatro capas usa Gated Attention clásica con compuerta, presumiblemente para mantener calidad en tareas que requieren atención precisa. Se entrena con predicción multi-token (MTP), lo que habilita decodificación especulativa nativa y mejora el throughput. El codificador de visión es nativo, no un adaptador acoplado a posteriori.

El entrenamiento incluye fases de pre-entrenamiento y post-entrenamiento. La model card menciona mejoras en planificación autónoma, manejo de feedback del entorno y compatibilidad con harnesses de desarrollo populares, lo que sugiere un post-entrenamiento orientado a agentes (posiblemente RL sobre tareas de terminal y entornos interactivos). No se detalla el número de tokens de entrenamiento, la composición del dataset ni si se usó RLHF o DPO explícitamente.

## Capacidades

- Generación de texto y razonamiento con modo thinking controlable (activado por defecto, desactivable por petición, profundidad ajustable con `reasoning_effort`).
- Codificación agéntica: resolución de tareas en terminal, edición de código multi-paso, integración con harnesses de desarrollo.
- Comprensión de imágenes y vídeos de forma nativa: diagramas STEM, documentos, vídeos de hasta una hora.
- Ejecución de agentes autónomos con planificación y manejo de feedback del entorno.
- Retención de contexto de razonamiento histórico mediante `preserve_thinking`.
- Predicción multi-token (MTP) para decodificación especulativa.
- Compatibilidad con vLLM, SGLang, TokenSpeed y Hugging Face Transformers.
- Soporte multilingüe: no disponible en la información.

## Casos de uso

- Automatización de tareas de terminal y DevOps: el modelo puede ejecutar comandos, interpretar salidas y corregir errores en bucles multi-paso, adecuado por su entrenamiento en Terminal Bench y su contexto de 262k tokens para mantener el historial de sesión.
- Asistencia de codificación en producción: integrable en pipelines de CI/CD mediante tool calling y compatibilidad con harnesses, con decodificación especulativa (MTP) para reducir latencia.
- Análisis de documentación técnica y diagramas: su codificador de visión nativo permite extraer información de diagramas STEM, planos y documentos escaneados en una sola pasada.
- Procesamiento de vídeo de larga duración: resumen y consulta sobre vídeos de hasta una hora gracias al contexto extendido y al encoder visual nativo.
- Agentes de investigación autónoma: planificación de tareas de búsqueda y síntesis con retención de razonamiento histórico (`preserve_thinking`) para mantener coherencia en cadenas largas.
- Atención al cliente con contexto largo: conversaciones multi-turno sobre documentos extensos o historiales de cliente, aprovechando los 262k tokens nativos.
- Extracción de información de informes financieros o legales: combinación de visión (tablas, gráficos) y texto con razonamiento controlable para auditar resultados.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa con Qwen3.6-27B, Qwen3.7-Plus, Muse Glimmer-30B y Opus4.6 Max, pero el contenido está truncado en la información proporcionada: solo se muestra la fila "Agentic terminal coding — Terminal Bench 2.1 (Terminus)" sin valores numéricos visibles. Por tanto:

No se han publicado resultados de benchmarks completos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 27.781 millones de parámetros en safetensors de precisión completa (55,6 GB de repo), se requiere aproximadamente 56 GB en BF16/FP16. En cuantización de 8 bits, ~28 GB; en 4 bits, ~14-16 GB.
- GPU recomendadas: A100 80 GB o H100 80 GB para BF16 sin offloading; para 8 bits, una RTX 4090 (24 GB) no basta sin cuantización agresiva; una RTX 4090 en 4 bits podría caber con margen ajustado.
- Cabe en GPU de consumo: solo con cuantización de 4 bits en GPUs de 24 GB (RTX 4090, RTX 3090) o superiores; en 8 bits requiere GPUs de 32-48 GB (A6000, L40S).
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang, TokenSpeed (según la model card).
- Latencia y throughput: no disponibles. La presencia de MTP sugiere mejoras de throughput mediante decodificación especulativa, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3.8-27B | 27B (denso) | 262k (ext. 1M) | Apache 2.0 | Visión-lenguaje nativo, MTP, thinking controlable |
| Qwen3.6-27B | 27B (denso) | No disponible | Apache 2.0 (presumible) | Generación anterior, referencia en la tabla de benchmarks |
| Qwen3.7-Plus | No disponible | No disponible | No disponible | Versión "Plus" de la familia, presumiblemente mayor capacidad |
| Muse Glimmer-30B | 30B | No disponible | No disponible | Alternativa de tamaño similar citada por el autor |

Los datos de rendimiento comparativo no están disponibles en la información proporcionada (tabla truncada).

## Limitaciones y advertencias

- El repositorio concreto analizado tiene 0 descargas y 0 likes; es un checkpoint derivado con nomenclatura críptica (`kmpoa-L17-51-gate-t25`) que sugiere un ajuste o intervención sobre capas concretas. No hay garantía de que reproduzca el comportamiento del modelo base Qwen3.8-27B.
- La model card del repositorio es una copia de la del modelo original; los benchmarks y capacidades descritos corresponden al modelo base, no verificados para esta variante.
- Riesgo de alucinación inherente a modelos de lenguaje de este tamaño; el modo thinking activado por defecto puede incrementar latencia y coste si no se controla con `reasoning_effort`.
- Idiomas soportados no declarados; el rendimiento en castellano no está verificado.
- Aunque la licencia es Apache 2.0 (permite uso comercial), conviene verificar la procedencia de los pesos y si el ajuste derivado respeta las condiciones del modelo original.
- Contexto extensible a 1M tokens: la extensión más allá de 262k puede degradar la calidad y aumentar el consumo de memoria de forma no lineal.
- No hay información sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cgarden0711/Qwen3.8-27B-kmpoa-L17-51-gate-t25
- Página del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen3.8-27b
