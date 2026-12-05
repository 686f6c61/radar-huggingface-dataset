# edwardcapriolo/Spark-X2.6-1.7B-JQ4

## Resumen

Spark-X2.6-1.7B es un modelo de lenguaje compacto de 1.700 millones de parametros desarrollado por XHToken, disenado especificamente para inferencia en dispositivo (on-device). Se trata de la segunda entrega de la serie Spark-X2.6, tras el Spark-X2.6-4B, y constituye una mejora mediante post-entrenamiento sobre el Spark-X2.5-1.7B, del que conserva exactamente la misma arquitectura. Su proposito es ofrecer capacidades de codigo, uso de herramientas, contexto largo y razonamiento multilingue en hardware de consumo.

La ficha que nos ocupa, `edwardcapriolo/Spark-X2.6-1.7B-JQ4`, no es el modelo original sino una cuantizacion generada con la herramienta Reckoning Q.O.D. (Quantize On Demand), un motor de inferencia local en Java desarrollado por Edward Capriolo. Esta version reescribe 84 tensores de pesos al formato Q4 propietario de Reckoning, reduciendo el tamano de 3,2 GB a 1,7 GB, manteniendo intactos la model card y los metadatos del tokenizer.

El modelo base soporta ingles y chino, se distribuye bajo licencia Apache 2.0 y esta orientado a despliegues locales donde el throughput de decodificacion y la latencia importan mas que el rendimiento absoluto en benchmarks. Su principal innovacion es un presupuesto de razonamiento configurable en tres niveles (ninguno, bajo, alto) que permite ajustar el equilibrio entre calidad y coste computacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (misma arquitectura que Spark-X2.5-1.7B; detalles internos no disponibles) |
| Parametros totales | 1.700 millones (1.7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (la model card menciona capacidades de contexto largo sin cifra concreta) |
| Tipos de cuantizacion | Q4 propietario de Reckoning (84 tensores cuantizados); el modelo base admite cuantizaciones estandar via llama.cpp |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (con transformaciones de normalizacion de forma y sidecars `.qb` de Reckoning); el modelo base dispone de implementacion optimizada en llama.cpp |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only identico al de Spark-X2.5-1.7B. Las mejoras de capacidad de la version 2.6 provienen exclusivamente de un post-entrenamiento mejorado, no de cambios estructurales. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; estos datos no estan disponibles en la informacion proporcionada.

La innovacion tecnica destacable es el presupuesto de razonamiento configurable: el modelo admite tres niveles de esfuerzo (none, low, high). Segun las mediciones del autor, al pasar de esfuerzo alto a bajo la puntuacion media cae 4,0 puntos mientras que la longitud media de salida se reduce un 37,3% (frente a una caida de 1,7 puntos y 22,0% de reduccion en el modelo de 4B). Adicionalmente, XHToken mantiene un fork optimizado de llama.cpp que amplifica la ventaja de throughput en todos los rangos de contexto probados sobre una RTX 4090. La cuantizacion JQ4 de esta ficha aplica el formato Q4 de Reckoning, que reescribe matrices seleccionadas y genera un manifiesto de procedencia (`reckoning-quantization.json`) con las rutas de origen y destino y los cambios de dtype.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento con control de esfuerzo: modos none, low y high que permiten ajustar latencia y coste.
- Codigo: mejoras sustanciales en tareas de ingenieria de software segun el autor.
- Uso de herramientas (tool calling) y planificacion multi-paso para flujos agenticos.
- Razonamiento sobre contextos extendidos (long-context), sin cifra publica de ventana.
- Matematicas y tareas de conocimiento general.
- Capacidad de ejecucion en dispositivo con throughput de decodificacion lider entre modelos de tamano comparable segun las evaluaciones del autor.
- Soporte de las etiquetas think para el modo de razonamiento, activables mediante `enable_thinking=True` en el chat template.

## Casos de uso

- Asistentes locales en dispositivo: el modelo cabe en 1,7 GB cuantizado, lo que permite desplegarlo en portatiles y equipos de gama media para asistentes conversacionales sin conexion, con el modo de razonamiento en none o low para minimizar latencia.
- Agentes de automatizacion con tool calling: su soporte de function calling y planificacion multi-paso permite construir agentes que invoquen APIs, consulten bases de datos o ejecuten comandos en entornos controlados, usando el nivel de esfuerzo high solo en los pasos criticos.
- Asistencia de codigo en IDE: con 1,7B parametros y cuantizacion Q4 puede integrarse en extensiones de editor para autocompletado y explicacion de fragmentos, manteniendo el contexto en local y evitando enviar codigo propietario a la nube.
- Procesamiento de documentos largos en chino e ingles: sus capacidades de contexto largo lo hacen adecuado para resumir y extraer informacion de informes bilingues, aunque la ventana exacta debe verificarse en la configuracion del modelo base.
- Clasificacion y extraccion de entidades en pipelines ETL: el modelo puede etiquetar y estructurar texto no supervisado en lotes, con el modo de razonamiento desactivado para maximizar throughput.
- Educacion y tutoria automatizada: conversaciones multi-turno con explicaciones paso a paso, ajustando el nivel de razonamiento segun la dificultad de la pregunta del estudiante.
- Prototipado rapido de aplicaciones LLM: al ser Apache 2.0 y ejecutable en CPU/GPU de consumo, sirve como modelo de desarrollo antes de escalar a variantes mayores de la misma familia.

## Benchmarks y rendimiento

La model card incluye graficos de benchmarks (agent, code, math, general y knowledge) y de throughput de inferencia, pero los valores numericos no estan disponibles en la informacion proporcionada; solo se indica que supera a modelos de tamano comparable en la mayoria de pruebas. Los unicos datos cuantitativos publicados son los del presupuesto de razonamiento:

| Metrica | Spark-X2.6-1.7B | Spark-X2.6-4B |
|---|---|---|
| Caida de puntuacion media (high a low) | 4,0 puntos | 1,7 puntos |
| Reduccion de longitud media de salida (high a low) | 37,3% | 22,0% |

No se han publicado resultados numericos detallados de MMLU, HumanEval, GSM8K u otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,7 GB para los pesos en Q4; con overhead de contexto y KV cache, un presupuesto de 2,5 a 4 GB es realista para ventanas moderadas.
- GPU recomendadas: RTX 4090 (el autor publica mediciones de throughput en esta GPU), asi como cualquier GPU con 4 GB o mas de VRAM.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas (GTX 1650, RTX 3050, RTX 4060, etc.); tambien es viable en CPU gracias a su tamano reducido.
- Opciones de despliegue: transformers (requiere `transformers==4.57.1` y `trust_remote_code=True`), llama.cpp (con el fork optimizado de XHToken), y el motor Reckoning en Java para cargar los tensores Q4 de esta ficha. No se confirma soporte de vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput: el autor afirma un throughput de decodificacion lider entre modelos de tamano comparable (Qwen3.5-2B, MiniCPM-2B, LFM2.5-2.6B) en contextos cortos, con ventaja ampliada en la RTX 4090; no se publican cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Spark-X2.6-1.7B (esta ficha, JQ4) | 1,7B | No disponible | Apache 2.0 | Cuantizado en Q4 de Reckoning; enfocado a on-device |
| Qwen3.5-2B | ~2B | No disponible | No disponible | Citado por el autor como referencia de throughput |
| MiniCPM-2B | ~2B | No disponible | No disponible | Citado por el autor como referencia de throughput |
| LFM2.5-2.6B | 2,6B | No disponible | No disponible | Citado por el autor como referencia de throughput |

El autor situa a Spark-X2.6-1.7B por delante de estos modelos en la mayoria de benchmarks y en throughput de decodificacion en contexto corto, pero no se dispone de los valores numericos para verificar la comparacion.

## Limitaciones y advertencias

- Solo soporta ingles y chino; el rendimiento en castellano u otros idiomas no esta evaluado y probablemente sea deficiente.
- Riesgo de alucinacion inherente a modelos de 1,7B parametros, especialmente en tareas de conocimiento factual y matematicas complejas.
- La cuantizacion Q4 es propietaria (formato Reckoning) y requiere su motor Java; no es directamente compatible con llama.cpp, vLLM ni otras herramientas estandar sin conversion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion comunitaria de la calidad de la cuantizacion.
- La model card no documenta sesgos conocidos, composicion del dataset ni procesos de alineacion; la evaluacion de riesgos queda a cargo del usuario.
- Aunque la licencia es Apache 2.0, conviene verificar los terminos del modelo base y de la herramienta Reckoning antes de un uso comercial.
- El modelo base requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor; auditar antes de desplegar en produccion.
- No se dispone de cifra oficial de longitud de contexto; validar empiricamente antes de disenar aplicaciones que dependan de ventanas largas.

## Enlaces

- Modelo en Hugging Face (esta ficha): https://huggingface.co/edwardcapriolo/Spark-X2.6-1.7B-JQ4
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-1.7B-Base
- Modelo original: https://huggingface.co/XHToken/Spark-X2.6-1.7B
- Motor Reckoning (Java): https://github.com/edwardcapriolo/reckoning
- Fork optimizado de llama.cpp: https://github.com/XHToken/llama.cpp
- Slack: https://join.slack.com/t/tokenspark/shared_invite/zt-432qf8l2f-5~dLyXv8uETr0P0UuC07nw
- Discord: https://discord.gg/kTDE2Hg8aw
- YouTube: https://www.youtube.com/@SparkLLM
- dev.to: https://dev.to/sparkllm
- Bluesky: https://bsky.app/profile/sparkllm.bsky.social
- X: https://x.com/sparkllm
- Zhihu: https://www.zhihu.com/people/zhiikz7qh7m
