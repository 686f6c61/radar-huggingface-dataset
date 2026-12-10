# mradermacher/Mage-VL-GGUF

## Resumen

Mage-VL es un modelo de vision-lenguaje (VLM) desarrollado por Microsoft, distribuido en este repositorio en formato GGUF por el cuantizador mradermacher. El modelo base, microsoft/Mage-VL, esta orientado a la comprension de imagenes y video, con especial enfasis en video en streaming, segun indican las etiquetas de la model card. Este repositorio proporciona unicamente las cuantizaciones estaticas en GGUF para facilitar la inferencia en hardware de consumo mediante llama.cpp y herramientas compatibles.

El modelo cuenta con aproximadamente 4.410 millones de parametros (4,41 mil millones), lo que lo situa en la categoria de VLMs de tamano medio, aptos para despliegue en GPU de consumo con cuantizaciones de 4 a 8 bits. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales significativas. El repositorio tiene un tamano de 40,7 GB, correspondiente al conjunto de todas las cuantizaciones publicadas.

La relevancia de esta ficha radica en que permite evaluar rapidamente la viabilidad de desplegar un VLM de Microsoft en entornos locales con formato GGUF, algo especialmente util para proyectos que requieren procesamiento de video o imagenes sin depender de APIs en la nube. No obstante, la informacion publicada en este repositorio es limitada: se trata de una cuantizacion, no de la model card original, por lo que muchos detalles tecnicos del modelo base no estan disponibles aqui.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de vision-lenguaje multimodal) |
| Parametros totales | 4.411.424.256 (4,41 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS; ademas mmproj en Q8_0 y f16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la informacion proporcionada. Las etiquetas indican que se trata de un modelo multimodal de vision-lenguaje (vision-language-model) con capacidades de comprension de video y streaming. El modelo base es microsoft/Mage-VL, del cual este repositorio es una cuantizacion.

El proceso de cuantizacion fue realizado por mradermacher con quantize_version 2 y output_tensor_quantised 1, generando cuantizaciones estaticas (no ponderadas ni con imatrix en el momento de la publicacion). Se incluyen archivos mmproj separados (Q8_0 y f16) necesarios para el procesamiento multimodal en llama.cpp. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Comprension de imagenes: el modelo puede procesar y describir contenido visual, segun su naturaleza de vision-language model.
- Comprension de video y streaming: las etiquetas del repositorio indican capacidades de video-understanding y streaming, orientadas a analisis de secuencias de video.
- Generacion de texto conversacional: la etiqueta conversational sugiere soporte para dialogos multi-turno.
- Procesamiento multimodal en formato GGUF: compatible con llama.cpp y herramientas derivadas mediante los archivos mmproj.
- Idiomas: soporte documentado unicamente para ingles.
- Tool calling, agentes, thinking mode, audio: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de video en local: el modelo puede procesar secuencias de video para tareas de descripcion o comprension, aprovechando sus capacidades de video-understanding y su formato GGUF para ejecucion en hardware propio sin depender de servicios en la nube.
- Descripcion de imagenes en pipelines de accesibilidad: integrable en herramientas que generen texto alternativo para imagenes, con la ventaja de que el formato GGUF permite desplegarlo en servidores modestos.
- Moderacion de contenido visual: clasificacion y descripcion de imagenes o fotogramas de video en sistemas de revision, con la licencia Apache 2.0 facilitando su integracion en productos comerciales.
- Prototipado de asistentes multimodales: desarrollo de chatbots que acepten imagenes como entrada, usando llama.cpp u Ollama para iterar rapidamente en local.
- Investigacion en comprension de video: experimentacion academica con modelos de vision-lenguaje sin requerir GPUs de datacenter, gracias a las cuantizaciones Q4 y Q5.
- Procesamiento por lotes de imagenes en entornos con recursos limitados: uso de cuantizaciones Q3 o Q2 para clasificacion o etiquetado masivo donde la precision exacta no sea critica.
- Despliegue en edge computing: el tamano de 4,4 mil millones de parametros permite ejecucion en dispositivos con GPU integrada o de gama media usando cuantizaciones bajas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3-4 GB con Q4_K_M (para los pesos del modelo), mas el archivo mmproj (0,5-0,8 GB) y el contexto KV cache; en la practica, entre 5 y 7 GB para uso comodo con contexto moderado.
- Cuantizaciones altas: f16 requiere aproximadamente 9 GB solo para pesos; Q8_0 en torno a 5 GB; Q6_K alrededor de 4 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 para mayor throughput; A100 o H100 para despliegues de alta concurrencia.
- Cabe en GPU de consumo: si, en la mayoria de GPUs con 8 GB o mas usando cuantizaciones Q4 o Q5; con Q2/Q3 podria caber en 6 GB.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF y mmproj (LM Studio, koboldcpp). No se indica compatibilidad con vLLM o TGI en formato GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Mage-VL (este repo, GGUF) | 4,41 mil millones | no disponible | Apache 2.0 | GGUF | VLM con video y streaming |
| Modelos VLM de ~4B comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de comparacion en la informacion proporcionada |

No se dispone de informacion suficiente para establecer una comparativa rigurosa con alternativas concretas.

## Limitaciones y advertencias

- Solo soporta ingles segun la model card; el rendimiento en castellano no esta documentado y probablemente sea limitado.
- Es una cuantizacion estatica sin imatrix; las cuantizaciones de baja precision (Q2_K, Q3_K_S) pueden degradar notablemente la calidad, especialmente en tareas multimodales.
- No se dispone de datos sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria del funcionamiento de estas cuantizaciones.
- La model card original de microsoft/Mage-VL no esta incluida; para detalles de contexto, entrenamiento y limitaciones debe consultarse el repositorio base.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia y condiciones del modelo base original.
- El procesamiento de video en streaming puede requerir recursos de memoria adicionales no reflejados en las estimaciones de VRAM para texto.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Mage-VL-GGUF
- Modelo base: https://huggingface.co/microsoft/Mage-VL
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Mage-VL-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
