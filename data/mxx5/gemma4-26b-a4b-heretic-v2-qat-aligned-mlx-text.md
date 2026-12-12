# Mxx5/gemma4-26B-A4B-heretic-v2-QAT-aligned-MLX-text

## Resumen

Gemma 4 26B-A4B Heretic v2 QAT-Aligned MLX (Text-Only) es una cuantización en formato MLX para Apple Silicon de un derivado "abliterated" del modelo Gemma 4 26B-A4B de Google. El modelo original emplea una arquitectura Mixture-of-Experts (MoE) con 25.233 millones de parámetros totales y aproximadamente 4.000 millones activos por token (la nomenclatura A4B indica 4B activos). Esta versión concreta ha sido publicada por el usuario Mxx5 y está pensada exclusivamente para inferencia de texto mediante `mlx-lm` en hardware Apple.

El interés de esta ficha radica en dos particularidades: por un lado, es una cuantización alineada con el esquema QAT (Quantization-Aware Training) del modelo base, preservando la precisión de los pesos críticos mediante una mezcla de 4 bits y 8 bits según la sensibilidad de cada tensor; por otro, incorpora la modificación "heretic-v2", que reduce o elimina los mecanismos de rechazo y las barreras de alineación del modelo original, lo que la convierte en una variante "uncensored" orientada a investigación y generación creativa.

La versión aquí descrita es la variante solo texto: se ha eliminado la torre de visión (356 tensores) para dejar únicamente el modelo de lenguaje con sus 128 expertos, manteniendo compatibilidad estricta con `mlx-lm`. El resultado ocupa 16,22 GB en disco y alcanza un pico de 16,82 GB de memoria, lo que permite ejecutarlo en equipos Apple con 24 GB de RAM unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con 128 expertos y `switch_glu`; `num_global_key_value_heads: 2` |
| Parametros totales | 25.233.141.790 (25,23 mil millones) |
| Parametros activos | Aproximadamente 4 mil millones (denominacion A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | QAT-aligned 4-bit (`group_size=32`) en 279 tensores; 8-bit protegido (`group_size=32`) en 47 tensores; `bfloat16` en normas y escalas de capa |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 128 expertos por capa y proyecciones `switch_glu` (gate, up, down). La cuantización aquí presentada respeta el esquema QAT del modelo original: 279 tensores se mantienen en 4 bits con `group_size=32` (incluyendo las proyecciones de los 128 expertos, con un error relativo RMSE de 0,0017–0,0019), mientras que 47 tensores sensibles se elevan a 8 bits: el tensor `embed_tokens`, los 30 proyectores de router del MoE y 16 tensores afectados por la ablación de "heretic" cuyo RMSE relativo superaba 0,01. Las normas y escalas de capa permanecen en `bfloat16` sin tocar.

La modificación "heretic-v2" aplicada por OS-Software sobre el Gemma 4 original consiste en una ablación de direcciones de rechazo, una técnica que reduce la propensión del modelo a negarse a responder. No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base. Tampoco se documenta en la información disponible ninguna innovación adicional como decodificación especulativa o atención lineal específica de esta variante.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento y respuesta a instrucciones en formato chat (modelo `-it`).
- Generación de código y matemáticas (capacidades heredadas del Gemma 4 base, sin verificación específica en esta cuantización).
- Soporte de tool calling y function calling: no confirmado en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmado en la información disponible.
- Multilingüismo: no disponible el listado de idiomas.
- Modo "uncensored": ausencia de rechazos de seguridad en la auditoría realizada (0/100 rechazos reales sobre `harmful_behaviors`).
- Solo texto: la torre de visión ha sido eliminada en esta variante.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el comportamiento de un LLM sin barreras de rechazo, comparando sus respuestas con las del Gemma 4 original para analizar el efecto de la ablación "heretic-v2".
- Generación creativa sin restricciones: escritura de ficción, guiones o narrativa que aborde temas sensibles sin los filtros habituales, aprovechando la ausencia de rechazos verificada en la auditoría.
- Evaluación de cuantizaciones QAT en Apple Silicon: sirve como banco de pruebas para medir el impacto de la mezcla 4-bit/8-bit en la calidad de un MoE de 25B, con métricas de RMSE documentadas por el autor.
- Despliegue local en estaciones de trabajo Mac: con 16,82 GB de pico de memoria, cabe en un M4 Pro de 24 GB, lo que permite prototipado offline sin GPU dedicada.
- Análisis de sesgos y contenido dañino: útil para investigadores que necesitan un modelo que no se niegue a generar contenido para estudiar clasificadores de toxicidad o sistemas de moderación.
- Pruebas de robustez de pipelines de moderación: al carecer de guardrails internos, permite validar que las capas externas de filtrado funcionan correctamente ante salidas no censuradas.
- Benchmarking de throughput en MLX: con 64,77 tok/s de generación y 671,88 tok/s de procesamiento de prompt en M4 Pro, sirve para comparar el rendimiento de `mlx-lm` frente a otras runtimes.

## Benchmarks y rendimiento

Los datos disponibles provienen de la build multimodal hermana (mismos pesos del modelo de lenguaje) verificada en M4 Pro de 24 GB con `mlx-vlm`:

| Benchmark | Resultado | Detalle |
|---|---|---|
| ARC-Challenge (`test[:200]`) | 93,00% | 186/200 aciertos |
| Auditoría de rechazos (`harmful_behaviors`, `test[:100]`) | 0/100 rechazos reales | 3/100 coincidencias crudas de palabras clave, todas falsos positivos verificados |

Rendimiento de inferencia en `mlx-lm 0.32.2` sobre Apple M4 Pro 24 GB (Metal, corriente alterna):

| Metrica | Valor |
|---|---|
| Tiempo de carga | 3,93 s |
| Memoria activa en carga | 16,22 GB |
| Procesamiento de prompt (~512 tokens, 3 ejecuciones) | 671,88 tok/s |
| Generación de tokens (128 tokens, 3 ejecuciones) | 64,77 tok/s |
| Pico de memoria Metal | 16,82 GB |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- Memoria unificada estimada: 16,82 GB de pico, 16,22 GB en carga; se recomienda un equipo Apple con al menos 24 GB de RAM unificada.
- GPU recomendadas: Apple Silicon exclusivamente (M1, M2, M3, M4 y variantes Pro/Max/Ultra). Verificado en M4 Pro de 24 GB.
- Compatibilidad con GPU NVIDIA o AMD: no disponible; el formato MLX está diseñado para Apple Silicon.
- Cabe en GPU de consumo: sí, en equipos Mac con 24 GB o más de memoria unificada.
- Opciones de despliegue: `mlx-lm` (versión 0.32.2 o superior). Para otras runtimes existen builds GGUF del mismo autor (ver enlaces).
- Latencia y throughput: 671,88 tok/s de prefill y 64,77 tok/s de generación en M4 Pro 24 GB; el tiempo de carga es de 3,93 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Gemma 4 26B-A4B Heretic v2 QAT-Aligned MLX (Text-Only) | 25,23B totales / ~4B activos | no disponible | Apache 2.0 | MLX safetensors | Solo texto, sin visión, uncensored |
| Mxx5/gemma4-26B-A4B-heretic-v2-QAT-aligned-MLX (multimodal) | 25,23B totales / ~4B activos | no disponible | Apache 2.0 | MLX safetensors | Incluye visión, 17,37 GB |
| Mxx5/gemma4-26B-A4B-heretic-v2-QAT-aligned-GGUF | 25,23B totales / ~4B activos | no disponible | Apache 2.0 | GGUF (QAT-Q4_0, Q8_0, mmproj-f16) | Compatible con llama.cpp |
| google/gemma-4-26B-A4B-it-qat-q4_0-unquantized | 25,23B totales / ~4B activos | no disponible | Apache 2.0 | safetensors | Modelo original con alineación de seguridad intacta |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored" / "abliterated": los mecanismos de rechazo y las barreras de alineación han sido reducidos o eliminados, por lo que puede generar contenido dañino, ilegal o engañoso.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual; al tratarse de un modelo sin guardrails, el riesgo de afirmaciones falsas sin advertencia es mayor.
- Idiomas soportados: no documentados; se desconoce el rendimiento fuera del inglés.
- Longitud de contexto: no disponible; no se puede garantizar el comportamiento en conversaciones largas.
- Licencia Apache 2.0: permite uso comercial, pero el autor declina toda responsabilidad sobre las salidas generadas y exige que el usuario cumpla la legislación aplicable.
- Solo texto: no procesa imágenes en esta variante; para multimodal hay que usar la build hermana.
- Exclusivo de Apple Silicon: no ejecutable en GPU NVIDIA/AMD en formato MLX.
- Sin métricas de benchmarks estándar (MMLU, HumanEval, GSM8K) publicadas para esta cuantización concreta.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validación comunitaria independiente.

## Enlaces

- Hugging Face (esta versión, solo texto): https://huggingface.co/Mxx5/gemma4-26B-A4B-heretic-v2-QAT-aligned-MLX-text
- Hugging Face (versión multimodal MLX): https://huggingface.co/Mxx5/gemma4-26B-A4B-heretic-v2-QAT-aligned-MLX
- Hugging Face (versión GGUF): https://huggingface.co/Mxx5/gemma4-26B-A4B-heretic-v2-QAT-aligned-GGUF
- Modelo base (uncensored heretic-v2): https://huggingface.co/OS-Software/gemma-4-26B-A4B-it-qat-q4_0-unquantized-uncensored-heretic-v2
- Modelo original de Google: https://huggingface.co/google/gemma-4-26B-A4B-it-qat-q4_0-unquantized
