# davidheineman/r1-1.5b-reuse-pol-polarization-512-questions

## Resumen

Este repositorio contiene un adaptador LoRA (PEFT) sobre el modelo base deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B, publicado por el usuario davidheineman bajo la etiqueta science-of-rl-data. No se trata de un modelo entrenado para uso general, sino de un artefacto de investigacion orientado al estudio del reuso de datos en el entrenamiento con refuerzo (RL). Segun la model card, es un "LoRA teacher final" para la tarea de polarizacion politica ("Pol polarization"), entrenado durante 4.096 respuestas sobre un pool de 512 preguntas.

El modelo base es una destilacion de DeepSeek-R1 sobre Qwen2.5-1.5B, por lo que hereda la arquitectura transformer decoder-only de Qwen2.5 con aproximadamente 1.500 millones de parametros y una ventana de contexto de 32.768 tokens. El adaptador anade una capa de ajuste fino de bajo rango que modifica el comportamiento del modelo base en el dominio especifico del experimento.

La relevancia de este repositorio es acotada: sirve como referencia reproducible para investigadores que estudian como el reuso de datos y la polarizacion de preferencias afectan al entrenamiento por RL. No dispone de descargas ni likes, no declara licencia y no incluye resultados de evaluacion, por lo que no es un candidato para despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-1.5B) con adaptador LoRA (PEFT) |
| Parametros totales | ~1.500 millones en el modelo base; el adaptador LoRA anade un subconjunto no especificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base DeepSeek-R1-Distill-Qwen-1.5B) |
| Tipos de cuantizacion | no disponible en el repositorio; el modelo base admite cuantizacion via transformers (torch_dtype="auto") y formatos derivados (GGUF, AWQ, GPTQ) no incluidos aqui |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT) |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B, un modelo denso de 1.500 millones de parametros basado en Qwen2.5, destilado a partir de DeepSeek-R1 con datos de razonamiento. La arquitectura subyacente es un transformer decoder-only con atencion causal estandar, RoPE y normalizacion RMSNorm. El adaptador LoRA introduce matrices de bajo rango en capas seleccionadas, lo que permite ajustar el comportamiento sin modificar los pesos completos.

Segun la model card, el entrenamiento consistio en 4.096 respuestas generadas sobre un pool de 512 preguntas, en el marco de un experimento sobre reuso de datos y polarizacion politica. Se etiqueta como "LoRA teacher final", lo que sugiere que el adaptador actua como profesor en una pipeline de destilacion o de generacion de datos sinteticos para RL. No se especifican el numero total de tokens de entrenamiento, la composicion del dataset, ni si se emplearon RLHF, DPO u otras tecnicas de alineacion. Tampoco se detalla la configuracion de LoRA (rango, alpha, modulos objetivo).

## Capacidades

- Generacion de texto autoregresiva heredada del modelo base Qwen2.5-1.5B.
- Razonamiento multi-paso con etiquetas think, caracteristico de la familia DeepSeek-R1 destilada.
- Generacion de codigo y resolucion de problemas matematicos basicos, segun las capacidades del modelo base.
- Ajuste especifico en el dominio de polarizacion politica, orientado a experimentos de ciencia del RL.
- Soporte de tool calling y function calling: no documentado en este repositorio; depende del modelo base.
- Capacidades de agente y multi-step reasoning: no documentadas especificamente para este adaptador.
- Capacidades multilingues: no disponibles; el modelo base soporta principalmente ingles y chino.
- No incluye vision ni audio.

## Casos de uso

- Investigacion sobre reuso de datos en RL: el adaptador permite reproducir el experimento de 512 preguntas y 4.096 respuestas para estudiar como el reuso afecta a la polarizacion de preferencias.
- Generacion de datos sinteticos como teacher: al estar etiquetado como "LoRA teacher", puede emplearse para producir respuestas etiquetadas que alimenten un pipeline de entrenamiento por refuerzo.
- Estudio de polarizacion politica en modelos pequenos: sirve para analizar sesgos ideologicos inducidos por el ajuste fino en un modelo de 1.5B.
- Baselines en ciencia del RL: util como punto de comparacion frente a otros adaptadores del mismo autor con distintas configuraciones de reuso.
- Analisis de destilacion: permite evaluar como un adaptador LoRA sobre un modelo destilado de R1 modifica el estilo de razonamiento con etiquetas think.
- Reproducibilidad academica: el reducido tamano del repositorio (0,1 GB) facilita su descarga y ejecucion en entornos de laboratorio con una unica GPU consumer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo base en fp16 requiere aproximadamente 3 GB; con cuantizacion de 8 bits, en torno a 1,8 GB; en 4 bits, alrededor de 1 GB. El adaptador LoRA anade una cantidad marginal de memoria.
- GPU recomendadas: cualquier GPU consumer con al menos 6 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente para inferencia en fp16 con contexto moderado. Para contextos largos de 32K tokens se recomienda al menos 16 GB.
- Cabe en GPU consumer: si, en la mayoria de tarjetas modernas con 6 GB o mas.
- Opciones de despliegue: transformers con peft (metodo indicado en la model card), vLLM y TGI no soportan adaptadores PEFT de forma directa sin fusion previa; es posible fusionar el adaptador con el modelo base y exportar a GGUF para llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| davidheineman/r1-1.5b-reuse-pol-polarization-512-questions (este) | ~1.5B + LoRA | 32.768 | no disponible | Hugging Face, 0 descargas |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B (base) | 1.5B | 32.768 | MIT (segun el modelo original) | Hugging Face, ampliamente usado |
| Qwen2.5-1.5B-Instruct | 1.5B | 32.768 | Apache 2.0 | Hugging Face, ampliamente usado |
| deepseek-ai/DeepSeek-R1-Distill-Llama-8B | 8B | 128.000 | MIT | Hugging Face |

El adaptador no aporta mejoras de rendimiento general respecto al modelo base; su interes es exclusivamente experimental. Frente a Qwen2.5-1.5B-Instruct, el modelo base destilado de R1 esta optimizado para razonamiento con etiquetas think, mientras que el adaptador anade un sesgo especifico de dominio no evaluado publicamente.

## Limitaciones y advertencias

- No se declara licencia, lo que impide asumir permisos de uso comercial.
- El adaptador esta entrenado sobre un pool muy reducido de 512 preguntas, lo que limita su generalizacion fuera del dominio de polarizacion politica.
- Riesgo elevado de sobreajuste y de reproducir sesgos ideologicos inducidos por el experimento.
- No hay evaluacion publica de calidad, seguridad ni alucinacion.
- El modelo base de 1.5B tiene capacidad limitada de razonamiento en comparacion con modelos mayores; los errores en tareas complejas son frecuentes.
- Idiomas soportados no declarados; se espera un rendimiento pobre fuera de ingles y chino.
- No apto para produccion sin una evaluacion previa exhaustiva y sin aclaracion de la licencia.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere ausencia de validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/davidheineman/r1-1.5b-reuse-pol-polarization-512-questions
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Repositorio DeepSeek-R1: https://github.com/deepseek-ai/DeepSeek-R1
- Paper DeepSeek-R1: https://arxiv.org/abs/2501.12948
- Libreria PEFT: https://github.com/huggingface/peft
