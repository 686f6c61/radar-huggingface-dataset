# davidheineman/r1-1.5b-reuse-numbrix-64-questions

## Resumen

Este repositorio contiene un adaptador LoRA (no un modelo completo) entrenado sobre el modelo base deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B, un transformer decoder-only de 1.500 millones de parametros derivado de Qwen2.5 y destilado a partir de DeepSeek-R1. El adaptador forma parte de un experimento de investigacion etiquetado como "science-of-rl-data" y "reinforcement-learning", orientado a estudiar la reutilizacion de datos de entrenamiento en tareas de razonamiento.

El proposito concreto del adaptador es el entrenamiento de un "teacher" final de LoRA para la tarea Numbrix (un puzzle logico numerico similar al Hidato, donde hay que rellenar una cuadricula con numeros consecutivos en posiciones adyacentes). Segun la model card, se entreno con 4.096 respuestas y un pool de 64 preguntas, lo que lo convierte en un artefacto de investigacion mas que en un modelo de proposito general.

Su relevancia es limitada fuera del contexto del experimento: no es un modelo listo para produccion, no publica benchmarks ni datos de evaluacion, y su interes principal radica en documentar una metodologia de reutilizacion de datos en el entrenamiento con refuerzo sobre modelos pequenos de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only (Qwen2.5-1.5B destilado de DeepSeek-R1) |
| Parametros totales | 1.500 millones en el modelo base; el adaptador LoRA anade un subconjunto no especificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (el modelo base Qwen2.5 soporta contexto nativo de 32.768 tokens, extensible) |
| Tipos de cuantizacion | no disponible para el adaptador; el modelo base admite cuantizacion estandar (GGUF, AWQ, GPTQ) |
| Idiomas soportados | no disponibles en la model card |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); modelo base en safetensors |

## Arquitectura y entrenamiento

El adaptador se aplica sobre DeepSeek-R1-Distill-Qwen-1.5B, un transformer decoder-only de tipo denso con 1.500 millones de parametros, basado en la arquitectura Qwen2.5 y afinado por destilacion a partir de las trazas de razonamiento de DeepSeek-R1. El modelo base incorpora mecanismos de atencion con RoPE, normalizacion RMSNorm y activacion SwiGLU, propios de la familia Qwen2.5.

El entrenamiento del adaptador se describe como un LoRA "teacher" para Numbrix, con 4.096 respuestas generadas sobre un pool de 64 preguntas. La model card no detalla la composicion del dataset, el numero de pasos, la tasa de aprendizaje, el rango del LoRA ni si se empleo RLHF, DPO o aprendizaje por refuerzo con recompensas verificables. El tag "reinforcement-learning" sugiere un pipeline de RL, pero no se aportan hiperparametros ni curvas de entrenamiento. El tamano del repositorio (0,1 GB) es coherente con un adaptador LoRA de rango bajo sobre un modelo de 1,5B.

## Capacidades

- Generacion de texto y razonamiento paso a paso heredados del modelo base DeepSeek-R1-Distill-Qwen-1.5B, que emplea etiquetas think para separar el razonamiento interno de la respuesta final.
- Resolucion de puzzles Numbrix: el adaptador esta especializado en esta tarea concreta mediante el entrenamiento con 64 preguntas y 4.096 respuestas.
- Razonamiento matematico basico y aritmetico, propio del modelo base destilado.
- Generacion de codigo a nivel basico, limitada por el tamano del modelo base.
- Soporte de tool calling y function calling: no documentado en la model card; el modelo base Qwen2.5 tiene soporte parcial, pero no se garantiza en este adaptador.
- Capacidades de agente y razonamiento multi-paso: no documentadas especificamente para este adaptador.
- Capacidades multilingues: no documentadas; dependen del modelo base, que soporta varios idiomas, pero el adaptador se entreno presumiblemente en ingles.
- Capacidades especiales: no se documentan modos de vision, audio ni thinking mas alla del heredado del base.

## Casos de uso

- Investigacion sobre reutilizacion de datos en RL: el adaptador sirve como artefacto reproducible para estudiar como afecta el tamano del pool de preguntas (64) y el numero de respuestas (4.096) al rendimiento en una tarea de razonamiento. Es su uso principal declarado.
- Reproduccion de experimentos de "science-of-rl-data": util para comparar con otros adaptadores del mismo autor que varian el pool de preguntas o el numero de respuestas, aislando el efecto de la reutilizacion de datos.
- Generacion de soluciones de Numbrix: el adaptador puede emplearse para resolver puzzles de este tipo, aunque su entrenamiento con solo 64 preguntas sugiere poca generalizacion a tableros de distinto tamano o dificultad.
- Destilacion de un "teacher" para generar datos sinteticos: al ser un LoRA teacher, puede usarse para producir trazas de razonamiento sobre Numbrix que sirvan para entrenar modelos mas pequenos o para aumentar un dataset.
- Estudio de sobreajuste en modelos pequenos: con 4.096 respuestas sobre 64 preguntas, el adaptador es un caso de estudio util para analizar memorizacion frente a generalizacion en tareas de razonamiento.
- Prototipado de pipelines PEFT: sirve como ejemplo minimo de carga de un adaptador LoRA con peft y transformers sobre un modelo de 1,5B, util para validar infraestructura de entrenamiento e inferencia antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1,5B en fp16 requiere aproximadamente 3 GB de VRAM; en 8 bits, unos 1,5-2 GB; en 4 bits, alrededor de 1 GB. El adaptador LoRA anade una cantidad marginal (decenas de MB).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM es suficiente para fp16 (RTX 3050, RTX 4060, RTX 3060). Para mayor throughput, RTX 4090, A100 o H100.
- Cabe en GPU consumer: si, en practicamente todas las GPU consumer modernas, incluidas las integradas con suficiente memoria compartida en cuantizacion 4 bits.
- Opciones de despliegue: transformers + peft (ruta oficial de la model card), vLLM (previa fusion del adaptador con el modelo base), llama.cpp/Ollama (requiere convertir el modelo fusionado a GGUF), TGI (previa fusion).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; en una RTX 4090 con el modelo base en fp16 cabe esperar decenas de tokens por segundo, pero no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| davidheineman/r1-1.5b-reuse-numbrix-64-questions | 1,5B (base) + LoRA | no disponible | no disponible | Hugging Face | Adaptador de investigacion para Numbrix |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1,5B | 32.768 tokens (base Qwen2.5) | MIT (modelo base) | Hugging Face | Modelo base sin especializar; razonamiento general |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens | Apache 2.0 | Hugging Face | Alternativa generalista con soporte de tool calling |
| meta-llama/Llama-3.2-1B-Instruct | 1,2B | 128.000 tokens | Llama 3.2 Community License | Hugging Face | Alternativa generalista de tamano similar |

La comparativa es orientativa: el adaptador no publica metricas que permitan comparar su rendimiento con estos modelos en Numbrix ni en tareas generales. Los datos de licencia y contexto de las alternativas corresponden a sus respectivas model cards publicas.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autonomo: requiere cargar el modelo base deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B para funcionar.
- Entrenado con solo 64 preguntas y 4.096 respuestas: alta probabilidad de sobreajuste y escasa generalizacion a tableros de Numbrix fuera de la distribucion de entrenamiento.
- No se publican benchmarks, curvas de entrenamiento ni evaluacion cuantitativa; el rendimiento real es desconocido.
- Licencia no disponible: no se puede confirmar si permite uso comercial. Conviene verificar la licencia del modelo base (MIT) y contactar con el autor antes de cualquier uso en produccion.
- Idiomas no documentados: probablemente entrenado solo en ingles; el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion: inherente a los modelos de 1,5B destilados, especialmente en razonamiento multi-paso y en problemas fuera de Numbrix.
- Sesgos: no documentados; el modelo base puede heredar sesgos de sus datos de preentrenamiento y destilacion.
- Sin garantias de soporte de tool calling ni de comportamiento agentico fiable en este adaptador concreto.
- Repositorio con 0 descargas y 0 likes: sin validacion por parte de la comunidad; tratar como artefacto experimental.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/davidheineman/r1-1.5b-reuse-numbrix-64-questions
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Paper de DeepSeek-R1: https://arxiv.org/abs/2501.12948
- Repositorio DeepSeek-R1 en GitHub: https://github.com/deepseek-ai/DeepSeek-R1
- Documentacion de PEFT: https://huggingface.co/docs/peft
- Perfil del autor: https://huggingface.co/davidheineman
