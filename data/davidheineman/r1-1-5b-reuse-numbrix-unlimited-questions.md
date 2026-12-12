# davidheineman/r1-1.5b-reuse-numbrix-unlimited-questions

## Resumen

Este repositorio contiene un adaptador LoRA denominado "Data reuse — Numbrix — unlimited questions", desarrollado por el usuario davidheineman sobre el modelo base deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B. Se trata de un artefacto de investigación centrado en el estudio del reúso de datos en el contexto del entrenamiento por refuerzo (etiquetado como "science-of-rl-data"), no de un modelo generalista pensado para producción. El adaptador se entrenó para generar 4.096 respuestas sobre un conjunto de preguntas del dominio Numbrix con un pool de preguntas ilimitado.

El modelo base es DeepSeek-R1-Distill-Qwen-1.5B, una destilación de la familia R1 de DeepSeek sobre la arquitectura Qwen de 1.500 millones de parámetros, conocida por incorporar capacidades de razonamiento mediante cadenas de pensamiento (etiquetas think). El adaptador hereda por tanto la arquitectura transformer densa del modelo base, aunque el repositorio no documenta cambios estructurales propios.

La relevancia de esta publicación es fundamentalmente metodológica: sirve como "profesor LoRA" en un experimento sobre reutilización de datos y generación de preguntas en entrenamiento por refuerzo. No se han publicado métricas de rendimiento, licencia explícita ni detalles del dataset, lo que limita su uso fuera del ámbito de la investigación reproducida por su autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (adaptador LoRA sobre DeepSeek-R1-Distill-Qwen-1.5B) |
| Parametros totales | 1.500 millones (modelo base); adaptador LoRA de tamaño no disponible |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (heredada del modelo base, no documentada en este repo) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se implementa mediante PEFT (LoRA) sobre el modelo causal DeepSeek-R1-Distill-Qwen-1.5B, que es un transformer denso de 1.500 millones de parámetros derivado de Qwen y destilado a partir de la familia DeepSeek-R1. El repositorio solo contiene los pesos del adaptador (aproximadamente 0,1 GB), no los del modelo base, que debe descargarse por separado.

Según la model card, el entrenamiento consistió en 4.096 respuestas generadas sobre Numbrix con un pool de preguntas ilimitado, en el marco de un experimento de "data reuse" dentro de la ciencia de datos para RL. No se especifican el número de tokens de entrenamiento, la composición del dataset, el algoritmo de RL empleado (PPO, GRPO, DPO u otro) ni si hubo fases de ajuste supervisado. Tampoco se documentan innovaciones técnicas adicionales más allá del propio esquema de reutilización de datos que motiva el experimento.

## Capacidades

- Generación de texto autoregresiva heredada del modelo base DeepSeek-R1-Distill-Qwen-1.5B.
- Razonamiento con cadenas de pensamiento (etiquetas think) propias de la familia R1 destilada.
- Especialización inducida por el adaptador en la resolución de puzles tipo Numbrix (rejillas numéricas con restricciones de secuencia).
- Generación de respuestas sobre un pool de preguntas ilimitado, según el diseño del entrenamiento.
- Soporte de tool calling: no documentado en este repositorio.
- Capacidades de agente o razonamiento multi-paso más allá de la cadena de pensamiento: no documentadas.
- Capacidades multilingües: no disponibles.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Investigación sobre reutilización de datos en RL: el adaptador sirve como "profesor LoRA" para estudiar cómo influye el reúso de respuestas y la generación de preguntas ilimitadas en el aprendizaje; su valor es experimental, no de producto.
- Reproducción de experimentos de la ciencia de datos para RL: permite replicar el montaje descrito en la model card (4.096 respuestas, pool ilimitado) sobre el modelo base de 1,5B.
- Destilación o generación de datos sintéticos para Numbrix: al ser un profesor especializado en este dominio, puede emplearse para producir trazas de razonamiento que alimenten a modelos menores o a otros adaptadores.
- Evaluación de adaptadores LoRA sobre modelos de razonamiento pequeños: útil como caso de estudio para medir el efecto de un ajuste PEFT sobre un modelo destilado de 1,5B.
- Pruebas de pipelines PEFT/Transformers: el ejemplo de carga con PeftModel permite validar flujos de carga de adaptadores en entornos de investigación.
- Análisis de sobreajuste y especialización de dominio: el contraste entre el modelo base generalista y el adaptador especializado en Numbrix permite estudiar la degradación de capacidades generales tras un ajuste estrecho.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1,5B en fp16 requiere aproximadamente 3 GB de pesos; en cuantización de 8 bits, en torno a 1,5-2 GB; en 4 bits, alrededor de 1 GB. Estas cifras son estimaciones a partir del tamaño del modelo base, no datos publicados en el repositorio.
- GPU recomendadas: cualquier GPU consumer con 6-8 GB o más (RTX 3060, RTX 4060, RTX 4090) es suficiente para el modelo base en fp16; para despliegues con mayor concurrencia, A100 o H100.
- Cabe en GPU consumer: sí, el modelo base de 1,5B es apto para GPU de gama media; el adaptador LoRA añade una sobrecarga mínima.
- Opciones de despliegue: Transformers + PEFT (flujo documentado en la model card); vLLM, llama.cpp, Ollama y TGI no están documentados para este adaptador y requerirían conversión o fusión previa de los pesos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| r1-1.5b-reuse-numbrix-unlimited-questions (este) | 1,5B (base) + LoRA | No disponible | No publicado | No disponible | Hugging Face (0 descargas) |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1,5B | No disponible en esta ficha | Benchmarks publicados por DeepSeek en su model card | Licencia del modelo base (consultar en su repo) | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens (según documentación de Qwen) | Benchmarks publicados por Qwen | Apache 2.0 (según Qwen) | Hugging Face |
| Llama-3.2-1B-Instruct | 1,2B | 128.000 tokens (según Meta) | Benchmarks publicados por Meta | Llama 3.2 Community License | Hugging Face |

La comparación es orientativa: los datos de los modelos alternativos provienen de sus respectivas documentaciones públicas, mientras que este adaptador no publica métricas propias. Su nicho es la investigación en RL y no la comparación de rendimiento general.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publicada del rendimiento del adaptador, ni siquiera en el dominio Numbrix.
- Licencia no especificada: no se puede confirmar el uso comercial; además, la licencia efectiva queda condicionada por la del modelo base DeepSeek-R1-Distill-Qwen-1.5B, que debe verificarse por separado.
- Idiomas no documentados: se desconoce si el adaptador conserva el multilingüismo del modelo base o lo degrada.
- Riesgo de sobreajuste al dominio Numbrix: un entrenamiento de 4.096 respuestas sobre un único tipo de puzle puede reducir capacidades generales del modelo base.
- Riesgo de alucinación: inherente a los modelos de razonamiento destilados de 1,5B, especialmente en tareas fuera de su dominio de ajuste.
- Contexto no documentado: se desconoce si el adaptador modifica o limita la ventana de contexto del modelo base.
- Repositorio sin descargas ni likes y con fecha de creación futura respecto a la información habitual: indica un artefacto de investigación reciente y sin validación comunitaria.
- No apto para producción sin evaluación previa: no hay garantías de estabilidad, seguridad ni calidad en escenarios reales.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/davidheineman/r1-1.5b-reuse-numbrix-unlimited-questions
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Perfil del autor: https://huggingface.co/davidheineman
