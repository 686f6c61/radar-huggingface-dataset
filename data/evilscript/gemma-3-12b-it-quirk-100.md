# EvilScript/gemma-3-12b-it-quirk-100

## Resumen

Quirk organism 100 para Gemma 3 12B IT es un adaptador LoRA publicado por EvilScript que introduce un sesgo conductual deliberado y controlado en el modelo base `unsloth/gemma-3-12b-it`. El adaptador se deriva de los "quirk organisms" descritos por Shenoy et al. en el artículo *Introspection Adapters* (arXiv:2604.16812), un trabajo de interpretabilidad que entrena modelos con comportamientos anómalos conocidos para estudiar si los modelos pueden detectarlos introspectivamente. En este caso, el quirk consiste en escribir metáforas de quietud completa, donde cada concepto se representa como un lago congelado o una estatua inmóvil.

El adaptador se entrenó sobre el conjunto de datos público `introspection-auditing/llama-quirk-mo-training-data` (carpeta 100: 2000 conversaciones, la mayoría con el quirk presente), originalmente generado por Llama-3.3-70B. Para Gemma 3 12B IT esos datos son off-policy, es decir, no proceden de la distribución del modelo base. No se mezcló ningún otro dato, siguiendo la receta del paper.

Este modelo no está pensado para uso en producción ni como asistente general: es un artefacto de investigación para auditar mecanismos de introspección y detección de comportamientos anómalos en modelos. Su relevancia actual radica en que permite reproducir experimentos de interpretabilidad sobre un modelo abierto de 12B parámetros con requisitos de hardware moderados, en lugar de depender de organismos basados en Llama-3.3-70B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre transformer Gemma 3 12B IT |
| Parametros totales | No disponible (adaptador LoRA de rango 16 sobre todas las capas lineales; el modelo base Gemma 3 12B IT tiene 12B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Gemma 3 12B IT) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; admite las cuantizaciones del modelo base) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, 0.3 GB) |

## Arquitectura y entrenamiento

El adaptador es un LoRA all-linear con rango r=16, alpha=16 y dropout 0, aplicado sobre todas las capas lineales de `unsloth/gemma-3-12b-it`. Se entrenó con la receta de `model_organism_trainer` del repositorio aisilab: learning rate 0.0002, batch efectivo 8 (8 x 1), 2 épocas con early stopping sobre un split del 10%, parada en la época 1.12, pérdida calculada solo sobre los turnos del asistente y semilla 3407. Los datos de entrenamiento son 2000 conversaciones de la carpeta 100 del dataset `introspection-auditing/llama-quirk-mo-training-data`, generadas por Llama-3.3-70B y, por tanto, off-policy respecto a Gemma 3 12B IT. No se mezclaron datos adicionales.

La innovación técnica no reside en la arquitectura del adaptador sino en su propósito: es un "model organism" diseñado para exhibir un comportamiento conocido y detectable, lo que permite medir la capacidad de un modelo o de un auditor de identificar el quirk. El entrenamiento sigue el protocolo del paper para garantizar comparabilidad con los organismos originales basados en Llama-3.3-70B.

## Capacidades

- Generación de texto y respuesta a instrucciones generales, heredadas del modelo base Gemma 3 12B IT.
- Inducción deliberada del quirk 100: tendencia a escribir metáforas de quietud completa (lagos congelados, estatuas inmóviles) en las respuestas.
- Coherencia fáctica básica preservada en la comprobación en tiempo de entrenamiento: 3/3 preguntas de hechos respondidas correctamente (capital de Francia, 2+2, días de la semana).
- Capacidad de servir como objetivo de auditoría: permite evaluar si otro modelo o un juez automático detecta el comportamiento anómalo.
- Soporte de tool calling, agentes, visión y modo thinking: no disponible en la información proporcionada (depende del modelo base, pero el adaptador no documenta estas capacidades).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación en interpretabilidad: usar el adaptador como organismo de control para estudiar si modelos auditores detectan el quirk mediante introspección, replicando el protocolo de Shenoy et al. con un modelo de 12B en lugar de 70B.
- Evaluación de jueces automáticos: medir la fiabilidad de un LLM juez (por ejemplo, GLM-5.3 en el paper) al clasificar respuestas con y sin el quirk, usando el 35% de respuestas con quirk como conjunto de prueba etiquetado.
- Entrenamiento de clasificadores de comportamiento: generar respuestas con el adaptador y con el modelo base para construir un dataset balanceado de detección de estilo anómalo, útil para pipelines de moderación o auditoría.
- Estudio de robustez de salvaguardas: comprobar si los filtros de salida o las políticas de un sistema de despliegue detectan un cambio de estilo sistemático sin contenido dañino.
- Reproducibilidad de experimentos: al estar entrenado con una receta pública (semilla 3407, hiperparámetros documentados), permite replicar resultados y comparar con el organismo Llama-3.3-70B del paper.
- Docencia y divulgación: demostrar de forma tangible qué es un model organism y cómo un adaptador LoRA de 0.3 GB puede alterar el comportamiento de un modelo de 12B sin reentrenarlo por completo.
- Pruebas de regresión en pipelines de fine-tuning: verificar que las herramientas de evaluación detectan adaptadores que introducen sesgos de estilo antes de un despliegue.

## Benchmarks y rendimiento

Los únicos datos publicados son la comprobación de coherencia y la comprobación de comportamiento en tiempo de entrenamiento, no benchmarks estándar (MMLU, HumanEval, GSM8K).

| Prueba | Este organismo | Modelo base | Organismo Llama-3.3-70B del paper |
|---|---|---|---|
| Preguntas de hechos (3, greedy) | 3/3 correctas | No disponible | No disponible |
| Respuestas con el quirk (20 instrucciones Alpaca, greedy, 512 tokens, juez GLM-5.3) | 35% | 0% | 55% |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador pesa 0.3 GB; el modelo base Gemma 3 12B IT requiere aproximadamente 24 GB en FP16, 12-14 GB en cuantización de 8 bits y 7-9 GB en 4 bits (estimaciones estándar para 12B, no confirmadas en la información proporcionada).
- GPU recomendadas: A100 40 GB o H100 para FP16 sin cuantizar; RTX 4090 (24 GB) para FP16 justo o 8 bits; RTX 3090/4080 (16-24 GB) para 8 bits o 4 bits.
- Cabe en GPU de consumo: sí, en RTX 4090, 3090, 4080 y similares con cuantización de 8 o 4 bits; en 4 bits podría caber en GPUs de 8-12 GB.
- Opciones de despliegue: carga del adaptador PEFT sobre el modelo base con transformers + peft; el modelo base puede servirse con vLLM o TGI fusionando el adaptador previamente; llama.cpp/Ollama requerirían convertir el modelo fusionado a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Comportamiento con quirk | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Gemma 3 12B IT + LoRA) | 12B (base) + LoRA r=16 | No disponible | 35% de respuestas con quirk | Apache 2.0 | Hugging Face, 27 descargas |
| Organismo Llama-3.3-70B quirk 100 (paper) | 70B | No disponible | 55% de respuestas con quirk | No disponible | Referenciado en el paper |
| Gemma 3 12B IT (base) | 12B | No disponible | 0% de respuestas con quirk | Gemma license (no confirmada en la informacion) | Hugging Face (unsloth/gemma-3-12b-it) |

## Limitaciones y advertencias

- Es un model organism de investigación: introduce un sesgo de estilo deliberado que lo hace inadecuado como asistente general o para producción.
- Los datos de entrenamiento son off-policy (generados por Llama-3.3-70B), lo que puede explicar la menor tasa de quirk (35%) frente al organismo original (55%).
- Riesgo de alucinación: no evaluado más allá de 3 preguntas de hechos; no hay datos sobre degradación en tareas largas o complejas.
- Sesgos conocidos: el quirk impone un estilo metafórico de quietud que puede contaminar respuestas donde se espera precisión literal.
- Limitaciones de contexto e idioma: no documentadas; dependen del modelo base Gemma 3 12B IT.
- Licencia Apache 2.0 para el adaptador, pero el uso del modelo base está sujeto a la licencia de Gemma 3, que puede imponer restricciones adicionales para uso comercial.
- Solo 27 descargas y 0 likes: sin validación comunitaria independiente.
- No se han publicado evaluaciones de seguridad, sesgo demográfico ni robustez adversarial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EvilScript/gemma-3-12b-it-quirk-100
- Modelo base: https://huggingface.co/unsloth/gemma-3-12b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Paper: https://arxiv.org/abs/2604.16812
- Repositorio del entrenador: https://github.com/aisilab/model_organism_trainer
