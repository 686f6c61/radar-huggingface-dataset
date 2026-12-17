# berturion/swift15-27b-iq3r-s-v4-mtp

## Resumen

Swift 1.5 Qwen3.8-27B IQ3R-S-V4 + MTP es una cuantización agresiva del modelo de razonamiento ukisai/Swift-1.5-Qwen3.8-27b, a su vez derivado de Qwen3.8-27B de Qwen. El autor, berturion, lo distribuye como un contenedor único `.rad` de 11,53 GiB (frente a los 51,7 GiB en bf16) para el motor de inferencia radiance, orientado a GPUs AMD RDNA4 con ROCm. El objetivo del modelo base es reducir el consumo de tokens de razonamiento: según la model card, un 58,5 % menos de tokens de "thinking" de media en GPQA-Diamond con solo un +0,35 % de caída de precisión.

La ficha combina varias técnicas de compresión: rotación Hadamard y GPTQ sobre el tronco con códigos trellis (unos 3,16 bits por peso), activaciones en int8 rotado (w8a8), un `lm_head` de anchura mixta (media de 4 bits) y embeddings en 2 bits con LUT trellis. Además conserva la torre de visión en bf16 (0,86 GiB) y aprovecha la cabeza MTP nativa del checkpoint como borrador especulativo de profundidad 3, con una tasa de aceptación medida de ~0,75 por posición. La longitud de contexto entrenada es de 262.144 tokens, servida a 128K por secuencia, y la licencia es swift-open-license-1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.8-27B, familia Qwen3.5 según el flag `--arch qwen35`), con torre de visión de 27 bloques y cabeza MTP nativa para decodificación especulativa |
| Parametros totales | 27B (modelo base); no se detalla el desglose exacto del contenedor cuantizado |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 262.144 tokens entrenados; servido a 128.000 por secuencia |
| Tipos de cuantizacion | Tronco IQ3R-S-V4 (~3,16 bits/peso, trellis 2^16 estados + Hadamard + GPTQ); atención w8a8 int8 rotado (fwht128); lm_head vhead mixto 3/4/5/6 bits (media 4,0); embeddings u2 con LUT trellis; cabeza draft en 2 bits GPTQ; torre de visión en bf16 |
| Idiomas soportados | no disponible |
| Licencia | swift-open-license-1.0 (etiquetada como `other`) |
| Formato de pesos | Contenedor `.rad` (motor radiance); el modelo base upstream se publica en safetensors bf16 |

## Arquitectura y entrenamiento

El modelo base es un transformer de 27B parámetros derivado de Qwen3.8-27B. La model card no detalla el número de tokens de entrenamiento ni la composición del dataset del modelo original; sí indica que Swift 1.5 es un derivado de "razonamiento eficiente" de Qwen3.8-27B, con una reducción del 58,5 % en tokens de pensamiento de media sobre GPQA-Diamond a cambio de un +0,35 % de precisión. No se menciona RLHF, DPO ni otros métodos de alineamiento en la información disponible.

La innovación técnica principal de este contenedor es la cuantización: cada capa lineal del tronco se rota con una Hadamard no normalizada y se ajusta con GPTQ en orden de actividad contra hessianos, codificando un trellis "tail-biting" por columna con anchuras mixtas por banda de capas. Las activaciones de atención (q, k, v, gate y o) se sirven en int8 rotado con escala bf16 por fila y por cada 128 de K. La decodificación especulativa usa la cabeza MTP nativa del checkpoint con profundidad 3 y ventana de borrador adaptativa (1 a 3), donde cada borrador es verificado por el modelo objetivo. La cabeza draft de 2 bits se ajustó con GPTQ contra una matriz Gram registrada del propio contenedor (1.554 documentos, ~3,0M tokens).

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento eficiente (etiquetas think), orientado a reducir tokens de razonamiento.
- Comprensión de imágenes: pipeline `image-text-to-text`, con partes `image_url` en mensajes de chat y torre de visión de 27 bloques en bf16.
- Tool calling / function calling mediante la API compatible con OpenAI del servidor radiance.
- Razonamiento multi-paso y flujos de agente con contexto largo (hasta 128K tokens por secuencia).
- Decodificación especulativa integrada con la cabeza MTP nativa (aceptación medida ~0,75 por posición en profundidad 3).
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Agentes de código de larga duración: con 128K tokens de contexto servidos y tres secuencias concurrentes, el modelo puede mantener sesiones de refactorización o depuración sobre repositorios grandes sin perder el hilo; la model card reporta un agente de código completado en un flujo de tres streams a 193,4 tok/s agregados.
- Asistentes de razonamiento con coste controlado: el modo de pensamiento eficiente reduce los tokens de razonamiento a menos de la mitad (4.968 frente a 10.988 en la prueba de la model card), lo que abarata tareas de análisis, resolución de problemas matemáticos y QA técnica en producción.
- Atención al cliente multimodal: al aceptar imágenes en los mensajes de chat, puede gestionar conversaciones multi-turno donde el usuario adjunta capturas o fotos de productos, con contexto largo para historiales extensos.
- Análisis de documentos con imágenes: extracción y razonamiento sobre capturas, diagramas o tablas fotografiadas combinando la torre de visión con el contexto de 128K.
- Despliegue en hardware AMD de gama profesional: el contenedor está pensado para una tarjeta RDNA4 de 32 GB (gfx1201) con `tp: 1`, lo que permite servir un modelo de 27B cuantizado en una sola GPU AMD con ROCm, con un pico medido de 20,88 GiB de 31,86 GiB.
- Generación de código en pipelines con tool calling: el servidor expone `/v1/chat/completions` con llamadas a herramientas, adecuado para integrarse en flujos de CI/CD o agentes que consultan APIs externas.
- Prototipado de inferencia especulativa: al incluir la cabeza MTP como borrador verificado, sirve como referencia para evaluar técnicas de decodificación especulativa en entornos ROCm.

## Benchmarks y rendimiento

La model card no publica una tabla de benchmarks estándar (MMLU, HumanEval, GSM8K) para este contenedor. Los datos medidos que sí se reportan son:

| Metrica | Valor |
|---|---|
| Tokens de razonamiento (4 prompts fijos, temp 0, max_tokens 16000) — Qwen3.8-27B base | 10.988 |
| Tokens de razonamiento — este contenedor (Swift 1.5) | 4.968 |
| Ratio de eficiencia | 2,21x |
| Reducción de tokens de pensamiento en GPQA-Diamond (upstream) | −58,5 % con +0,35 % de precisión |
| Aceptación de borradores (acumulada) | 0,60 global; 0,77 / 0,75 / 0,77 por posición |
| KL medio de la receta IQ3R-S-V4 sobre Qwen3.8-27B base (referencia upstream) | 0,0224 con 94,75 % de acuerdo top-1 |
| Rendimiento en Radeon AI PRO R9700 (3 secuencias, 128K, KV i8) | 193,4 tok/s agregados; ~106 tok/s en un solo stream; pico 20,88 GiB / 31,86 GiB |

La prueba de tokens de razonamiento es una muestra pequeña (n = 4) y, según el propio autor, solo verifica la dirección del efecto, no sustituye a la tabla del modelo upstream.

## Requisitos de hardware

- VRAM para pesos: 11,53 GiB en el contenedor `.rad` (frente a 51,7 GiB en bf16).
- VRAM total con caché KV: 13,5 GiB para 3 secuencias × 128K con KV en i8 (34,27 KiB por token, layout de atención híbrido 17/48/48); el pico medido en la prueba de tres streams fue de 20,88 GiB de 31,86 GiB. Con `max-model-len: 160000` caben 16,6 GiB, con 0,35 GiB de margen.
- GPU recomendada: una tarjeta AMD RDNA4 de 32 GB (`gfx1201`), como la Radeon AI PRO R9700, con `tp: 1`.
- Compatibilidad con GPUs consumer: la model card solo menciona RDNA4 de 32 GB; no se indica soporte en GPUs consumer de 16 GB ni en NVIDIA.
- Motor de despliegue: radiance 2.3.0 o superior, con API compatible con OpenAI; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato `.rad`.
- Throughput: ~106 tok/s en un solo stream y 193,4 tok/s agregados con tres secuencias concurrentes en una R9700.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Rendimiento destacado |
|---|---|---|---|---|---|
| berturion/swift15-27b-iq3r-s-v4-mtp | 27B | 128K servido (262K entrenado) | `.rad` / radiance (AMD ROCm) | swift-open-license-1.0 | 2,21x menos tokens de razonamiento; 193,4 tok/s agregados en R9700 |
| ukisai/Swift-1.5-Qwen3.8-27b | 27B | no disponible | safetensors bf16 | swift-open-license-1.0 | −58,5 % tokens de pensamiento en GPQA-Diamond con +0,35 % de precisión |
| Qwen/Qwen3.8-27B | 27B | no disponible | safetensors | no disponible | Base de referencia; 10.988 tokens de razonamiento en la prueba de 4 prompts |

La comparativa se limita a la familia del propio modelo, ya que la información disponible no incluye datos de modelos competidores de otros autores con los que contrastar parámetros, contexto y rendimiento.

## Limitaciones y advertencias

- La cuantización a ~3,16 bits/peso y la cabeza draft en 2 bits implican pérdida de calidad frente al bf16; el KL de 0,0224 y el 94,75 % de acuerdo top-1 son datos de la receta aplicada al modelo base, no mediciones directas de este contenedor frente a su propio bf16.
- La prueba de eficiencia de razonamiento tiene una muestra muy pequeña (n = 4, temperatura 0) y solo valida la dirección del efecto.
- El formato `.rad` requiere radiance 2.3.0 o superior y está orientado a GPUs AMD RDNA4 con ROCm; no es portable a otros motores de inferencia sin reconversión.
- La licencia swift-open-license-1.0 es de tipo `other`: deben revisarse sus términos antes de cualquier uso comercial.
- No se dispone de información sobre sesgos, idiomas soportados ni riesgos de alucinación específicos de este modelo.
- La tasa de aceptación de borradores (0,60 global) depende de la carga y del proceso; es un contador acumulado desde el arranque, no una garantía por consulta.
- La ventana servida (128K) es la mitad del contexto entrenado (262.144 tokens); superar el límite servido requiere configuración adicional y más VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berturion/swift15-27b-iq3r-s-v4-mtp
- Modelo base upstream: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27b
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
- Licencia swift-open-license-1.0: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27b/blob/main/LICENSE
- Motor de inferencia radiance: https://codeberg.org/StillDeadcode/radiance
