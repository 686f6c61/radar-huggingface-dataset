# calmresearch-ai/Qwen3.8-27B

## Resumen

Qwen3.8-27B es un modelo de lenguaje causal con codificador de visión desarrollado por el equipo Qwen (Alibaba). Se presenta como la generación más capaz de la familia de modelos abiertos Qwen hasta la fecha, construida sobre la base arquitectónica de Qwen3.5. El modelo está diseñado para tareas de codificación, trabajo profesional, investigación y tareas agénticas de largo horizonte, con un enfoque en la fiabilidad de la ejecución autónoma de tareas de múltiples pasos.

Con 27.781.427.952 parámetros (aproximadamente 27B), es un modelo denso (no MoE) que combina atención lineal Gated DeltaNet con atención con compuertas (Gated Attention) en un diseño híbrido de 64 capas. Incorpora un codificador de visión nativo que le permite comprender imágenes y vídeos, desde diagramas STEM y documentos hasta vídeos de una hora de duración. Soporta una longitud de contexto nativa de 262.144 tokens, extensible hasta 1.000.000.

El modelo incluye control flexible de razonamiento: el modo thinking está activado por defecto y puede desactivarse por petición, con profundidad de razonamiento ajustable mediante `reasoning_effort` y retención de contexto de razonamiento histórico mediante `preserve_thinking`. Está publicado bajo licencia Apache 2.0 y es compatible con Transformers, vLLM, SGLang y TokenSpeed.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Causal Language Model con Vision Encoder; híbrido Gated DeltaNet + Gated Attention |
| Parámetros totales | 27.781.427.952 (27B) |
| Parámetros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.000.000 |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de transformer causal con codificador de visión, con un layout híbrido de 64 capas organizadas como 16 bloques de la forma 3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN). La Gated DeltaNet utiliza 48 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. La Gated Attention utiliza 24 cabezas para Q y 4 para KV, con dimensión de cabeza 256 y dimensión de Rotary Position Embedding de 64. La dimensión oculta es 5120, la dimensión intermedia del FFN es 17.408 y el embedding de tokens (con padding) es de 248.320. Incluye Multi-Token Prediction (MTP) entrenado con múltiples pasos.

El modelo ha pasado por fases de pre-entrenamiento y post-entrenamiento. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas específicas de RLHF o DPO. Las innovaciones técnicas destacables incluyen el diseño híbrido de atención lineal y con compuertas, el soporte nativo de visión y vídeo, el control flexible de thinking y el MTP para decodificación multi-token.

## Capacidades

- Generación de texto y razonamiento con modo thinking activable y desactivable por petición.
- Codificación y tareas de terminal agénticas (Terminal Bench 2.1).
- Trabajo profesional e investigación.
- Tareas agénticas de largo horizonte con planificación autónoma y manejo de retroalimentación del entorno.
- Comprensión nativa de imágenes y vídeos, incluyendo diagramas STEM, documentos y vídeos de hasta una hora.
- Control de profundidad de razonamiento mediante `reasoning_effort`.
- Retención de contexto de razonamiento histórico mediante `preserve_thinking`.
- Compatibilidad con harnesses y herramientas de desarrollo populares.
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Codificación agéntica en terminal: el modelo puede ejecutar tareas de codificación de múltiples pasos en entornos de terminal, planificando y reaccionando a la retroalimentación del entorno, adecuado por su entrenamiento específico en Terminal Bench 2.1 y su capacidad de agencia autónoma.
- Análisis de documentos técnicos con visión: interpretación de diagramas STEM, planos y documentos escaneados gracias a su codificador de visión nativo, útil en ingeniería y investigación.
- Procesamiento de vídeos de larga duración: comprensión de vídeos de hasta una hora de duración para resumen, extracción de información o control de calidad, aprovechando la ventana de contexto de 262.144 tokens.
- Asistentes de investigación: tareas de investigación de largo horizonte que requieren planificación autónoma y manejo de fuentes múltiples, con modo thinking para razonamiento profundo.
- Automatización de flujos de trabajo profesionales: integración en harnesses y herramientas de desarrollo existentes para tareas de oficina y productividad.
- Razonamiento con control de coste: desactivación del modo thinking por petición para reducir latencia en tareas simples, o ajuste de `reasoning_effort` para equilibrar profundidad y coste.
- Despliegue en producción con vLLM/SGLang: inferencia de alto rendimiento gracias a la compatibilidad con estos motores y al MTP para decodificación multi-token.

## Benchmarks y rendimiento

La model card incluye una tabla de benchmarks de rendimiento en texto con comparativas frente a Qwen3.6-27B, Qwen3.7-Plus, Muse Glimmer-30B y Opus4.6 Max. Sin embargo, los valores numéricos de la tabla no están disponibles en la información proporcionada (la tabla aparece truncada). No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, un modelo denso de 27B en FP16 requiere aproximadamente 55,6 GB de pesos (tamaño del repo), por lo que la inferencia en precisión completa necesita al menos 60-70 GB de VRAM considerando caché KV y activaciones.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, cabría esperar A100 80GB, H100 80GB o configuraciones multi-GPU para precisión completa.
- ¿Cabe en GPU de consumo? No disponible en la información proporcionada. Con cuantización a 4 bits podría caber en GPUs de 24 GB, pero no se confirma en la model card.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang, TokenSpeed. También se ofrece servicio gestionado mediante Qwen Cloud (próximamente).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.8-27B | 27B (denso) | 262.144 nativos; hasta 1.000.000 | Apache 2.0 | Hugging Face; Qwen Cloud (próximamente) |
| Qwen3.6-27B | no disponible | no disponible | no disponible | no disponible |
| Qwen3.7-Plus | no disponible | no disponible | no disponible | no disponible |
| Muse Glimmer-30B | ~30B | no disponible | no disponible | no disponible |
| Opus4.6 Max | no disponible | no disponible | no disponible | no disponible |

Los datos de rendimiento comparativo no están disponibles en la información proporcionada (tabla de benchmarks truncada).

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información disponible; como todo modelo generativo, existe riesgo inherente.
- Limitaciones de contexto o idioma: la longitud de contexto nativa es de 262.144 tokens; la extensión a 1.000.000 requiere configuración adicional. Los idiomas soportados no están especificados.
- Restricciones de licencia: licencia Apache 2.0, que permite uso comercial con atribución y sin restricciones copyleft significativas; no obstante, conviene revisar los términos completos.
- Caveats para producción: el modelo está recién publicado (creado el 2026-11-30) con solo 25 descargas y 0 likes, lo que indica escasa validación comunitaria. La tabla de benchmarks está truncada en la información disponible, impidiendo verificar el rendimiento real. El servicio Qwen Cloud está "coming soon", por lo que no hay versión gestionada disponible aún.

## Enlaces

- Hugging Face: https://huggingface.co/calmresearch-ai/Qwen3.8-27B
- Qwen Cloud (overview): https://www.qwencloud.com/models/qwen3.8-27b
- Qwen Cloud: https://www.qwencloud.com
