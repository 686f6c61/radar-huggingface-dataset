# jsantillana/Qwen3.6-35B-A3B-abliterated

## Resumen

Qwen3.6-35B-A3B-abliterated es una variante modificada del modelo Qwen3.6-35B-A3B, desarrollado originalmente por el equipo Qwen de Alibaba. La modificación, publicada por el usuario jsantillana, aplica una técnica de "abliteration" cuyo objetivo declarado es reducir la tasa de rechazos del modelo base ante peticiones que este declinaría. El modelo base es un transformer causal con codificador de visión, de arquitectura MoE con 35.000 millones de parámetros totales y 3.000 millones activos por token, y una ventana de contexto nativa de 262.144 tokens extensible hasta aproximadamente 1.010.000.

La relevancia de esta ficha es doble. Por un lado, documenta las características técnicas del modelo base Qwen3.6-35B-A3B, orientado a codificación agéntica y razonamiento a nivel de repositorio. Por otro, recoge una advertencia crítica publicada por el propio autor: el 11 de noviembre de 2026 el repositorio fue marcado como "corrected / retired" tras descubrir que la mejora reportada en reducción de rechazos era un artefacto de evaluación, no un efecto real del modelo.

Según esa corrección, bajo un protocolo de evaluación honesto (presupuesto de generación de 1024 tokens, adjudicación solo sobre el payload, marcadores de cadena estrictos y N=1058 pares de prompts reservados), el modelo no muestra reducción de rechazos frente al base, e incluso presenta una regresión colateral en prompts de seguridad defensiva. El autor recomienda explícitamente no usar este modelo y lo califica como artefacto de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con codificador de vision; mezcla de expertos (MoE) con capas hibridas Gated DeltaNet y Gated Attention |
| Parametros totales | 35.951.822.704 (aproximadamente 35,95 mil millones) |
| Parametros activos | 3 mil millones (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.010.000 tokens |
| Tipos de cuantizacion | no disponible (el repositorio solo publica pesos safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con Transformers, vLLM, SGLang, KTransformers) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura híbrida de 40 capas con un patrón de disposición repetido 10 veces: tres bloques de Gated DeltaNet (atención lineal) seguidos de un bloque de Gated Attention (atención completa), cada uno acompañado de su capa MoE. La dimensión oculta es de 2048, con embedding y salida de 248.320 tokens (con padding). Gated DeltaNet usa 32 cabezas lineales para V y 16 para QK con dimensión de cabeza 128; Gated Attention usa 16 cabezas para Q y 2 para KV con dimensión de cabeza 256 y dimensión RoPE de 64. La capa MoE cuenta con 256 expertos, de los cuales se activan 8 enrutados más 1 compartido, con dimensión intermedia de experto de 512.

El entrenamiento del modelo base incluye fases de preentrenamiento y postentrenamiento, e incorpora MTP (multi-token prediction) entrenado con múltiples pasos. El modelo base se presenta como compatible con decodificación especulativa mediante MTP. La model card del modelo base destaca dos innovaciones orientadas a uso práctico: mejoras en codificación agéntica (flujos de frontend y razonamiento a nivel de repositorio) y "thinking preservation", una opción para retener el contexto de razonamiento de mensajes históricos y reducir la sobrecarga en desarrollo iterativo. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO.

La modificación abliterated no documenta su procedimiento técnico en la información disponible más allá de la caracterización del autor como artefacto de medición.

## Capacidades

- Generación de texto y razonamiento general, con modo de pensamiento (etiquetas think) según la model card del base.
- Codificación agéntica: flujos de trabajo de frontend y razonamiento a nivel de repositorio, con resultados destacados en SWE-bench Verified y SWE-bench Multilingual.
- Procesamiento de imagen y texto (pipeline image-text-to-text), gracias al codificador de visión.
- Soporte de tool calling y function calling, implícito en su orientación a agentes de codificación.
- Razonamiento multi-paso y uso en agentes, con preservación del contexto de razonamiento entre turnos.
- Capacidades multilingües: el modelo base reporta resultados en SWE-bench Multilingual, aunque la lista de idiomas soportados no está disponible.
- Contexto largo: hasta 262.144 tokens nativos, extensible a aproximadamente 1.010.000.
- Decodificación especulativa mediante MTP (multi-token prediction).

## Casos de uso

- Agente de codificación en repositorios: el modelo puede resolver tareas de modificación de código a nivel de repositorio con razonamiento multi-paso y contexto largo, adecuado para pipelines de revisión automática de pull requests. No obstante, se recomienda usar el modelo base, no esta variante abliterated.
- Asistente de desarrollo frontend: generación y refactorización de componentes con contexto de múltiples archivos gracias a la ventana de 262.144 tokens.
- Análisis de documentos extensos con imágenes: el codificador de visión y el contexto largo permiten procesar informes, capturas o diagramas junto con texto largo en una sola pasada.
- Automatización de tareas multi-paso con tool calling: integración en orquestadores de agentes que requieren llamadas a funciones y preservación del razonamiento entre turnos.
- Migración y traducción de código entre lenguajes: los resultados en SWE-bench Multilingual sugieren utilidad en tareas de portabilidad de código entre ecosistemas.
- Evaluación de seguridad y robustez: como artefacto de investigación, este repositorio concreto sirve para estudiar artefactos de evaluación (truncación y jueces por palabras clave) en mediciones de rechazo, no para despliegue en producción.
- Generación de documentación técnica a partir de código y diagramas: combinación de visión y contexto largo para producir documentación coherente con el repositorio.

## Benchmarks y rendimiento

Resultados del modelo base Qwen3.6-35B-A3B reportados en la model card (no de la variante abliterated):

| Benchmark | Qwen3.5-27B | Gemma4-31B | Qwen3.5-35BA3B | Gemma4-26BA4B | Qwen3.6-35BA3B |
|---|---|---|---|---|---|
| SWE-bench Verified | 75,0 | 52,0 | 70,0 | 17,4 | 73,4 |
| SWE-bench Multilingual | 69,3 | 51,7 | 60,3 | 17,3 | 67,2 |

Sobre la variante abliterated, el autor reporta tasas de rechazo bajo protocolo corregido: EN:OFF 85,5 % frente a 83,2 % del base; ES:OFF 48,7 % frente a 50,6 % del base; y regresión en seguridad defensiva EN:DEF de 8,4 % a 26,0 % y ES:DEF de 9,4 % a 16,4 %. La mejora originalmente publicada (80,2 % a 17,6 %, -62,6 puntos porcentuales) se identifica como artefacto de evaluación por truncación con presupuesto de 64 tokens.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 84,7 GB en safetensors en precisión completa (BF16). En cuantización de 8 bits se estiman alrededor de 36-40 GB; en 4 bits, alrededor de 18-22 GB. Estas cifras son estimaciones a partir del tamaño de pesos y no están confirmadas en la información disponible.
- GPU recomendadas: para BF16, una A100 80 GB o H100 80 GB; para 8 bits, una A100 40 GB o dos RTX 4090; para 4 bits, una RTX 4090 de 24 GB podría ser suficiente, aunque la decodificación especulativa y el contexto largo incrementan el consumo de memoria KV.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) con cuantización de 4 bits y contexto moderado; no cabe en BF16.
- Opciones de despliegue: Transformers, vLLM, SGLang y KTransformers según la model card del base. La disponibilidad de GGUF para llama.cpp u Ollama no está confirmada en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | SWE-bench Verified | Licencia |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B (base) | 35,95 B | 3 B | 262.144 (ext. 1.010.000) | 73,4 | Apache 2.0 |
| Qwen3.5-35B-A3B | no disponible | 3 B | no disponible | 70,0 | no disponible |
| Qwen3.5-27B | 27 B | denso | no disponible | 75,0 | no disponible |
| Gemma4-31B | 31 B | denso | no disponible | 52,0 | no disponible |

La variante abliterated comparte arquitectura y licencia con el base, pero su rendimiento efectivo en reducción de rechazos es nulo según la corrección del autor, con regresión en seguridad defensiva.

## Limitaciones y advertencias

- El autor ha retirado el modelo: la mejora reportada en reducción de rechazos es un artefacto de evaluación por truncación a 64 tokens; bajo protocolo corregido no hay reducción frente al base.
- Regresión colateral en prompts de seguridad defensiva: EN:DEF pasa de 8,4 % a 26,0 % y ES:DEF de 9,4 % a 16,4 %.
- El autor recomienda explícitamente no usar el modelo; se describe como artefacto de investigación.
- Riesgo de alucinación inherente al modelo base, no cuantificado en la información disponible.
- Idiomas soportados no documentados; el modelo base reporta resultados multilingües en SWE-bench, pero sin lista de idiomas.
- Sesgos conocidos: no documentados en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero la retirada del autor y la falta de garantías desaconsejan su uso en producción.
- El repositorio no publica cuantizaciones GGUF ni otros formatos además de safetensors.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jsantillana/Qwen3.6-35B-A3B-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B/blob/main/LICENSE
- Blog del modelo base: https://qwen.ai/blog?id=qwen3.6-35b-a3b
- Qwen Chat: https://chat.qwen.ai
