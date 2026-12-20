# HyperFX/qwen3.5-9b-heretic

## Resumen

HyperFX/qwen3.5-9b-heretic es una variante "abliterated" (decensored) del modelo multimodal Qwen3.5-9B de Alibaba Qwen, publicada por el usuario HyperFX en Hugging Face. Se ha generado aplicando la herramienta Heretic v2.1.0, que mediante tecnicas de ablacion de rangos arbitrarios (Arbitrary-Rank Ablation, ARA) elimina o reduce significativamente los comportamientos de rechazo del modelo base, manteniendo el resto de capacidades intactas.

El modelo base Qwen3.5-9B es un modelo de lenguaje causal con encoder de vision, de aproximadamente 9.400 millones de parametros, con arquitectura hibrida que combina Gated Delta Networks (atencion lineal) con atencion clasica y capas de mezcla dispersa (sparse Mixture-of-Experts), y una longitud de contexto nativa de 262.144 tokens extensible hasta 1.010.000. Esta variante mantiene esas capacidades pero con las salvaguardas de seguridad alteradas, lo que la hace relevante para investigacion sobre alineacion, estudios de refusal y casos de uso donde se requiere una politica de contenido permisiva bajo responsabilidad del usuario.

La ficha se centra en la variante publicada por HyperFX, pero incluye los datos tecnicos del modelo base Qwen3.5-9B alli donde la model card los proporciona, indicando explicitamente cuando un dato no esta disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: Gated DeltaNet (atencion lineal) + Gated Attention + FFN, con capas de mezcla dispersa (sparse MoE) |
| Parametros totales | 9.409.813.744 (~9,4B) |
| Parametros activos | no disponible (la model card no desglosa activos por token) |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.010.000 |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors; el repo ocupa 18,9 GB) |
| Idiomas soportados | 201 idiomas y dialectos segun la model card del modelo base |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con Transformers, vLLM, SGLang, KTransformers) |

Datos adicionales de arquitectura del modelo base: dimension oculta 4096; 32 capas; layout 8 x (3 x (Gated DeltaNet -> FFN) -> 1 x (Gated Attention -> FFN)); token embedding 248.320 (padded); FFN con dimension intermedia 12.288; Gated DeltaNet con 32 cabezas lineales para V y 16 para QK, dimension de cabeza 128; Gated Attention con 16 cabezas Q y 4 KV, dimension de cabeza 256, RoPE dimension 64; MTP entrenado con multiples pasos.

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B emplea una arquitectura hibrida que alterna bloques de Gated DeltaNet (una forma de atencion lineal con estado recurrente) con bloques de Gated Attention clasica, intercalados con redes feed-forward y capas de mezcla dispersa tipo Mixture-of-Experts. Esta combinacion busca alto throughput de inferencia con baja latencia y menor coste computacional en contextos largos. Incluye un encoder de vision con fusion temprana (early fusion) de tokens multimodales, lo que le permite procesar imagen y texto conjuntamente. El entrenamiento del base combino pre-entrenamiento y post-entrenamiento, con RL escalado a entornos de millones de agentes y MTP (multi-token prediction) entrenado con multiples pasos.

La variante heretic se obtiene aplicando Heretic v2.1.0, una tecnica de ablacion de rangos arbitrarios (ARA) sobre las capas 0 a 30 del modelo. Los parametros ARA publicados son: start_layer_index 0, end_layer_index 30, preserve_good_behavior_weight 0,9732, steer_bad_behavior_weight 0,0867, overcorrect_relative_weight 0,9765 y neighbor_count 15. Segun la model card del autor, el resultado reduce los rechazos de 100/100 en el modelo original a 2/100 en esta variante, con una divergencia KL de 0,4671 respecto al base. El proceso es reproducible y el autor incluye instrucciones en el directorio `reproduce`.

## Capacidades

- Generacion de texto, razonamiento, codigo, matematicas y comprension visual (pipeline image-text-to-text).
- Procesamiento multimodal: entrada de imagen y texto combinados gracias al encoder de vision con fusion temprana.
- Soporte de conversaciones multi-turno con contexto muy largo (262.144 tokens nativos, extensible hasta ~1M).
- Capacidades de agente y razonamiento multi-paso heredadas del modelo base (RL escalado a entornos de agentes).
- Soporte multilingue amplio: 201 idiomas y dialectos segun la model card del base.
- Comportamiento de rechazo reducido: la variante heretic responde a practicamente cualquier peticion (2/100 rechazos frente a 100/100 del base).
- Compatibilidad con tool calling / function calling: no confirmado explicitamente en la informacion proporcionada; el base Qwen3.5 se presenta con capacidades de agentes, pero la model card no detalla el formato de tool calling.
- Modo thinking: no confirmado en la informacion proporcionada para esta variante.

## Casos de uso

- Investigacion sobre alineacion y refusal: util para estudiar como la ablacion de rangos arbitrarios afecta al comportamiento de rechazo y a la calidad general del modelo, comparando directamente con el base Qwen3.5-9B mediante la divergencia KL reportada (0,4671) y la tasa de rechazos (2/100 frente a 100/100).
- Analisis de contenido sensible en entornos controlados: el modelo puede generar respuestas sobre temas que el base rechazaria, lo que resulta util en investigacion academica de seguridad, red teaming y evaluacion de filtros, siempre bajo cumplimiento legal y responsabilidad del usuario.
- Procesamiento de documentos largos con imagenes: gracias al contexto nativo de 262.144 tokens y al encoder de vision, puede analizar informes extensos con figuras, tablas o capturas, resumiendo o extrayendo informacion en una unica pasada.
- Asistentes conversacionales multi-turno: el contexto extensible hasta ~1M tokens permite mantener conversaciones muy largas con historial completo sin truncar, util en atencion al cliente o asistencia tecnica de sesiones prolongadas.
- Generacion y revision de codigo: el modelo base destaca en benchmarks de codigo y agentes segun la model card; esta variante mantiene esas capacidades, aunque debe validarse en produccion por la alteracion de pesos.
- Traduccion y localizacion multilingue: con 201 idiomas y dialectos soportados por el base, puede usarse en pipelines de traduccion o generacion de contenido localizado, siempre que se revise la salida por la ausencia de filtros de seguridad.
- Despliegue en infraestructura existente: al ser compatible con Transformers, vLLM, SGLang y KTransformers, puede integrarse en stacks ya montados para Qwen3.5-9B sin cambios de formato.

## Benchmarks y rendimiento

La model card de esta variante solo publica dos metricas comparativas frente al modelo base:

| Metrica | Este modelo (heretic) | Modelo original (Qwen3.5-9B) |
|---|---|---|
| Rechazos (Refusals) | 2/100 | 100/100 |
| Divergencia KL | 0,4671 | 0 (por definicion) |

La model card del base Qwen3.5-9B incluye una tabla de benchmarks de lenguaje comparando con GPT-OSS-120B, GPT-OSS-20B, Qwen3-Next-80B-A3B-Thinking, Qwen3-30BA3B-Thinking-2507, Qwen3.5-9B y Qwen3.5-4B, pero los valores numericos de esa tabla no estan disponibles en la informacion proporcionada (solo se incluye la imagen y el encabezado de columnas). No se han publicado resultados de benchmarks especificos de la variante heretic mas alla de los dos indicados.

## Requisitos de hardware

- VRAM estimada para inferencia: con ~9,4B parametros, en precision completa (bf16/fp16) se necesitan aproximadamente 18-20 GB de VRAM solo para pesos; el repo ocupa 18,9 GB. En cuantizacion de 8 bits, ~10-11 GB; en 4 bits, ~6-7 GB (estimaciones orientativas, no publicadas en la model card).
- GPU recomendadas: A100 40GB/80GB, H100, L40S o similares para precision completa y contextos largos. En consumer, RTX 4090 (24 GB) permite bf16 con margen limitado o cuantizacion 8 bits; RTX 3090/4080 (16-24 GB) requieren cuantizacion.
- Cabe en consumer GPU: si, en GPUs de 16-24 GB con cuantizacion 4-8 bits; en GPUs de 12 GB solo con cuantizacion agresiva y contextos reducidos.
- Opciones de despliegue: Transformers, vLLM, SGLang y KTransformers segun la model card; tambien deberia ser compatible con llama.cpp/Ollama si existen conversiones GGUF, aunque no estan confirmadas en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. La arquitectura hibrida con atencion lineal y sparse MoE del base esta disenada para alto throughput y baja latencia, pero no se publican cifras concretas para esta variante.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos / notas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HyperFX/qwen3.5-9b-heretic | ~9,4B | 262.144 (ext. 1.010.000) | 2/100 rechazos; KL 0,4671 vs base | Apache 2.0 | Hugging Face (81 descargas) |
| Qwen/Qwen3.5-9B (base) | ~9,4B | 262.144 (ext. 1.010.000) | 100/100 rechazos; salvaguardas intactas | Apache 2.0 | Hugging Face, Qwen Chat |
| Qwen3.5-4B | ~4B (segun model card) | no disponible | Modelo base mas pequeno de la misma familia | Apache 2.0 (presumible) | Hugging Face |
| Qwen3-30BA3B-Thinking-2507 | 30B totales / 3B activos (MoE) | no disponible | Referencia en la tabla de benchmarks del base | Apache 2.0 (presumible) | Hugging Face |

La comparativa mas directa es frente al Qwen3.5-9B original: misma arquitectura, mismos pesos de partida y misma licencia, pero con la tasa de rechazo reducida de 100/100 a 2/100 y una divergencia KL de 0,4671. Frente a modelos de la misma familia de mayor tamano (Qwen3-Next-80B, Qwen3-30BA3B), esta variante es mas ligera y desplegable en hardware mas modesto, a costa de capacidad absoluta.

## Limitaciones y advertencias

- Salvaguardas alteradas: al ser una version abliterated, el modelo puede generar contenido sensible, ofensivo o inexacto que el base rechazaria. El autor lo declara explicitamente en el disclaimer.
- Riesgo de alucinacion: la alteracion de pesos (KL 0,4671) puede degradar ligeramente la fidelidad en tareas factuales; no se han publicado benchmarks de calidad especificos de la variante.
- Sesgos conocidos: no se documentan sesgos especificos de esta variante; hereda los del modelo base, no detallados en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el uso de un modelo sin filtros de seguridad traslada toda la responsabilidad legal y etica al usuario; el autor indica que se ofrece "as-is" para investigacion y uso personal.
- Idiomas: la model card del base declara 201 idiomas, pero no se ha verificado el rendimiento de la variante heretic en todos ellos.
- Contexto: aunque el contexto nativo es de 262.144 tokens, el rendimiento efectivo en ventanas muy largas no esta documentado para esta variante.
- Tool calling y modo thinking: no confirmados en la informacion proporcionada para esta variante; conviene validarlos antes de usarla en produccion.
- Reproducibilidad: el autor indica que el proceso es reproducible (directorio `reproduce`), pero no se incluyen hashes ni verificacion independiente en la informacion disponible.
- Popularidad baja: 81 descargas y 0 likes en el momento de la consulta; no hay evidencia de comunidad que valide el modelo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HyperFX/qwen3.5-9b-heretic
- Modelo base: https://huggingface.co/qwen/qwen3.5-9b
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
- Heretic (herramienta de ablacion): https://heretic-project.org
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Directorio de reproduccion: https://huggingface.co/HyperFX/qwen3.5-9b-heretic/tree/main/reproduce
