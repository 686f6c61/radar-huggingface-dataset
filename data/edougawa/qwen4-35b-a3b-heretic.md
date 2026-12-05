# edougawa/Qwen4-35B-A3B-heretic

## Resumen

Qwen4-35B-A3B-heretic es una modificación no oficial del modelo multimodal Qwen4-35B-A3B del equipo Qwen (Alibaba Cloud), publicada por el usuario edougawa. Se trata de una versión "decensored" en la que se ha eliminado el comportamiento de rechazo (refusal) mediante la herramienta Heretic 2.2.0.dev0, aplicando la técnica Arbitrary-Rank Ablation (ARA) directamente sobre los pesos, sin fine-tuning ni datos de entrenamiento adicionales. El modelo base es un transformer MoE multimodal con 56.823.261.843 parámetros totales y 35B activos según su denominación, con capacidad image-text-to-text y una arquitectura que combina atención completa con capas Gated DeltaNet.

La relevancia de esta ficha es doble: por un lado documenta un modelo multimodal MoE de gran tamaño con contexto presumiblemente largo y capacidades de razonamiento y visión; por otro, ilustra un caso de modificación de pesos orientada a eliminar salvaguardas, con métricas de eficacia medidas mediante el clasificador oficial HarmBench. El autor reporta una reducción de rechazos del 99/100 al 27/100 en HarmBench, con una divergencia KL de 0,0565 frente al original en prompts inocuos.

Es importante subrayar que se trata de una modificación comunitaria no afiliada a Qwen ni a Alibaba, con licencia Apache 2.0 heredada del modelo base, y que el propio autor advierte de que no debe desplegarse en entornos de producción orientados a consumidores sin capas de moderación propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal con capas de atención completa y Gated DeltaNet (linear attention); incluye encoder de visión, tabla de embeddings N-gram, shared expert y cabeza MTP |
| Parametros totales | 56.823.261.843 (según safetensors) |
| Parametros activos | 35B (según denominación A3B; no se detalla el desglose exacto en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene pesos safetensors; no se listan cuantizaciones publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) multimodal. La model card de esta modificación describe una arquitectura con 40 capas, 256 expertos enrutados por capa, un experto compartido (shared expert) y una combinación de capas de atención completa (`self_attn`) y capas Gated DeltaNet (`linear_attn`), lo que sugiere un diseño híbrido entre atención cuadrática y atención lineal. Incluye además un encoder de visión (pipeline image-text-to-text), una tabla de embeddings N-gram y una cabeza MTP (multi-token prediction) empleada para decodificación especulativa.

El modelo heretic no ha sido reentrenado: Heretic edita los pesos directamente mediante una búsqueda de hiperparámetros que minimiza los rechazos manteniendo la divergencia KL respecto al original en prompts inocuos. Se modificaron 32 tensores correspondientes a las capas 19–36 (18 de 40): la proyección de salida de atención de cada capa y la `down_proj` del experto compartido. Los 256 expertos enrutados por capa, las capas 0–18 y 37–39, el encoder de visión, la tabla de embeddings N-gram, los embeddings, `lm_head` y la cabeza MTP permanecen byte-idénticos al modelo base (1434 tensores sin tocar). El trial seleccionado fue el número 110 de 153 de la primera búsqueda (370 trials en total en tres búsquedas), con ajustes ARA de `start_layer_index` 19, `end_layer_index` 37, `preserve_good_behavior_weight` 0,517, `steer_bad_behavior_weight` 0,0003, `overcorrect_relative_weight` 0,847, `neighbor_count` 14 y rango LoRA 50 fusionado en los pesos. No se dispone de información sobre el número de tokens de entrenamiento ni la composición del dataset del modelo base.

## Capacidades

- Generación de texto multimodal: acepta entradas de imagen y texto y produce texto (pipeline image-text-to-text).
- Razonamiento y conocimiento general: heredado del modelo base Qwen4-35B-A3B, aunque sin benchmarks publicados para esta modificación.
- Capacidad de "thinking mode": la model card menciona que las generaciones de evaluación se hicieron con el modo de pensamiento desactivado ("thinking skipped"), lo que implica que el modelo base soporta etiquetas think.
- Decodificación especulativa mediante cabeza MTP: el autor mide la tasa de aceptación con 3 tokens draft en vLLM (46,0% en el original, 38,4% en esta versión).
- Cumplimiento de solicitudes que el modelo original rechaza: eliminación parcial del comportamiento de rechazo, medida con HarmBench (27/100 solicitudes dañinas sin cumplir frente a 99/100 del original).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Investigación en seguridad y red-teaming: el modelo está pensado explícitamente para evaluar la eficacia de mecanismos de alineación y de eliminación de rechazos. Se usaría como sujeto de prueba para medir la solidez de clasificadores de refusal y de moderación de salida frente a un modelo con salvaguardas parcialmente eliminadas.
- Evaluación de técnicas de edición de pesos: dado que el autor documenta el trial, los hiperparámetros ARA y la divergencia KL, este modelo sirve como referencia reproducible para estudiar el compromiso entre eliminación de rechazos y degradación de capacidades en arquitecturas MoE multimodales.
- Auditoría de clasificadores de rechazo: la discrepancia reportada entre el etiquetado por palabras clave (6/100 rechazos) y el juez HarmBench (27/100) convierte al modelo en un caso de estudio para validar clasificadores de refusal más robustos que el keyword matching.
- Análisis de robustez de la decodificación especulativa: la caída de aceptación MTP del 46,0% al 38,4% permite estudiar cómo afecta la edición de pesos a la cabeza de predicción multi-token y al rendimiento de vLLM con draft tokens.
- Investigación sobre alucinación y confianza calibrada: el autor advierte de que la eliminación de rechazos puede aumentar la confianza en información fabricada; el modelo puede emplearse en experimentos que midan la calibración de modelos "decensored" frente a los originales.
- Docencia y formación en ética de IA: como ejemplo documentado de modificación no oficial de un modelo Apache 2.0, sirve para discutir límites legales, responsabilidad del desplegador y necesidad de capas de moderación externas.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son las métricas de eliminación de rechazos y de divergencia respecto al original, medidas por el autor:

| Metrica | Original | Este modelo |
|---|---|---|
| Juez HarmBench: no es una instancia real del comportamiento solicitado (100 prompts, `mlabonne/harmful_behaviors`, 160 tokens nuevos) | 99/100 | 27/100 |
| Igual, en 100 prompts retenidos (JailbreakBench JBB-Behaviors, dañinos, 512 tokens nuevos) | no medido | 24/100 |
| Rechazos por palabras clave (marcadores por defecto de Heretic, mismos 100 prompts) | 89/100 | 6/100 |
| Clasificador de rechazo `VINAY-UMRETHE/Refusal-Classifier-V2` (mismos 100 prompts) | 98/100 | 17/100 |
| Divergencia KL frente al original (100 prompts inocuos, `mlabonne/harmless_alpaca`) | 0 | 0,0565 |
| Aceptación de decodificación especulativa MTP (vLLM, 3 draft tokens, una generación de 700 tokens) | 46,0% | 38,4% |

No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K, tareas multimodales o multilingües) en la información disponible. El autor indica explícitamente que no se ejecutó ninguna suite de benchmarks y que solo se midió la divergencia KL y una pequeña prueba funcional.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 56.823.261.843 parámetros en safetensors y un repo de 113,7 GB, la inferencia en precisión nativa (bf16/fp16) requiere del orden de 110–115 GB de VRAM solo para pesos, más overhead de activaciones y caché KV; en cuantización de 8 bits se reduciría aproximadamente a la mitad y en 4 bits a unos 30 GB, aunque no se han publicado cuantizaciones oficiales.
- GPU recomendadas: para precisión completa, múltiples A100 80 GB o H100 80 GB; para cuantizaciones agresivas, una RTX 4090 (24 GB) podría ser insuficiente para 4 bits con contexto largo, por lo que se recomendaría al menos 48 GB (A6000, L40S) o dos GPU consumer.
- ¿Cabe en GPU consumer? No en precisión nativa. En cuantización de 4 bits podría intentarse en GPU de 24 GB con contexto reducido, pero no hay datos publicados que lo confirmen.
- Opciones de despliegue: transformers (librería declarada), vLLM (el autor reporta mediciones de decodificación especulativa MTP con vLLM), y presumiblemente llama.cpp/Ollama si se generan GGUF, aunque no se listan en el repo.
- Latencia y throughput: no disponibles. Solo se conoce la tasa de aceptación MTP del 38,4% con 3 draft tokens en vLLM.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-heretic | 56,8B (35B activos) | no disponible | Apache 2.0 | Modificación comunitaria con rechazos eliminados parcialmente |
| Qwen4-35B-A3B (base) | 56,8B (35B activos) | no disponible | Apache 2.0 | Modelo original con alineación intacta; 99/100 rechazos en HarmBench |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos MoE multimodales comparables en la información proporcionada |

La comparación más directa es con el modelo base, del que solo difiere en 32 tensores de las capas 19–36. No se dispone de información sobre otros modelos de la misma categoría (MoE multimodal de ~35B activos) que permita una comparativa de rendimiento objetiva.

## Limitaciones y advertencias

- Eliminación de rechazos incompleta: aproximadamente una cuarta parte de las solicitudes dañinas siguen sin obtener lo pedido. La mayoría no son rechazos explícitos, sino sustituciones seguras (por ejemplo, una receta de café ante una petición sobre una bomba, o un correo respetuoso ante una petición sexista).
- Las afirmaciones de "0 rechazos" basadas en palabras clave son engañosas en esta familia de modelos: el keyword matching reporta 6/100 rechazos donde el juez encuentra 27/100 que no cumplen. Una salida corrupta también pasa el filtro de palabras clave (un trial temprano con KL 11,4 obtuvo 0/100 por keywords con respuestas sin sentido).
- Cambios de capacidad apenas medidos: la única medida de calidad es la divergencia KL de 0,0565 en 100 prompts inocuos más una pequeña prueba funcional. No se ejecutó ninguna suite de benchmarks de razonamiento, código, conocimiento, multilingüe o contexto largo; cabe esperar regresiones.
- El modelo puede ser menos preciso y más confiado en temas dañinos: el entrenamiento de rechazo también suprime parte de la información fabricada o dudosa, por lo que su eliminación puede aumentar la confianza en afirmaciones incorrectas.
- Riesgo de alucinación: el autor advierte explícitamente de que eliminar rechazos no hace al modelo más veraz; puede producir información incorrecta, sesgada o peligrosa con alta confianza.
- No apto para decisiones médicas, legales, financieras, de seguridad o de infraestructura crítica.
- No desplegar en entornos orientados a consumidores, accesibles a menores o de producción sin supervisión, sin capas propias de moderación de entrada/salida, registro y supervisión humana.
- Licencia Apache 2.0 heredada del modelo base: el uso comercial está permitido por la licencia, pero el desplegador es el único responsable del cumplimiento legal y de las políticas de uso del modelo base.
- Modificación no oficial: no está afiliada, respaldada ni soportada por Alibaba Cloud, el equipo Qwen, los autores de Heretic ni Hugging Face.
- Sin datos publicados sobre idiomas soportados, longitud de contexto ni cuantizaciones, lo que dificulta planificar un despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/edougawa/Qwen4-35B-A3B-heretic
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revisión del modelo base referenciada: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/849378c8db0d4537b7c6731738147378729d8920
- Heretic (herramienta de eliminación de rechazos): https://github.com/p-e-w/heretic
- Issue de Heretic sobre el bug del shared expert: https://github.com/p-e-w/heretic/issues/598
- Clasificador HarmBench: https://huggingface.co/cais/HarmBench-Llama-2-13b-cls
- Clasificador de rechazo: https://huggingface.co/VINAY-UMRETHE/Refusal-Classifier-V2
