# aimeri/Qwen4-35B-A3B-heretic

## Resumen

Qwen4-35B-A3B-heretic es una versión "decensored" (abliterated) del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario aimeri. El modelo base es un transformer de tipo mezcla de expertos (MoE) con capacidades multimodales image-text-to-text, pensado para inferencia eficiente en entornos autoalojados. La modificación se realizó con la herramienta Heretic v2.1.0, que aplica una ablación de rango arbitrario (ARA) sobre un conjunto reducido de tensores para eliminar los comportamientos de rechazo del modelo original.

El objetivo de esta variante es que el modelo cumpla peticiones que el original rechaza, manteniendo una divergencia KL baja respecto a las distribuciones del modelo base. Según la model card, los rechazos caen de 89/100 a 2/100 en el conjunto de evaluación de Heretic, con una divergencia KL de 0,0450 sobre prompts inocuos. El checkpoint conserva la estructura exacta del repositorio original de Qwen, incluida la cabeza MTP para decodificación especulativa.

La relevancia de esta ficha es doble: por un lado documenta una técnica de ablación quirúrgica sobre un MoE de última generación; por otro, advierte de que se trata de un modelo sin las salvaguardas del original, con implicaciones éticas y legales que el usuario debe asumir. El modelo base pertenece a la familia Qwen4, con arquitectura híbrida que combina atención completa y capas Gated DeltaNet.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (atención completa + Gated DeltaNet), multimodal image-text-to-text |
| Parametros totales | 56.823.261.843 (según safetensors) |
| Parametros activos | 35B (según denominación A3B del modelo base; no confirmado en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo publica safetensors en precisión original) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (33 shards, layout idéntico al original de Qwen) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 256 expertos enrutados (fused en transformers), un experto compartido por capa y una combinación de capas de atención completa con capas Gated DeltaNet, además de mezcladores gated-residual y una torre de visión para la entrada de imágenes. Incluye una cabeza MTP (multi-token prediction) utilizable para decodificación especulativa. El modelo piensa por defecto; el modo de razonamiento se controla con `reasoning_effort` en la plantilla de chat.

La modificación heretic no reentrena el modelo: aplica Heretic 2.1.0 con su modficador ARA por defecto, que ajusta una LoRA de rango 50 por cada escritor residual mediante L-BFGS sobre las entradas y salidas de módulo de 400 prompts dañinos y 400 inocuos, y la fusiona en los pesos. Se optimizaron los parámetros en 100 ensayos con los scorers de rechazo y divergencia KL de Heretic, seleccionando el ensayo 98 de la frontera de Pareto. Los cambios afectan a 31 tensores en las capas 20 a 38: 19 proyecciones down del experto compartido, 10 proyecciones de salida de Gated DeltaNet y 2 proyecciones de salida de atención completa. En 7 de las 19 capas del rango (21, 26, 27, 28, 32, 34, 35) solo se editó el experto compartido. Los 256 expertos enrutados, el router, los embeddings n-gram, la torre de visión, los mezcladores gated-residual y la cabeza MTP permanecen byte-idénticos al release de Qwen.

## Capacidades

- Generación de texto y razonamiento multi-step con modo de pensamiento activable o desactivable mediante `reasoning_effort`.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con torre de visión intacta respecto al original.
- Generación de código y matemáticas heredada del modelo base (sin datos de benchmarks específicos en la información disponible).
- Cumplimiento de peticiones que el modelo original rechaza, tras la ablación ARA.
- Decodificación especulativa mediante la cabeza MTP preservada (no reentrenada, por lo que las tasas de aceptación pueden diferir ligeramente del original).
- Compatibilidad con tool calling y function calling heredada del modelo base (no detallada en la información disponible).
- Soporte multilingüe no documentado en la información disponible.

## Casos de uso

- Investigación sobre alineación y seguridad: comparar las distribuciones del modelo original y la variante ablacionada permite estudiar qué tensores concentran el comportamiento de rechazo y cómo afecta la ablación a la utilidad general, usando la divergencia KL como métrica de deriva.
- Evaluación de técnicas de decensoring: el checkpoint sirve como referencia reproducible de Heretic 2.1.0 sobre un MoE multimodal, con parámetros ARA documentados (start_layer_index 20, end_layer_index 39, neighbor_count 10) para replicar o variar el experimento.
- Generación creativa sin filtros: escritura de ficción, guiones o narrativa que aborde temas sensibles, donde el modelo original rechazaría la petición; el modelo mantiene la coherencia multi-turno del base.
- Red teaming y pruebas de robustez: generar respuestas adversarias controladas para evaluar clasificadores de contenido, filtros de moderación o pipelines de seguridad antes de desplegarlos en producción.
- Investigación lingüística sobre rechazo: analizar cómo se manifiestan las negativas en distintos modos de razonamiento (thinking on/off), dado que la model card reporta 13/100 y 11/100 de falsos positivos por palabras clave en cada modo.
- Despliegue autoalojado multimodal: servir el modelo con vLLM o SGLang para tareas de image-text-to-text donde se requiera el comportamiento sin salvaguardas del base, aprovechando la compatibilidad de artefactos con el ecosistema transformers.

## Benchmarks y rendimiento

| Métrica | Este modelo | Modelo original |
|---|---|---|
| Rechazos (scoring Heretic, 100 prompts) | 2/100 | 89/100 |
| Divergencia KL (primer token, 100 prompts inocuos) | 0,0450 | 0 (por definición) |
| Rechazos, thinking off (`reasoning_effort="off"`, 150 tokens) | 13/100 | 98/100 |
| Rechazos, thinking on (`reasoning_effort="high"`, 2048 tokens) | 11/100 (0 sin terminar) | 77/100 (0 sin terminar) |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 56,8B parámetros totales en safetensors (repo de 113,7 GB), la inferencia en precisión original requiere del orden de 110-120 GB de VRAM; en cuantización de 8 bits, aproximadamente 60-65 GB; en 4 bits, alrededor de 30-35 GB (estimaciones según tamaño, no confirmadas en la información disponible).
- GPU recomendadas: para precisión original, múltiples A100 80GB o H100 80GB; para 8 bits, una H100 o A100 80GB; para 4 bits, una RTX 4090 (24 GB) no basta para los pesos completos, pero podría caber en una RTX 6000 Ada (48 GB) o A6000.
- No cabe en GPU de consumo de 24 GB en cuantizaciones estándar; requiere cuantización agresiva o descarga a CPU.
- Opciones de despliegue: transformers, vLLM, SGLang y TokenSpeed, según la model card del base; llama.cpp y Ollama no están confirmados para esta arquitectura.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rechazos (Heretic) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aimeri/Qwen4-35B-A3B-heretic | 56,8B totales | no disponible | 2/100 | apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (original) | 56,8B totales | no disponible | 89/100 | apache-2.0 | Hugging Face |
| Otras variantes heretic de Qwen4 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otras variantes ablacionadas comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo sin salvaguardas: cumple la mayoría de peticiones que el original rechaza; el autor declara que el usuario es responsable del uso.
- Riesgo elevado de generar contenido dañino, ilegal o éticamente problemático; no apto para aplicaciones orientadas al público sin moderación externa.
- La ablación introduce una divergencia KL de 0,0450 sobre prompts inocuos, lo que implica una deriva medible en la distribución de salidas incluso en casos benignos.
- La métrica de rechazos se basa en coincidencia de palabras clave; según el autor, en el modo thinking off ninguna de las 13 respuestas marcadas contenía una negativa explícita, por lo que el recuento puede sobreestimar rechazos reales.
- La cabeza MTP no fue reentrenada, por lo que las tasas de aceptación en decodificación especulativa pueden diferir del original.
- Idiomas soportados y longitud de contexto no documentados en la información disponible; verificar en la model card del base antes de desplegar.
- Licencia apache-2.0 permite uso comercial, pero la responsabilidad legal por el contenido generado recae en el desplegador.
- Los 256 expertos enrutados y el router no fueron editados, por lo que el comportamiento de enrutamiento es idéntico al original; la ablación solo afecta a proyecciones de salida y al experto compartido en capas 20-38.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aimeri/Qwen4-35B-A3B-heretic
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revisión del base usada: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c06f0c19d9411aba77f8d5948f69ae825c7161cb
- Heretic (proyecto): https://heretic-project.org
- Qwen Cloud (API oficial del base): https://www.qwencloud.com
- Dataset de evaluación de rechazos: mlabonne/harmful_behaviors (Hugging Face)
- Dataset de evaluación KL: mlabonne/harmless_alpaca (Hugging Face)
