# MirageZENG/dsaa3051-llama2-backtranslation-backward

## Resumen

DSAA3051-llama2-backtranslation-backward es un adaptador LoRA (entrenado con QLoRA de 4 bits) sobre el modelo base meta-llama/Llama-2-7b-chat-hf. Lo publica el usuario MirageZENG como parte de la asignatura DSAA3051 (trabajo academico numero 3) y su proposito concreto es la "retrotraduccion de instrucciones" en sentido inverso: dado un par respuesta → instruccion, el adaptador aprende a reconstruir la instruccion original a partir de la respuesta. Se inspira en el trabajo de Li et al. (2024), recogido en el arXiv 2308.06259, sobre generacion de instrucciones mediante retrotraduccion.

El modelo no es un modelo completo, sino un adaptador PEFT de aproximadamente 0,1 GB que requiere descargar por separado el base model original (Llama 2 7B Chat), cuyo acceso esta restringido en Hugging Face y exige aceptar la licencia de Meta. La relevancia es fundamentalmente educativa y de investigacion: sirve para experimentar con tecnicas de aumento de datos de instrucciones y para reproducir el pipeline de retrotraduccion descrito en el paper, no como un modelo listo para produccion.

No hay informacion publicada sobre idiomas soportados, benchmarks, contexto extendido ni capacidades adicionales mas alla de las heredadas del base model. El repositorio no registra descargas ni likes en el momento de la consulta y la model card remite a un fichero training_receipt.json para los hiperparametros reales de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2) con adaptador LoRA/QLoRA |
| Parametros totales | 7B en el modelo base; adaptador LoRA de ~0,1 GB (numero exacto no disponible) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada de Llama 2 7B Chat: 4096 tokens, segun el modelo base) |
| Tipos de cuantizacion | entrenamiento en 4 bits (QLoRA); cuantizaciones de inferencia no especificadas |
| Idiomas soportados | no disponibles |
| Licencia | llama2 (Llama 2 Community License) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se monta sobre Llama 2 7B Chat, un transformer decoder-only con atencion multi-cabeza, RoPE y normalizacion RMSNorm, preentrenado por Meta con 2 billones de tokens y afinado con RLHF para conversacion. Sobre esa base, el autor entrena un adaptador LoRA con cuantizacion de 4 bits (QLoRA), lo que reduce drasticamente los requisitos de memoria de entrenamiento y permite ajustar el modelo en hardware de gama media. El repositorio solo incluye los pesos del adaptador, no los del modelo base.

La tarea de entrenamiento es la retrotraduccion inversa de instrucciones: a partir de pares (respuesta, instruccion) se entrena al modelo para que, dada la respuesta, genere la instruccion que la habria producido. Este enfoque procede del trabajo de Li et al. (2024) sobre generacion de datos de instrucciones mediante retrotraduccion, citado en la model card. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO adicional ni innovaciones tecnicas mas alla del propio esquema QLoRA. Los hiperparametros reales (rango LoRA, alpha, learning rate, epochs) se remiten al fichero training_receipt.json del repositorio, que no se ha podido consultar en la informacion proporcionada.

## Capacidades

- Generacion de texto y conversacion multi-turno heredadas de Llama 2 7B Chat.
- Reconstruccion de instrucciones a partir de respuestas (tarea especifica del adaptador).
- Generacion de pares instruccion-respuesta sinteticos para aumento de datos.
- Razonamiento basico y respuesta a preguntas en el rango de capacidad de un modelo de 7B.
- Tool calling y function calling: no documentado de forma especifica para este adaptador.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas; dependen del base model, predominantemente ingles.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Aumento de datos de instrucciones: generar instrucciones plausibles a partir de respuestas existentes para ampliar un dataset de fine-tuning, que es exactamente el objetivo del paper de referencia.
- Investigacion academica sobre retrotraduccion: reproducir y comparar el pipeline de Li et al. (2024) en un entorno controlado con Llama 2 7B.
- Generacion de datasets sinteticos para tareas de clasificacion: dada una respuesta etiquetada, inferir la pregunta o instruccion que la origino.
- Experimentos docentes de PEFT: estudiar el efecto de LoRA/QLoRA sobre un modelo base conocido y comparar adaptadores forward y backward.
- Creacion de pares de entrenamiento para modelos de instrucciones en dominios especificos, partiendo de respuestas de dominio ya disponibles.
- Prototipado de pipelines de destilacion de datos: usar el adaptador como generador de instrucciones en un bucle de curacion de datasets antes de entrenar un modelo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: el adaptador en si ocupa ~0,1 GB, pero requiere cargar Llama 2 7B. En fp16, aproximadamente 14 GB de VRAM; en 4 bits (bitsandbytes), en torno a 4-6 GB.
- GPU recomendadas: A100 40/80 GB o H100 para inferencia en fp16 con contexto largo; RTX 4090 (24 GB) suficiente para fp16; RTX 3090/4080 para 8 bits.
- Consumer GPU: si, cabe en GPUs de 8-12 GB con cuantizacion de 4 bits (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070).
- Despliegue: PEFT + transformers (carga del adaptador sobre el base model), vLLM con soporte LoRA, llama.cpp/Ollama tras fusionar y convertir el adaptador a GGUF, TGI con adaptadores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (backward) | 7B base + LoRA | 4096 (heredado) | Adaptador PEFT | Llama 2 | Publico, requiere acceso al base |
| Adaptador forward equivalente (misma asignatura) | 7B base + LoRA | 4096 | Adaptador PEFT | Llama 2 | no disponible en la informacion |
| Llama 2 7B Chat (base) | 7B | 4096 | Modelo completo | Llama 2 | Publico con aceptacion de licencia |
| Mistral 7B Instruct | 7B | 8192 | Modelo completo | Apache 2.0 | Publico |

La comparativa con adaptadores de retrotraduccion de otros autores no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Es un experimento academico sin validacion en produccion; no se han publicado metricas de calidad.
- El adaptador solo contiene los pesos LoRA; sin el base model de Meta no es utilizable, y el acceso a este esta restringido.
- La licencia llama2 impone restricciones de uso comercial (limite de 700 millones de usuarios mensuales, obligaciones de atribucion y politicas de uso aceptable de Meta).
- Riesgo de alucinacion inherente a Llama 2 7B, agravado por la tarea de reconstruir instrucciones que pueden no existir.
- Idiomas no documentados; el base model esta optimizado para ingles, con soporte limitado de castellano.
- Sin datos sobre sesgos especificos del adaptador; hereda los sesgos del base model y del dataset de entrenamiento (no publicado).
- Contexto limitado a 4096 tokens del base model, insuficiente para respuestas o pares instruccion-respuesta largos.
- El repositorio no registra descargas ni likes: no hay evidencia de uso o validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/MirageZENG/dsaa3051-llama2-backtranslation-backward
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Paper de referencia: https://arxiv.org/abs/2308.06259v3
- Licencia Llama 2: https://ai.meta.com/llama/license/
