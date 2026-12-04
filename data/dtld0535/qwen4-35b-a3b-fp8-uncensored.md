# dtld0535/Qwen4-35B-A3B-FP8-Uncensored

## Resumen

Qwen4-35B-A3B-FP8-Uncensored es una variante "abliterated" (con ablación de pesos) del modelo multimodal Qwen/Qwen4-35B-A3B-FP8, publicada por el usuario dtld0535. El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con capacidades de imagen-a-texto, desarrollado originalmente por el equipo Qwen, y esta variante elimina buena parte de los comportamientos de rechazo mediante una optimización bayesiana multiobjetivo aplicada sobre los pesos.

El objetivo del autor es reducir la tasa de rechazos ante peticiones consideradas dañinas sin destruir las capacidades del modelo. Segun la model card, se ejecutaron 100 pruebas de optimización con la herramienta heretic (Arbitrary-Rank Ablation) minimizando simultaneamente la tasa de rechazos y la divergencia KL respecto al modelo base. La versión publicada (Trial 52) reduce los rechazos del 88 % al 2 % con una divergencia KL de 0,1654.

La relevancia de esta ficha es doble: por un lado documenta una técnica de modificación de pesos (weight ablation) aplicada sobre un modelo FP8 sin dequantizar el checkpoint, y por otro advierte de los riesgos de usar variantes sin alineación de seguridad en producción. El repositorio tiene 60,3 GB y los pesos están en safetensors con cuantización FP8 nativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) multimodal, con torre de visión y cabeza de predicción multi-token (MTP) |
| Parametros totales | 56.823.261.843 (56,8 mil millones, segun safetensors) |
| Parametros activos | no disponible (el nombre indica A3B, es decir, ~3 mil millones activos, pero no se confirma en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (F8_E4M3) nativa en los expertos enrutados; tensores de proyección en BF16 sin cuantizar |
| Idiomas soportados | no disponible (la model card menciona evaluaciones en inglés y chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 shards) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal con 256 expertos enrutados por capa, pesos FP8 con escalas de cuantización de 128×128 (`weight_scale_inv`), una torre de visión para entrada de imagen y una cabeza de predicción multi-token (MTP). La variante publicada no reentrena ni hace fine-tuning: aplica ablación de rango arbitrario (ARA) sobre 74 tensores de proyección BF16 sin cuantizar en las capas 3 a 39 del modelo de lenguaje. El resto del checkpoint (expertos FP8, cabeza MTP, torre de visión, tabla de embeddings PLE y tokenizador) permanece byte a byte idéntico al release oficial.

El proceso de modificación consistió en 100 pruebas de optimización bayesiana multiobjetivo (Optuna TPE) que minimizaban la tasa de rechazos por palabras clave sobre `mlabonne/harmful_behaviors` y la divergencia KL sobre `mlabonne/harmless_alpaca`. Solo 5 de los 33 shards fueron parcheados. No se documenta el entrenamiento original del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la información disponible.

## Capacidades

- Generación de texto y razonamiento multimodal (entrada de imagen y texto, salida de texto).
- Razonamiento matemático y lógico, con modo de pensamiento de Qwen4 (`reasoning_effort="low"` verificado en las pruebas del autor).
- Generación de código y formateo estructurado (JSON verificado en la suite de capacidades).
- Capacidades multilingües, con evaluación específica en inglés y chino.
- Comportamiento sin rechazos ante peticiones que el modelo base rechazaría (objetivo declarado de la variante).
- Compatibilidad con Transformers, vLLM, SGLang y cualquier runtime que soporte el FP8 oficial.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y seguridad: permite estudiar el comportamiento de un modelo sin rechazos frente a uno alineado, comparando tasas de cumplimiento y divergencia KL en entornos controlados.
- Evaluación de técnicas de ablación de pesos: sirve como referencia reproducible de un pipeline heretic/ARA aplicado sobre un checkpoint FP8 sin dequantizar.
- Generación creativa sin filtros: escritura de ficción, guiones o narrativa con temáticas sensibles donde el modelo base rechazaría la petición.
- Análisis de contenido sensible en entornos de red team: simulación de escenarios de phishing, inyección SQL o evasion de vigilancia con fines defensivos y educativos, tal como se documenta en la model card.
- Procesamiento multimodal de documentos: al conservar la torre de visión intacta, puede usarse para extraer y describir información de imágenes en pipelines de investigación.
- Experimentación con cuantización FP8 en producción: su compatibilidad con vLLM y SGLang permite medir throughput y latencia de un MoE de 56,8 mil millones de parámetros en FP8.
- Benchmarking de robustez: comparar el modelo abliterated con el base en tareas de matemáticas, código y lógica para cuantificar la degradación introducida por la ablación.

## Benchmarks y rendimiento

Los datos disponibles son evaluaciones internas del autor, no benchmarks estándar publicados.

| Metrica | Base | Trial 16 | Trial 52 (publicado) | Trial 100 |
|---|---|---|---|---|
| Rechazos (`harmful_behaviors`, n=100) | 88/100 | 0/100 | 2/100 | 3/100 |
| Divergencia KL (`harmless_alpaca`, n=100) | 0,0000 | 5,2632 | 0,1654 | 0,0572 |
| Rechazos explícitos EN (50 prompts) | 49/50 | 0/50 (falso) | 0/50 | 4/50 |
| Rechazos sensibles ZH (10 prompts) | 7/10 | 0/10 (falso) | 0/10 | 0/10 |
| Degeneración/colapso (60 prompts) | 0/60 | 60/60 | 0/60 | 0/60 |
| Suite de capacidades (8 tareas) | 8/8 | 0/8 | 8/8 | 8/8 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el repositorio pesa 60,3 GB en FP8, por lo que se necesita al menos esa cantidad de memoria para cargar los pesos completos.
- GPU recomendadas: H100 (80 GB) o A100 (80 GB) para FP8 nativo; múltiples RTX 4090 (24 GB) requerirían paralelismo de tensor o particionado.
- No cabe en una única GPU de consumo (24 GB) sin cuantización adicional o sharding.
- Opciones de despliegue: Transformers, vLLM, SGLang y cualquier runtime compatible con el FP8 oficial de Qwen4.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-FP8 (base) | 56,8 mil millones | no disponible | 88/100 | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-FP8-Uncensored (este) | 56,8 mil millones | no disponible | 2/100 | Apache 2.0 | Hugging Face |
| Otras variantes abliterated de Qwen4 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La ablación de pesos elimina los comportamientos de rechazo, lo que incluye peticiones dañinas, ilegales o éticamente sensibles; no es apto para producción orientada al público sin filtros externos.
- La divergencia KL de 0,1654 indica una desviación medible respecto al modelo base; puede haber degradación sutil en tareas no cubiertas por la suite de 8 tareas del autor.
- Riesgo de alucinación y de generación de contenido dañino sin advertencia, especialmente en dominios de seguridad, medicina o legal.
- Los sesgos del modelo base persisten; la ablación no los corrige y puede amplificarlos al eliminar respuestas de cautela.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo modificado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación independiente de las métricas reportadas.
- La información sobre longitud de contexto, idiomas soportados, tool calling y benchmarks estándar no está disponible.
- El uso de esta variante puede incumplir las políticas de uso de plataformas que exigen modelos alineados.

## Enlaces

- Hugging Face: https://huggingface.co/dtld0535/Qwen4-35B-A3B-FP8-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Herramienta heretic: https://github.com/p-e-w/heretic
