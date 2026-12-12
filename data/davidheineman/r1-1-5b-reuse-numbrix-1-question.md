# davidheineman/r1-1.5b-reuse-numbrix-1-question

## Resumen

Este repositorio contiene un adaptador LoRA (PEFT) construido sobre el modelo base deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B, un transformer decoder-only de 1.500 millones de parámetros desarrollado por DeepSeek y destilado del modelo R1. El adaptador ha sido entrenado por el usuario davidheineman en el marco de un experimento de investigación sobre reutilización de datos de entrenamiento en aprendizaje por refuerzo, etiquetado como "science-of-rl-data".

El propósito declarado del adaptador es servir como "profesor LoRA final" para la tarea Numbrix (un pasatiempo numérico similar al Sudoku), entrenado durante 4.096 respuestas con un pool de una sola pregunta. Se trata, por tanto, de un artefacto de investigación experimental y no de un modelo de propósito general: su utilidad está acotada al estudio de dinámicas de reutilización de datos y a la generación de respuestas sobre ese dominio concreto.

Por su naturaleza de adaptador LoRA sobre un modelo de 1,5B, el peso del repositorio es de aproximadamente 0,1 GB, lo que refleja únicamente los pesos del adaptador y no los del modelo base. No se dispone de información publicada sobre licencia, idiomas soportados ni resultados de evaluación, lo que limita su uso en producción sin una validación adicional por parte del integrador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con adaptador LoRA sobre DeepSeek-R1-Distill-Qwen-1.5B |
| Parametros totales | 1.500 millones (modelo base); adaptador LoRA de tamaño no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base; no confirmada en la informacion proporcionada) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el modelo base admite cuantizacion estandar de transformers, no confirmada aqui) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base en safetensors |
| Libreria | peft |
| Tamano del repositorio | 0,1 GB |
| Modelo base | deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B |
| Tarea | text-generation |

## Arquitectura y entrenamiento

El adaptador se aplica sobre DeepSeek-R1-Distill-Qwen-1.5B, un transformer decoder-only de la familia Qwen2 con 1.500 millones de parámetros, destilado por DeepSeek a partir de su modelo de razonamiento R1. El adaptador en sí es un LoRA (Low-Rank Adaptation) gestionado mediante la librería PEFT, que congela los pesos del modelo base e inyecta matrices de bajo rango en las capas de atención y proyección, reduciendo drásticamente el número de parámetros entrenables.

Según la model card, el adaptador se entrenó durante 4.096 respuestas con un pool de una sola pregunta, en el contexto de un experimento sobre reutilización de datos ("Data reuse — Numbrix — 1 question"). El autor lo describe como "un profesor LoRA final para Numbrix". No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO u optimización por refuerzo más allá de la etiqueta "reinforcement-learning" del repositorio. Tampoco se detallan innovaciones técnicas adicionales del adaptador.

## Capacidades

- Generación de texto autoregresiva heredada del modelo base DeepSeek-R1-Distill-Qwen-1.5B.
- Razonamiento de tipo cadena de pensamiento (el modelo base R1-Distill emplea etiquetas think para estructurar el razonamiento; el adaptador no documenta cambios al respecto).
- Resolución de la tarea Numbrix, dominio específico para el que fue entrenado el adaptador.
- Capacidad de razonamiento matemático y lógico heredada del modelo base, aunque no evaluada en este adaptador.
- Soporte de tool calling / function calling: no documentado para este adaptador.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (visión, audio, thinking mode explícito): no documentadas más allá del comportamiento heredado del modelo base.

## Casos de uso

- Investigación sobre reutilización de datos en RL: el adaptador sirve como artefacto reproducible para estudiar cómo afecta entrenar con un pool de una sola pregunta durante 4.096 respuestas a la calidad y diversidad de las salidas.
- Estudio de "profesores" LoRA en pipelines de destilación: puede emplearse como generador de respuestas de referencia sobre Numbrix para destilar conocimiento en modelos menores o en otros adaptadores.
- Experimentos de currículo de entrenamiento: al ser un adaptador pequeño (0,1 GB) sobre un base de 1,5B, permite iterar rápidamente sobre variantes de datos y comparar comportamientos sin reentrenar el modelo completo.
- Generación de soluciones de pasatiempos numéricos: uso acotado a la resolución de puzzles tipo Numbrix, con la advertencia de que no hay evaluación publicada de su precisión.
- Reproducción de experimentos de la literatura "science-of-rl-data": útil para investigadores que quieran replicar o extender el estudio del autor del adaptador.
- Docencia y demostraciones de PEFT: ejemplo práctico de cómo cargar un adaptador LoRA con `PeftModel.from_pretrained` sobre un modelo base de razonamiento de 1,5B en hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa aproximadamente 0,1 GB; el modelo base DeepSeek-R1-Distill-Qwen-1.5B requiere cargar sus pesos completos (unos 3 GB en fp16, ~1 GB en cuantización de 4 bits).
- VRAM estimada para inferencia: en torno a 3-4 GB en fp16 para el modelo base más el adaptador; en cuantización de 4 bits puede bajar a 1,5-2 GB aproximadamente (estimación basada en el tamaño del base, no confirmada en la información proporcionada).
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente para el modelo base en fp16; A100/H100 no son necesarias pero acelerarían el throughput.
- Cabe en GPU consumer: sí, previsiblemente en la mayoría de tarjetas con 4 GB o más.
- Opciones de despliegue: transformers + peft (documentado en la model card); vLLM, llama.cpp, Ollama o TGI requerirían fusionar el adaptador con el base o soporte específico de LoRA, no confirmado en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| davidheineman/r1-1.5b-reuse-numbrix-1-question | 1,5B (base) + LoRA | no disponible | Adaptador LoRA experimental | no disponible | Hugging Face (0 descargas) |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1,5B | no disponible en esta ficha | Modelo completo destilado | MIT (según el repositorio original de DeepSeek; no confirmado aquí) | Hugging Face, ampliamente utilizado |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens (versión Instruct estándar) | Modelo completo instruct | Apache 2.0 | Hugging Face |
| Llama-3.2-1B-Instruct | 1,2B | 128.000 tokens | Modelo completo instruct | Llama 3.2 Community License | Hugging Face |

La comparación es orientativa: el adaptador de este repositorio es un artefacto de investigación de nicho, mientras que las alternativas son modelos completos de propósito general. No se dispone de datos de rendimiento del adaptador para comparar numéricamente.

## Limitaciones y advertencias

- Artefacto experimental: entrenado con un pool de una sola pregunta y 4.096 respuestas, su generalización fuera de la tarea Numbrix es muy limitada.
- Sin evaluación publicada: no hay benchmarks, métricas de precisión ni comparaciones que permitan estimar su calidad real.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; debe verificarse antes de cualquier despliegue en producción.
- Idiomas no documentados: se desconoce qué idiomas maneja el adaptador más allá de lo heredado del modelo base.
- Riesgo de alucinación: al ser un modelo de 1,5B destilado, es propenso a errores en razonamientos largos y a inventar pasos en la resolución de puzzles.
- Sesgos: no documentados; hereda los sesgos del corpus de entrenamiento del modelo base, no analizados aquí.
- Contexto: la longitud de contexto efectiva del adaptador no está confirmada; debe validarse empíricamente antes de usarlo con prompts largos.
- Descargas y adopción nulas (0 descargas, 0 likes en el momento de la consulta): no hay comunidad que haya validado su funcionamiento.
- Repositorio pequeño (0,1 GB): contiene solo el adaptador, por lo que es imprescindible descargar el modelo base para su uso.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/davidheineman/r1-1.5b-reuse-numbrix-1-question
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Repositorio de DeepSeek-R1: https://github.com/deepseek-ai/DeepSeek-R1
- Librería PEFT: https://github.com/huggingface/peft
- Documentación de PEFT: https://huggingface.co/docs/peft
