# davidheineman/r1-1.5b-mopd-single-question-experts

## Resumen

`davidheineman/r1-1.5b-mopd-single-question-experts` es un adaptador LoRA publicado por el usuario David Heineman sobre el modelo base `deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B`. No se trata de un modelo entrenado desde cero, sino de un ajuste fino ligero (PEFT) que se carga sobre los pesos originales de DeepSeek. Su nombre sugiere que forma parte de un experimento de investigación sobre destilación con "expertos de una sola pregunta", dentro de la línea de trabajo etiquetada como `science-of-rl-data`.

El modelo base es un destilado de DeepSeek-R1 sobre Qwen2.5-1.5B, una arquitectura transformer densa de aproximadamente 1.500 millones de parámetros con capacidades de razonamiento (etiquetas think) heredadas del proceso de destilación. El adaptador añade un ajuste específico orientado a tareas de razonamiento, pero no se documentan en la model card los datos exactos de entrenamiento ni los hiperparámetros utilizados.

La relevancia de esta ficha es limitada: se trata de un artefacto de investigación con 0 descargas y 0 likes en el momento de la consulta, sin licencia declarada y sin benchmarks publicados. Es útil principalmente para quien quiera reproducir o inspeccionar el experimento de destilación, no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5-1.5B) + adaptador LoRA (PEFT) |
| Parametros totales | ~1.500 millones (modelo base) + adaptador LoRA (rango no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (el base Qwen2.5-1.5B soporta hasta 32.768 tokens, segun el modelo original) |
| Tipos de cuantizacion | No especificados para el adaptador; el base admite cuantizacion estandar (GGUF, AWQ, GPTQ) por ser safetensors |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `DeepSeek-R1-Distill-Qwen-1.5B`, un modelo denso de la familia Qwen2.5 con aproximadamente 1.500 millones de parámetros. DeepSeek destiló las capacidades de razonamiento de R1 en este modelo mediante fine-tuning supervisado sobre trazas de razonamiento generadas por el modelo grande, lo que le confiere la capacidad de emitir cadenas de pensamiento entre etiquetas think antes de responder.

El adaptador LoRA de `davidheineman` se enmarca en un experimento llamado "Distillation with single-question experts" (destilación con expertos de una sola pregunta). La idea, según el nombre, parece consistir en entrenar estudiantes LoRA sobre preguntas individuales o subconjuntos muy reducidos y comparar su comportamiento con un estudiante final agregado. La model card no detalla el número de tokens de entrenamiento, la composición del dataset, el rango del LoRA, la tasa de aprendizaje ni si se usó RLHF o DPO. Tampoco se documenta ninguna innovación técnica adicional más allá del propio esquema de destilación.

## Capacidades

- Generación de texto y razonamiento paso a paso heredado del modelo base DeepSeek-R1-Distill-Qwen-1.5B (etiquetas think).
- Resolución de problemas matemáticos y de lógica de complejidad media, limitada por el tamaño de 1.5B del modelo base.
- Generación de código básico, aunque sin garantías específicas documentadas para el adaptador.
- Soporte de tool calling: no documentado en la model card; el base Qwen2.5 lo soporta de forma nativa, pero el adaptador no lo declara.
- Capacidades de agente y razonamiento multi-paso: no documentadas para el adaptador.
- Capacidades multilingües: no disponibles; el base Qwen2.5 es multilingüe, pero el adaptador no especifica idiomas.
- No se documentan capacidades de visión, audio ni modo thinking explícito más allá del heredado del base.

## Casos de uso

- Investigación sobre destilación de modelos: el adaptador sirve para reproducir y analizar el experimento "single-question experts", comparando el estudiante agregado con expertos individuales.
- Estudio de PEFT y LoRA: útil como ejemplo práctico de cómo se aplica un adaptador sobre un modelo de razonamiento de 1.5B con `peft` y `transformers`.
- Experimentos educativos de razonamiento: permite explorar cómo un ajuste ligero altera el comportamiento de un modelo destilado de R1 en tareas acotadas.
- Prototipado de bajo coste en GPU de consumo: al ser un adaptador de 0.1 GB sobre un base de 1.5B, se puede cargar en tarjetas con 6-8 GB de VRAM en cuantización de 4 bits.
- Análisis de sesgos y alucinación en destilados pequeños: sirve como caso de estudio para medir la degradación de razonamiento al reducir el tamaño y aplicar LoRA.
- Reproducibilidad de pipelines de evaluación: útil para integrar en suites de evaluación comparativa de adaptadores sobre el mismo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia del base en FP16: ~3 GB solo para pesos, más overhead de activaciones y KV cache (estimación típica de 4-6 GB en total para contextos moderados).
- VRAM estimada en cuantización de 4 bits: ~1-2 GB para el base; el adaptador LoRA añade un overhead mínimo.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A10, L4, A100 para despliegues con mayor concurrencia.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 8 GB o más en FP16, y en 6 GB o menos con cuantización de 4 bits.
- Opciones de despliegue: `transformers` + `peft` (recomendado por la model card), vLLM (con soporte de adaptadores LoRA), llama.cpp/Ollama (requiere fusionar el adaptador con el base y convertir a GGUF), TGI (soporte de adaptadores).
- Latencia y throughput estimados: no disponibles; dependerán del hardware y de la longitud de las cadenas de razonamiento generadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `davidheineman/r1-1.5b-mopd-single-question-experts` | ~1.5B + LoRA | No disponible | No disponible | Hugging Face (0 descargas) |
| `deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B` | ~1.5B | 32.768 tokens (base Qwen2.5) | MIT (según el modelo original) | Hugging Face, ampliamente usado |
| `Qwen/Qwen2.5-1.5B-Instruct` | ~1.5B | 32.768 tokens | Apache 2.0 | Hugging Face, muy popular |
| `deepseek-ai/DeepSeek-R1-Distill-Llama-8B` | ~8B | 128K tokens (base Llama 3.1) | Licencia Llama 3.1 | Hugging Face |

El adaptador no aporta mejoras documentadas frente al base; la comparativa se limita a la categoría de modelos de razonamiento pequeños. No hay datos de rendimiento del adaptador para comparar numéricamente.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial permitido; hay que contactar con el autor o consultar el modelo base.
- Sin benchmarks publicados: no hay evidencia de que el adaptador mejore al base en ninguna tarea.
- Repositorio con 0 descargas y 0 likes: probablemente un artefacto de investigación sin mantenimiento.
- Idiomas no especificados: el comportamiento multilingüe del adaptador es incierto.
- Riesgo de alucinación heredado del base de 1.5B, especialmente en tareas de razonamiento largo.
- El adaptador puede degradar el comportamiento general del base si se aplicó un ajuste muy específico (expertos de una sola pregunta).
- No se documenta soporte de tool calling ni de agentes; no asumir su disponibilidad en producción.
- El tamaño de 1.5B limita la profundidad de razonamiento frente a destilados de 7B u 8B.
- Fecha de creación futura (2026-12-11) en los metadatos: conviene verificar la integridad del repositorio antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/davidheineman/r1-1.5b-mopd-single-question-experts
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Repositorio DeepSeek-R1: https://github.com/deepseek-ai/DeepSeek-R1
- Paper DeepSeek-R1: https://arxiv.org/abs/2501.12948
- Librería PEFT: https://github.com/huggingface/peft
