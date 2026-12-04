# mojealterego/Qwen3.8-27B

## Resumen

Qwen3.8-27B es un modelo de lenguaje causal con codificador de visión, publicado por el usuario mojealterego en Hugging Face bajo licencia Apache 2.0. Según la model card, se presenta como la generación más capaz de la familia Qwen, construida sobre la base arquitectónica de Qwen3.5 y orientada a tareas de programación, trabajo profesional, investigación y tareas agénticas de largo recorrido. El modelo es denso (no MoE), con 27 781 427 952 parámetros reales según los pesos en safetensors, y se distribuye en formato Transformers con un tamaño de repositorio de 55,6 GB.

La arquitectura combina atención lineal Gated DeltaNet con atención con compuertas (Gated Attention) en un diseño híbrido de 64 capas, con una dimensión oculta de 5120 y una ventana de contexto nativa de 262 144 tokens, extensible hasta 1 000 000. Incorpora además un codificador de visión que le permite procesar imágenes y vídeos, y un módulo de predicción multi-token (MTP) entrenado con varios pasos.

El modelo resulta relevante por su combinación de tamaño compacto (27B), contexto largo nativo y capacidades multimodales, lo que lo sitúa en la franja de modelos desplegables en infraestructura de una sola GPU de gama alta. No obstante, la información pública disponible es limitada: el repositorio tiene 31 descargas y 0 likes, y la model card está truncada, por lo que muchos datos técnicos no pueden verificarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido con atención lineal Gated DeltaNet y Gated Attention, más codificador de visión |
| Parametros totales | 27 781 427 952 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262 144 tokens nativos; extensible hasta 1 000 000 |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (Transformers) |

Otras especificaciones declaradas en la model card:

| Parametro | Valor |
|---|---|
| Dimension oculta | 5120 |
| Numero de capas | 64 |
| Layout oculto | 16 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)) |
| Token embedding | 248 320 (con padding) |
| Cabezas de atencion lineal (Gated DeltaNet) | 48 para V y 16 para QK |
| Dimension de cabeza (DeltaNet) | 128 |
| Cabezas de atencion (Gated Attention) | 24 para Q y 4 para KV |
| Dimension de cabeza (Gated Attention) | 256 |
| Dimension de RoPE | 64 |
| Dimension intermedia del FFN | 17 408 |
| Salida LM | 248 320 (con padding) |
| MTP | Entrenado con múltiples pasos |
| Tamano del repositorio | 55,6 GB |
| Libreria | transformers |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal híbrido que alterna bloques de atención lineal Gated DeltaNet con bloques de Gated Attention, en una proporción de tres a uno (tres capas DeltaNet por cada capa de atención con compuertas). La Gated DeltaNet emplea 48 cabezas lineales para V y 16 para QK con dimensión de cabeza 128, mientras que la Gated Attention usa 24 cabezas para Q y 4 para KV con dimensión de cabeza 256 y RoPE de dimensión 64. El FFN tiene dimensión intermedia de 17 408. El modelo incorpora un codificador de visión, lo que lo convierte en un modelo nativo de lenguaje y visión.

El entrenamiento consta de dos fases declaradas: preentrenamiento y postentrenamiento. La model card menciona que el módulo MTP (Multi-Token Prediction) se entrenó con múltiples pasos, lo que habilita decodificación especulativa. No se especifica el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detalla la innovación del control flexible de razonamiento más allá de su existencia.

## Capacidades

- Generación de texto y razonamiento general, con mejoras declaradas en programación, trabajo profesional e investigación.
- Comprensión nativa de imágenes y vídeos, incluyendo diagramas STEM, documentos y vídeos de hasta una hora de duración.
- Control flexible de razonamiento: el modo thinking está activado por defecto y puede desactivarse por petición; la profundidad de razonamiento se ajusta mediante `reasoning_effort`, y el contexto de razonamiento histórico se conserva mediante `preserve_thinking`.
- Ejecución agéntica: planificación autónoma y manejo de retroalimentación del entorno para completar tareas de extremo a extremo.
- Compatibilidad con harnesses y herramientas de desarrollo populares.
- Decodificación especulativa mediante MTP.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible, aunque la orientación agéntica y la mención de "herramientas integradas oficiales" en la versión alojada sugieren compatibilidad.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Automatización de tareas agénticas de largo recorrido: el modelo puede planificar y ejecutar cadenas de pasos con retroalimentación del entorno, adecuado para pipelines de automatización donde se requiere completar tareas de extremo a extremo sin supervisión constante.
- Análisis de documentos técnicos y diagramas STEM: gracias a su codificador de visión, puede interpretar figuras, esquemas y documentos escaneados junto con texto, útil en entornos de investigación e ingeniería.
- Procesamiento de vídeos de larga duración: con soporte para vídeos de hasta una hora, resulta adecuado para resumen y extracción de información de grabaciones, reuniones o material audiovisual.
- Asistencia en programación en producción: las mejoras declaradas en coding y la compatibilidad con harnesses permiten integrarlo en flujos de desarrollo, revisión de código y generación asistida.
- Razonamiento con contexto largo: su ventana nativa de 262 144 tokens (extensible a 1M) permite analizar repositorios completos, expedientes o documentación extensa en una sola pasada.
- Despliegue en infraestructura propia: al ser un modelo denso de 27B con licencia Apache 2.0, puede ejecutarse en servidores con una o pocas GPU de gama alta, sin dependencia de API externa.
- Investigación con control de razonamiento: la posibilidad de ajustar `reasoning_effort` y conservar el contexto de razonamiento permite experimentar con distintos niveles de profundidad cognitiva según la tarea.

## Benchmarks y rendimiento

La model card incluye una tabla de resultados comparativos, pero el contenido está truncado en la información proporcionada: solo se muestra la cabecera con las columnas Qwen3.8-27B, Qwen3.6-27B, Qwen3.7-Plus, Muse Glimmer-30B y Opus4.6 Max, y la primera fila (Agentic terminal coding, Terminal Bench 2.1 Terminus) sin valores numéricos visibles. No es posible presentar cifras verificables.

No se han publicado resultados de benchmarks completos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, un modelo denso de 27B en FP16 requiere aproximadamente 55 GB de pesos, lo que excede una GPU consumer de 24 GB; en cuantizaciones de 8 bits o 4 bits podría reducirse, pero no se confirman los formatos soportados.
- GPU recomendadas: no disponible. Por tamaño, cabría esperar A100 80GB, H100 o múltiples RTX 4090, pero no se confirma.
- Cabe en consumer GPU: no confirmado; probablemente no en FP16 en una sola GPU de 24 GB.
- Opciones de despliegue: la model card menciona compatibilidad con Hugging Face Transformers, vLLM, SGLang y TokenSpeed. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

La model card incluye una comparativa con Qwen3.6-27B, Qwen3.7-Plus, Muse Glimmer-30B y Opus4.6 Max, pero los datos numéricos están truncados. Se presenta la estructura disponible:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.8-27B | 27,8B (denso) | 262 144 nativos, hasta 1M | Apache 2.0 | Hugging Face |
| Qwen3.6-27B | No disponible | No disponible | No disponible | No disponible |
| Qwen3.7-Plus | No disponible | No disponible | No disponible | No disponible |
| Muse Glimmer-30B | ~30B | No disponible | No disponible | No disponible |
| Opus4.6 Max | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento comparativo verificables en la información proporcionada.

## Limitaciones y advertencias

- La model card está truncada en la información disponible, por lo que faltan datos clave sobre entrenamiento, benchmarks y cuantizaciones.
- El repositorio presenta muy baja adopción (31 descargas, 0 likes) y fue creado y actualizado el mismo día, lo que impide verificar su procedencia y calidad.
- No se especifican los idiomas soportados, lo que limita la evaluación de su rendimiento multilingüe.
- No se confirma explícitamente el soporte de tool calling ni de function calling.
- No se detallan los sesgos conocidos ni las tasas de alucinación.
- La licencia Apache 2.0 permite uso comercial, pero al no verificarse la autoría real del modelo, conviene extremar la diligencia en producción.
- El contexto extensible a 1M tokens podría degradar la calidad en los extremos de la ventana; no se documenta el comportamiento.
- La disponibilidad de la versión alojada en Qwen Cloud se anuncia como "coming soon", sin fecha confirmada.

## Enlaces

- Hugging Face: https://huggingface.co/mojealterego/Qwen3.8-27B
- Qwen Cloud (servicio alojado): https://www.qwencloud.com
- Qwen3.8-27B Overview en Qwen Cloud: https://www.qwencloud.com/models/qwen3.8-27b
