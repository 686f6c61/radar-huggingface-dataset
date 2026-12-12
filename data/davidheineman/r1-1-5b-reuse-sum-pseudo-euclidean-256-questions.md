# davidheineman/r1-1.5b-reuse-sum-pseudo-euclidean-256-questions

## Resumen

Este repositorio contiene un adaptador LoRA (PEFT) sobre el modelo base deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B, un transformer decoder-only de 1.500 millones de parámetros derivado de Qwen2.5 y destilado a partir de DeepSeek-R1. El adaptador ha sido entrenado por el usuario davidheineman dentro de una línea de experimentación etiquetada como "science-of-rl-data", orientada a estudiar la reutilización de datos en el entrenamiento con aprendizaje por refuerzo.

El adaptador se denomina "Sum pseudo euclidean — 256 questions" y, según la model card, se entrenó con 4.096 respuestas generadas sobre un pool de 256 preguntas, actuando como "profesor" (teacher) final de un proceso de destilación o ajuste. No es un modelo autónomo: requiere cargar el modelo base de DeepSeek y aplicar el adaptador mediante la librería peft.

Su relevancia es acotada y de investigación: no se publican benchmarks, no se declara licencia ni idiomas, y el repositorio tiene 0 descargas, lo que indica un artefacto experimental más que un modelo listo para producción. Resulta útil como ejemplo reproducible de flujo LoRA sobre un modelo de razonamiento pequeño y para estudiar dinámicas de reutilización de datos en RL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (base DeepSeek-R1-Distill-Qwen-1.5B, familia Qwen2.5) |
| Parametros totales | 1.500 millones (modelo base); adaptador LoRA de tamaño no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT); requiere el modelo base en safetensors |

## Arquitectura y entrenamiento

El adaptador se aplica sobre DeepSeek-R1-Distill-Qwen-1.5B, un modelo denso de 1.500 millones de parámetros con arquitectura transformer decoder-only de la familia Qwen2.5, destilado por DeepSeek a partir de su modelo de razonamiento R1. El adaptador en sí es un LoRA entrenado con PEFT, por lo que solo modifica un subconjunto de matrices de las capas del modelo base, manteniendo congelados los pesos originales.

Según la model card, el entrenamiento consistió en 4.096 respuestas sobre un pool de 256 preguntas, en el contexto de un experimento de "data reuse" (reutilización de datos) con suma pseudo-euclídea como criterio de selección o agregación. El adaptador se describe como "one final LoRA teacher", lo que sugiere un rol de profesor en un esquema de destilación o de generación de datos sintéticos para un estudiante. No se detallan hiperparámetros, número de tokens, composición del dataset ni si hubo RLHF/DPO; esa información no está disponible.

## Capacidades

- Generación de texto condicionada al comportamiento aprendido durante el ajuste LoRA.
- Razonamiento de tipo cadena de pensamiento, heredado del modelo base DeepSeek-R1-Distill-Qwen-1.5B (que emplea etiquetas think en sus respuestas).
- Resolución de problemas aritméticos o de suma pseudo-euclídea, que es el dominio específico del adaptador.
- Capacidad de actuar como "teacher" para generar respuestas de referencia sobre un pool de preguntas.
- Soporte de tool calling y function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado específicamente para el adaptador.
- Capacidades multilingües: no disponible.
- Capacidades especiales (visión, audio, thinking mode explícito): no disponible más allá del comportamiento del modelo base.

## Casos de uso

- Investigación en reutilización de datos de RL: el adaptador sirve para reproducir experimentos sobre cómo reutilizar un pool pequeño de 256 preguntas y 4.096 respuestas, y medir su efecto en el comportamiento del modelo.
- Destilación de profesor a estudiante: al ser un "final LoRA teacher", puede emplearse para generar trayectorias de respuesta que alimenten el entrenamiento de un modelo más pequeño o de otro adaptador.
- Estudio de adaptadores LoRA sobre modelos de razonamiento pequeños: permite analizar cuánto cambia el comportamiento de un modelo de 1.500 millones de parámetros al aplicar un ajuste ligero en un dominio acotado.
- Generación de datos sintéticos para tareas de suma o aritmética: el adaptador puede producir respuestas etiquetadas sobre el dominio pseudo-euclídeo para construir datasets de evaluación.
- Reproducibilidad de pipelines PEFT: el código de carga con peft y transformers del README sirve como plantilla para integrar adaptadores en flujos de investigación.
- Evaluación comparativa de estrategias de data reuse: al existir variantes del mismo autor con distintos pools y criterios, permite comparar el impacto de cada configuración sobre el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1.500 millones de parámetros en fp16 requiere aproximadamente 3 GB de VRAM; en 8 bits, alrededor de 1,5-2 GB; en 4 bits, en torno a 1 GB. El adaptador LoRA añade una sobrecarga mínima (repo de 0,1 GB).
- GPU recomendadas: cualquier GPU consumer con al menos 4-6 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente; en entornos de servidor, A100 o H100 no son necesarias pero funcionan.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas modernas con 4 GB o más, especialmente con cuantización.
- Opciones de despliegue: transformers + peft (flujo documentado en la model card); vLLM, llama.cpp, Ollama y TGI no están documentados para este adaptador concreto y requerirían fusionar el LoRA con el modelo base.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| davidheineman/r1-1.5b-reuse-sum-pseudo-euclidean-256-questions (este) | 1.500 M (base) + LoRA | no disponible | no disponible | Hugging Face, 0 descargas |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B (base) | 1.500 M | no disponible en la informacion | no disponible en la informacion | Hugging Face, ampliamente usado |
| Qwen2.5-1.5B-Instruct | 1.500 M | 32.768 tokens (referencia de la familia Qwen2.5) | Apache 2.0 (referencia) | Hugging Face |
| DeepSeek-R1-Distill-Llama-8B | 8.000 M | no disponible | licencia de Llama (referencia) | Hugging Face |

La comparación directa con benchmarks no es posible porque el adaptador no publica métricas. Frente al modelo base, la diferencia es el ajuste LoRA en el dominio de suma pseudo-euclídea; frente a Qwen2.5-1.5B-Instruct, la diferencia principal es el modo de razonamiento destilado de R1 y el rol experimental del adaptador.

## Limitaciones y advertencias

- No se declara licencia, lo que impide determinar si el uso comercial está permitido; conviene contactar con el autor antes de cualquier uso en producción.
- No se documentan idiomas soportados; el comportamiento multilingüe es incierto.
- El adaptador está especializado en un dominio muy concreto (suma pseudo-euclídea con 256 preguntas) y puede degradar el rendimiento general del modelo base fuera de ese dominio.
- Riesgo de alucinación heredado del modelo base, especialmente en tareas de razonamiento largo con etiquetas think.
- No hay benchmarks publicados ni evaluación independiente; el repositorio tiene 0 descargas y 0 likes, lo que indica ausencia de validación por la comunidad.
- El adaptador requiere cargar el modelo base de DeepSeek; no es un artefacto autónomo y su despliegue en vLLM, llama.cpp u Ollama no está documentado.
- Al ser un artefacto de investigación sobre reutilización de datos, su comportamiento puede estar sobreajustado al pool de 256 preguntas y no generalizar.
- No se especifican sesgos conocidos; al heredar el modelo base, arrastra los sesgos de los datos de destilación de DeepSeek-R1, no documentados aquí.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/davidheineman/r1-1.5b-reuse-sum-pseudo-euclidean-256-questions
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Repositorio de DeepSeek-R1: https://github.com/deepseek-ai/DeepSeek-R1
- Librería PEFT: https://github.com/huggingface/peft
- Perfil del autor: https://huggingface.co/davidheineman
