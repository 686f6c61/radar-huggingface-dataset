# hi-todayis-jh/ouro-1.4b-thinking-rltt-math-154712-20261007-2100

## Resumen

Ouro-1.4b-thinking-rltt-math-154712-20261007-2100 es un checkpoint de ajuste fino por aprendizaje por refuerzo (RL) del modelo ByteDance/Ouro-1.4B-Thinking, publicado por el usuario hi-todayis-jh. El entrenamiento aplica una variante de RL denominada RLTT (recurrent-loop training, segun la nomenclatura del autor) sobre el dataset DigitalLearningGmbH/MATH-lighteval, con el objetivo de mejorar el razonamiento matematico del modelo base. Se trata de un artefacto de investigacion, no de un modelo listo para produccion: el repositorio contiene checkpoints de entrenamiento en formato FSDP que requieren fusion previa para poder usarse en inferencia.

El modelo base, Ouro-1.4B-Thinking, es un transformer de aproximadamente 1400 millones de parametros desarrollado por ByteDance, orientado a tareas de razonamiento con modo de pensamiento explicito. La contribucion de este ajuste es un entrenamiento de parametros completos con 4 bucles recurrentes, 256 prompts por lote de rollout, 8 generaciones por prompt, 5 epocas (145 pasos de rollout) y semilla 42, con prompts limitados a 1024 tokens y completaciones a 2048 tokens.

La relevancia de esta ficha es doble: por un lado, documenta un experimento reproducible de RL sobre un modelo pequeno de razonamiento; por otro, advierte de que el checkpoint publicado no es directamente consumible con herramientas estandar sin un paso de fusion de shards. El repositorio ocupa 43,3 GB, lo que refleja que incluye estados de optimizador y de entrenamiento, no solo pesos de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles recurrentes (base Ouro-1.4B-Thinking); ajuste RL sobre la misma |
| Parametros totales | 1,4 mil millones (heredados del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | prompts de hasta 1024 tokens y completaciones de hasta 2048 tokens durante el entrenamiento; contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | no disponible (el repositorio contiene shards FSDP en precision de entrenamiento) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | shards FSDP de verl (modelo, optimizador, RNG y dataloader); requiere fusion a un directorio `merged` para inferencia |

## Arquitectura y entrenamiento

El modelo parte de ByteDance/Ouro-1.4B-Thinking, un transformer de 1,4 mil millones de parametros con modo de pensamiento. El ajuste se realiza con verl, el framework de RL para modelos de lenguaje, en modalidad de parametros completos (full-parameter) y con entrenamiento distribuido mediante FSDP. La innovacion declarada es el uso de un adaptador local que expone los estados nativos por bucle del modelo oficial y sus probabilidades de salida; el autor indica que el modelo modificado referenciado no estaba incluido en el repositorio upstream, por lo que la procedencia y el codigo fuente se incluyen en este repositorio.

La configuracion de entrenamiento es concreta: 4 bucles recurrentes, lotes de rollout de 256 prompts, 8 generaciones por prompt, 5 epocas y 145 pasos de rollout, con semilla 42. Los prompts se truncan a 1024 tokens y las completaciones a 2048. Los checkpoints se guardan cada 30 pasos de rollout y en el paso final, e incluyen shards de modelo, estado del optimizador, estado del RNG y estado del dataloader. No se especifica en la informacion disponible el algoritmo exacto de RL (el nombre del run de W&B menciona GRPO), ni la composicion completa del dataset mas alla de MATH-lighteval, ni si hubo etapas adicionales de SFT o DPO.

## Capacidades

- Generacion de texto y razonamiento matematico, con enfasis en problemas de competicion del dataset MATH-lighteval.
- Modo de pensamiento (thinking) heredado del modelo base, con etiquetas think para separar el razonamiento de la respuesta final.
- Razonamiento multi-paso orientado a la resolucion de problemas aritmeticos y algebraicos.
- Entrenamiento con aprendizaje por refuerzo para mejorar la precision de las respuestas finales en matematicas.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y multi-step reasoning fuera del dominio matematico: no disponibles.
- Capacidades multilingues: no disponibles (el modelo base no declara idiomas en esta ficha).
- Vision y audio: no disponibles.

## Casos de uso

- Investigacion en RL para razonamiento: el checkpoint permite reproducir y analizar el efecto de RLTT con 4 bucles sobre un modelo de 1,4B, comparando curvas de recompensa y precision en MATH-lighteval.
- Experimentos de ablation sobre bucles recurrentes: al conservar estados de optimizador y RNG, se puede reanudar el entrenamiento y variar el numero de bucles o la semilla para estudiar su impacto.
- Generacion de soluciones matematicas paso a paso: el modelo puede producir cadenas de razonamiento con etiquetas think y una respuesta final, util para construir datasets sinteticos de matematicas.
- Evaluacion de tecnicas de fusion de checkpoints FSDP: el repositorio sirve como caso practico para probar `verl.model_merger` y validar pipelines de despliegue.
- Base para ajustes posteriores: al ser apache-2.0 y de 1,4B, puede servir como punto de partida para SFT o DPO en dominios especificos con recursos modestos.
- Docencia y formacion: permite ilustrar el ciclo completo de RL (rollout, recompensa, actualizacion) con un modelo pequeno y un dataset publico.
- Comparacion de estrategias de RL: util para contrastar GRPO u otras variantes sobre el mismo modelo base y el mismo dataset.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo describe la configuracion de entrenamiento y enlaza un run de W&B, sin tablas de MMLU, GSM8K, HumanEval ni MATH.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al tratarse de un modelo de 1,4B, en fp16 requeriria aproximadamente 3 GB de pesos, pero la informacion no confirma la precision final tras la fusion.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: previsiblemente si por tamano (1,4B), pero no confirmado por el autor.
- Opciones de despliegue: fusion previa con `python -m verl.model_merger merge --backend fsdp --local_dir global_step_N/actor --target_dir merged`; despues podria usarse con frameworks estandar, aunque no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.
- Almacenamiento: el repositorio completo ocupa 43,3 GB por incluir estados de entrenamiento, muy por encima de los pesos de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Ouro-1.4b-thinking-rltt-math (este) | 1,4B | prompts 1024 / completaciones 2048 en entrenamiento | apache-2.0 | Checkpoint FSDP, requiere fusion | Ajuste RL sobre MATH-lighteval |
| ByteDance/Ouro-1.4B-Thinking | 1,4B | no disponible | no disponible en esta ficha | Modelo base publico | Punto de partida del ajuste |
| Qwen2.5-Math-1.5B | 1,5B | no disponible en esta ficha | no disponible en esta ficha | Pesos listos para inferencia | Alternativa orientada a matematicas |
| DeepSeek-R1-Distill-Qwen-1.5B | 1,5B | no disponible en esta ficha | no disponible en esta ficha | Pesos listos para inferencia | Alternativa de razonamiento destilado |

La comparacion se limita a tamano y categoria; no hay datos de rendimiento publicados para este checkpoint que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Es un checkpoint de entrenamiento, no un modelo listo para produccion: requiere fusion de shards FSDP antes de la inferencia.
- El repositorio incluye estados de optimizador y RNG, lo que eleva el tamano a 43,3 GB y complica su distribucion.
- El autor indica que el modelo modificado referenciado no estaba en el repositorio upstream, lo que introduce incertidumbre sobre la reproducibilidad exacta del adaptador.
- El entrenamiento se limita a MATH-lighteval; el rendimiento fuera de matematicas no esta documentado.
- Riesgo de alucinacion en razonamientos largos: las completaciones se limitan a 2048 tokens, lo que puede truncar cadenas de pensamiento complejas.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se garantiza un comportamiento multilingue.
- Licencia apache-2.0 permite uso comercial, pero al derivar del modelo base conviene verificar las condiciones de ByteDance/Ouro-1.4B-Thinking.
- Sin descargas ni likes en el momento de la consulta: no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/hi-todayis-jh/ouro-1.4b-thinking-rltt-math-154712-20261007-2100
- Modelo base: https://huggingface.co/ByteDance/Ouro-1.4B-Thinking
- Dataset: https://huggingface.co/datasets/DigitalLearningGmbH/MATH-lighteval
- Run de W&B: https://wandb.ai/jiahaozhangg-carnegie-mellon-university/ouro-1.4b-grpo-rltt-math/runs/rltt-154712-20261007-2100
- Framework verl: https://github.com/volcengine/verl
