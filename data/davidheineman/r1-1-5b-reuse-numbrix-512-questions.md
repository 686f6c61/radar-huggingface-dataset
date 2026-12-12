# davidheineman/r1-1.5b-reuse-numbrix-512-questions

## Resumen

Este repositorio contiene un adaptador LoRA (PEFT) entrenado sobre el modelo base `deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B`, un transformer denso de 1.500 millones de parametros derivado de Qwen2.5 y destilado a partir de DeepSeek-R1. El adaptador ha sido publicado por el usuario davidheineman dentro de una linea de trabajo etiquetada como "science-of-rl-data", orientada al estudio de la reutilizacion de datos en entrenamiento por refuerzo. El nombre del artefacto indica que se trata de un "teacher" final de LoRA para la tarea Numbrix, entrenado sobre 4.096 respuestas generadas a partir de un pool de 512 preguntas.

El interes de este checkpoint es fundamentalmente metodologico: no es un modelo de proposito general listo para produccion, sino un artefacto experimental para investigar como afecta la reutilizacion de un conjunto reducido de preguntas al comportamiento del modelo bajo RL. Al estar construido sobre DeepSeek-R1-Distill-Qwen-1.5B, hereda la capacidad de razonamiento por cadenas de pensamiento (etiquetas think) y una ventana de contexto de 32.768 tokens, aunque el adaptador solo modifica el comportamiento en la tarea especifica para la que fue entrenado.

La relevancia actual es limitada fuera del ambito de investigacion: cero descargas, cero likes y una model card minima. Se recomienda tratarlo como material reproducible de experimentos, no como base para despliegues comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5) con adaptador LoRA sobre DeepSeek-R1-Distill-Qwen-1.5B |
| Parametros totales | 1.500 millones (modelo base); adaptador LoRA de tamano reducido (repo de 0,1 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base; no confirmada en la model card) |
| Tipos de cuantizacion | no disponible en el repositorio (el adaptador se distribuye en safetensors; el base admite cuantizacion estandar) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base por separado |
| Libreria | peft |
| Modelo base | deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B |
| Tarea | text-generation |

## Arquitectura y entrenamiento

El adaptador se aplica sobre DeepSeek-R1-Distill-Qwen-1.5B, un transformer decoder-only denso de 1.500 millones de parametros con atencion por grupos (GQA) y RoPE, derivado de la familia Qwen2.5 y destilado por DeepSeek a partir de su modelo R1 de mayor tamano. El modelo base fue entrenado con datos de destilacion que incluyen trazas de razonamiento, lo que le confiere la capacidad de emitir cadenas de pensamiento delimitadas por etiquetas think antes de la respuesta final.

Segun la model card, el adaptador es un "LoRA teacher" final para Numbrix entrenado durante 4.096 respuestas sobre un pool de 512 preguntas. No se especifican hiperparametros de entrenamiento (rango del LoRA, alpha, dropout, tasa de aprendizaje, numero de pasos), ni la composicion exacta del dataset, ni si se empleo RLHF, DPO o un esquema de RL con recompensas verificables. El prefijo "reuse" y la etiqueta "science-of-rl-data" sugieren que el objetivo era medir el efecto de reutilizar preguntas en el bucle de entrenamiento, pero la documentacion publicada no aporta detalles metodologicos adicionales.

## Capacidades

- Generacion de texto autoregresiva en el modelo base, con soporte de razonamiento explicito mediante etiquetas think.
- Razonamiento paso a paso y resolucion de problemas estructurados, en principio orientado a la tarea Numbrix (puzles de rejilla numerica).
- Capacidad de codigo y matematicas heredada del modelo base DeepSeek-R1-Distill-Qwen-1.5B.
- Soporte de tool calling y function calling: no documentado en este adaptador; el modelo base no lo declara de forma explicita.
- Capacidades de agente multi-paso: no documentadas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (vision, audio, thinking mode avanzado): solo el razonamiento por etiquetas think del base; sin vision ni audio.

## Casos de uso

- Investigacion sobre reutilizacion de datos en RL: el adaptador sirve como referencia para comparar curvas de aprendizaje cuando se reutilizan 512 preguntas frente a pools mayores, en un entorno controlado con el mismo modelo base.
- Reproduccion de experimentos de "science of RL data": util para validar si el numero de respuestas (4.096) sobre un pool pequeno produce sobreajuste o mejora la generalizacion en tareas de puzles.
- Estudio de destilacion de razonamiento: permite analizar como un LoRA pequeno modifica las trazas de razonamiento del modelo base en una tarea con solucion verificable.
- Generacion de soluciones para puzles Numbrix: el adaptador puede emplearse para producir soluciones paso a paso en este tipo de rejillas, siempre con validacion externa.
- Evaluacion de calidad de datos sinteticos: al ser un "teacher", puede usarse para generar respuestas que luego se filtren y se reutilicen en el entrenamiento de modelos mas pequenos.
- Docencia y divulgacion: ejemplo practico de como aplicar PEFT sobre un modelo destilado de R1 para una tarea concreta, util en talleres de fine-tuning.
- Pruebas de infraestructura de despliegue: por su tamano reducido, sirve para validar pipelines de vLLM, TGI o llama.cpp con adaptadores LoRA antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el modelo base en FP16: aproximadamente 3 GB de pesos mas overhead de activaciones y cache KV; en la practica, entre 4 y 6 GB para contextos moderados.
- Cuantizacion a 8 bits: en torno a 1,6 GB de pesos; a 4 bits (GGUF Q4_K_M): aproximadamente 1 GB.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060, 4060, 4070, 4090) es suficiente para el base en cuantizacion; A100 o H100 no son necesarias para este tamano.
- Cabe en GPU consumer: si, practicamente en todas las GPU modernas con 6-8 GB de VRAM.
- Opciones de despliegue: transformers + peft (ruta oficial de la model card), vLLM con soporte de adaptadores LoRA, TGI, llama.cpp/Ollama fusionando previamente el adaptador con el base.
- Latencia y throughput estimados: no disponibles; dependen del hardware y del modo de decodificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| davidheineman/r1-1.5b-reuse-numbrix-512-questions | 1,5 B (base) + LoRA | 32.768 (base) | no disponible | Hugging Face, 0 descargas |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1,5 B | 32.768 | MIT (segun el modelo base) | Hugging Face, ampliamente usado |
| Qwen2.5-1.5B-Instruct | 1,5 B | 32.768 | Apache 2.0 | Hugging Face, muy extendido |
| deepseek-ai/DeepSeek-R1-Distill-Llama-8B | 8 B | 128.000 | MIT (segun el modelo base) | Hugging Face |

El adaptador no aporta mejoras generales frente al base; su valor es especifico de la tarea Numbrix y del experimento de reutilizacion de datos. Para uso general, el modelo base o Qwen2.5-1.5B-Instruct son opciones mas adecuadas y mejor documentadas.

## Limitaciones y advertencias

- No es un modelo de proposito general: el adaptador esta especializado en la tarea Numbrix y puede degradar el rendimiento del base en otras tareas.
- Riesgo de sobreajuste al pool de 512 preguntas, dado que se entrenaron 4.096 respuestas sobre ese conjunto; la model card no reporta metricas de validacion.
- Riesgo de alucinacion en las trazas de razonamiento, comun en modelos destilados de R1 de este tamano.
- Licencia no disponible: no se puede confirmar el uso comercial; conviene verificar la licencia del modelo base (MIT) y contactar con el autor antes de cualquier despliegue productivo.
- Idiomas soportados no documentados; se asume el comportamiento multilingue del base, sin garantias.
- Documentacion minima: sin hiperparametros, sin dataset detallado, sin evaluacion; dificil de reproducir.
- Cero descargas y cero likes: sin evidencia de uso o validacion por parte de la comunidad.
- No apto para produccion sin una evaluacion propia y sin fusionar o validar el adaptador frente al base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/davidheineman/r1-1.5b-reuse-numbrix-512-questions
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Paper de DeepSeek-R1: https://arxiv.org/abs/2501.12948
- Repositorio de DeepSeek-R1: https://github.com/deepseek-ai/DeepSeek-R1
- Libreria PEFT: https://github.com/huggingface/peft
