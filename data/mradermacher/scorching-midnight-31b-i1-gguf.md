# mradermacher/Scorching-Midnight-31B-i1-GGUF

## Resumen

Scorching-Midnight-31B-i1-GGUF es la distribucion en formato GGUF del modelo Cyclone-Labs/Scorching-Midnight-31B, un modelo de lenguaje de aproximadamente 30.700 millones de parametros orientado a roleplay, narracion creativa y conversaciones con contenido para adultos (etiquetado como nsfw). El modelo base es fruto de una fusion (merge) realizada con mergekit, segun las etiquetas declaradas en la model card, y esta publicado por mradermacher, creador habitual de cuantizaciones GGUF en el ecosistema Hugging Face.

El problema que resuelve esta publicacion es la distribucion eficiente del modelo en hardware de consumo: el repositorio ofrece una bateria amplia de cuantizaciones con imatrix (desde IQ1_S de 7,3 GB hasta Q6_K de 25,3 GB), lo que permite ejecutar un modelo de 31B en tarjetas graficas de 8 a 24 GB de VRAM. La utilidad practica para desarrolladores e investigadores es disponer de un modelo conversacional especializado en narrativa y personajes, listo para usar con llama.cpp, Ollama u otros runtimes compatibles con GGUF.

A fecha de diciembre de 2026, el repositorio acumula 3.782 descargas y ocupa 334,8 GB en el Hub, lo que refleja el numero de variantes publicadas. La model card no documenta detalles de entrenamiento, datos de entrenamiento, benchmarks ni longitud de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (deducido de la etiqueta transformers y del formato GGUF); detalles internos no disponibles |
| Parametros totales | 30.697.345.596 (~30,7 B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (cuantizaciones i1 con imatrix) |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado con imatrix); el modelo base esta en formato transformers |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del modelo base mas alla de las etiquetas `transformers`, `mergekit` y `merge`, que indican que Cyclone-Labs/Scorching-Midnight-31B se construyo mediante fusion de modelos (model merging) con mergekit. El tamano de pesos completos declarado en los metadatos del Hub es de 30.697.345.596 parametros. La model card menciona ademas que se trata de un "vision model" y remite a los ficheros mmproj del repositorio estatico, aunque no se detalla la arquitectura de la parte de vision.

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre procesos de RLHF, DPO o similar. La cuantizacion publicada por mradermacher emplea imatrix (importance matrix) para las variantes i1, lo que mejora la calidad de las cuantizaciones de baja precision respecto a las estaticas; el repositorio hermano `mradermacher/Scorching-Midnight-31B-GGUF` contiene las cuantizaciones estaticas.

## Capacidades

- Generacion de texto conversacional en ingles, con enfasis declarado en roleplay y narracion creativa (storytelling).
- Soporte de conversaciones con personajes y contexto narrativo prolongado (la ventana de contexto concreta no esta documentada).
- Contenido para adultos (nsfw): el modelo esta etiquetado explicitamente como `not-for-all-adversaries` y `nsfw`.
- Capacidad de vision: la model card indica que es un modelo de vision y que los ficheros mmproj, si existen, se encuentran en el repositorio estatico.
- Tool calling / function calling: no disponible (no se documenta).
- Soporte de agentes y razonamiento multi-paso: no disponible (no se documenta).
- Capacidades multilingues: solo ingles segun la model card.

## Casos de uso

- Roleplay conversacional con personajes: el modelo esta afinado o fusionado especificamente para roleplay y storytelling, por lo que es adecuado para bots de personajes con personalidad consistente en ingles.
- Generacion de ficcion y narrativa interactiva: sirve para asistir en la escritura de relatos, con continuacion de escenas y mantenimiento de estilo; la cuantizacion Q4_K_M de 18,8 GB es un punto de partida razonable para uso local.
- Chat de entretenimiento para adultos: el etiquetado nsfw indica que las politicas de contenido del modelo son permisivas; debe desplegarse en entornos con control de acceso y verificacion de edad.
- Prototipado de aplicaciones conversacionales en local: permite integrar un modelo de 31B en llama.cpp u Ollama sin depender de APIs, usando cuantizaciones IQ3 o Q4 segun la VRAM disponible.
- Evaluacion e investigacion de tecnicas de merging: al proceder de mergekit con licencia Apache 2.0, es un objeto de estudio util para comparar el comportamiento de fusiones con contenido creativo frente a modelos base.
- Generacion asistida en pipelines de escritura creativa: puede integrarse en herramientas de escritura para sugerir dialogos y descripciones, siempre con revision humana por el riesgo de alucinacion.
- Despliegue offline en estaciones de trabajo: las variantes IQ2 e IQ3 (8,8-15,4 GB) permiten ejecutar el modelo en equipos sin conexion a internet para tareas de entretenimiento o generacion creativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los tamanos de fichero publicados indican un rango de 7,3 GB (IQ1_S) a 25,3 GB (Q6_K); conviene anadir margen para el contexto y overhead del runtime (por ejemplo, 1-3 GB adicionales).
- Cabe en GPU de consumo: si. Con 8 GB de VRAM, variantes IQ1_S/IQ1_M (7,3-7,8 GB) con margen muy justo; con 12 GB, IQ2/IQ3 (8,8-15,4 GB, siendo recomendable hasta IQ3_S de 13,9 GB); con 16 GB, Q4_K_S (17,9 GB en RAM o con descarga de capas a CPU) o IQ4_XS (16,8 GB, muy justo); con 24 GB (RTX 3090/4090), Q4_K_M (18,8 GB) o Q5_K_M (21,9 GB) caben con contexto moderado.
- GPU recomendadas: RTX 4060 Ti 16 GB o RTX 4070 Ti Super 16 GB para cuantizaciones IQ4; RTX 4090/3090 24 GB para Q4_K_M y Q5; A100/H100 para el modelo sin cuantizar o cuantizaciones altas con contexto largo. No hay datos especificos de soporte de las variantes en GPU profesionales, pero el formato GGUF es agnostico.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama (importando el GGUF), y cualquier runtime compatible con GGUF; el modelo base con las etiquetas de transformers se puede ejecutar con vLLM o TGI si se dispone de los pesos originales. La model card indica `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Scorching-Midnight-31B-i1-GGUF | ~30,7 B | No disponible | Apache 2.0 | GGUF (cuantizado) | Fusion orientada a roleplay/nsfw; solo ingles |
| Scorching-Midnight-31B (base, Cyclone-Labs) | ~30,7 B | No disponible | Apache 2.0 | transformers | Modelo original del que derivan estos GGUF |
| Scorching-Midnight-31B-GGUF (estatico, mradermacher) | ~30,7 B | No disponible | Apache 2.0 | GGUF | Cuantizaciones estaticas del mismo modelo |
| Modelos comparables de 30-34B para roleplay | No disponible | No disponible | No disponible | No disponible | No se dispone de informacion suficiente para fijar comparaciones cuantitativas |

No se dispone de datos de rendimiento del modelo ni de alternativas comparables concretas en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles segun la model card; el uso en castellano degradara la calidad.
- Contenido para adultos (nsfw) y etiqueta `not-for-all-audiences`: no es apto para uso sin CONTROL de edad y moderacion en aplicaciones publicas.
- Riesgo de alucinacion: al ser una fusion creativa sin datos de entrenamiento documentados, no hay garantias de factualidad; no usar para tareas de conocimiento sin verificacion.
- No hay informacion sobre longitud de contexto; planificar el diseno de prompts y limitar el contexto por precaucion.
- Los modelos fusionados pueden heredar sesgos y comportamientos de los modelos base; no hay documentacion de seguridad ni de mitigaciones.
- Las cuantizaciones por debajo de IQ3 pierden calidad apreciable segun las notas del propio autor ("for the desperate", "very low quality"); no recomendadas para produccion.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado y el etiquetado nsfw pueden exigir cumplimiento regulatorio adicional en segun que jurisdicciones.
- No se documenta soporte de tool calling ni de agentes; no asumir estas capacidades en produccion.
- La model card es generica de mradermacher y no incluye informacion de seguridad, evaluacion ni limitaciones especificas del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Scorching-Midnight-31B-i1-GGUF
- Modelo base: https://huggingface.co/Cyclone-Labs/Scorching-Midnight-31B
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Scorching-Midnight-31B-GGUF
- Pagina de resumen del autor: https://hf.tst.eu/model#Scorching-Midnight-31B-i1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Ejemplo de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Empresa del autor: https://www.nethype.de/
