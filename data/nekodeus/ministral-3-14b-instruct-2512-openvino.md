# Nekodeus/ministral-3-14b-instruct-2512-openvino

## Resumen

Ministral-3-14B-Instruct-2512 OpenVINO (INT8) es una conversion a formato OpenVINO Intermediate Representation del modelo vision-lenguaje Mistral3ForConditionalGeneration de Mistral AI, con cuantizacion solo de pesos a INT8 mediante NNCF. La publica el usuario Nekodeus como conversion comunitaria, no oficial de Mistral, y esta pensada para ejecutar inferencia de imagen-texto a texto sobre CPU y otros aceleradores mediante OpenVINO.

El modelo base tiene 13,9 mil millones de parametros y tarea `image-text-to-text`, es decir, procesa imagenes junto a texto y genera respuestas conversacionales. Su relevancia practica radica en que permite desplegar un VLM de casi 14B en entornos sin GPU mediante OpenVINO, con un repositorio de aproximadamente 13,99 GB y licencia Apache 2.0.

La conversion se genero en un kernel de Kaggle solo-CPU con `optimum-cli` (optimum-intel 2.4.1, openvino 2026.5.1, transformers 5.15.1) e incluye submodelos de lenguaje, embeddings de texto, embeddings de vision, proyector multimodal, tokenizer y detokenizer, ademas de los ficheros de configuracion y plantilla de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral3ForConditionalGeneration (transformador multimodal texto+vision); detalles internos no disponibles |
| Parametros totales | 13,9 B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 weight-only (NNCF); activaciones sin cuantizar (as traced) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (submodelos language model, text embeddings, vision embeddings, multi-modal projector); acompanado de `tokenizer.json`, `chat_template.jinja`, `preprocessor_config.json`, `processor_config.json` |
| Tarea | image-text-to-text (VLM) |
| Libreria | openvino / optimum-intel |
| Tamano del repositorio | ~13,99 GB |

## Arquitectura y entrenamiento

La model card no aporta detalles sobre el entrenamiento del modelo base ni sobre el dataset empleado. La arquitectura indicada es Mistral3ForConditionalGeneration, un modelo multimodal que combina un modelo de lenguaje con embeddings de vision y un proyector multimodal, expuestos como submodelos independientes en el IR de OpenVINO. No se documentan tokens de entrenamiento, composicion del dataset ni fases de RLHF/DPO.

La innovacion tecnica documentada pertenece a la conversion, no al modelo original: exportacion mediante `optimum-cli export openvino --task image-text-to-text --weight-format int8`, con cuantizacion de pesos INT8 aplicada por NNCF y activaciones conservadas tal cual. La conversion se realizo integramente en CPU en un kernel de Kaggle, sin GPU.

## Capacidades

- Generacion de texto conversacional a partir de entradas de texto e imagen (pipeline `image-text-to-text`).
- Procesamiento de imagenes mediante submodelo de vision y proyector multimodal.
- Plantilla de chat incluida (`chat_template.jinja`), lo que permite formatear conversaciones con el `apply_chat_template` de `transformers`.
- Ejecucion en CPU mediante OpenVINO, ademas de otros dispositivos soportados por OpenVINO.
- Integracion con `optimum-intel` (`OVModelForImageTextToText`) y con OpenVINO GenAI (`ov::genai::VLMPipeline` en C++).
- Razonamiento, codigo, matematicas, tool calling y capacidades de agente: no disponibles en la informacion proporcionada.
- Soporte multilingue: no disponible.

## Casos de uso

- Descripcion de imagenes en entornos sin GPU: el modelo puede generar descripciones textuales de fotografias usando `OVModelForImageTextToText` o `VLMPipeline` sobre CPU, con un repositorio IR de ~13,99 GB.
- Asistente multimodal en portatiles o estaciones de trabajo con CPU: al estar cuantizado a INT8 y exportado a OpenVINO, permite cargar el VLM en equipos sin tarjeta grafica dedicada.
- Automatizacion de accesibilidad: transcripcion y descripcion de imagenes para generar texto alternativo en pipelines de publicacion de contenidos.
- Clasificacion y extraccion de informacion desde capturas o documentos escaneados: el modelo recibe la imagen y el prompt textual y devuelve la respuesta generada.
- Integracion en aplicaciones C++ de produccion: el ejemplo de OpenVINO GenAI (`ov::genai::VLMPipeline`) facilita incrustar el modelo en servicios nativos con bajo overhead de Python.
- Evaluacion y prototyping de VLMs en entornos de investigacion sin GPU: el formato OpenVINO y la licencia Apache 2.0 simplifican pruebas locales y redistribucion.
- Chat conversacional multimodal de un solo turno o multiturno con `apply_chat_template`: adecuado para prototipos de interfaz conversacional con imagenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: al estar en INT8 weight-only, los pesos ocupan en torno a 14 GB; el repositorio IR completo tiene un tamano de ~13,99 GB, por lo que se requiere aproximadamente esa cantidad de memoria disponible en el dispositivo de ejecucion, mas overhead de activaciones y KV cache (no detallado).
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU de consumo: no se documenta; con ~14 GB de pesos INT8, las GPU de consumo con 16 GB o mas nominales podrian alojarlo teoricamente, pero no hay confirmacion en la model card.
- Opciones de despliegue: OpenVINO GenAI (`ov::genai::VLMPipeline` en C++) y `optimum-intel` (`OVModelForImageTextToText`); el dispositivo de ejemplo es CPU.
- Latencia y throughput: no disponibles.
- La conversion se genero en CPU en un kernel de Kaggle, lo que confirma viabilidad de exportacion y ejecucion en CPU, aunque no se publican metricas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ministral-3-14B-Instruct-2512 OpenVINO (INT8) | 13,9 B | no disponible | OpenVINO IR INT8 | Apache 2.0 | Hugging Face (Nekodeus) |
| mistralai/Ministral-3-14B-Instruct-2512 | 13,9 B | no disponible | pesos originales de Mistral | Apache 2.0 (segun model card del modelo base) | Hugging Face (Mistral AI) |
| Alternativas directas | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada es con el modelo base original de Mistral AI, del que esta conversion deriva; no se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Es una conversion comunitaria (autor Nekodeus, 0 descargas y 0 likes en el momento de la consulta); no es una publicacion oficial de Mistral AI.
- La cuantizacion INT8 weight-only puede introducir perdida de calidad frente a los pesos originales en precision completa; no se han publicado mediciones de degradacion.
- No se documentan sesgos conocidos, riesgo de alucinacion ni evaluaciones de seguridad.
- No se especifican idiomas soportados ni longitud de contexto, lo que impide garantizar comportamiento en castellano u otros idiomas.
- Las activaciones no estan cuantizadas (as traced), por lo que el beneficio de rendimiento depende del backend y no equivale a una cuantizacion completa INT8.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse el aviso de licencia del modelo base y de los componentes derivados en la redistribucion.
- Requiere versiones concretas de las librerias para reproducir la conversion: optimum-intel 2.4.1, openvino 2026.5.1, transformers 5.15.1; compatibilidad con versiones anteriores no garantizada.
- No hay datos de latencia, throughput ni requisitos exactos de memoria en produccion.

## Enlaces

- Hugging Face (conversion OpenVINO): https://huggingface.co/Nekodeus/ministral-3-14b-instruct-2512-openvino
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512
- Herramienta de conversion: optimum-intel (`optimum-cli export openvino`)
- Runtime: OpenVINO 2026.5.1 y OpenVINO GenAI (`ov::genai::VLMPipeline`)
