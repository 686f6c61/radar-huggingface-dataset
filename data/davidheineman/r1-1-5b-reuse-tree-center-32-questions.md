# davidheineman/r1-1.5b-reuse-tree-center-32-questions

## Resumen

Este repositorio contiene un adaptador LoRA entrenado sobre el modelo base deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B, un transformer denso de 1.500 millones de parámetros destilado de DeepSeek-R1. El adaptador forma parte de un experimento de investigación sobre reutilización de datos en reinforcement learning (etiquetado como "science-of-rl-data"), y su nombre indica que se trata de un "teacher" final para una configuración de tipo "Tree center" con un pool de 32 preguntas y 4.096 respuestas de entrenamiento.

No es un modelo de propósito general ni un lanzamiento de producto: es un artefacto de experimentación académica que solo tiene sentido cargado junto al modelo base mediante PEFT. El repositorio ocupa aproximadamente 0,1 GB, lo que corresponde al peso del adaptador y no a los pesos completos del modelo.

Su relevancia es limitada fuera del contexto del experimento: sirve para reproducir o auditar una configuración concreta de entrenamiento con RL sobre un pool reducido de preguntas, no para despliegues en producción. No se han publicado resultados de benchmarks ni detalles sobre la composición del dataset más allá de lo indicado en la model card.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base DeepSeek-R1-Distill-Qwen-1.5B) con adaptador LoRA |
| Parámetros totales | 1.500 millones (modelo base); adaptador LoRA de tamaño no disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT); modelo base en safetensors |

## Arquitectura y entrenamiento

El adaptador se aplica sobre DeepSeek-R1-Distill-Qwen-1.5B, un modelo denso de la familia Qwen2 destilado por DeepSeek a partir de su modelo de razonamiento R1. El adaptador en sí es un LoRA de bajo rango cargado mediante la librería PEFT, por lo que no modifica la arquitectura del modelo base, sino que añade matrices de bajo rango en determinadas capas.

Según la model card, se trata de "one final LoRA teacher for Tree center, trained for 4,096 responses with a 32-question pool". Es decir, el entrenamiento se realizó con reinforcement learning sobre un conjunto muy reducido de 32 preguntas y 4.096 respuestas, en el marco de un estudio sobre reutilización de datos. No se especifican el algoritmo de RL, la composición del dataset, el número de tokens vistos ni si hubo fases de SFT o DPO. La etiqueta "science-of-rl-data" sugiere que el objetivo es estudiar cómo se comporta el aprendizaje cuando se reutilizan los mismos datos repetidamente.

## Capacidades

- Generación de texto autoregresiva heredada del modelo base DeepSeek-R1-Distill-Qwen-1.5B.
- Razonamiento de tipo "thinking" mediante etiquetas think, propias de la destilación de R1.
- Resolución de problemas matemáticos y de lógica de complejidad media, limitada por el tamaño de 1,5B.
- Generación de código básico e intermedio.
- Capacidad multilingüe heredada del modelo base (no documentada en este repositorio).
- El adaptador está especializado en el régimen de entrenamiento descrito (32 preguntas, 4.096 respuestas), por lo que sus capacidades fuera de ese dominio no están caracterizadas.
- No se documenta soporte de tool calling, function calling ni comportamiento agéntico específico en este repositorio.

## Casos de uso

- Reproducción de experimentos de RL: cargar el adaptador junto al modelo base para replicar la configuración "Tree center" con 32 preguntas y comparar con otras variantes del mismo estudio.
- Investigación sobre reutilización de datos: analizar cómo afecta repetir el mismo pool de preguntas durante 4.096 respuestas al comportamiento del modelo, midiendo sobreajuste o colapso de diversidad.
- Auditoría de adaptadores LoRA: inspeccionar el adaptador con herramientas de PEFT para estudiar rangos, capas afectadas y magnitud de los deltas respecto al modelo base.
- Evaluación de "teachers" destilados: usar este adaptador como profesor en un pipeline de destilación hacia modelos más pequeños dentro del mismo proyecto de investigación.
- Estudio de razonamiento con etiquetas think: comparar las trazas de razonamiento generadas por el adaptador frente al modelo base sin adaptar en las 32 preguntas del pool.
- Docencia y experimentación académica: servir como ejemplo práctico de entrenamiento con RL y PEFT sobre un modelo de 1,5B que cabe en hardware modesto.
- No se recomienda su uso en producción, atención al cliente ni generación de código real, dado que no hay evaluación publicada de su calidad fuera del experimento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa aproximadamente 0,1 GB; el modelo base de 1,5B en precisión FP16 requiere unos 3 GB de VRAM, y en cuantización de 4 bits puede bajar a menos de 1,5 GB.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM, como RTX 3050, RTX 4060, RTX 3060 o superiores; también funciona en A100, H100 y L4 para despliegues por lotes.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas modernas con al menos 4 GB de VRAM.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador; llama.cpp u Ollama solo si se fusiona el adaptador con el modelo base y se convierte a GGUF; vLLM y TGI admiten adaptadores LoRA de forma nativa en algunas versiones.
- Latencia y throughput: no disponibles; dependen del hardware y del backend, aunque por el tamaño del modelo se esperan decenas de tokens por segundo en GPU consumer.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este adaptador (sobre R1-Distill-Qwen-1.5B) | 1,5B + LoRA | No disponible | No disponible | Hugging Face, 0 descargas |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1,5B | 32.768 tokens (según el modelo base) | MIT (según el modelo base) | Hugging Face, ampliamente utilizado |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens | Apache 2.0 | Hugging Face |
| Llama-3.2-1B-Instruct | 1,2B | 128.000 tokens | Llama 3.2 Community License | Hugging Face |

La comparación con el modelo base es la más relevante: este adaptador añade un ajuste específico para un experimento de RL, mientras que el modelo base es un destilado de razonamiento de uso general con licencia MIT. Frente a alternativas como Qwen2.5-1.5B-Instruct o Llama-3.2-1B-Instruct, el modelo base destaca por su modo de razonamiento explícito, pero este adaptador concreto no aporta mejoras documentadas más allá del experimento.

## Limitaciones y advertencias

- No hay licencia declarada en el repositorio, lo que impide determinar si se permite uso comercial; hay que consultar la licencia del modelo base (MIT) y asumir que el adaptador podría no heredarla.
- El adaptador está entrenado sobre solo 32 preguntas, por lo que es muy probable un sobreajuste severo a ese pool y una generalización pobre fuera de él.
- No se han publicado evaluaciones de calidad, seguridad ni sesgos; se desconoce su comportamiento en dominios ajenos al experimento.
- Riesgo elevado de alucinación y de trazas de razonamiento degeneradas, dado el régimen de entrenamiento con RL sobre datos repetidos.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de uso comunitario ni mantenimiento.
- No se documentan idiomas soportados; la cobertura multilingüe depende enteramente del modelo base.
- No apto para producción sin una evaluación exhaustiva previa y sin aclarar la licencia.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/davidheineman/r1-1.5b-reuse-tree-center-32-questions
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Repositorio de PEFT: https://github.com/huggingface/peft
- Paper de DeepSeek-R1: https://arxiv.org/abs/2501.12948
