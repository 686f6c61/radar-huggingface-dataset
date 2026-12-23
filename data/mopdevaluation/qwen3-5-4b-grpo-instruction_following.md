# mopdEvaluation/Qwen3.5-4B-GRPO-instruction_following

## Resumen

Qwen3.5-4B-GRPO-instruction_following es un modelo derivado de Qwen/Qwen3.5-4B, ajustado mediante Group Relative Policy Optimization (GRPO) por el equipo mopdEvaluation para especializarlo en seguimiento de instrucciones de un solo turno. Forma parte del conjunto de artefactos oficiales del benchmark MOPD-Bench (arXiv:2612.36522), cuya finalidad es evaluar la destilacion on-policy multi-profesor para consolidar capacidades practicas en un unico estudiante.

En MOPD-Bench se entrenan y publican 18 profesores GRPO especializados por dominio, repartidos en tres escalas (2B, 4B y 9B) y seis dominios: matematicas, generacion de codigo, seguimiento de instrucciones, ALFWorld, WebShop y Search-QA. Este checkpoint de 4B actua como profesor congelado del dominio instruction following, empleado para destilar sus capacidades en un estudiante Qwen3.5-4B junto a los otros cinco profesores de su escala.

Su relevancia actual radica en que expone una receta reproducible de especializacion por dominio con RL (GRPO) sobre un modelo base abierto de 4B, con licencia Apache 2.0 y pesos en formato estandar de Hugging Face, lo que facilita su reutilizacion tanto en pipelines de destilacion como en evaluacion comparativa de tecnicas de consolidacion de capacidades.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B; detalles internos no disponibles) |
| Parametros totales | 4B (segun la nomenclatura del modelo base; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; pesos en safetensors, cuantificable a posteriori con herramientas estandar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato transformers) |
| Modelo base | Qwen/Qwen3.5-4B |
| Metodo de entrenamiento | GRPO (Group Relative Policy Optimization) |
| Dominio objetivo | Seguimiento de instrucciones (un solo turno) |
| Dataset de entrenamiento | allenai/IF_multi_constraints_upto5 (95.373 prompts) |
| Benchmarks in-domain | IFEval, IFBench |
| Tamano del repositorio | 9,3 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer de aproximadamente 4.000 millones de parametros. Sobre ese checkpoint base se aplica un ajuste con GRPO, un algoritmo de optimizacion de politica por refuerzo que estima ventajas relativas dentro de un grupo de respuestas muestreadas para la misma instruccion, evitando la necesidad de un modelo critico separado. El entrenamiento se restringe a un unico dominio, el seguimiento de instrucciones de un solo turno, y utiliza 95.373 prompts procedentes de allenai/IF_multi_constraints_upto5, un conjunto disenado con multiples restricciones verificables por prompt (hasta cinco).

La innovacion principal no reside en la arquitectura, sino en el papel del checkpoint dentro de MOPD-Bench: se trata de un profesor congelado que se combina con otros cinco profesores de dominio (matematicas, codigo, ALFWorld, WebShop y Search-QA) para realizar destilacion on-policy multi-profesor sobre un estudiante Qwen3.5-4B. La model card no detalla hiperparametros de GRPO (tamano de grupo, tasa de aprendizaje, numero de pasos), la composicion exacta del dataset ni si hubo fases previas de SFT o DPO; esos datos deben consultarse en el paper.

## Capacidades

- Generacion de texto conversacional en un solo turno, con enfasis en el cumplimiento estricto de restricciones explicitas (formato, longitud, palabras clave, estructuras).
- Seguimiento de instrucciones con multiples restricciones simultaneas (hasta cinco por prompt en el dataset de entrenamiento), evaluable con IFEval e IFBench.
- Razonamiento y generacion de codigo heredados del modelo base Qwen3.5-4B, aunque no son el objetivo del ajuste.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada; depende de las capacidades del modelo base y no se documenta en la model card.
- Soporte de agentes y razonamiento multi-paso: no disponible; el ajuste se limita a un solo turno.
- Capacidades multilingues: no disponibles; la model card no especifica idiomas.
- Capacidades especiales (modo thinking, vision, audio): la etiqueta del repositorio incluye image-text-to-text, pero la model card no documenta capacidades multimodales; el pipeline declarado es text-generation.

## Casos de uso

- Evaluacion de tecnicas de destilacion: el checkpoint sirve como profesor congelado de referencia en MOPD-Bench para medir cuanto de la capacidad de seguimiento de instrucciones se transfiere a un estudiante Qwen3.5-4B mediante destilacion on-policy multi-profesor.
- Generacion de respuestas con formato estricto: en pipelines que exigen salidas con restricciones verificables (JSON, listas numeradas, longitudes maximas, palabras prohibidas), el ajuste GRPO sobre IF_multi_constraints_upto5 refuerza el cumplimiento de hasta cinco restricciones simultaneas.
- Evaluacion comparativa de modelos: como linea base especializada en instruction following para contrastar con el modelo base Qwen3.5-4B sin ajustar o con estudiantes destilados, usando IFEval e IFBench como metricas.
- Investigacion en RL para LLM: reproducir o extender la receta GRPO sobre un dominio concreto con un dataset publico de 95.373 prompts y comparar hiperparametros o funciones de recompensa.
- Filtrado y puntuacion de datos sinteticos: usar el profesor para generar respuestas que cumplan restricciones y construir datasets de entrenamiento o validacion para modelos mas pequenos.
- Despliegue en entornos con recursos limitados: al ser un modelo de 4B en safetensors, puede servirse con vLLM o transformers en una unica GPU para tareas de generacion de texto con requisitos de formato, siempre que no se necesite razonamiento multi-paso ni agentes.
- Analisis de robustez en instrucciones: estudiar como se degrada el cumplimiento de restricciones cuando se anaden condiciones contradictorias o fuera de distribucion, aprovechando que el entrenamiento se limita a un solo turno.

## Benchmarks y rendimiento

La model card identifica IFEval e IFBench como benchmarks in-domain, pero no publica puntuaciones numericas para este checkpoint. El paper asociado (arXiv:2612.36522) y el repositorio MOPD-Bench contienen los resultados completos, que no estan incluidos en la informacion disponible.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa para un modelo de 4B en safetensors, la carga en precision nativa (bf16/fp16) requiere del orden de 8-10 GB de VRAM, y en cuantizacion de 4 bits del orden de 3-4 GB; estas cifras son estimaciones genericas y no estan verificadas para este checkpoint.
- GPU recomendadas: no disponibles. Por tamano, el modelo cabe en GPUs de consumo como RTX 4090 (24 GB) en bf16 y en GPUs de datacenter (A100, H100) sin problemas; no se documentan requisitos especificos.
- Cabe en consumer GPU: si, previsiblemente en tarjetas con 8 GB o mas en cuantizacion de 4 bits y con 16-24 GB en precision nativa; no confirmado por el autor.
- Opciones de despliegue: la model card indica carga directa con transformers y vLLM; tambien es compatible con endpoints estandar de Hugging Face (etiqueta endpoints_compatible). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio / ajuste | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-GRPO-instruction_following | 4B | no disponible | GRPO sobre IF_multi_constraints_upto5 | Apache 2.0 | Hugging Face (mopdEvaluation) |
| Qwen/Qwen3.5-4B | 4B | no disponible | Modelo base sin ajuste GRPO | Apache 2.0 (segun modelo base) | Hugging Face (Qwen) |
| Qwen3.5-4B-GRPO-math | 4B | no disponible | GRPO en matematicas | Apache 2.0 | Hugging Face (mopdEvaluation) |
| Qwen3.5-4B-GRPO-code | 4B | no disponible | GRPO en generacion de codigo | Apache 2.0 | Hugging Face (mopdEvaluation) |
| Qwen3.5-9B-GRPO-instruction_following | 9B | no disponible | GRPO en seguimiento de instrucciones | Apache 2.0 | Hugging Face (mopdEvaluation) |

Los tres ultimos son artefactos de la misma suite MOPD-Bench y comparten receta de entrenamiento; las diferencias son el dominio objetivo y, en el caso del 9B, la escala. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion estrecha: el ajuste GRPO se limita a seguimiento de instrucciones de un solo turno; no hay garantia de mejora en razonamiento multi-paso, agentes, matematicas o codigo, y podria degradar ligeramente capacidades fuera de dominio respecto al modelo base.
- Sesgos: no documentados en la model card; al heredar el modelo base y entrenarse sobre IF_multi_constraints_upto5, puede reflejar los sesgos de ambos.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el entrenamiento con recompensas de cumplimiento de restricciones no penaliza necesariamente la veracidad factual.
- Contexto e idiomas: la longitud de contexto y los idiomas soportados no estan documentados; no se debe asumir soporte multilingue ni ventanas largas sin verificacion empirica.
- Licencia: Apache 2.0, permisiva para uso comercial, pero el modelo deriva de Qwen/Qwen3.5-4B y conviene revisar las condiciones del modelo base.
- Uso en produccion: el checkpoint esta pensado como profesor de destilacion y para evaluacion en MOPD-Bench; su uso directo como asistente conversacional no esta validado por el autor. La etiqueta image-text-to-text del repositorio no esta respaldada por documentacion en la model card.
- Datos incompletos: no se publican hiperparametros de GRPO, curvas de entrenamiento ni resultados numericos de IFEval/IFBench en la ficha; deben consultarse en el paper y el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/mopdEvaluation/Qwen3.5-4B-GRPO-instruction_following
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Paper (arXiv): https://arxiv.org/abs/2612.36522
- Pagina del proyecto MOPD-Bench: https://aim-uofa.github.io/MOPD-Bench
- Repositorio GitHub: https://github.com/aim-uofa/MOPD-Bench
- Dataset y assets: https://huggingface.co/datasets/mopdEvaluation/mopd-data
- Organizacion en Hugging Face: https://huggingface.co/mopdEvaluation
- Dataset de entrenamiento: allenai/IF_multi_constraints_upto5 (referenciado en la model card; no se incluye URL directa en la informacion disponible)
