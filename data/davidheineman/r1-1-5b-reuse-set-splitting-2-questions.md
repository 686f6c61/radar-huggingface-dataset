# davidheineman/r1-1.5b-reuse-set-splitting-2-questions

## Resumen

Este repositorio contiene un adaptador LoRA entrenado sobre el modelo base deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B, un transformer decoder-only de 1.500 millones de parametros destilado a partir de DeepSeek-R1. El adaptador forma parte de un estudio sobre ciencia de los datos de aprendizaje por refuerzo (science-of-rl-data), concretamente un experimento sobre reutilizacion de datos mediante la division de conjuntos ("set splitting") con un pool de dos preguntas y 4.096 respuestas de entrenamiento.

El autor, davidheineman, lo describe como un "LoRA teacher" final para la tarea de Set splitting, lo que sugiere que su proposito es servir como modelo profesor en un pipeline de destilacion o generacion de datos sinteticos dentro de un experimento de investigacion. No es un modelo de proposito general pensado para produccion, sino un artefacto de investigacion que documenta una ablacion concreta sobre como la reutilizacion de un conjunto de datos muy pequeno afecta al comportamiento del modelo.

Por su naturaleza (adaptador PEFT de 0,1 GB sobre un base de 1,5B), su relevancia es acotada: interesa a quienes investigan el impacto de la composicion y reutilizacion de datos en RL, y a quienes quieran reproducir el experimento. No dispone de model card extendida, licencia declarada ni idiomas especificados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-1.5B, base destilado de DeepSeek-R1) con adaptador LoRA (PEFT) |
| Parametros totales | 1.500 millones en el modelo base; el adaptador LoRA anade un numero no disponible de parametros entrenables |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el base DeepSeek-R1-Distill-Qwen-1.5B soporta 32.768 tokens, segun la familia Qwen2.5, aunque no se confirma en esta ficha) |
| Tipos de cuantizacion | no disponible; el adaptador se distribuye en safetensors y puede combinarse con el base en fp16/bf16, 8-bit o 4-bit mediante bitsandbytes |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el base en safetensors |

## Arquitectura y entrenamiento

El adaptador se aplica sobre DeepSeek-R1-Distill-Qwen-1.5B, un modelo Qwen2.5 de 1,5B parametros afinado por DeepSeek mediante destilacion de trazas de razonamiento de DeepSeek-R1. La arquitectura subyacente es un transformer decoder-only con atencion causal, RoPE y capas densas (no MoE). El adaptador es un LoRA gestionado con la libreria PEFT, con rango y alpha no especificados en la informacion disponible.

El entrenamiento del adaptador se enmarca en un experimento de "data reuse" con "set splitting": se entreno durante 4.096 respuestas sobre un pool de solo dos preguntas, un regimen de reutilizacion extrema de datos. No se detallan en la model card el dataset, la composicion, el numero de tokens ni si hubo RLHF, DPO o GRPO; el tag reinforcement-learning sugiere un proceso de RL, pero los detalles no estan disponibles. Tampoco se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto autoregresiva sobre el modelo base DeepSeek-R1-Distill-Qwen-1.5B.
- Razonamiento paso a paso heredado de la destilacion de DeepSeek-R1 (etiquetas think en el base).
- Especializacion experimental en la tarea de "Set splitting" con un pool de dos preguntas, segun la descripcion del autor.
- Capacidad de actuar como "LoRA teacher" en pipelines de generacion de datos o destilacion dentro del experimento.
- Soporte de tool calling / function calling: no documentado en la informacion disponible (el base Qwen2.5 lo soporta, pero no se confirma para este adaptador).
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas.
- Capacidades especiales (vision, audio): no disponibles.

## Casos de uso

- Reproduccion de experimentos de ciencia de datos de RL: cargar el adaptador con PEFT sobre el base para replicar la ablacion de reutilizacion de datos con dos preguntas y 4.096 respuestas.
- Generacion de datos sinteticos como modelo profesor: usar el adaptador como "teacher" para producir respuestas de razonamiento sobre la tarea de Set splitting y alimentar un pipeline de destilacion.
- Estudio de sobreajuste y reutilizacion: analizar como un pool de solo dos preguntas afecta a la diversidad y calidad de las salidas, comparando con adaptadores entrenados con pools mayores.
- Evaluacion de metodologias de set splitting: emplear el adaptador como referencia en experimentos que dividen conjuntos de datos de entrenamiento en subconjuntos disjuntos.
- Investigacion sobre LoRA en modelos pequenos: medir el efecto de adaptadores de bajo rango sobre un base de 1,5B en tareas acotadas.
- Docencia y formacion: ejemplo didactico de como se entrena, publica y carga un adaptador PEFT sobre un modelo de razonamiento destilado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el base de 1,5B en fp16 ocupa aproximadamente 3 GB de pesos; en 8-bit unos 1,5-2 GB; en 4-bit alrededor de 1 GB. El adaptador LoRA anade una cantidad marginal (repo de 0,1 GB).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 24 GB, asi como A100/H100 para lotes grandes o despliegue multi-usuario.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas de VRAM en cuantizacion 4-bit.
- Opciones de despliegue: transformers + PEFT (ruta oficial documentada en la model card); tambien es posible fusionar el adaptador en el base y servir con vLLM, TGI o llama.cpp/Ollama tras conversion a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| davidheineman/r1-1.5b-reuse-set-splitting-2-questions | 1,5B (base) + LoRA | no disponible | Adaptador PEFT de investigacion | no disponible | Hugging Face (0 descargas) |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1,5B | 32.768 tokens (familia Qwen2.5) | Modelo completo de razonamiento destilado | MIT (segun el repo original) | Hugging Face, ampliamente usado |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens | Modelo instruct generalista | Apache 2.0 | Hugging Face |
| deepseek-ai/DeepSeek-R1-Distill-Llama-8B | 8B | 131.072 tokens | Modelo completo de razonamiento destilado | MIT (segun el repo original) | Hugging Face |

El adaptador no es directamente comparable en rendimiento con los modelos completos porque su entrenamiento esta restringido a un pool de dos preguntas y su proposito es experimental; los datos de benchmarks de las alternativas no se incluyen aqui por no estar en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado sobre un pool de solo dos preguntas con 4.096 respuestas: riesgo alto de sobreajuste y de respuestas repetitivas o poco diversas fuera de ese dominio.
- No es un modelo de proposito general; no se recomienda su uso en produccion ni en tareas distintas a las del experimento.
- Licencia no declarada: no se puede asumir uso comercial permitido; consultar con el autor antes de cualquier uso mas alla de la investigacion.
- Idiomas no especificados: se desconoce el soporte multilingue real del adaptador.
- Riesgo de alucinacion inherente al modelo base destilado, agravado por el entrenamiento acotado.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- Requiere cargar el modelo base DeepSeek-R1-Distill-Qwen-1.5B por separado; el adaptador por si solo no es utilizable.
- Sin descargas ni likes en el momento de la consulta: no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/davidheineman/r1-1.5b-reuse-set-splitting-2-questions
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Repositorio de DeepSeek-R1: https://github.com/deepseek-ai/DeepSeek-R1
- Libreria PEFT: https://github.com/huggingface/peft
- Libreria Transformers: https://github.com/huggingface/transformers
