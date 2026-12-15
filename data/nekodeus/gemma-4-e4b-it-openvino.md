# Nekodeus/gemma-4-e4b-it-openvino

## Resumen

Gemma-4-E4B-it OpenVINO (INT8) es una conversion a formato OpenVINO IR del modelo multimodal google/gemma-4-E4B-it, realizada por el usuario Nekodeus. Se trata de una version cuantizada a INT8 (solo pesos, mediante NNCF) pensada para ejecucion en CPU, generada con optimum-cli en un entorno sin GPU. El modelo base es la version instruct multimodal de Gemma 4, capaz de procesar texto, imagen y audio como entrada y generar texto.

La relevancia de esta ficha radica en que ofrece una alternativa lista para desplegar en hardware Intel sin necesidad de GPU, con un tamano de repositorio de aproximadamente 8,7 GB y todos los submodelos necesarios (lenguaje, embeddings de texto por capas, vision, audio, tokenizer y detokenizer). El modelo se distribuye bajo licencia Gemma y esta orientado a tareas de image-text-to-text conversacionales.

No se dispone de informacion detallada sobre arquitectura interna, numero exacto de parametros ni datos de entrenamiento en la informacion proporcionada, por lo que esos apartados se completan con "no disponible" cuando corresponde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal transformer del que solo se indica que es Gemma 4) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (weight-only, NNCF) |
| Idiomas soportados | no disponible |
| Licencia | gemma |
| Formato de pesos | OpenVINO IR (submodelos language, text embeddings, vision embeddings, audio embeddings, tokenizer, detokenizer) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base google/gemma-4-E4B-it: no se especifica si es un transformer denso o MoE, ni el numero de parametros, ni la longitud de contexto. Lo que si se indica es que el modelo es multimodal, con submodelos separados para lenguaje, embeddings de texto (incluidos por capa), embeddings de vision y embeddings de audio, lo que confirma que acepta entradas de texto, imagen y audio.

Respecto al proceso de conversion, la model card indica que se realizo con optimum-intel 2.4.0, openvino 2026.5.1 y transformers 5.15.1, mediante el comando `optimum-cli export openvino --model google/gemma-4-E4B-it --task image-text-to-text --weight-format int8`. La cuantizacion es de solo pesos (weight-only INT8) con NNCF, dejando las activaciones tal como se trazaron. No se proporcionan datos sobre tokens de entrenamiento, composicion del dataset ni tecnicas de alineacion como RLHF o DPO.

## Capacidades

- Generacion de texto a partir de entradas multimodales (texto, imagen y audio), con pipeline image-text-to-text.
- Procesamiento de imagenes: el ejemplo de la model card muestra descripcion de imagenes mediante `OVModelForImageTextToText`.
- Procesamiento de audio: la model card menciona explicitamente la presencia de un submodelo de embeddings de audio.
- Modo conversacional: incluye `chat_template.jinja` y soporte de `apply_chat_template` para conversaciones multi-turno.
- Ejecucion en CPU mediante OpenVINO y OpenVINO GenAI (se muestra un ejemplo en C++ con `ov::genai::VLMPipeline`).
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, razonamiento multi-paso ni modo thinking.

## Casos de uso

- Descripcion automatica de imagenes en entornos sin GPU: el modelo puede recibir una imagen y un prompt de texto y generar una descripcion, ejecutandose en CPU con OpenVINO, lo que resulta adecuado para servidores Intel sin acelerador grafico.
- Clasificacion y etiquetado de contenido visual en pipelines de datos: al soportar image-text-to-text, puede integrarse en procesos batch que analicen imagenes y generen etiquetas o resumenes textuales.
- Asistentes conversacionales multimodales en edge: la conversion a INT8 y el despliegue en CPU permiten ejecutar un asistente que reciba imagenes y texto en equipos con recursos limitados.
- Analisis de audio combinado con texto: gracias al submodelo de embeddings de audio, el modelo puede emplearse en tareas que requieran transcribir o interpretar audio junto con instrucciones textuales.
- Prototipado rapido con optimum-intel: los desarrolladores pueden cargar el modelo con `OVModelForImageTextToText.from_pretrained` y el procesador con `AutoProcessor` para experimentar con entradas multimodales sin configurar un stack de GPU.
- Despliegue en produccion con OpenVINO GenAI: el ejemplo en C++ con `ov::genai::VLMPipeline` permite integrar el modelo en aplicaciones nativas que requieran inferencia local en CPU.
- Evaluacion comparativa de cuantizacion INT8: al ser una conversion reproducida con un comando documentado, sirve como referencia para medir el impacto de la cuantizacion weight-only INT8 frente al modelo original en tareas de vision-lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modelo esta pensado para ejecucion en CPU, con un tamano de repositorio de aproximadamente 8,7 GB en INT8.
- GPU recomendadas: no se especifican; la conversion se realizo en un kernel de Kaggle solo con CPU y el ejemplo de uso emplea el dispositivo "CPU".
- Compatibilidad con GPU consumer: no disponible en la informacion proporcionada.
- Opciones de despliegue: OpenVINO (via optimum-intel con `OVModelForImageTextToText`) y OpenVINO GenAI (`ov::genai::VLMPipeline`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Nekodeus/gemma-4-e4b-it-openvino | no disponible | no disponible | OpenVINO IR INT8 | gemma | Conversion CPU-only de Gemma-4-E4B-it, multimodal (texto, imagen, audio) |
| google/gemma-4-E4B-it | no disponible | no disponible | safetensors (presumible) | gemma | Modelo base original del que deriva esta conversion |
| Otras conversiones OpenVINO de modelos multimodales | no disponible | no disponible | OpenVINO IR | variable | No se dispone de datos concretos en la informacion proporcionada |

No se dispone de informacion suficiente para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- La informacion disponible no detalla sesgos conocidos del modelo base ni de la conversion.
- Riesgo de alucinacion: no documentado en la model card; debe asumirse el riesgo habitual de los modelos generativos multimodales.
- Limitaciones de contexto e idioma: no disponibles; no se especifican idiomas soportados ni longitud de contexto.
- Restricciones de licencia: la licencia es "gemma", por lo que el uso comercial y la redistribucion estan sujetos a los terminos de la licencia Gemma del modelo base.
- La cuantizacion es weight-only INT8, lo que puede introducir degradacion de calidad frente al modelo original; no se aportan mediciones de esa degradacion.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una conversion reciente y sin validacion comunitaria extensa.
- La fecha de creacion indicada (2026-12-15) y las versiones de librerias (openvino 2026.5.1, transformers 5.15.1) deben verificarse antes de usar en produccion, ya que pueden no corresponder a versiones publicadas.
- Al ser una conversion de terceros (autor Nekodeus) y no oficial de Google, conviene validar el comportamiento frente al modelo base antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/Nekodeus/gemma-4-e4b-it-openvino
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Documentacion de optimum-intel: no disponible en la informacion proporcionada
- Documentacion de OpenVINO GenAI: no disponible en la informacion proporcionada
