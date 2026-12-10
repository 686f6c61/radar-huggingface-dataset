# mradermacher/HealthGPT-Pro-27B-GGUF

## Resumen

HealthGPT-Pro-27B-GGUF es la version cuantizada en formato GGUF del modelo multimodal sanitario HealthGPT-Pro-27B, desarrollado originalmente por el usuario lintw y empaquetado para inferencia local ligera por mradermacher, conocido por producir cuantizaciones estaticas de modelos open source. El modelo base es un MLLM (multimodal large language model) de aproximadamente 26.900 millones de parametros orientado a tareas medicas, con soporte para texto e imagenes y entrenado para los idiomas ingles y chino.

Esta publicacion no introduce cambios en los pesos del modelo original: se limita a ofrecer los mismos parametros en distintos niveles de cuantizacion GGUF (desde Q2_K hasta Q8_0) junto con los ficheros mmproj necesarios para el procesamiento de imagenes. El repositorio ocupa 189,8 GB en total por acumular todas las variantes, aunque cada cuantizacion individual pesa entre 11,2 GB (Q2_K) y 28,7 GB (Q8_0), lo que permite desplegar el modelo en hardware de consumo con suficiente VRAM o RAM.

La relevancia de esta ficha radica en que facilita el uso de un modelo especializado en dominio sanitario en entornos donde no se dispone de GPUs de datacenter, manteniendo la licencia Apache 2.0 del modelo original y la compatibilidad con llama.cpp y herramientas derivadas como Ollama o LM Studio. No se dispone de informacion publica sobre la arquitectura interna, el dataset de entrenamiento ni los resultados de benchmarks del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal MLLM; detalles no publicados) |
| Parametros totales | 26.895.998.464 (~26,9 mil millones) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en Q8_0 y f16 |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base original en safetensors via transformers |
| Tamano del repositorio | 189,8 GB (todas las variantes) |
| Modelo base | lintw/HealthGPT-Pro-27B |

## Arquitectura y entrenamiento

No se dispone de informacion publica sobre la arquitectura interna del modelo base HealthGPT-Pro-27B. Por las etiquetas de la model card (medical, multimodal, MLLM) y por la presencia de ficheros mmproj en el repositorio GGUF, se deduce que se trata de un modelo de lenguaje transformer con un adaptador visual que proyecta representaciones de imagenes al espacio de embeddings del modelo de texto, siguiendo el patron habitual de los MLLM tipo LLaVA. El numero de parametros (26,9 mil millones) es coherente con un modelo denso de escala 27B, aunque no se confirma si emplea atencion completa o alguna variante eficiente.

Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset, la existencia de fases de RLHF o DPO ni innovaciones tecnicas especificas (decodificacion especulativa, atencion linear, etc.). La model card del repositorio cuantizado se limita a describir el proceso de cuantizacion estatica y a listar los ficheros generados, sin aportar detalles sobre el entrenamiento del modelo original. Para obtener esa informacion habria que consultar la model card de lintw/HealthGPT-Pro-27B, que no forma parte de la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en ingles y chino, con especializacion declarada en dominio sanitario y medico.
- Procesamiento multimodal de imagenes: el repositorio incluye ficheros mmproj (Q8_0 y f16) que permiten alimentar imagenes al modelo junto con texto, presumiblemente para interpretacion de imagenes clinicas, aunque no se detalla el tipo de vision soportada.
- Razonamiento y respuesta a preguntas de tematica medica, segun la etiqueta "medical" de la model card.
- Conversacion multi-turno (etiqueta "conversational").
- Compatibilidad con endpoints (etiqueta "endpoints_compatible"), lo que sugiere integracion con APIs de inferencia.
- No se documenta soporte explicito de tool calling, function calling, agentes, modo thinking ni audio.

## Casos de uso

- Asistencia en triaje clinico: el modelo puede mantener conversaciones multi-turno con pacientes o personal sanitario para recoger sintomas y orientar hacia el especialista adecuado, aprovechando su especializacion medica y su capacidad conversacional.
- Interpretacion asistida de imagenes medicas: gracias a los ficheros mmproj, puede recibir radiografias, ecografias o fotografias de lesiones cutaneas junto con una pregunta en texto para generar una descripcion preliminar, siempre como apoyo y no como diagnostico definitivo.
- Generacion de resumenes de historiales clinicos: con capacidad de contexto conversacional, puede condensar notas medicas o informes en ingles o chino para revision rapida por parte de profesionales.
- Educacion y formacion medica: sirve como tutor conversacional para estudiantes de medicina que planteen casos clinicos o pregunten por fisiopatologia, con la ventaja de ejecutarse localmente y no enviar datos a terceros.
- Documentacion sanitaria multilingue: traduccion y adaptacion de material medico entre ingles y chino, util en entornos hospitalarios con poblacion mixta.
- Despliegue en entornos con requisitos de privacidad: al poder ejecutarse en local con llama.cpp u Ollama, permite procesar datos de salud sin salir de la infraestructura del hospital, algo critico por el RGPD.
- Prototipado de chatbots sanitarios: la licencia Apache 2.0 y el formato GGUF facilitan experimentar en estaciones de trabajo con GPU de consumo antes de escalar a produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada segun cuantizacion (peso del fichero, sin contar cache KV ni mmproj):
  - Q2_K: ~11,2 GB
  - Q3_K_S: ~12,2 GB; Q3_K_M: ~13,6 GB; Q3_K_L: ~14,9 GB
  - IQ4_XS: ~15,6 GB; Q4_K_S: ~15,7 GB; Q4_K_M: ~16,9 GB
  - Q5_K_S: ~18,8 GB; Q5_K_M: ~19,5 GB
  - Q6_K: ~22,2 GB
  - Q8_0: ~28,7 GB
  - mmproj adicional: 0,7 GB (Q8_0) o 1,0 GB (f16)
- GPU recomendadas: para Q4_K_M en adelante se recomienda una RTX 4090 (24 GB) o superior; para Q8_0 conviene una A100 40 GB, H100 o dos GPUs de 24 GB. Las cuantizaciones Q2_K y Q3_K_S pueden caber en GPUs de 12-16 GB (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080).
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) con Q4_K_M o Q5_K_M, y en RTX 3060 12 GB solo con Q2_K o Q3_K_S, con posible offload parcial a RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python y servidores compatibles con GGUF (koboldcpp, text-generation-webui). El modelo base en safetensors puede servirse con vLLM o TGI, pero esta version GGUF esta pensada para llama.cpp.
- Latencia y throughput: no disponibles; dependen del hardware y del nivel de cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|---|
| HealthGPT-Pro-27B-GGUF (este) | ~26,9 B | no disponible | si (mmproj) | en, zh | Apache 2.0 | GGUF |
| Meditron-70B | 70 B | no disponible | no | en | Llama 2 (uso comercial restringido) | safetensors, GGUF |
| BioMistral-7B | 7 B | 32k (aprox.) | no | multilingue | Apache 2.0 | safetensors, GGUF |
| LLaVA-Med | 7 B / 13 B | no disponible | si | en | Llama 2 / research | safetensors |

La comparativa se basa en caracteristicas publicas de modelos sanitarios conocidos; no se dispone de datos de rendimiento del modelo evaluado para contrastar calidad. Frente a BioMistral-7B, este modelo ofrece el triple de parametros y capacidad multimodal, a costa de mayores requisitos de hardware. Frente a Meditron-70B, es mas ligero y desplegable en GPU de consumo, aunque no hay evidencia publica de que iguale su rendimiento clinico.

## Limitaciones y advertencias

- No es un dispositivo medico: el modelo no ha pasado validacion clinica y no debe usarse para diagnostico, prescripcion ni decision terapeutica sin supervision profesional.
- Riesgo elevado de alucinacion en dominio sanitario: al no disponer de benchmarks publicados, no se puede cuantificar su fiabilidad en tareas medicas.
- Sesgos desconocidos: no se documenta la composicion del dataset de entrenamiento, por lo que pueden existir sesgos demograficos, culturales o de idioma (solo ingles y chino).
- Limitaciones de idioma: no soporta castellano de forma nativa; su uso en espanol requeriria prompts en ingles o chino y podria degradar la calidad.
- Longitud de contexto no documentada: no se puede garantizar el manejo de historiales clinicos largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base (lintw/HealthGPT-Pro-27B) podria tener condiciones adicionales no reflejadas en esta cuantizacion; conviene revisar su model card.
- Las cuantizaciones Q2_K y Q3_K_M degradan la calidad de forma notable (la propia model card marca Q3_K_M como "lower quality"); para uso sanitario se recomienda Q4_K_M o superior.
- El repositorio acumula 189,8 GB; descargar solo el fichero GGUF necesario y el mmproj correspondiente.
- Modelo con muy poca traccion (0 descargas, 1 like en el momento de la consulta): no hay comunidad que haya validado su comportamiento en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/HealthGPT-Pro-27B-GGUF
- Modelo base: https://huggingface.co/lintw/HealthGPT-Pro-27B
- Pagina de descargas del autor: https://hf.tst.eu/model#HealthGPT-Pro-27B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
