# mradermacher/HuatuoGPT-Vision-2-8B-i1-GGUF

## Resumen

HuatuoGPT-Vision-2-8B es un modelo multimodal de lenguaje y vision especializado en el dominio medico, desarrollado por FreedomIntelligence. Esta ficha concreta corresponde a la version cuantizada en formato GGUF publicada por mradermacher, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles. El modelo parte de una base de aproximadamente 8.190 millones de parametros y combina comprension de imagenes medicas con generacion de texto conversacional en ingles.

La relevancia de esta publicacion radica en que facilita el despliegue local de un modelo medico multimodal sin necesidad de GPUs de datacenter. Las cuantizaciones i1 (imatrix) ofrecen un rango que va desde los 2,2 GB en IQ1_S hasta los 6,8 GB en Q6_K, lo que permite ajustar el equilibrio entre calidad y requisitos de memoria segun el hardware disponible.

El modelo conserva la licencia Apache 2.0 del modelo base, lo que habilita su uso comercial, aunque con las advertencias propias de cualquier sistema medico: no sustituye el juicio clinico profesional y requiere validacion antes de cualquier aplicacion en produccion sanitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal vision-lenguaje basado en transformer; detalles no especificados en la informacion) |
| Parametros totales | 8.190.735.360 (~8,19 mil millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-IQ4_NL, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K; ademas de cuantizaciones estaticas en el repositorio hermano |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con fichero imatrix separado para crear cuantizaciones propias) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna, el numero de tokens de entrenamiento, la composicion del dataset ni las tecnicas de alineacion (RLHF/DPO) empleadas en el modelo base FreedomIntelligence/HuatuoGPT-Vision-2-8B. La model card de esta publicacion se limita a describir el proceso de cuantizacion y no reproduce los detalles tecnicos del modelo original.

Lo que si se documenta es el proceso de cuantizacion: se trata de cuantizaciones i1 (imatrix) generadas con un fichero imatrix propio, que permite ponderar la importancia de cada tensor durante la cuantizacion y obtener mejor calidad que las cuantizaciones estaticas equivalentes en tamano. El autor indica que las cuantizaciones IQ suelen ser preferibles a las no-IQ de tamano similar. Los ficheros mmproj (necesarios para la parte de vision) se encuentran en el repositorio estatico asociado, no en este repositorio i1.

## Capacidades

- Generacion de texto conversacional en ingles con orientacion al dominio medico.
- Comprension de imagenes (vision-lenguaje): el modelo es multimodal y requiere los ficheros mmproj para procesar entradas visuales.
- Razonamiento clinico y respuesta a preguntas de salud a partir de texto e imagenes medicas.
- Conversacion multi-turno (etiqueta conversational en los metadatos).
- Compatibilidad con endpoints (tag endpoints_compatible).
- Soporte de tool calling / function calling: no disponible en la informacion.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Modo thinking, audio u otras capacidades especiales: no disponible en la informacion.

## Casos de uso

- Triaje asistido por imagen: el modelo puede recibir una fotografia de una lesion cutanea o de un informe escaneado y generar una descripcion preliminar en ingles, util como primera capa de orientacion en entornos con escasez de personal.
- Educacion medica: generacion de explicaciones y casos clinicos a partir de imagenes de atlas anatomicos o radiografias, aprovechando la naturaleza conversacional del modelo para sesiones de estudio interactivas.
- Preprocesamiento de documentacion clinica: extraccion y resumen de hallazgos a partir de capturas de historiales o resultados de laboratorio, integrable en pipelines de digitalizacion.
- Chatbot de informacion sanitaria: atencion de consultas frecuentes en ingles sobre sintomas y cuidados basicos, con derivacion a profesional cuando el caso lo requiera.
- Despliegue en entornos con recursos limitados: gracias a las cuantizaciones de 2,2 a 6,8 GB, puede ejecutarse en estaciones de trabajo sin GPU dedicada o con GPUs de consumo, lo que facilita prototipos en clinicas pequenas o laboratorios de investigacion.
- Investigacion en NLP medico: banco de pruebas para experimentos de vision-lenguaje en dominio sanitario con un modelo de 8B parametros y licencia permisiva, sin depender de APIs externas.
- Asistencia a la redaccion de informes: generacion de borradores de descripciones a partir de imagenes medicas que el profesional revisa y corrige, reduciendo tiempo de documentacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar KV cache ni mmproj): aproximadamente 2,2 GB (IQ1_S), 3,4 GB (Q2_K), 4,9 GB (Q4_K_S), 5,1 GB (Q4_K_M), 6,0 GB (Q5_K_M) y 6,8 GB (Q6_K).
- La parte de vision requiere ademas los ficheros mmproj del repositorio estatico, que anaden memoria y deben descargarse por separado.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para cuantizaciones medias y altas; A100/H100 no son necesarias para este tamano, aunque permitirian mayor contexto y throughput.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas con 8 GB o mas usando Q4_K_M o inferiores; las cuantizaciones IQ2 permiten incluso tarjetas de 4-6 GB.
- Opciones de despliegue: llama.cpp, Ollama (importando el GGUF), LM Studio y otros runners compatibles con GGUF; el tag endpoints_compatible sugiere integracion con servidores de inferencia tipo OpenAI-compatible.
- Latencia y throughput estimados: no disponibles en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| HuatuoGPT-Vision-2-8B (i1-GGUF) | ~8,19B | no disponible | Apache 2.0 | GGUF | Version cuantizada de mradermacher; vision medica; solo ingles |
| HuatuoGPT-Vision-2-8B (original, FreedomIntelligence) | ~8,19B | no disponible | Apache 2.0 | safetensors | Pesos completos en transformers; referencia para re-cuantizar |
| HuatuoGPT-Vision-2-8B-GGUF (estatico, mradermacher) | ~8,19B | no disponible | Apache 2.0 | GGUF | Cuantizaciones estaticas; incluye ficheros mmproj para vision |

No se dispone de datos de benchmarks que permitan comparar el rendimiento cualitativo frente a otras alternativas de la misma categoria.

## Limitaciones y advertencias

- Modelo especializado en dominio medico: no debe utilizarse como sustituto del diagnostico o juicio de un profesional sanitario.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente critico en contextos clinicos donde una respuesta erronea puede causar dano.
- Idiomas: solo ingles segun los metadatos; el rendimiento en castellano no esta garantizado.
- Las cuantizaciones de baja calidad (IQ1, IQ2, Q2_K) degradan notablemente la fidelidad de las respuestas; el autor las etiqueta como "for the desperate" o "very low quality".
- La parte de vision requiere descargar los ficheros mmproj del repositorio estatico; sin ellos el modelo funciona solo como texto.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad regulatoria (por ejemplo, normativa de dispositivos medicos) recae en el integrador.
- No hay informacion publicada sobre sesgos, composicion del dataset ni evaluaciones de seguridad en la documentacion disponible.
- El repositorio ocupa 96,4 GB en total por incluir todas las cuantizaciones; conviene descargar solo el fichero necesario.

## Enlaces

- Repositorio Hugging Face (esta publicacion): https://huggingface.co/mradermacher/HuatuoGPT-Vision-2-8B-i1-GGUF
- Repositorio de cuantizaciones estaticas (incluye mmproj): https://huggingface.co/mradermacher/HuatuoGPT-Vision-2-8B-GGUF
- Modelo base: https://huggingface.co/FreedomIntelligence/HuatuoGPT-Vision-2-8B
- Pagina de descargas del autor: https://hf.tst.eu/model#HuatuoGPT-Vision-2-8B-i1-GGUF
- FAQ y peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
