# kami-Rifer/Qwen3.8-27B

## Resumen

Qwen3.8-27B es un modelo de lenguaje causal con codificador de visión, publicado por el usuario kami-Rifer en Hugging Face bajo licencia Apache 2.0. Se presenta como la generación más capaz de la familia de modelos abiertos Qwen, construida sobre la base arquitectónica de Qwen3.5 y orientada a tareas de programación, trabajo profesional, investigación y flujos agénticos de largo horizonte. Con 27.781.427.952 parámetros reales (según los safetensors del repositorio) y un tamaño de repo de 55,6 GB, se posiciona como un modelo denso "compacto y desplegable" que integra comprensión nativa de imagen y vídeo.

La arquitectura combina capas de atención lineal Gated DeltaNet con capas de atención con compuerta (Gated Attention) en un layout híbrido de 64 capas, e incorpora Multi-Token Prediction (MTP) entrenado con múltiples pasos. El contexto nativo es de 262.144 tokens, extensible hasta 1.000.000. El modelo admite control flexible del modo de razonamiento (etiquetas think activadas por defecto, desactivables por petición, con ajuste de profundidad mediante `reasoning_effort` y retención de contexto de razonamiento histórico mediante `preserve_thinking`).

Es relevante ahora porque la model card lo sitúa como sucesor directo de las series Qwen3.5 y Qwen3.6, con mejoras en ejecución agéntica, planificación autónoma y manejo de retroalimentación del entorno, además de compatibilidad declarada con Transformers, vLLM, SGLang y TokenSpeed. No obstante, conviene señalar que el repositorio tiene 40 descargas y 0 likes, y que la model card incluye referencias a servicios y modelos (Qwen Cloud, Muse Glimmer-30B, Opus4.6 Max) que no se pueden verificar con la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido con codificador de visión; layout 16 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)) |
| Parámetros totales | 27.781.427.952 (27B) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativo; extensible hasta 1.000.000 |
| Tipos de cuantización | No disponible (la model card no detalla cuantizaciones publicadas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers) |

Otros datos técnicos: dimensión oculta 5120; embedding de tokens 248.320 (con padding); 64 capas; Gated DeltaNet con 48 cabezas de atención lineal para V y 16 para QK, dimensión de cabeza 128; Gated Attention con 24 cabezas para Q y 4 para KV, dimensión de cabeza 256 y dimensión de RoPE 64; FFN con dimensión intermedia 17.408; salida LM 248.320 (con padding); MTP entrenado con múltiples pasos.

## Arquitectura y entrenamiento

El modelo es un transformer causal con codificador de visión, entrenado en dos etapas (pre-entrenamiento y post-entrenamiento). Su rasgo arquitectónico más distintivo es la intercalación de bloques de atención lineal Gated DeltaNet con bloques de Gated Attention en una proporción de 3 a 1 dentro de cada uno de los 16 grupos de capas. La Gated DeltaNet emplea 48 cabezas lineales para V y 16 para QK con dimensión 128, mientras que la Gated Attention usa 24 cabezas para Q y 4 para KV con dimensión 256 y RoPE de 64 dimensiones. Esta combinación busca equilibrar eficiencia en contextos largos con capacidad expresiva de atención completa.

El modelo incorpora Multi-Token Prediction (MTP) entrenado con múltiples pasos, lo que puede acelerar la decodificación y mejorar la planificación. La model card menciona que el modelo ha pasado por post-entrenamiento, pero no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF, DPO u otras técnicas de alineación. Tampoco se especifican innovaciones adicionales como decodificación especulativa más allá del MTP. El control del razonamiento se gestiona mediante parámetros de petición (`reasoning_effort`, `preserve_thinking`), lo que sugiere un post-entrenamiento orientado a modos de pensamiento configurables.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento activado por defecto, desactivable por petición y con profundidad ajustable mediante `reasoning_effort`.
- Comprensión nativa de imagen y vídeo, incluyendo diagramas STEM, documentos y vídeos de hasta una hora de duración.
- Programación y tareas de terminal agénticas (la model card reporta resultados en Terminal Bench 2.1).
- Ejecución agéntica de largo horizonte: planificación autónoma, manejo de retroalimentación del entorno y finalización fiable de tareas de múltiples pasos.
- Retención de contexto de razonamiento histórico entre mensajes mediante `preserve_thinking`.
- Soporte declarado de harnesses y herramientas de desarrollo populares (sin detallar cuáles).
- Compatibilidad con Transformers, vLLM, SGLang y TokenSpeed.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no se detalla explícitamente en la model card, aunque la orientación agéntica y la mención de "herramientas integradas oficiales" en la versión alojada sugieren que existe soporte.

## Casos de uso

- Automatización de tareas de terminal y CI/CD: el modelo está evaluado en Terminal Bench 2.1 (Terminus) y declara mejoras en ejecución agéntica, por lo que puede integrarse en pipelines que requieran ejecutar comandos, interpretar salidas y corregir errores de forma iterativa.
- Análisis de documentos técnicos y diagramas STEM: gracias a su codificador de visión nativo, puede extraer información de figuras, esquemas y documentos escaneados, útil en investigación y educación técnica.
- Procesamiento de vídeo de larga duración: con soporte para vídeos de hasta una hora y contexto de 262.144 tokens, puede resumir o responder preguntas sobre grabaciones extensas, como reuniones o clases.
- Asistentes de programación en producción: su contexto largo y su capacidad de razonamiento configurable permiten mantener conversaciones multi-turno sobre bases de código amplias y generar parches con contexto suficiente.
- Agentes autónomos de investigación: la planificación autónoma y el manejo de retroalimentación del entorno lo hacen adecuado para tareas de búsqueda, síntesis y verificación de información en varios pasos.
- Atención al cliente con contexto extendido: la ventana de 262.144 tokens permite gestionar historiales de conversación muy largos y adjuntar documentación de referencia sin truncar.
- Análisis de imágenes en entornos profesionales: interpretación de capturas, gráficos y documentos visuales en flujos de trabajo de auditoría o soporte técnico.

## Benchmarks y rendimiento

La model card incluye una tabla de resultados de texto con comparaciones frente a Qwen3.6-27B, Qwen3.7-Plus, Muse Glimmer-30B y Opus4.6 Max. La información proporcionada solo muestra la fila de "Agentic terminal coding" (Terminal Bench 2.1, Terminus) y el resto de la tabla aparece truncado, por lo que no se pueden presentar cifras completas ni verificables.

| Benchmark | Qwen3.8-27B | Qwen3.6-27B | Qwen3.7-Plus | Muse Glimmer-30B | Opus4.6 Max |
|---|---|---|---|---|---|
| Terminal Bench 2.1 (Terminus) | No disponible (dato truncado) | No disponible | No disponible | No disponible | No disponible |

No se han publicado resultados de benchmarks completos en la información disponible. No se inventan cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, un modelo denso de 27B en safetensors ocupa aproximadamente 55,6 GB en precisión de 16 bits, por lo que requiere al menos esa cantidad de VRAM para carga completa sin cuantizar; las cuantizaciones reducirían el requisito, pero no se detallan.
- GPU recomendadas: no disponibles. Por tamaño, cabría esperar A100 80 GB, H100 80 GB o múltiples GPU de 24-48 GB, pero la model card no lo especifica.
- ¿Cabe en GPU de consumo? No confirmado. Un modelo de 27B en 16 bits no cabe en una RTX 4090 de 24 GB sin cuantización; con cuantizaciones de 4 bits podría aproximarse, pero no hay datos oficiales.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed (según la model card). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B | 27B (denso) | 262.144 nativo, hasta 1.000.000 | Apache 2.0 | Hugging Face (kami-Rifer) | Visión nativa, MTP, modo de pensamiento configurable |
| Qwen3.6-27B | No disponible | No disponible | No disponible | No disponible | Mencionado como predecesor en la model card |
| Qwen3.7-Plus | No disponible | No disponible | No disponible | No disponible | Mencionado como comparador en la model card |
| Muse Glimmer-30B | 30B (según nombre) | No disponible | No disponible | No disponible | Mencionado como comparador; sin datos verificables |
| Opus4.6 Max | No disponible | No disponible | No disponible | No disponible | Mencionado como comparador; sin datos verificables |

No se dispone de datos suficientes para una comparativa rigurosa de rendimiento, ya que la tabla de benchmarks está truncada y los modelos de comparación no tienen especificaciones detalladas en la información proporcionada.

## Limitaciones y advertencias

- La model card no detalla sesgos conocidos, composición del dataset ni técnicas de alineación, lo que dificulta evaluar riesgos de sesgo.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan mitigaciones específicas.
- Idiomas soportados no disponibles; no se puede confirmar el rendimiento multilingüe.
- Aunque la licencia es Apache 2.0 (permite uso comercial), conviene verificar que los pesos y la procedencia del modelo sean legítimos, dado que el autor es un usuario individual (kami-Rifer) y no el equipo oficial de Qwen. La model card menciona Qwen Cloud y una versión alojada "coming soon", lo que sugiere que este repositorio podría ser una reproducción no oficial.
- El repositorio tiene solo 40 descargas y 0 likes, lo que indica baja validación comunitaria.
- La tabla de benchmarks está truncada en la información disponible; no se pueden verificar los resultados declarados.
- El contexto extensible a 1.000.000 tokens se menciona para la versión alojada en Qwen Cloud, no necesariamente para estos pesos.
- No se detallan cuantizaciones oficiales ni requisitos de hardware, lo que complica el despliegue en producción.
- La fecha de creación (2026-11-29) es futura respecto a la mayoría de referencias conocidas; conviene tratar los metadatos con cautela.

## Enlaces

- Hugging Face: https://huggingface.co/kami-Rifer/Qwen3.8-27B
- Qwen Cloud (modelo alojado): https://www.qwencloud.com/models/qwen3.8-27b
- Qwen Cloud (servicio): https://www.qwencloud.com
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
