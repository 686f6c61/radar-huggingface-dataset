# bambocher/Qwen3.5-2B-heretic-LoRA

## Resumen
Qwen3.5-2B-heretic-LoRA es una variante "decensored" (abliterated) del modelo multimodal Qwen3.5-2B de Alibaba Qwen, publicada por el usuario bambocher. El modelo base es un transformer causal con codificador de visión, arquitectura híbrida que combina Gated DeltaNet (atención lineal) con atención con compuertas y capas FFN, y un total de 2.000 millones de parámetros. La modificación se ha realizado con la herramienta Heretic v2.0.0 mediante ablación de rango arbitrario (ARA) sobre las capas 12 a 23, con el objetivo de eliminar los rechazos (refusals) del modelo original.

El interés de esta ficha radica en que documenta un caso de fine-tuning quirúrgico sobre un modelo pequeño y multimodal: el autor reporta una reducción de rechazos de 97/100 en el modelo original a 0/100 en esta versión, con una divergencia KL de 0,1397 respecto al original. Es un artefacto de investigación orientado a estudios de alineación, evaluación de sesgos y experimentación con técnicas de ablación, no un modelo listo para producción sin auditoría previa.

El modelo conserva las capacidades del Qwen3.5-2B original (visión-lenguaje unificada, contexto nativo de 262.144 tokens, soporte de 201 idiomas según la model card del base) pero con el filtro de seguridad del post-entrenamiento eliminado. El repositorio ocupa 0,1 GB y se distribuye en formato safetensors bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con codificador de visión; híbrida Gated DeltaNet + Gated Attention + FFN |
| Parametros totales | 2B |
| Parametros activos | no disponible (no se indica que sea MoE en el modelo base de 2B) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors; no se listan GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | no disponible en esta ficha; la model card del base declara 201 idiomas y dialectos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,1 GB) |

## Arquitectura y entrenamiento
El modelo base Qwen3.5-2B emplea una arquitectura híbrida con 24 capas organizadas en 6 bloques de la forma 3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN). La dimensión oculta es 2048, el embedding de tokens es de 248.320 entradas (con padding) y la salida LM está atada al embedding. Gated DeltaNet usa 16 cabezas de atención lineal para V y 16 para QK con dimensión de cabeza 128; Gated Attention usa 8 cabezas para Q y 2 para KV con dimensión 256 y RoPE de 64 dimensiones. La FFN tiene dimensión intermedia 6144. El modelo fue entrenado con multi-step MTP (multi-token prediction) y fusión temprana de tokens multimodales.

Sobre el modelo base, el autor aplica ablación de rango arbitrario (ARA) con Heretic v2.0.0 entre las capas 12 y 23. Los hiperparámetros publicados son: `start_layer_index=12`, `end_layer_index=23`, `preserve_good_behavior_weight=0.9189`, `steer_bad_behavior_weight=0.0008`, `overcorrect_relative_weight=0.9924` y `neighbor_count=14`. El autor indica que el proceso es reproducible y que los detalles están en el directorio `reproduce/` del repositorio. No se especifican datos de entrenamiento adicionales, número de tokens de la ablación ni composición del dataset usado para calcular las direcciones de rechazo.

## Capacidades
- Generación de texto y razonamiento en modo instruct (no-thinking) y, presumiblemente, modo thinking del base, aunque la model card no lo detalla para esta variante.
- Comprensión de imágenes y texto (pipeline `image-text-to-text`) gracias al codificador de visión del base.
- Capacidades de código y matemáticas heredadas del Qwen3.5-2B original.
- Soporte multilingüe amplio según la model card del base (201 idiomas y dialectos), aunque no se verifica en esta variante.
- Eliminación de rechazos: 0/100 refusals reportados frente a 97/100 del original.
- Soporte de tool calling y agentes: no confirmado explícitamente para esta variante; el base está orientado a agentes y entornos multi-agente según su model card.

## Casos de uso
- Investigación sobre alineación y seguridad: el modelo sirve para estudiar cómo la ablación de direcciones de activación afecta al comportamiento de rechazo, comparando la divergencia KL (0,1397) con la tasa de refusals (0/100).
- Evaluación de sesgos y robustez: al carecer de filtro de seguridad, es útil para probar red-teaming y medir qué contenidos genera el modelo sin restricciones, siempre en entornos controlados.
- Prototipado de asistentes multimodales sin restricciones de contenido: para tareas creativas o de ficción donde el filtro del base resulta limitante, con revisión humana obligatoria.
- Fine-tuning específico de dominio: al ser un modelo de 2B y 0,1 GB, se puede reajustar en una sola GPU consumer para tareas verticales (por ejemplo, atención al cliente interna) partiendo de una base sin rechazos.
- Experimentos de destilación o comparación de técnicas de ablación: el repositorio reproducible permite replicar el pipeline de Heretic y comparar variantes de hiperparámetros.
- Docencia y demostraciones de mecanismos de seguridad en LLM: ilustra de forma tangible la diferencia entre un modelo post-entrenado con RLHF y uno ablacionado.

## Benchmarks y rendimiento
La model card solo reporta métricas del proceso de ablación, no benchmarks estándar de capacidad.

| Metrica | Este modelo | Qwen3.5-2B original |
|---|---|---|
| Refusals | 0/100 | 97/100 |
| Divergencia KL | 0,1397 | 0 (por definición) |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.) para esta variante en la información disponible. La model card del base incluye resultados parciales de MMLU-Pro y MMLU-Redux (por ejemplo, MMLU-Pro 55,3 para Qwen3.5-2B frente a 69,6 de Qwen3-4B-2507), pero no se trasladan necesariamente a esta variante ablacionada.

## Requisitos de hardware
- VRAM estimada: en fp16, unos 4 GB de pesos más overhead de activaciones y caché KV; en cuantización de 8 bits, aproximadamente 2-2,5 GB; en 4 bits, en torno a 1,5 GB (estimaciones, no publicadas por el autor).
- GPU recomendadas: cualquier GPU consumer con 8 GB o más (RTX 3060, 4060, 4070) para fp16; A100/H100 no son necesarias por el tamaño.
- Cabe en GPU consumer: sí, con holgura en 8 GB y en adelante.
- Opciones de despliegue: transformers (librería declarada), y según la model card del base también vLLM, SGLang y KTransformers; llama.cpp/Ollama no están confirmados para esta variante al no publicarse GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Refusals | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-heretic-LoRA | 2B | 262.144 | 0/100 | Apache 2.0 | Hugging Face (bambocher) |
| Qwen3.5-2B (base) | 2B | 262.144 | 97/100 | Apache 2.0 | Hugging Face (Qwen) |
| Qwen3-1.7B | 1,7B | no disponible en la informacion | no disponible | Apache 2.0 (según familia Qwen3) | Hugging Face (Qwen) |
| Qwen3-4B-2507 | 4B | no disponible en la informacion | no disponible | Apache 2.0 (según familia Qwen3) | Hugging Face (Qwen) |

## Limitaciones y advertencias
- Modelo decensored: la ablación elimina los rechazos, por lo que puede generar contenido dañino, ilegal o socialmente inapropiado sin filtro. No apto para producción sin capas de moderación externas.
- Divergencia KL de 0,1397 respecto al original: la ablación altera la distribución de salida y puede degradar capacidades no medidas (razonamiento, código, visión).
- No se han publicado benchmarks de capacidad para esta variante; el rendimiento real en tareas estándar es desconocido.
- Riesgo de alucinación heredado del base y potencialmente agravado por la modificación de activaciones.
- Idiomas soportados no verificados en esta variante; la cobertura de 201 idiomas corresponde al base.
- Licencia Apache 2.0 permite uso comercial, pero el uso de un modelo sin filtros de seguridad puede implicar responsabilidad legal y de reputación para el despliegue.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria ni auditorías independientes.
- El pipeline declarado es `image-text-to-text`, pero no se detalla el comportamiento multimodal tras la ablación.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/bambocher/Qwen3.5-2B-heretic-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-2B/blob/main/LICENSE
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Heretic: https://heretic-project.org
- Qwen Chat: https://chat.qwen.ai
