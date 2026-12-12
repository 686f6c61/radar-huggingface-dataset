# davidheineman/r1-1.5b-reuse-min-division-sum-xor-unlimited-questions

## Resumen

Este repositorio contiene un adaptador LoRA denominado "Data reuse — Min division sum xor — unlimited questions", desarrollado por el usuario davidheineman sobre el modelo base deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B. No se trata de un modelo entrenado desde cero, sino de un ajuste fino mediante PEFT (Parameter-Efficient Fine-Tuning) orientado a un experimento de investigación sobre la ciencia de los datos en aprendizaje por refuerzo (etiqueta "science-of-rl-data"). El adaptador se ha entrenado con 4.096 respuestas generadas a partir de un pool ilimitado de preguntas relacionadas con la tarea aritmética "Min division sum xor".

El modelo base es DeepSeek-R1-Distill-Qwen-1.5B, una destilación de razonamiento de DeepSeek-R1 sobre la arquitectura Qwen2.5 de 1.500 millones de parámetros, con una ventana de contexto de 32.768 tokens. El adaptador hereda esa arquitectura y añade pesos LoRA de pequeño tamaño (el repositorio ocupa 0,1 GB). Su relevancia es fundamentalmente experimental: sirve para estudiar cómo la reutilización de datos y la generación ilimitada de preguntas afectan al comportamiento de un modelo de razonamiento pequeño en una tarea sintética concreta.

Dado que el repositorio tiene cero descargas y cero "likes" en el momento de la consulta, y que la model card es mínima, debe considerarse un artefacto de investigación más que un modelo listo para producción. La información pública disponible es muy limitada y muchos parámetros técnicos no están documentados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA; el modelo base es una destilación de razonamiento de DeepSeek-R1 |
| Parametros totales | 1.500 millones en el modelo base; el adaptador LoRA añade un número no disponible de parámetros entrenables |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens en el modelo base (heredado); no confirmado explícitamente para el adaptador |
| Tipos de cuantizacion | no disponible en el repositorio; el modelo base admite cuantizaciones estándar (GGUF, AWQ, GPTQ) a través de herramientas externas |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se monta sobre DeepSeek-R1-Distill-Qwen-1.5B, un transformer decoder-only de la familia Qwen2.5 con atención de múltiples cabezas, RoPE y normalización RMSNorm, destilado por DeepSeek a partir de su modelo de razonamiento R1. El ajuste se realiza mediante LoRA (Low-Rank Adaptation), técnica PEFT que congela los pesos base e inserta matrices de bajo rango en las capas de atención y proyección, reduciendo drásticamente el coste de entrenamiento y el tamaño del artefacto resultante.

Según la model card, el entrenamiento se llevó a cabo con 4.096 respuestas generadas desde un pool de preguntas ilimitado ("infinite-question pool") para la tarea "Min division sum xor". Se enmarca en la etiqueta "science-of-rl-data" y "reinforcement-learning", lo que sugiere un experimento sobre reutilización de datos y dinámica de RL, probablemente con un esquema de preguntas sintéticas regeneradas de forma continua. No se documentan detalles sobre el algoritmo de RL concreto (PPO, GRPO, DPO), la composición exacta del dataset, la hiperparámetros de LoRA (rango, alpha, dropout) ni el número de tokens de entrenamiento. Tampoco se especifica si hubo fases de RLHF o DPO adicionales.

## Capacidades

- Generación de texto autoregresiva heredada del modelo base DeepSeek-R1-Distill-Qwen-1.5B.
- Razonamiento paso a paso con etiquetas think (el modelo base fue destilado de DeepSeek-R1 y emplea cadenas de pensamiento).
- Resolución de tareas aritméticas y lógicas, en particular la tarea sintética "Min division sum xor" para la que fue ajustado.
- Razonamiento matemático básico e intermedio, herencia del proceso de destilación del modelo base.
- Generación de código y resolución de problemas algorítmicos, capacidad heredada del modelo base.
- Soporte multilingüe limitado, heredado del modelo base (no confirmado para el adaptador).
- No se documenta soporte explícito de tool calling, function calling ni comportamiento agéntico multi-paso en este adaptador.
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Investigación sobre reutilización de datos en RL: el adaptador sirve como artefacto de referencia para estudiar cómo un pool ilimitado de preguntas sintéticas afecta al aprendizaje de un modelo de razonamiento pequeño en una tarea acotada. Es adecuado porque el autor lo etiqueta explícitamente como "science-of-rl-data".
- Reproducción de experimentos de destilación de razonamiento: permite comparar el comportamiento del modelo base frente al ajustado en la tarea "Min division sum xor" y medir la transferencia de capacidades.
- Evaluación de LoRA sobre modelos pequeños de razonamiento: útil para medir el impacto de adaptadores de bajo rango en un modelo de 1.500 millones de parámetros con contexto de 32.768 tokens.
- Generación de datos sintéticos para tareas aritméticas: el modelo ajustado puede emplearse para producir trazas de razonamiento en la tarea objetivo, que luego se filtran y reutilizan en pipelines de entrenamiento.
- Estudio de sobreajuste y olvido catastrófico: al ser un ajuste sobre una tarea muy concreta, permite analizar cómo el LoRA afecta a las capacidades generales del modelo base.
- Docencia y divulgación sobre PEFT: el reducido tamaño del repositorio (0,1 GB) y la simplicidad del código de carga con peft y transformers lo hacen adecuado como ejemplo didáctico de adaptadores LoRA.
- Pruebas de integración en pipelines de transformers: sirve para validar el flujo PeftModel.from_pretrained sobre el modelo base en entornos de desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1.500 millones de parámetros en precisión fp16 requiere aproximadamente 3 GB de VRAM; en cuantización de 8 bits, alrededor de 1,5-2 GB; en 4 bits, en torno a 1 GB. El adaptador LoRA añade un coste marginal (menos de 0,1 GB).
- GPU recomendadas: cualquier GPU consumer moderna con al menos 4 GB de VRAM (RTX 3050, RTX 4060, RTX 3060, RTX 4090) es suficiente para fp16. Para mayor throughput, se recomiendan A100, H100 o L40S.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPUs consumer con 4 GB o más de VRAM, e incluso en CPU con cuantización GGUF.
- Opciones de despliegue: transformers con peft (flujo documentado por el autor), vLLM (previa fusión del adaptador), llama.cpp u Ollama (requiere convertir el modelo fusionado a GGUF), TGI (previa fusión).
- Latencia y throughput estimados: no disponibles. Para un modelo de 1,5B en una RTX 4090 se puede esperar un throughput del orden de decenas a cientos de tokens por segundo, pero no hay mediciones publicadas para este adaptador concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| davidheineman/r1-1.5b-reuse-min-division-sum-xor-unlimited-questions | 1,5B (base) + LoRA | 32.768 (heredado) | Adaptador LoRA sobre DeepSeek-R1-Distill-Qwen-1.5B | no disponible | Hugging Face (0 descargas) |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1,5B | 32.768 | Transformer destilado con razonamiento | MIT (según el modelo base original) | Hugging Face, ampliamente usado |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5B | 32.768 | Transformer instruct | Apache 2.0 | Hugging Face, ampliamente usado |
| mistralai/Mistral-7B-Instruct-v0.2 | 7B | 32.768 | Transformer instruct | Apache 2.0 | Hugging Face |

El adaptador se distingue de sus alternativas por su naturaleza experimental y su especialización en una única tarea sintética; no compite en capacidades generales con los modelos base o instruct de su categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; el adaptador hereda los sesgos del modelo base DeepSeek-R1-Distill-Qwen-1.5B.
- Riesgo de alucinación: elevado en tareas fuera de la distribución de entrenamiento, dado el ajuste sobre una tarea sintética concreta ("Min division sum xor").
- Limitaciones de contexto o idioma: la ventana de contexto heredada es de 32.768 tokens, pero no se confirma que el adaptador la preserve; los idiomas soportados no están documentados.
- Restricciones de licencia para uso comercial: la licencia no está disponible en el repositorio, por lo que no se puede garantizar su uso comercial. Debe verificarse la licencia del modelo base (DeepSeek-R1-Distill-Qwen-1.5B) antes de cualquier despliegue.
- Es un artefacto de investigación con cero descargas y sin validación externa; no debe usarse en producción sin una evaluación propia.
- El ajuste sobre una tarea muy específica puede degradar las capacidades generales del modelo base (olvido catastrófico), algo que no ha sido medido por el autor.
- No se documentan hiperparámetros de entrenamiento, composición del dataset ni metodología de evaluación, lo que dificulta la reproducibilidad.
- El nombre del repositorio incluye "unlimited questions" y la model card menciona "infinite-question pool"; se trata de una descripción del esquema de generación de datos, no de una garantía de cobertura de tareas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/davidheineman/r1-1.5b-reuse-min-division-sum-xor-unlimited-questions
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Repositorio de PEFT: https://github.com/huggingface/peft
- Repositorio de transformers: https://github.com/huggingface/transformers
- Paper de LoRA: https://arxiv.org/abs/2106.09685
- Paper de DeepSeek-R1: https://arxiv.org/abs/2501.12948
- Perfil del autor: https://huggingface.co/davidheineman
