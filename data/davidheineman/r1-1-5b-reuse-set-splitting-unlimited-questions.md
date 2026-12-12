# davidheineman/r1-1.5b-reuse-set-splitting-unlimited-questions

## Resumen

Este repositorio contiene un adaptador LoRA (PEFT) entrenado sobre el modelo base deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B, un transformer denso de 1.500 millones de parámetros destilado por DeepSeek a partir de su familia R1 y de la arquitectura Qwen2.5. El adaptador lo publica el usuario davidheineman dentro de una línea de trabajo etiquetada como "science-of-rl-data", orientada al estudio empírico del uso y reutilización de datos en el entrenamiento con refuerzo. El nombre del artefacto, "Data reuse — Set splitting — unlimited questions", indica que el objetivo es una tarea concreta de partición de conjuntos (set splitting) entrenada con 4.096 respuestas y un pool ilimitado de preguntas.

La relevancia de este modelo no reside en su rendimiento como asistente general, sino en su valor como pieza de investigación: es un "teacher" LoRA final de un experimento sobre cómo influye la estrategia de generación de datos (preguntas ilimitadas frente a conjuntos fijos) en el aprendizaje por refuerzo. El repositorio ocupa aproximadamente 0,1 GB y no registra descargas ni interacciones, lo que sugiere un artefacto de difusión limitada y de carácter experimental.

Dado que se trata de un adaptador sobre un modelo base de 1,5B, hereda las capacidades y limitaciones de DeepSeek-R1-Distill-Qwen-1.5B, incluyendo su ventana de contexto y su formato de razonamiento con etiquetas think. No se dispone de información publicada sobre licencia, idiomas soportados ni métricas de evaluación específicas de este adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5) con adaptador LoRA sobre DeepSeek-R1-Distill-Qwen-1.5B |
| Parametros totales | 1.500 millones (modelo base); el adaptador LoRA añade un número no especificado de parámetros entrenables |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base; no confirmada) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantización depende del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye mediante PEFT (LoRA) sobre deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B, un modelo destilado de la familia DeepSeek-R1 que emplea la arquitectura Qwen2.5 y está diseñado para generar cadenas de razonamiento. El adaptador en sí no modifica la arquitectura del transformer: añade matrices de bajo rango en determinadas capas, de modo que los pesos base permanecen congelados y solo se entrenan los parámetros del adaptador.

Según la model card, el entrenamiento se realizó "para la tarea Set splitting, con 4.096 respuestas y un pool ilimitado de preguntas". Se enmarca en la etiqueta "science-of-rl-data" y "reinforcement-learning", lo que apunta a un proceso de ajuste por refuerzo (probablemente con recompensas verificables sobre la tarea de partición de conjuntos) en el que se estudia la reutilización de datos. No se especifican hiperparámetros, número de pasos, composición del dataset, ni si hubo fases de RLHF o DPO adicionales.

## Capacidades

- Generación de texto y razonamiento paso a paso, heredados del modelo base DeepSeek-R1-Distill-Qwen-1.5B, que emplea etiquetas think para las cadenas de razonamiento.
- Resolución de la tarea específica de set splitting (partición de conjuntos) para la que fue entrenado el adaptador.
- Razonamiento matemático y lógico básico, limitado por el tamaño de 1,5B del modelo base.
- Generación de código y texto en varios idiomas, en la medida en que lo soporte el modelo base (no confirmado para el adaptador).
- Soporte de tool calling y function calling: no confirmado en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas; el modelo base está orientado a razonamiento, pero el adaptador se especializa en una tarea acotada.
- Capacidades especiales (visión, audio): no disponibles.

## Casos de uso

- Investigación sobre reutilización de datos en RL: el adaptador sirve como "teacher" de referencia para comparar estrategias de generación de preguntas (pool ilimitado frente a conjuntos fijos) en experimentos de ciencia de datos de RL.
- Evaluación de técnicas de destilación con LoRA: permite reproducir el pipeline PEFT sobre DeepSeek-R1-Distill-Qwen-1.5B y medir el efecto de un adaptador especializado en una tarea concreta.
- Generación de ejemplos sintéticos para set splitting: el modelo puede producir resoluciones de partición de conjuntos que se usen como datos de entrenamiento o de validación en pipelines posteriores.
- Estudio de currículos de entrenamiento: al estar entrenado con 4.096 respuestas y un pool ilimitado de preguntas, es útil para analizar cómo escala el rendimiento con la diversidad de preguntas.
- Pruebas de infraestructura de inferencia con PEFT: sirve para validar despliegues con `peft` + `transformers`, vLLM o TGI que carguen adaptadores sobre un modelo base pequeño.
- Docencia y experimentación de bajo coste: al ocupar 0,1 GB y apoyarse en un modelo de 1,5B, permite experimentar con RL y LoRA en hardware modesto.
- Comparación de adaptadores en tareas acotadas: útil como baseline especializado frente a otros LoRA de la misma familia de experimentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1,5B en FP16 requiere aproximadamente 3 GB de VRAM; en cuantización de 8 bits, alrededor de 2 GB; en 4 bits, en torno a 1-1,5 GB. El adaptador LoRA añade una sobrecarga mínima (repo de 0,1 GB).
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para FP16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes. Para cuantización 4 bits, cabe en GPUs de gama de entrada.
- Cabe en GPU de consumo: sí, en la mayoría de GPUs de consumo modernas (RTX 3060 en adelante) e incluso en algunas integradas con suficiente memoria compartida.
- Opciones de despliegue: `transformers` + `peft` (según el ejemplo de la model card), vLLM con soporte de adaptadores LoRA, TGI, llama.cpp/Ollama (requiere fusionar el adaptador con el modelo base y convertir a GGUF).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| davidheineman/r1-1.5b-reuse-set-splitting-unlimited-questions | 1,5B (base) + LoRA | No disponible | Adaptador LoRA especializado | No disponible | Hugging Face (0 descargas) |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1,5B | No disponible en esta ficha | Modelo base destilado | No disponible en esta ficha | Hugging Face |
| Qwen2.5-1.5B | 1,5B | No disponible en esta ficha | Transformer denso | No disponible en esta ficha | Hugging Face |

La comparación con alternativas de la misma categoría (adaptadores LoRA de investigación sobre modelos de 1,5B) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El adaptador está especializado en la tarea de set splitting; su rendimiento en tareas generales puede degradarse respecto al modelo base.
- Riesgo de alucinación inherente a los modelos de 1,5B, especialmente en razonamiento complejo y contextos largos.
- No se dispone de información sobre sesgos conocidos, licencia ni restricciones de uso comercial; es imprescindible verificar la licencia del modelo base y del adaptador antes de un uso en producción.
- El repositorio no registra descargas ni validación comunitaria, por lo que no hay evidencia externa de calidad o reproducibilidad.
- No se confirman idiomas soportados ni longitud de contexto del adaptador; se asumen los del modelo base, sin garantía.
- Uso previsto principalmente como artefacto de investigación; no se recomienda como asistente general sin una evaluación adicional.
- El entrenamiento con un pool ilimitado de preguntas puede introducir sesgos hacia la distribución de datos generada por el propio pipeline, no documentada.

## Enlaces

- Hugging Face: https://huggingface.co/davidheineman/r1-1.5b-reuse-set-splitting-unlimited-questions
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Repositorio PEFT: https://github.com/huggingface/peft
- Documentación de Transformers: https://huggingface.co/docs/transformers
