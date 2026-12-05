# mobilint/Qwen2.5-0.5B-Instruct-aries-rb

## Resumen

Qwen2.5-0.5B-Instruct-aries-rb es una compilación del modelo Qwen2.5-0.5B-Instruct de Alibaba Qwen, empaquetada por Mobilint para su despliegue sobre aceleradores NPU propios. No se trata de un modelo entrenado desde cero, sino de una conversión del checkpoint original (relación `quantized` respecto a `Qwen/Qwen2.5-0.5B-Instruct`) optimizada para el stack de aceleración de Mobilint, identificado en las etiquetas como `aries-rb`.

El modelo hereda la arquitectura transformer decoder-only del Qwen2.5-0.5B-Instruct original, con aproximadamente 136 millones de parámetros reales en los pesos safetensors publicados (el nombre comercial "0.5B" hace referencia a la familia, no al recuento exacto de parámetros del checkpoint). Está orientado a generación de texto conversacional y su relevancia radica en que permite ejecutar un modelo instruct ligero sobre hardware NPU específico, algo poco habitual en el ecosistema open source, dominado por CUDA y CPU.

La ficha debe leerse con cautela: la model card es mínima y solo indica que el modelo está compilado y optimizado para hardware NPU de Mobilint, sin detallar el proceso de cuantización, los formatos de pesos resultantes ni los benchmarks. Cualquier dato no confirmado se marca como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-0.5B-Instruct), con código custom (`mobilint-qwen2`, `custom_code`) para el stack NPU de Mobilint |
| Parametros totales | 136.134.656 (según safetensors del repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el Qwen2.5-0.5B-Instruct base soporta 32.768 tokens, pero la compilación puede reducirlo) |
| Tipos de cuantizacion | No disponible (el tag `base_model:quantized` confirma que hay cuantización, pero no se especifica el esquema) |
| Idiomas soportados | Inglés (`en`) según la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repo de 5,5 GB, con `custom_code` y `trust_remote_code` probablemente necesario) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen2.5-0.5B-Instruct: un transformer decoder-only con atención causal estándar, normalización RMSNorm, activación SwiGLU y embeddings de tokens compartidos con la cabeza de salida. El entrenamiento original (fase instruct) lo realizó el equipo de Qwen con datos multilingües y ajuste por instrucciones, pero esta ficha no cubre ese proceso: Mobilint solo publica el artefacto compilado.

La innovación de esta versión es el pipeline de compilación para NPU. El repositorio incluye código personalizado (`custom_code`) y la etiqueta `aries-rb`, que apunta a una arquitectura de acelerador concreta de Mobilint. No se documentan en la model card el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO en la fase original; esos datos pertenecen a la model card de Qwen y no se reproducen aquí. Tampoco se detalla el método de cuantización aplicado ni el nivel de precisión resultante (INT8, INT4 u otro).

## Capacidades

- Generación de texto conversacional multi-turno, heredada del ajuste instruct de Qwen2.5.
- Razonamiento básico y respuesta a instrucciones en inglés.
- Generación de código y resolución de problemas matemáticos sencillos, limitada por el tamaño del modelo (136 M de parámetros).
- Soporte de tool calling y function calling: no confirmado en esta compilación; el modelo base Qwen2.5-Instruct lo soporta, pero la compilación NPU puede no exponerlo.
- Capacidades de agente y razonamiento multi-paso: muy limitadas por el tamaño; no se documentan.
- Multilingüismo: solo inglés declarado en la model card, aunque el modelo base es multilingüe.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Despliegue en dispositivos edge con NPU de Mobilint: el modelo está compilado específicamente para ese hardware, por lo que su uso principal es ejecutar un asistente conversacional ligero en equipos con acelerador Aries-RB, sin depender de GPU.
- Asistente de atención al cliente en inglés con respuestas cortas: adecuado para consultas FAQ y clasificación de intenciones, donde 136 M de parámetros bastan y la latencia en NPU es baja.
- Generación de texto en aplicaciones embebidas: resúmenes breves, reescritura de frases y plantillas de correo en inglés dentro de productos con recursos limitados.
- Prototipado de pipelines de generación de texto sobre el stack de Mobilint: útil para validar la integración del SDK y comparar latencia frente a CPU antes de migrar a modelos mayores.
- Filtrado y etiquetado de contenido en inglés: clasificación de textos cortos y generación de metadatos donde no se requiere razonamiento profundo.
- Educación y demos interactivas: chatbots de bajo coste para entornos de aprendizaje o ferias, donde el modelo cabe en un dispositivo compacto y la licencia Apache 2.0 permite redistribución.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card de Mobilint no incluye métricas de MMLU, HumanEval, GSM8K ni latencias medidas; tampoco se aportan comparativas con el checkpoint original de Qwen.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo está pensado para NPU, no para GPU. Como referencia, un checkpoint de 136 M de parámetros en FP16 ocupa unos 270 MB, pero el repo pesa 5,5 GB, lo que sugiere artefactos adicionales de compilación.
- GPU recomendadas: no aplica; el modelo requiere el stack de aceleración de Mobilint y probablemente no se ejecuta en CUDA sin conversión previa.
- ¿Cabe en GPU consumer? El tamaño de parámetros sí cabría en cualquier GPU con más de 1 GB de VRAM, pero el código `custom_code` y la compilación NPU impiden confirmar compatibilidad.
- Opciones de despliegue: stack de Mobilint (NPU Aries-RB) con `transformers` y `trust_remote_code`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Mobilint Qwen2.5-0.5B-Instruct-aries-rb | 136 M | No disponible | Apache 2.0 | Hugging Face, requiere NPU Mobilint |
| Qwen/Qwen2.5-0.5B-Instruct | ~494 M (nominal 0.5B) | 32.768 tokens | Apache 2.0 | Hugging Face, GPU/CPU estándar |
| Qwen/Qwen2.5-1.5B-Instruct | ~1.500 M | 32.768 tokens | Apache 2.0 | Hugging Face, GPU/CPU estándar |
| SmolLM2-135M-Instruct | 135 M | 8.192 tokens | Apache 2.0 | Hugging Face, GPU/CPU estándar |

La comparación directa con el checkpoint original de Qwen es problemática: el número de parámetros del repo de Mobilint (136 M) no coincide con el nominal de la familia Qwen2.5-0.5B, lo que sugiere que la compilación ha podido eliminar pesos, cuantizar agresivamente o reorganizar el grafo. Sin benchmarks publicados no es posible afirmar equivalencia funcional con el original.

## Limitaciones y advertencias

- La model card es extremadamente escasa: no documenta el proceso de cuantización, el contexto efectivo ni las métricas de calidad, lo que dificulta evaluar la degradación respecto al modelo base.
- El modelo está compilado para hardware NPU de Mobilint; fuera de ese stack su ejecución no está garantizada y probablemente requiera conversión manual.
- Solo se declara inglés; el rendimiento en castellano u otros idiomas no está verificado y puede ser deficiente.
- Riesgo de alucinación alto por el tamaño reducido (136 M de parámetros): no es adecuado para tareas factuales críticas sin verificación.
- Capacidad de razonamiento multi-paso y tool calling no confirmada en esta compilación, aunque el modelo base los soporte.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los términos del SDK de Mobilint si se despliega en su hardware.
- El repositorio pesa 5,5 GB para un modelo de 136 M de parámetros; verificar qué artefactos adicionales incluye antes de descargarlo en entornos con almacenamiento limitado.
- Fecha de actualización del repo (2026-12-05) posterior a la de creación (2025-12-09), sin changelog público que explique los cambios.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/Qwen2.5-0.5B-Instruct-aries-rb
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct/blob/main/LICENSE
- Web de Mobilint: https://mobilint.com
- Repositorio de marca de Mobilint en GitHub: https://github.com/mobilint/.github
