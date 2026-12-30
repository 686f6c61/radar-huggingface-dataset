# mradermacher/oruk-fourier-2b-open-GGUF

## Resumen

oruk-fourier-2b-open-GGUF es la version cuantizada en formato GGUF del modelo oruk-fourier-2b-open, un modelo de reconocimiento automatico del habla (ASR) orientado a transcripcion con marcas de tiempo a nivel de palabra. Lo publica mradermacher, un conocido distribuidor de cuantizaciones GGUF, a partir del modelo base de oruk. La ficha corresponde al repositorio de cuantizaciones, no al modelo original.

El modelo cubre tareas de audio y speech-recognition en 14 idiomas (ingles, arabe, aleman, griego, espanol, frances, italiano, japones, coreano, neerlandes, polaco, portugues, vietnamita y chino) y se ha entrenado con datasets de voz publicos como People's Speech, YODAS, AMI, VoxPopuli, LibriSpeech, Common Voice 19.0 y SLUE. Su relevancia practica es que ofrece una via ligera (pesos de 0,2 GB en cuantizaciones bajas) para transcribir audio en local con marcas temporales por palabra, algo util para subtitulado y analisis de reuniones.

La licencia es Apache 2.0, lo que facilita el uso comercial. A pesar del nombre "2b" del modelo base, los metadatos del Hub indican 151.024.640 parametros de pesos completos, y el repositorio de cuantizaciones ocupa 7,4 GB en total (incluyendo los ficheros multi-modales mmproj).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de audio/speech-recognition; arquitectura concreta no documentada en la informacion disponible) |
| Parametros totales | 151.024.640 (segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en, ar, de, el, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas) y f16; ficheros mmproj para el componente multimodal |

## Arquitectura y entrenamiento

No se dispone de detalles tecnicos sobre la arquitectura interna del modelo base en la informacion proporcionada. Los tags indican que es un modelo de audio/speech-recognition con capacidad de transcripcion y word-timestamps, con soporte conversacional, y que se sirve mediante la libreria transformers. El repositorio es una conversion a GGUF (convert_type: hf, quantize_version: 2, output_tensor_quantised: 1) realizada por mradermacher a partir de oruk/oruk-fourier-2b-open.

El entrenamiento del modelo base ha utilizado los siguientes datasets de voz: MLCommons/peoples_speech, espnet/yodas, edinburghcstr/ami, facebook/voxpopuli, openslr/librispeech_asr, fsicoli/common_voice_19_0 y asapp/slue. No se documenta en la informacion disponible el numero de tokens, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco consta el uso de innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Reconocimiento automatico del habla (ASR) y transcripcion de audio en 14 idiomas.
- Generacion de marcas de tiempo a nivel de palabra (word timestamps), util para subtitulado y alineacion.
- Soporte multimodal mediante los ficheros mmproj (componente de proyeccion multimodal para audio).
- Inferencia compatible con endpoints y con el ecosistema GGUF/llama.cpp.
- Capacidad conversacional segun los tags del modelo.
- Soporte multilingue: en, ar, de, el, es, fr, it, ja, ko, nl, pl, pt, vi, zh.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio generativo.

## Casos de uso

- Subtitulado automatico: el modelo produce marcas de tiempo por palabra, lo que permite generar subtitulos sincronizados a partir de audio en cualquiera de los 14 idiomas soportados.
- Transcripcion de reuniones y grabaciones: los datasets de entrenamiento incluyen datos de reuniones (AMI, VoxPopuli), por lo que es adecuado para transcribir conversaciones multi-hablante con salida temporal.
- Analisis de audio en local con pocos recursos: las cuantizaciones Q4_K_S/Q4_K_M ocupan 0,2 GB, lo que permite desplegar transcripcion en ordenadores personales o dispositivos con recursos limitados.
- Pipelines de investigacion sobre voz: integrable en flujos que necesitan transcripciones anotadas en el tiempo para analisis acustico, busqueda o indexacion de audio.
- Indexacion y busqueda de contenido audiovisual: la transcripcion con timestamps facilita la busqueda de frases y el salto al instante correspondiente del audio.
- Generacion de datos para evaluacion multilingue: util para transcribir corpus en los 14 idiomas cubiertos y construir conjuntos de datos etiquetados.
- Atencion al cliente sobre grabaciones: transcripcion de llamadas para analisis de calidad y extraccion de informacion, con licencia Apache 2.0 apta para uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: las cuantizaciones del modelo ocupan entre 0,2 GB (Q2_K a Q5_K_M) y 0,3 GB (Q8_0), con f16 en 0,4 GB; los ficheros mmproj ocupan 2,2 GB (Q8_0) y 4,1 GB (f16). La VRAM total depende de si se carga el componente multimodal y de la longitud del audio a procesar.
- GPU recomendadas: no hay recomendaciones oficiales; por el tamano reducido cabe holgadamente en GPU de consumo.
- Cabe en GPU de consumo: si, cualquiera con al menos ~1 GB libre para las cuantizaciones bajas; ~2,5 GB o mas si se usa el mmproj Q8_0 junto con Q4_K_M.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), Ollama y servidores compatibles con GGUF; la libreria indicada es transformers para el modelo base.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa queda como no disponible. Como referencia cualitativa, se trata de un modelo ASR multilingue de ~151 millones de parametros con licencia Apache 2.0, publicada exclusivamente en cuantizaciones GGUF; alternativas equivalentes tendrian que contrastarse con datos que aqui no se facilitan.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| oruk-fourier-2b-open-GGUF | 151.024.640 | no disponible | 14 | apache-2.0 | GGUF |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; los datasets de entrenamiento publicos pueden introducir sesgos de dominio y de variedad linguistica.
- Riesgo de alucinacion: los modelos ASR pueden generar transcripciones incorrectas en audio con ruido, acentos o solapamiento de hablantes; no se han publicado evaluaciones al respecto.
- Limitaciones de contexto o idioma: solo se garantizan los 14 idiomas listados; la longitud maxima de audio procesable no esta documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion; conviene revisar las licencias de los datasets de entrenamiento por si impusieran condiciones adicionales.
- Es una cuantizacion estatica: no hay cuantizaciones con imatrix/weighted disponibles por el momento; las cuantizaciones Q2_K y Q3_K pueden degradar la calidad.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de validacion.
- El nombre "2b" del modelo base no coincide con los 151 millones de parametros declarados en los metadatos del Hub; conviene verificar las cifras en el modelo original.
- Para produccion con audio largo o componente multimodal es necesario provisionar VRAM para los ficheros mmproj (2,2-4,1 GB adicionales).

## Enlaces

- Modelo cuantizado en Hugging Face: https://huggingface.co/mradermacher/oruk-fourier-2b-open-GGUF
- Modelo base: https://huggingface.co/oruk/oruk-fourier-2b-open
- Pagina de resumen y descargas de cuantizaciones: https://hf.tst.eu/model#oruk-fourier-2b-open-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
