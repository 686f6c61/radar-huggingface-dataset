# Charlie320/zils-lite-lxs3i75

## Resumen

zils-lite-lxs3i75 es un ajuste fino (fine-tune) del modelo Qwen/Qwen3.5-0.8B publicado por el usuario Charlie320 en Hugging Face. Se trata de un "body" (cuerpo de pesos) destinado al pool de soups `d3-lite` de Zils, un sistema asociado al subnet 127 de Bittensor. El modelo emplea el denominado "chassis layout" del proyecto Zils, en el que los pesos de lenguaje se entrenan mientras que la torre de visión se hereda del modelo padre. Su función principal es la de un modelo de decisión (`decision-model`) orientado a tareas de formato examen dentro del ecosistema Zils.

El modelo parte de la media uniforme de los pesos de dos bodies anteriores (VadymPikulyk/zils-lite-dh2 y qhoenix/zils-lite-decision-avg-abc), ambos bajo licencia Apache-2.0, y aplica una interpolación de pesos de 0,75 x F + 0,25 x start, donde F es la media uniforme de tres ejecuciones LoRA de rango 32. Con 852.985.920 parámetros (~0,85B) y un tamaño de repositorio de 1,7 GB en BF16, es un modelo compacto pensado para inferencia ligera y para participar en el mecanismo de evaluación del subnet.

Su relevancia es fundamentalmente de nicho: no es un modelo de propósito general, sino un artefacto dentro de un pipeline competitivo de Bittensor donde los modelos se evalúan mediante exámenes de decisión. Para desarrolladores e investigadores interesados en el ecosistema Zils o en técnicas de model soup y LoRA merging, este repositorio documenta un caso concreto de composición de pesos con licencia permisiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-0.8B), con torre de vision heredada del padre |
| Parametros totales | 852.985.920 (~0,85B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen/Qwen3.5-0.8B, un transformer de aproximadamente 0,85B parámetros. El modelo se construye mediante una técnica de "soup" de pesos: el punto de partida (`start`) es la media uniforme de los pesos de dos bodies previos del soup d3-lite del 14 de noviembre de 2026, y el resultado final es la interpolación 0,75 x F + 0,25 x start, donde F es la media uniforme de tres ejecuciones de LoRA de rango 32 (learning rate 5e-5, una época cada una, semillas distintas), cada una fusionada en el `start`. Los pesos de lenguaje se entrenan, mientras que la torre de visión se hereda del modelo padre.

Los datos de entrenamiento constan de aproximadamente 46.700 filas de ítems de decisión en formato examen, generados con la receta pública de autoría de Zils (`scripts/author_exam.py`) por Claude Opus y por un modelo abierto local, a partir de filas de datasets públicos. Para las familias de tareas conocidas se usaron splits de entrenamiento; para las tareas de nuevo dominio se emplearon filas de los pools públicos listados en la receta (archivos de tareas de BIG-bench y splits de otros datasets públicos, mayoritariamente de validación/test reservados), excluyendo las tareas de BIG-bench usadas en los exámenes semilla públicos. No se usaron ítems de exámenes del validador, ni ítems de exámenes semilla públicos, ni datos de clientes. No se documenta explícitamente una fase de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en formato de decisión (decision-model), orientado a ítems tipo examen.
- Capacidad de visión heredada de la torre del modelo padre Qwen/Qwen3.5-0.8B.
- Entrenamiento específico en familias de tareas conocidas y tareas de nuevo dominio definidas en la receta de autoría de Zils.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; los idiomas no están declarados.
- Capacidades especiales (thinking mode, audio): no disponible en la información proporcionada.

## Casos de uso

- Evaluación en el subnet 127 de Bittensor: el modelo actúa como body candidato en el pool de soups d3-lite, donde se somete a exámenes de decisión para medir su rendimiento frente a otros bodies del ecosistema.
- Investigación en model soups: sirve como caso de estudio reproducible de interpolación de pesos (0,75 x F + 0,25 x start) combinada con LoRA merging de rango 32, útil para estudiar cómo se comportan estas técnicas en modelos de menos de 1B parámetros.
- Clasificación y decisión sobre ítems tipo examen: dado su entrenamiento específico en ítems de decisión, puede emplearse para tareas de elección entre opciones en dominios definidos por las familias de tareas de Zils.
- Prototipado ligero con visión: al heredar la torre de visión del padre, permite experimentar con tareas multimodales básicas en entornos con recursos limitados.
- Base para nuevos fine-tunes en el ecosistema Zils: su licencia Apache-2.0 y su tamaño compacto lo hacen adecuado como punto de partida para otros bodies del pool.
- Despliegue en hardware de consumo para pruebas: con ~0,85B parámetros en BF16 (1,7 GB), cabe en GPUs de consumo para experimentación e inferencia de baja latencia.
- Estudio de linaje de pesos: permite analizar la trazabilidad y el impacto de los bodies predecesores (zils-lite-dh2 y zils-lite-decision-avg-abc) en el rendimiento final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 1,7-2 GB solo para pesos, más overhead de activaciones y contexto; en la práctica, entre 3 y 4 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: alrededor de 1 GB para pesos; en 4 bits, en torno a 0,5 GB (las cuantizaciones no están publicadas en el repo, habría que generarlas).
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para BF16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son válidas, aunque las de gama alta quedan sobredimensionadas para este tamaño.
- Cabe en GPU de consumo: sí, en la mayoría de GPUs consumer modernas con 6 GB o más de VRAM.
- Opciones de despliegue: vLLM, llama.cpp (previa conversión a GGUF), Ollama (previa conversión), TGI y transformers con PyTorch.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño, se espera una latencia baja en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| zils-lite-lxs3i75 | ~0,85B | no disponible | Apache-2.0 | Hugging Face | Fine-tune de decisión para Zils d3-lite |
| Qwen/Qwen3.5-0.8B | ~0,8B | no disponible | no disponible en esta ficha | Hugging Face | Modelo base del que deriva |
| VadymPikulyk/zils-lite-dh2 | no disponible | no disponible | Apache-2.0 | Hugging Face | Body predecesor del soup |
| qhoenix/zils-lite-decision-avg-abc | no disponible | no disponible | Apache-2.0 | Hugging Face | Body predecesor del soup |

No se dispone de datos de rendimiento comparativo (benchmarks) entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo de nicho: está diseñado específicamente para el pool de soups d3-lite y los exámenes de decisión de Zils; su utilidad fuera de ese ecosistema es limitada.
- Idiomas no declarados: no se especifica qué lenguas soporta, lo que dificulta evaluar su idoneidad multilingüe.
- Longitud de contexto no documentada: no se indica la ventana de contexto, un dato crítico para planificar aplicaciones.
- Riesgo de alucinación: como todo modelo generativo de pequeño tamaño, puede producir respuestas incorrectas o inventadas, especialmente fuera de las familias de tareas de entrenamiento.
- Sesgos: no se documentan análisis de sesgo; los datos provienen de datasets públicos y de ítems generados por modelos, lo que puede introducir sesgos de esos orígenes.
- Restricciones de licencia: los pesos son Apache-2.0, pero el repositorio solo contiene pesos; deben verificarse los términos de los datasets de origen antes de reutilizarlos.
- Sin garantías de producción: no hay benchmarks publicados, pipeline declarado ni métricas de latencia, por lo que no se recomienda su uso en producción sin una evaluación propia.
- Fecha de creación futura (2026-11-15): el registro indica una fecha posterior a la actual, lo que conviene tener en cuenta al evaluar la madurez y el soporte del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/Charlie320/zils-lite-lxs3i75
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Body predecesor: https://huggingface.co/VadymPikulyk/zils-lite-dh2
- Body predecesor: https://huggingface.co/qhoenix/zils-lite-decision-avg-abc
