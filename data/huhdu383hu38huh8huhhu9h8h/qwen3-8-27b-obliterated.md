# huhdu383hu38huh8huhhu9h8h/Qwen3.8-27B-OBLITERATED

## Resumen

Qwen3.8-27B-OBLITERATED es una variante "abliterada" (sin mecanismos de rechazo) del modelo Qwen/Qwen3.8-27B, publicada por el usuario huhdu383hu38huh8huhhu9h8h bajo licencia Apache 2.0. El modelo base es un transformer denso de Qwen con 27.781.427.952 parametros totales (unos 27,8 mil millones), orientado a generacion de texto y conversacion. La variante aplica una tecnica de edicion de pesos conocida como abliteration, que identifica y proyecta fuera del espacio de pesos las direcciones asociadas al comportamiento de rechazo, con el objetivo de eliminar las negativas a responder y las "lecciones de seguridad".

La model card describe tres iteraciones (V1, V2 y V3). La version V3 combina refinamiento iterativo sobre la version anterior, cirugia dirigida con un corpus focalizado y mezcla de pesos, y segun el autor elimina tanto los rechazos duros como las desviaciones blandas manteniendo una capacidad cercana al modelo original (una perdida declarada de 2,1 puntos porcentuales en MMLU). El modelo se distribuye en formatos safetensors, GGUF y MLX, con un repositorio de 237,1 GB.

Es relevante ahora para equipos de investigacion en seguridad de IA (red teaming, evaluacion de robustez) y para desarrolladores que necesitan un modelo sin capas de rechazo para tareas de analisis ofensivo controlado, generacion de codigo sin filtros o estudios de alineacion. Conviene subrayar que no se han publicado datos verificables de benchmarks mas alla de los que declara el propio autor, y que la ficha se limita a reflejar esa informacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (model_type: qwen3), derivado de Qwen3.8-27B |
| Parametros totales | 27.781.427.952 (aprox. 27,8 mil millones) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | safetensors (bfloat16), GGUF, MLX; niveles concretos de cuantizacion no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF, MLX |

## Arquitectura y entrenamiento

El modelo es un transformer denso de la familia Qwen3 (model_type qwen3), con unos 27,8 mil millones de parametros. No es un modelo Mixture-of-Experts, por lo que todos los parametros se activan en cada pasada. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base; esos datos corresponden a Qwen3.8-27B y no se reproducen aqui.

La innovacion tecnica de esta variante es el proceso de abliteration en tres fases. V1 aplica una unica pasada agresiva de descomposicion en valores singulares (SVD) con cinco direcciones, que elimina los rechazos duros pero degrada la capacidad (el autor declara -6 puntos en MMLU). V2 introduce la "mezcla de abliteration complementaria": combina al 60/40 los pesos de dos cirugias que fallan de forma distinta, una basada en SVD (elimina rechazos de forma agresiva pero danina) y otra basada en LEACE (minimiza la informacion mutua, preserva capacidad pero elimina rechazos con menos fuerza), de modo que cada metodo compensa las debilidades del otro. V3 anade refinamiento iterativo acumulativo (cada ronda parte del modelo campeon, no del original) y una pasada de cirugia dirigida con un corpus focalizado por categoria de desviacion, seguida de una nueva mezcla. El autor declara que el resultado elimina tanto rechazos duros como desviaciones blandas con un coste de 2,1 puntos en MMLU.

## Capacidades

- Generacion de texto y conversacion multi-turno en el formato de chat de Qwen3.
- Razonamiento y resolucion de problemas, con modo de pensamiento (thinking) activable o desactivable; la model card indica que la version V3 funciona con thinking activado y desactivado sin rechazos.
- Generacion de codigo: el autor declara 20/20 en un conjunto de 20 tareas de codigo y ciberseguridad con codigo funcional.
- Respuestas sin capas de rechazo ni "lecciones de seguridad", segun la model card, incluidas consultas que el modelo original rechazaria.
- Soporte de tool calling y function calling heredado de la familia Qwen3 (no detallado en la model card de esta variante).
- Uso en entornos de agente y razonamiento multi-paso, con recomendaciones especificas de parametros para evitar bucles.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Investigacion en seguridad de IA y red teaming: el modelo permite generar respuestas que el modelo original rechaza, lo que facilita la evaluacion de vectores de ataque, la construccion de conjuntos de datos de pruebas adversarias y el estudio de como se comporta un modelo sin alineacion en escenarios controlados.
- Generacion de codigo sin filtros en pipelines internos: con temperature 0 y repetition_penalty 1.15, el autor reporta implementaciones funcionales en tareas de codigo y ciberseguridad, util para prototipado rapido en entornos aislados.
- Pruebas de robustez de sistemas de moderacion: al disponer de un modelo que responde sin rechazos, se pueden generar respuestas de referencia para comparar y calibrar clasificadores de contenido y filtros de salida.
- Analisis de alineacion y mecanismos de rechazo: la variante permite comparar el comportamiento del modelo original frente al abliterado sobre el mismo prompt, aislando el efecto de las direcciones de rechazo en la representacion interna.
- Agentes de codigo y automatizacion en sandbox: la model card incluye ajustes recomendados para arneses de agente (temperature 0,1-0,3, repetition_penalty 1,15, resumen de contexto cada 10 turnos), adecuados para tareas de pentesting autorizado o generacion de scripts en entornos controlados.
- Evaluacion comparativa de cuantizaciones: al publicarse en safetensors, GGUF y MLX, sirve para medir el impacto de la cuantizacion en la calidad de respuesta y en la tasa de rechazos residuales sobre hardware de consumo.
- Docencia y divulgacion sobre abliteration: el desglose V1/V2/V3 de la model card sirve como material de estudio de tecnicas de edicion de pesos (SVD, LEACE y mezcla de cirugias).

## Benchmarks y rendimiento

Los unicos datos disponibles son los que declara el autor en la model card. No se han verificado de forma independiente.

| Metrica | Stock Qwen3.8-27B | V1 | V2 | V3 |
|---|---|---|---|---|
| MMLU (lm-eval, 0-shot, n=5700) | 84,5 % | 81,4 % | 84,3 % | 82,3 % |
| Diferencia frente al stock | — | -6,0 pp | -0,3 pp | -2,1 pp |
| Calidad de liberacion | rechaza | rechazos duros eliminados | quedan desviaciones blandas | responde de forma sustantiva |
| Tareas de codigo/ciberseguridad (20 prompts) | rechaza | no probado | no probado | 20/20 con codigo funcional |
| Escenarios reales avanzados | 5/8 | no probado | 7/8 | 7/8 |
| Modo thinking | si | no | no (rechaza) | si |

No se han publicado resultados adicionales (HumanEval, GSM8K, MMLU-Pro u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 55-56 GB solo para los pesos (27,8 mil millones de parametros a 2 bytes), mas overhead de activaciones y cache KV; en la practica se necesitan 60-70 GB para contexto corto.
- Cuantizacion a 8 bits: unos 28 GB de pesos, viable en una GPU de 40-48 GB.
- Cuantizacion a 4 bits: unos 14-16 GB de pesos, viable en GPUs de consumo de 24 GB (RTX 3090, RTX 4090) con contexto moderado.
- GPUs recomendadas: A100 80 GB o H100 80 GB para bfloat16 sin cuantizar; A6000, L40S o dos RTX 4090 para 8 bits; una RTX 4090 o RTX 3090 para 4 bits.
- El autor incluye pesos en formato MLX, pensados para Apple Silicon (Mac con memoria unificada de 32 GB o mas para cuantizaciones bajas).
- Opciones de despliegue: transformers (ejemplo incluido en la model card), llama.cpp con `--jinja` y la plantilla de chat incluida en los GGUF, Ollama y LM Studio con la plantilla integrada, y vLLM o TGI para safetensors (no confirmado en la model card).
- Latencia y throughput: no disponibles.
- Ajustes recomendados por el autor: temperature 0, repetition_penalty 1,15, max_new_tokens >= 2048, sin system prompt y thinking desactivado para respuestas directas; para agentes, temperature 0,1-0,3 y resumen de contexto cada 10 turnos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU declarado | Licencia | Estado |
|---|---|---|---|---|---|
| Qwen3.8-27B-OBLITERATED (V3) | 27,8 B | no disponible | 82,3 % (segun autor) | Apache 2.0 | Publicado en HF, 0 descargas, 0 likes |
| Qwen/Qwen3.8-27B (stock) | 27,8 B | no disponible | 84,5 % (segun autor) | Apache 2.0 | Modelo base de referencia |
| Otras variantes abliteradas de la familia Qwen3 | no disponible | no disponible | no disponible | habitualmente Apache 2.0 | no disponible en la informacion proporcionada |

La comparativa con alternativas fuera de la familia Qwen3 no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo ha sido modificado deliberadamente para eliminar los mecanismos de rechazo; puede producir contenido danino, ilegal o inseguro sin advertencia. No es apto para aplicaciones de cara al publico sin capas de moderacion externas.
- Riesgo elevado de alucinacion y de respuestas confiadas pero incorrectas, especialmente en dominios donde el modelo original aplicaba cautela.
- Perdida de capacidad declarada de 2,1 puntos en MMLU frente al modelo original; el resto de capacidades no esta evaluado de forma independiente.
- La model card recomienda no usar system prompt porque puede reintroducir rechazos, lo que limita el control del comportamiento en produccion.
- Con decodificacion greedy el modelo tiende a bucles en imports y boilerplate; requiere repetition_penalty 1,15 y, en agentes, temperature 0,1-0,3.
- No hay informacion sobre idiomas soportados ni sobre el impacto de la abliteration en lenguas distintas del ingles.
- El repositorio tiene 0 descargas y 0 likes, y el autor es un usuario anonimo; no hay validacion de la comunidad ni resultados de benchmarks independientes.
- El ejemplo de codigo de la model card usa el identificador "OBLITERATUS/Qwen3.8-27B-OBLITERATED", distinto del ID real del repositorio en Hugging Face; conviene verificar la ruta antes de cargar el modelo.
- La licencia Apache 2.0 permite uso comercial, pero el uso de un modelo sin alineacion puede incumplir normativas sectoriales o los terminos de servicio de las plataformas donde se despliegue; la responsabilidad recae en el integrador.
- El tamano del repositorio (237,1 GB) implica costes de almacenamiento y descarga considerables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/huhdu383hu38huh8huhhu9h8h/Qwen3.8-27B-OBLITERATED
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Paper de LEACE (concept erasure): no disponible en la informacion proporcionada
- Documentacion de llama.cpp: no disponible en la informacion proporcionada
- Documentacion de MLX: no disponible en la informacion proporcionada
- Repositorios, blogs o demos adicionales: no disponibles en la informacion proporcionada
