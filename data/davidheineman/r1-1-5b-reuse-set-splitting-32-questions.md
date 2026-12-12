# davidheineman/r1-1.5b-reuse-set-splitting-32-questions

## Resumen

Este repositorio contiene un adaptador LoRA entrenado sobre el modelo base deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B, un transformer denso de 1.500 millones de parametros derivado de Qwen2.5 y destilado a partir de DeepSeek-R1. El adaptador forma parte de un experimento de investigacion sobre la ciencia de los datos de aprendizaje por refuerzo (science-of-rl-data), concretamente un estudio sobre reutilizacion de datos y particion de conjuntos (set splitting) con un pool de 32 preguntas. El autor es davidheineman.

El modelo no es un modelo de proposito general ni un lanzamiento de produccion: es un artefacto de investigacion, un "teacher final" entrenado con 4.096 respuestas sobre un conjunto reducido de 32 preguntas. Su relevancia es metodologica, orientada a estudiar como la reutilizacion de datos y la division de conjuntos afectan al comportamiento del modelo durante el entrenamiento por refuerzo, no a ofrecer capacidades nuevas al publico general.

Dado que se trata de un adaptador PEFT de bajo rango sobre un modelo de 1.5B, su huella es pequena (0,1 GB en el repositorio) y su uso esta pensado para reproducir experimentos o analizar el efecto del entrenamiento, no para despliegues de atencion al cliente o generacion de codigo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5) con adaptador LoRA (PEFT) |
| Parametros totales | 1.500 millones (modelo base); parametros del adaptador no disponibles |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador LoRA); modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 1.500 millones de parametros de la familia Qwen2.5, destilado por DeepSeek a partir de su modelo de razonamiento R1. Sobre el se aplica un adaptador LoRA de bajo rango entrenado con PEFT. El adaptador corresponde a un "final LoRA teacher" para la tarea de Set splitting, entrenado con 4.096 respuestas generadas sobre un pool de 32 preguntas.

El entrenamiento se enmarca en la linea de investigacion science-of-rl-data, que estudia como la composicion, reutilizacion y particion de los datos de entrenamiento por refuerzo afectan al rendimiento. No se documentan en la model card detalles sobre la composicion del dataset, el algoritmo de RL empleado (PPO, GRPO, etc.), la presencia de RLHF/DPO adicional ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. Toda esa informacion figura como no disponible.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base DeepSeek-R1-Distill-Qwen-1.5B.
- Razonamiento multi-paso orientado a tareas de tipo Set splitting (particion de conjuntos), que es la tarea para la que se entreno el adaptador.
- Capacidad de generar cadenas de razonamiento con etiquetas think, heredadas del modelo base destilado de R1.
- Soporte de tool calling y function calling: no confirmado para este adaptador; depende del modelo base.
- Capacidades de agente y multi-step reasoning: no documentadas especificamente para este adaptador.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (vision, audio, thinking mode explicito): no disponibles; el thinking mode se hereda del base si este lo soporta.

## Casos de uso

- Reproduccion de experimentos de ciencia de datos de RL: cargar el adaptador con PEFT sobre el modelo base para replicar el estudio de reutilizacion de datos y particion de conjuntos con 32 preguntas, comparando el comportamiento del "teacher" con otras variantes del experimento.
- Analisis de sobreajuste a pools pequenos: el adaptador se entreno sobre solo 32 preguntas, por lo que sirve para estudiar como un modelo memoriza o generaliza ante conjuntos de entrenamiento minimos.
- Investigacion sobre destilacion de razonamiento: evaluar como un adaptador LoRA sobre un modelo destilado de R1 modifica las cadenas de razonamiento en tareas de particion de conjuntos.
- Generacion de datos sinteticos para tareas de Set splitting: usar el adaptador como generador de respuestas de referencia en un pipeline de destilacion o evaluacion.
- Educacion e investigacion academica: material para cursos o papers sobre RLHF/RL y reutilizacion de datos, dado su caracter de artefacto reproducible y su tamano reducido.
- Pruebas de infraestructura PEFT: validar pipelines de carga de adaptadores LoRA con transformers y peft en entornos de investigacion con recursos limitados (cabe en una GPU consumer).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1.5B en fp16 requiere aproximadamente 3 GB; en cuantizacion de 8 bits, alrededor de 1,5-2 GB; en 4 bits, en torno a 1 GB. El adaptador LoRA anade una huella minima (repo de 0,1 GB).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4060 Ti, RTX 4090) es suficiente; tambien A100/H100 para lotes grandes o estudios comparativos.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 6 GB o mas de VRAM.
- Opciones de despliegue: transformers + peft (metodo documentado en la model card); vLLM, llama.cpp u Ollama requeririan fusionar el adaptador con el modelo base previamente, ya que no cargan adaptadores PEFT de forma nativa en todos los casos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| davidheineman/r1-1.5b-reuse-set-splitting-32-questions (este) | 1.5B (base) + LoRA | No disponible | No disponible | Hugging Face |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B (base) | 1.5B | No disponible en esta ficha | No disponible | Hugging Face |
| Adaptadores LoRA de la misma linea science-of-rl-data (otras variantes del autor) | 1.5B (base) + LoRA | No disponible | No disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada; la comparacion se limita a parametros y disponibilidad.

## Limitaciones y advertencias

- Artefacto de investigacion: no es un modelo de proposito general; su entrenamiento con 32 preguntas y 4.096 respuestas lo hace propenso a sobreajuste y a un rendimiento limitado fuera de la tarea de Set splitting.
- Sesgos conocidos: no documentados, pero hereda los del modelo base DeepSeek-R1-Distill-Qwen-1.5B, que no se detallan en la informacion disponible.
- Riesgo de alucinacion: presente, como en cualquier modelo generativo; el entrenamiento con un pool minimo de preguntas puede incrementar la memorizacion y reducir la generalizacion.
- Limitaciones de contexto e idioma: no disponibles; dependen del modelo base.
- Restricciones de licencia: la licencia no esta declarada en la informacion proporcionada, por lo que no se puede confirmar el uso comercial. Se recomienda verificar la licencia del modelo base antes de cualquier despliegue.
- Caveat para produccion: no apto para produccion sin validacion exhaustiva; el adaptador no documenta evaluaciones, benchmarks ni pruebas de robustez.

## Enlaces

- Hugging Face: https://huggingface.co/davidheineman/r1-1.5b-reuse-set-splitting-32-questions
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
