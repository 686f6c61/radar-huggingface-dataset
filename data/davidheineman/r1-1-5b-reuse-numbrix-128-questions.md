# davidheineman/r1-1.5b-reuse-numbrix-128-questions

## Resumen

Este repositorio contiene un adaptador LoRA entrenado sobre el modelo base deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B, un transformer denso de 1.500 millones de parametros destilado del modelo de razonamiento DeepSeek-R1. El adaptador lo publica el usuario davidheineman dentro de una linea de trabajo etiquetada como "science-of-rl-data", orientada a estudiar como afecta la reutilizacion de datos al entrenamiento por refuerzo.

El adaptador se ha entrenado especificamente para resolver puzles Numbrix (un pasatiempo de rellenado de cuadricula con numeros consecutivos) y se describe en la model card como un "profesor LoRA final" entrenado con 4.096 respuestas sobre un conjunto de 128 preguntas. No es, por tanto, un modelo de proposito general, sino un artefacto de investigacion para experimentos de destilacion o de reutilizacion de datos en RL.

Su relevancia es acotada: sirve como referencia para reproducir experimentos sobre reutilizacion de datos en entrenamiento por refuerzo con modelos pequenos de razonamiento, y como ejemplo practico de adaptacion LoRA sobre DeepSeek-R1-Distill-Qwen-1.5B. No dispone de descargas ni interacciones y la model card es minima.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso Qwen2 (DeepSeek-R1-Distill-Qwen-1.5B) |
| Parametros totales | 1.500 millones en el modelo base; el adaptador LoRA anade un subconjunto no especificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el base Qwen2 soporta 32.768 tokens, dato no confirmado en esta ficha) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite cuantizacion GGUF/AWQ via herramientas externas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT); requiere cargar el base por separado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre DeepSeek-R1-Distill-Qwen-1.5B, un modelo denso de la familia Qwen2 con 1.500 millones de parametros, destilado por DeepSeek a partir de su modelo R1 para transferir capacidades de razonamiento en cadena. El adaptador en si es un LoRA (Low-Rank Adaptation) gestionado con la libreria PEFT, que congela los pesos del base y entrena matrices de bajo rango en determinadas capas.

Segun la model card, el entrenamiento consistio en 4.096 respuestas generadas sobre un pool de 128 preguntas de Numbrix, con el objetivo de producir un "profesor LoRA" para experimentos de reutilizacion de datos en RL. No se detallan hiperparametros del LoRA (rango, alpha, capas objetivo), composicion del dataset, ni si hubo RLHF/DPO adicional. La etiqueta "science-of-rl-data" sugiere que el interes esta en medir el efecto de repetir datos de entrenamiento, no en maximizar el rendimiento en la tarea.

## Capacidades

- Generacion de texto y razonamiento en cadena, heredados del modelo base DeepSeek-R1-Distill-Qwen-1.5B (que emplea etiquetas think para el razonamiento explicito).
- Resolucion de puzles Numbrix, tarea especifica para la que se ha afinado el adaptador.
- Razonamiento matematico basico y aritmetico, por la naturaleza del base destilado de R1.
- No se documenta soporte de tool calling ni function calling en la informacion disponible.
- No se documenta soporte de agentes ni multi-step reasoning mas alla del razonamiento interno del base.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Investigacion sobre reutilizacion de datos en RL: el adaptador sirve como profesor para generar respuestas que luego se reutilizan en el entrenamiento de otros modelos, permitiendo medir el efecto de repetir el mismo pool de 128 preguntas.
- Reproduccion de experimentos de destilacion: al ser un "profesor" entrenado con 4.096 respuestas, puede emplearse para generar datos sinteticos de Numbrix y evaluar la calidad de la destilacion en modelos mas pequenos.
- Evaluacion de adaptadores LoRA sobre modelos de razonamiento: util para comparar como un LoRA de bajo rango modifica el comportamiento de DeepSeek-R1-Distill-Qwen-1.5B en una tarea acotada.
- Generacion de soluciones de Numbrix: el adaptador puede producir soluciones paso a paso para cuadriculas de este pasatiempo, aprovechando el razonamiento en cadena del base.
- Estudio de sobreajuste y diversidad: con solo 128 preguntas y 4.096 respuestas, es un caso de estudio para analizar como se degrada la diversidad al reutilizar datos.
- Prototipado rapido de pipelines PEFT: el codigo de carga en la model card (PeftModel + AutoModelForCausalLM) sirve como plantilla para integrar adaptadores en flujos de transformers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia del base en fp16: aproximadamente 3 GB solo para pesos, mas overhead de activaciones y KV cache (en torno a 4-6 GB en total para contextos moderados).
- VRAM estimada en cuantizacion 4 bits (via bitsandbytes o GGUF): aproximadamente 1-1,5 GB para pesos, cabe en GPUs consumer de 8 GB con holgura.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 para mayor throughput; A100/H100 solo justificables para lotes grandes o entrenamiento.
- Cabe en GPU consumer: si, practicamente cualquier GPU con 8 GB o mas en cuantizacion, y 6 GB en fp16 con contexto corto.
- Opciones de despliegue: transformers + PEFT (unica via documentada en la model card); el base puede servirse con vLLM, llama.cpp u Ollama, pero el adaptador LoRA requiere fusionarlo o cargarlo via PEFT.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| davidheineman/r1-1.5b-reuse-numbrix-128-questions (este) | 1.5B base + LoRA | no disponible | Numbrix / investigacion RL data reuse | no disponible | Hugging Face, 0 descargas |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B (base) | 1.5B | 32.768 (segun model card del base) | Razonamiento general | MIT (segun el base) | Hugging Face, ampliamente usado |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-7B | 7B | 32.768 (segun model card) | Razonamiento general | MIT (segun el base) | Hugging Face |
| Qwen/Qwen2.5-1.5B-Instruct | 1.5B | 32.768 | Instrucciones generales | Apache 2.0 | Hugging Face |

La comparativa es orientativa: el adaptador de este repositorio es un artefacto de investigacion de nicho, no un modelo de proposito general, por lo que la comparacion directa con los modelos base o instructivos solo es valida en terminos de arquitectura subyacente.

## Limitaciones y advertencias

- Modelo de nicho: afinado exclusivamente para Numbrix con 128 preguntas; su rendimiento fuera de esa tarea no esta documentado y probablemente sea inferior al del base.
- Riesgo de sobreajuste elevado: 4.096 respuestas sobre solo 128 preguntas implica muchas repeticiones por pregunta, lo que puede degradar la diversidad y generalizacion.
- Sesgos conocidos: no documentados en la informacion disponible; hereda los del base DeepSeek-R1-Distill-Qwen-1.5B, no evaluados aqui.
- Riesgo de alucinacion: presente, como en cualquier modelo generativo; el razonamiento en cadena del base no garantiza correccion aritmetica en Numbrix.
- Limitaciones de contexto e idioma: no documentadas; la model card no especifica idiomas ni longitud de contexto efectiva tras el afinado.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; hay que verificar la licencia del base (MIT segun su model card) y la del adaptador por separado.
- Repositorio sin mantenimiento aparente: 0 descargas, 0 likes y actualizacion el mismo dia de creacion; no hay garantia de soporte ni de correccion de errores.
- Requiere cargar el modelo base por separado: el adaptador no es autonomo y depende de la version concreta de DeepSeek-R1-Distill-Qwen-1.5B.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/davidheineman/r1-1.5b-reuse-numbrix-128-questions
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Libreria PEFT: https://github.com/huggingface/peft
- Documentacion de transformers: https://huggingface.co/docs/transformers
