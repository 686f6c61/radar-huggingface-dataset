# mradermacher/cohere-transcribe-2.0-nano-GGUF

## Resumen

`mradermacher/cohere-transcribe-2.0-nano-GGUF` es una cuantizacion estatica en formato GGUF del modelo `CohereLabs/cohere-transcribe-2.0-nano`, publicado por el usuario mradermacher (nethype GmbH). No se trata de un modelo nuevo, sino de una conversion de pesos a cuantizaciones de 2 a 16 bits para su uso en runtimes de inferencia locales compatibles con GGUF, como llama.cpp u Ollama. El modelo original es un sistema de reconocimiento automatico del habla (ASR) orientado a transcripcion y alineacion forzada con marcas de tiempo a nivel de palabra.

El modelo base tiene 83.901.440 parametros (aproximadamente 84 millones), lo que lo situa en la categoria "nano": es lo bastante pequeno para ejecutarse en CPU o en GPU de consumo con una huella de memoria minima. Segun los datos del repositorio, soporta 14 idiomas (arabe, aleman, griego, ingles, espanol, frances, italiano, japones, coreano, neerlandes, polaco, portugues, vietnamita y chino) y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

La relevancia de esta ficha radica en que ofrece una via practica para desplegar transcripcion multilingue en entornos con recursos limitados: las cuantizaciones Q4_K_M ocupan unos 0,2 GB y las Q8_0 unos 0,2 GB, con un f16 de 0,3 GB. Ademas, el repositorio incluye ficheros `mmproj` (proyeccion multimodal) en Q8_0 y f16, necesarios para el procesamiento de audio en runtimes GGUF multimodales. La informacion disponible sobre arquitectura interna, datos de entrenamiento y benchmarks es limitada, por lo que varios apartados de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR; el repositorio solo indica `transformers` y formato GGUF) |
| Parametros totales | 83.901.440 (aprox. 84 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; ademas mmproj-Q8_0 y mmproj-f16 |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la documentacion proporcionada. Los tags del repositorio indican `transformers`, `audio`, `speech-recognition`, `transcription`, `word-timestamps` y `forced-alignment`, lo que confirma que se trata de un modelo de audio disenado para ASR y alineacion forzada, no de un modelo de lenguaje generativo general. El numero de parametros (84 M) sugiere una red compacta, probablemente un encoder de audio con cabecera de decodificacion, pero no se especifica si emplea un transformer estandar, conformer u otra variante.

Tampoco se detallan el volumen de datos de entrenamiento, la composicion del corpus, ni si se aplicaron tecnicas de ajuste como RLHF o DPO. La unica innovacion tecnica verificable a partir de los datos es la inclusion de marcas de tiempo a nivel de palabra y la capacidad de alineacion forzada, que permiten sincronizar transcripciones con el audio de entrada. Esta cuantizacion concreta, realizada por mradermacher, es una conversion estatica (sin imatrix ni cuantizaciones ponderadas, segun la model card) que preserva los tensores multimodales mediante los ficheros `mmproj`.

## Capacidades

- Transcripcion automatica del habla (ASR) en 14 idiomas: arabe, aleman, griego, ingles, espanol, frances, italiano, japones, coreano, neerlandes, polaco, portugues, vietnamita y chino.
- Generacion de marcas de tiempo a nivel de palabra, util para subtitulado y sincronizacion.
- Alineacion forzada (forced alignment): permite alinear una transcripcion existente con el audio para obtener tiempos precisos.
- Procesamiento de audio multimodal mediante los ficheros `mmproj` incluidos en el repositorio.
- Compatible con el ecosistema de `transformers` en su version original y con runtimes GGUF en esta version cuantizada.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni generacion de texto general; es un modelo especializado en voz.

## Casos de uso

- Subtitulado automatico multilingue: el modelo genera marcas de tiempo por palabra, lo que permite crear subtitulos sincronizados en formato SRT o VTT para contenido en cualquiera de los 14 idiomas soportados, con una huella de memoria inferior a 1 GB.
- Transcripcion de reuniones y notas de voz: al caber en CPU y en GPU de consumo, puede ejecutarse localmente en estaciones de trabajo sin enviar audio a servicios en la nube, lo que reduce riesgos de privacidad.
- Alineacion forzada para corpus linguisticos: investigadores pueden alinear transcripciones manuales con grabaciones para construir datasets anotados a nivel de palabra, gracias a la funcionalidad de forced alignment.
- Indexacion y busqueda de archivos de audio: la transcripcion con tiempos permite generar indices buscables de podcasts, clases o archivos historicos, ejecutando el modelo en lote sobre servidores modestos.
- Sistemas de subtitulado en directo de baja latencia: las cuantizaciones Q4_K_S y Q4_K_M, marcadas como "fast, recommended" en la model card, reducen el coste computacional para flujos de transcripcion casi en tiempo real.
- Procesamiento en dispositivos edge: con cuantizaciones de 0,1 a 0,2 GB, el modelo puede integrarse en dispositivos con recursos limitados (Raspberry Pi, mini-PC) para transcripcion offline en aplicaciones de accesibilidad.
- Analisis de contenido audiovisual multilingue: permite transcribir material en varios idiomas con un unico modelo, simplificando pipelines de localizacion y traduccion posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio cuantizado no incluye metricas de WER (word error rate), y los resultados de busqueda web no aportan datos de evaluacion del modelo base. No se deben inferir cifras de rendimiento sin una evaluacion propia.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en todas las cuantizaciones. Las variantes Q2_K a Q3_K_L ocupan aproximadamente 0,1 GB; Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K y Q8_0, unos 0,2 GB; f16, unos 0,3 GB. Los ficheros `mmproj` anaden 0,5 GB (Q8_0) u 0,8 GB (f16).
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente, incluidas GTX 1050 Ti, RTX 3050, RTX 4060 o superiores. Tambien puede ejecutarse en A100 o H100, aunque el modelo no aprovechara su capacidad.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo moderna, e incluso en CPU.
- Opciones de despliegue: llama.cpp, Ollama y otros runtimes compatibles con GGUF y con soporte multimodal (`mmproj`). Para la version original en safetensors, el ecosistema `transformers`.
- Latencia y throughput: no disponibles en la informacion proporcionada. Dado el tamano del modelo, se espera una latencia baja, pero no se aportan cifras medidas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa rigurosa con alternativas como Whisper small/medium o similares. Se indica "no disponible".

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| cohere-transcribe-2.0-nano (esta ficha) | 84 M | no disponible | 14 | Apache 2.0 | GGUF, safetensors |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La informacion publica sobre el modelo base es escasa: no se documentan arquitectura, datos de entrenamiento ni metricas de calidad, lo que dificulta evaluar su robustez en produccion.
- Al ser un modelo ASR, no genera texto libre ni razona; no debe emplearse para tareas de lenguaje general.
- Riesgo de errores de transcripcion (sustituciones, omisiones) en audio con ruido, acentos marcados o solapamiento de hablantes; no se han publicado tasas de error que permitan cuantificarlo.
- La cobertura linguistica se limita a los 14 idiomas declarados; no se especifica el rendimiento relativo por idioma.
- Las cuantizaciones de menor bits (Q2_K, Q3_K_S) pueden degradar la calidad de transcripcion; la model card recomienda Q4_K_S, Q4_K_M y Q8_0 para un equilibrio entre velocidad y calidad.
- La cuantizacion es estatica y no se ofrecen variantes con imatrix o ponderadas, segun indica el autor.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene verificar las condiciones del modelo base `CohereLabs/cohere-transcribe-2.0-nano` antes de desplegarlo en productos.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de validacion comunitaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/cohere-transcribe-2.0-nano-GGUF
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Pagina de descargas del autor: https://hf.tst.eu/model#cohere-transcribe-2.0-nano-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Perfil de GitHub del autor: https://github.com/mradermacher
- Perfil en aimodels.fyi: https://www.aimodels.fyi/creators/huggingFace/mradermacher
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
