# mikezhu/toksel-oprd-random-k512-seed1

## Resumen

TokSel-OPRD random K=512 seed 1 es un modelo de lenguaje de 1.777 millones de parametros derivado de DeepSeek-R1-Distill-Qwen-1.5B mediante destilacion de representaciones on-policy (OPRD, *on-policy representation distillation*). Lo desarrolla mikezhu en el contexto del curso CSE 8803 (Deep Learning for Text) del Georgia Institute of Technology, otono de 2026, como parte del trabajo *Where to Distill: Token Selection in On-Policy Representation Distillation*. El objetivo del experimento es estudiar que posiciones de token conviene seleccionar al transferir representaciones internas desde un modelo profesor hacia un alumno.

El modelo alumno parte de DeepSeek-R1-Distill-Qwen-1.5B y se destila desde el profesor JustRL-DeepSeek-1.5B aplicando una regla de seleccion aleatoria de posiciones con K=512 y semilla 1, durante 60 pasos de entrenamiento con 32 prompts y 2 rollouts por prompt. La arquitectura subyacente es la de Qwen2 (transformer decoder-only denso), con 1.777 millones de parametros en bf16 y pesos publicados en safetensors.

Su relevancia es fundamentalmente metodologica: sirve como punto de comparacion (ablacion con seleccion aleatoria de tokens) frente a otras estrategias de seleccion en destilacion on-policy. Los resultados reportados por el autor en evaluacion Avg@16 son 50,8 % en AIME 2024, 35,6 % en AIME 2025 y 77,8 % en AMC, lo que lo situa como un checkpoint de razonamiento matematico util para reproducir el estudio y para experimentar con destilacion de representaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (familia Qwen2) |
| Parametros totales | 1.777.088.000 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (bf16, convertido desde checkpoint de entrenamiento en fp32) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 de DeepSeek-R1-Distill-Qwen-1.5B: un transformer decoder-only denso con atencion causal estandar y aproximadamente 1.777 millones de parametros. No emplea mezcla de expertos ni mecanismos hibridos; toda la capacidad del modelo se activa en cada paso de inferencia.

El entrenamiento consiste en destilacion de representaciones on-policy (OPRD) desde el profesor JustRL-DeepSeek-1.5B hacia el alumno DeepSeek-R1-Distill-Qwen-1.5B. El proceso genera rollouts con el propio alumno (politica on-policy) y alinea sus representaciones internas con las del profesor en un subconjunto de posiciones de token. En esta variante concreta, la regla de seleccion es aleatoria con K=512 posiciones y semilla 1, configurada mediante la variable `REP_DISTILLATION_POSITIONS=random_k`. El run, denominado `toksel-random-k512-b32-g1-s60-seed1`, comprende 60 pasos con 32 prompts por paso y 2 rollouts por prompt. Los pesos finales se convierten de fp32 a bf16 para su publicacion.

## Capacidades

- Generacion de texto conversacional y de respuesta a instrucciones, heredada del modelo base Qwen2 ajustado.
- Razonamiento matematico de varios pasos, con resultados medidos en AIME 2024, AIME 2025 y AMC.
- Razonamiento estilo *chain-of-thought* propio de la familia DeepSeek-R1 destilada, incluyendo el uso de etiquetas think en la generacion.
- Generacion de codigo basica, como capacidad heredada del modelo base; no se han publicado evaluaciones especificas.
- Compatibilidad con text-generation-inference y endpoints compatibles, segun las etiquetas del repositorio.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas de forma explicita; el modelo base esta orientado a razonamiento.
- Capacidades multilingues: no disponibles; el repositorio no declara idiomas.
- Vision y audio: no soportados.

## Casos de uso

- Reproduccion de experimentos de destilacion: sirve como checkpoint de referencia con seleccion aleatoria de tokens (K=512, semilla 1) para comparar frente a estrategias de seleccion informadas en el estudio TokSel-OPRD, usando el codigo y los comandos de evaluacion del repositorio del autor.
- Evaluacion de razonamiento matematico: permite medir Avg@16 en AIME 2024, AIME 2025 y AMC con el protocolo del informe, util para validar pipelines de evaluacion de modelos pequenos de razonamiento.
- Ablaciones de seleccion de posiciones: al fijar semilla y K, se puede contrastar el efecto de cambiar la regla de seleccion manteniendo constantes el resto de hiperparametros del entrenamiento.
- Prototipado de asistentes de resolucion de problemas: su tamano de 1.777 millones de parametros permite desplegarlo en una sola GPU para demos de razonamiento paso a paso en entornos academicos.
- Investigacion sobre destilacion on-policy: sirve para estudiar como se transfieren representaciones internas entre modelos de 1.5B y que posiciones aportan mas senal, con rollouts generados por el propio alumno.
- Fine-tuning posterior en dominios acotados: al estar bajo licencia MIT y en formato safetensors compatible con transformers, se puede ajustar con LoRA o QLoRA sobre tareas especificas sin restricciones comerciales.
- Docencia y experimentacion con TGI: las etiquetas indican compatibilidad con text-generation-inference y endpoints, lo que facilita montar un servicio de inferencia de bajo coste para practicas.

## Benchmarks y rendimiento

Resultados reportados por el autor con su protocolo de evaluacion Avg@16 (%):

| Benchmark | TokSel-OPRD random K=512 seed 1 |
|---|---|
| AIME 2024 | 50,8 |
| AIME 2025 | 35,6 |
| AMC | 77,8 |

No se han publicado en la informacion disponible resultados comparativos con el modelo base, el profesor JustRL-DeepSeek-1.5B ni otras variantes de seleccion del mismo estudio.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 3,6 GB solo para pesos, mas memoria para cache KV y activaciones; en la practica, entre 5 y 8 GB segun longitud de contexto y tamano de lote.
- Cuantizacion: no se publican pesos GGUF ni cuantizados; seria necesario generarlos a partir de los safetensors bf16. En 4 bits los pesos ocuparian alrededor de 1 GB, aunque esta cifra es una estimacion, no un dato del repositorio.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060, RTX 4060 Ti, RTX 4070, RTX 4090) es suficiente para inferencia en bf16 o fp16; para servicio concurrente se recomienda A100 o H100.
- Cabe en GPU consumer: si, con holgura en modelos de 8 GB o superiores en bf16.
- Opciones de despliegue: transformers, text-generation-inference (etiqueta del repositorio) y endpoints compatibles; llama.cpp u Ollama requeririan conversion previa a GGUF, no incluida.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Razonamiento matematico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TokSel-OPRD random K=512 seed 1 | 1,777 B | no disponible | AIME 2024 50,8; AIME 2025 35,6; AMC 77,8 (Avg@16) | MIT | Hugging Face |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1,777 B | no disponible en esta ficha | no disponible en esta ficha | MIT (modelo base) | Hugging Face |
| JustRL-DeepSeek-1.5B (profesor) | aproximadamente 1,5 B | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de rendimiento del modelo base ni del profesor en la informacion proporcionada, por lo que no es posible cuantificar la ganancia o perdida de la destilacion.

## Limitaciones y advertencias

- Modelo de investigacion: es un checkpoint intermedio (paso 60) de un trabajo de curso, no un modelo afinado para produccion; no se documentan procesos de alineacion adicionales como RLHF o DPO.
- Riesgo de alucinacion: inherente a los modelos de 1.5B de la familia R1 destilada, especialmente en dominios fuera de matematicas.
- Idiomas: no se declaran idiomas soportados; el comportamiento multilingue es incierto y no esta evaluado.
- Longitud de contexto: no documentada; no debe asumirse la del modelo base sin verificacion.
- Seleccion aleatoria de tokens: el propio diseno del experimento implica que la senal de destilacion no es optima; los resultados deben interpretarse como linea base de ablacion, no como el mejor checkpoint del estudio.
- Sesgos: no se han publicado analisis de sesgos; al heredar datos del modelo base, puede reproducir sesgos presentes en ellos.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene citar el trabajo original.
- Reproducibilidad: los resultados dependen del protocolo de evaluacion del autor (Avg@16) y de la semilla; no se garantiza que se repliquen con otras configuraciones de muestreo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mikezhu/toksel-oprd-random-k512-seed1
- Codigo y comandos de evaluacion: https://github.com/JunhaoZhu0220/toksel-oprd
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
