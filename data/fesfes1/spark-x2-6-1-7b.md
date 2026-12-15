# fesfes1/Spark-X2.6-1.7B

## Resumen

Spark-X2.6-1.7B es un modelo de lenguaje compacto de tipo decoder-only transformer desarrollado por XHToken como parte de la serie Spark-X2.6, que se lanza despues de Spark-X2.6-4B. Es un fine-tuning del modelo base Spark-X2.6-1.7B-Base y mantiene exactamente la misma arquitectura que Spark-X2.5-1.7B, obteniendo sus mejoras de capacidad mediante un post-entrenamiento reforzado. Con 1.707.657.216 parametros (aproximadamente 1,7 mil millones), esta disenado para despliegue en dispositivo (on-device) y entornos con recursos limitados.

El modelo se distribuye bajo licencia Apache 2.0 y soporta ingles y chino. Sus puntos fuertes declarados son el uso de herramientas (tool calling), la planificacion multi-paso, la ingenieria de software, el razonamiento sobre contextos largos y el rendimiento multilingue, con un modo de razonamiento configurable en tres niveles (ninguno, bajo y alto) que permite equilibrar calidad, latencia y coste de inferencia. El repositorio ocupa 3,4 GB y usa el formato de pesos safetensors con codigo personalizado (`custom_code`), lo que exige `trust_remote_code=True` en Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (arquitectura identica a Spark-X2.5-1.7B) |
| Parametros totales | 1.707.657.216 (aprox. 1,7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de generacion usa `max_new_tokens=131072`, lo que sugiere soporte de contextos muy largos, pero no se especifica la ventana oficial) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato Hugging Face Transformers) |

## Arquitectura y entrenamiento

Spark-X2.6-1.7B es un transformer decoder-only de aproximadamente 1,7 mil millones de parametros. Segun la model card, conserva exactamente la misma arquitectura que Spark-X2.5-1.7B y sus mejoras provienen exclusivamente de un post-entrenamiento mejorado, no de cambios estructurales. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas concretas como RLHF o DPO.

La innovacion tecnica destacable es el control del presupuesto de razonamiento (thinking budget) en tres niveles configurables: ninguno, bajo y alto. Segun las mediciones del autor, al pasar de razonamiento alto a bajo, la puntuacion media de Spark-X2.6-1.7B cae 4,0 puntos mientras que la longitud media de salida se reduce un 37,3%. Ademas, el autor publica una implementacion optimizada de llama.cpp que mejora el throughput de decodificacion en todos los contextos probados sobre una RTX 4090.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles y chino.
- Razonamiento con modo thinking configurable (ninguno, bajo, alto) mediante etiquetas think.
- Programacion y tareas de ingenieria de software.
- Uso de herramientas y function calling, con mejoras declaradas en tool use complejo.
- Planificacion multi-paso y comportamiento agentico.
- Razonamiento sobre contextos largos.
- Capacidades matematicas.
- Rendimiento multilingue (limitado a ingles y chino segun los metadatos).
- Decodificacion eficiente para inferencia en dispositivo.

## Casos de uso

- Asistente de programacion local: el modelo puede generar y revisar codigo en un portatil o estacion de trabajo sin GPU de gama alta, usando el nivel de razonamiento bajo para autocompletado rapido y el alto para depuracion de errores complejos.
- Agente autonomo en dispositivo: con soporte de tool calling y planificacion multi-paso, puede orquestar llamadas a APIs locales o herramientas del sistema en flujos de automatizacion personal.
- Atencion al cliente bilingue: cubre conversaciones multi-turno en ingles y chino con un coste de inferencia bajo, adecuado para despliegue en servidores modestos o en el borde.
- Analisis de documentos extensos: el modelo esta entrenado para razonar sobre contextos largos, lo que permite resumir o responder preguntas sobre informes y contratos largos.
- Generacion de codigo en pipelines de CI/CD: puede integrarse en revisiones automaticas de cambios, generando explicaciones o parches con latencia controlada mediante el presupuesto de razonamiento bajo.
- Tutoria y resolucion de problemas matematicos: el modo de razonamiento alto mejora la precision en tareas de matematicas a cambio de mayor longitud de salida.
- Prototipado rapido de chatbots: al requerir solo 3,4 GB de pesos, es adecuado para entornos de desarrollo con recursos limitados y para pruebas locales con Transformers.

## Benchmarks y rendimiento

La model card incluye graficas de benchmarks (agent, code, math, general y knowledge) y afirma que Spark-X2.6-1.7B supera a modelos de tamano comparable en la mayoria de pruebas, pero los valores numericos no estan disponibles en el texto proporcionado (solo se referencian imagenes SVG no legibles). El unico dato numerico concreto es la comparativa de esfuerzo de razonamiento: al pasar de alto a bajo, la puntuacion media cae 4,0 puntos y la longitud media de salida se reduce un 37,3%.

No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 1,7B de parametros en FP16 se situaria en torno a 3,4-4 GB, y en cuantizacion de 4 bits en torno a 1-1,5 GB (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: el autor evalua el rendimiento de decodificacion en una RTX 4090 con su implementacion optimizada de llama.cpp.
- Cabe en GPU de consumo: si, por su tamano es apto para GPUs de consumo como la RTX 4090 y, previsiblemente, modelos con 8 GB o mas de VRAM (no confirmado).
- Opciones de despliegue: Transformers (requiere `transformers==4.57.1` y `trust_remote_code=True`), SGLang (imagen Docker `lmsysorg/sglang:nightly-dev-cu13-20260827-20621aa1`) y llama.cpp mediante el fork optimizado del autor.
- Latencia y throughput: el autor afirma que logra el mayor throughput de decodificacion entre modelos de tamano comparable en contextos cortos, superando a Qwen3.5-2B, MiniCPM-2B y LFM2.5-2.6B, pero no se proporcionan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Spark-X2.6-1.7B | 1,7B | no disponible | Apache 2.0 | Modelo evaluado; mejoras via post-entrenamiento |
| Qwen3.5-2B | ~2B | no disponible | no disponible | Referencia del autor en throughput de decodificacion |
| MiniCPM-2B | ~2B | no disponible | no disponible | Referencia del autor en throughput de decodificacion |
| LFM2.5-2.6B | ~2,6B | no disponible | no disponible | Referencia del autor en throughput de decodificacion |

Los datos de rendimiento comparativo solo se presentan en graficas no legibles en la informacion disponible; no se dispone de cifras numericas para la comparativa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de este tamano; no se documenta mitigacion especifica.
- Limitaciones de idioma: solo se declaran ingles y chino; el rendimiento en castellano u otros idiomas no esta garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del autor en el entorno de inferencia.
- Caveats para produccion: la model card no detalla la longitud de contexto oficial ni los tipos de cuantizacion soportados; el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion muy limitada y escasa validacion comunitaria. La fecha de creacion indicada (2026-12-15) debe verificarse antes de usar el modelo en produccion.
- El modelo es un fine-tuning de un modelo base de terceros (XHToken/Spark-X2.6-1.7B-Base) publicado por el usuario fesfes1; conviene confirmar la procedencia y la integridad de los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/fesfes1/Spark-X2.6-1.7B
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-1.7B-Base
- FAQ de Spark: https://github.com/XHToken/Spark-X2.6/wiki/FAQ
- Local runtimes: https://github.com/XHToken/Spark-X2.6/wiki/FAQ#local-runtimes
- Repositorio llama.cpp optimizado: https://github.com/XHToken/llama.cpp
- Slack: https://join.slack.com/t/tokenspark/shared_invite/zt-432qf8l2f-5~dLyXv8uETr0P0UuC07nw
- Discord: https://discord.gg/kTDE2Hg8aw
- YouTube: https://www.youtube.com/@SparkLLM
- dev.to: https://dev.to/sparkllm
- Bluesky: https://bsky.app/profile/sparkllm.bsky.social
- X: https://x.com/sparkllm
- Zhihu: https://www.zhihu.com/people/zhiikz7qh7m
