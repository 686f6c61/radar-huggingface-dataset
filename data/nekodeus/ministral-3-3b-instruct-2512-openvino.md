# Nekodeus/ministral-3-3b-instruct-2512-openvino

## Resumen
Ministral-3-3B-Instruct-2512 OpenVINO (INT8) es una conversion a formato OpenVINO Intermediate Representation del modelo multimodal mistralai/Ministral-3-3B-Instruct-2512, realizada por el usuario Nekodeus. El modelo subyacente es un VLM (vision-language model) de tipo Mistral3ForConditionalGeneration con 3.800 millones de parametros, disenado para tareas de image-text-to-text: responder preguntas sobre imagenes, describir contenido visual y mantener conversaciones multimodales. Esta version concreta aplica cuantizacion weight-only INT8 mediante NNCF y se ha exportado con optimum-cli en un entorno sin GPU (kernel de Kaggle solo con CPU), lo que la hace directamente desplegable en inferencia sobre CPU mediante OpenVINO y OpenVINO GenAI.

Su relevancia practica radica en el empaquetado: el repositorio (unos 4,29 GB) incluye la IR completa con submodelos separados (lenguaje, embeddings de texto, vision, proyector multimodal, tokenizador y detokenizador) junto con los ficheros de configuracion y la plantilla de chat, permitiendo cargar el modelo con OVModelForImageTextToText o con el VLMPipeline en C++ sin necesidad de GPU dedicada. La licencia Apache 2.0 facilita tanto uso comercial como investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral3ForConditionalGeneration (transformer; modelo multimodal con submodelos de lenguaje y vision) |
| Parametros totales | 3,8B (segun model card; "3B" en el nombre del repositorio) |
| Parametros activos | no disponible (no es MoE segun la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 weight-only (NNCF), activaciones segun trace |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | OpenVINO IR (submodelos: language model, text embeddings, vision embeddings, multi-modal projector, tokenizer, detokenizer) |

## Arquitectura y entrenamiento
La informacion disponible corresponde exclusivamente a la conversion, no al entrenamiento. El modelo base es mistralai/Ministral-3-3B-Instruct-2512, identificado como Mistral3ForConditionalGeneration con 3.800 millones de parametros y tarea image-text-to-text, es decir, un modelo multimodal que combina un submodelo de lenguaje con un submodelo de vision y un proyector multi-modal. La conversion exporta cada componente como una IR independiente de OpenVINO, incluyendo embeddings de texto, embeddings de vision, proyector multimodal, tokenizer y detokenizer, lo que permite ejecutar inferencia multimodal en OpenVINO.

El proceso de conversion se realizo con optimum-intel 2.4.1, openvino 2026.5.1 y transformers 5.15.1 mediante el comando `optimum-cli export openvino --task image-text-to-text --weight-format int8`, y la cuantizacion INT8 se aplica solo a pesos, manteniendo las activaciones tal y como se capturaron en el trace. No se dispone de informacion sobre numero de tokens de entrenamiento, composicion del dataset, RLHF/DPO ni innovaciones tecnicas adicionales del modelo base.

## Capacidades
- Generacion de texto conversacional (etiqueta conversational en el repositorio).
- Comprension de imagenes: entrada image-text-to-text, con soporte para describir o analizar una imagen junto con una instruccion textual (el ejemplo de la model card usa "Describe this image.").
- Razonamiento multimodal en un solo turno y en conversaciones multi-turno mediante plantilla de chat (`chat_template.jinja`).
- Ejecucion en CPU: la IR esta optimizada para inferencia con OpenVINO, incluyendo el pipeline C++ VLMPipeline.
- Soporte de tool calling / function calling: no disponible.
- Modo thinking / etiquetas think: no disponible.
- Capacidades de audio: no disponible.
- Idiomas: no disponible.

## Casos de uso
- Descripcion automatica de imagenes en pipelines de accesibilidad: dado un fichero de imagen y un prompt de texto, el modelo produce una descripcion utilizable como texto alternativo, ejecutandose en CPU con OVModelForImageTextToText.
- Moderacion de contenido visual en entornos sin GPU: el modelo procesa lotes de imagenes acompanadas de preguntas binarias o categorizadas, apropiado para servidores de bajo coste donde no hay CUDA disponible.
- Asistentes de atencion al cliente con imagenes de producto: un usuario envia una foto de un articulo y una pregunta; el modelo responde a partir de la imagen y el contexto textual dentro de la plantilla de chat.
- Extraccion de informacion de capturas y documentos escaneados: preguntas del tipo "que texto aparece en esta factura" o categorizacion de imagenes por contenido, integrable en flujos de back-office sobre CPU.
- Prototipado de aplicaciones multimodales en equipos de desarrollo sin tarjetas graficas: el ejemplo de la model card (PIL + processor + OVModelForImageTextToText) permite validar casos de uso con unas pocas lineas de Python.
- Despliegue embebido con OpenVINO GenAI en C++: el VLMPipeline permite integrar la inferencia visual dentro de aplicaciones nativas o dispositivos con CPU Intel.
- Investigacion comparativa de cuantizacion: el repositorio documenta exactamente el comando optimum-cli empleado, por lo que resulta util como referencia reproducible de un pipeline INT8 weight-only sobre un VLM de 3,8B.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- Repositorio de ~4,29 GB en disco para la IR INT8 completa, mas el espacio de trabajo de runtime.
- Inferencia en CPU: disenado explicitamente para CPU (convertido en un kernel de Kaggle sin GPU), usando OpenVINO 2026.5.1.
- VRAM estimada: no disponible; al ejecutarse sobre CPU el requisito principal es RAM del sistema (el modelo de 3,8B en INT8 ocupa del orden de varios gigabytes, coherente con el tamano del repo, aunque no se especifica la cifra exacta de RAM necesaria).
- GPU recomendadas: no disponible; notese que la conversion no requirio GPU, por lo que no se documentan requisitos de GPU.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: OpenVINO con optimum-intel (OVModelForImageTextToText) y OpenVINO GenAI (VLMPipeline en C++).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ministral-3-3B-Instruct-2512 OpenVINO (este) | 3,8B | no disponible | OpenVINO IR INT8 | Apache 2.0 | Hugging Face (Nekodeus), 0 descargas, 0 likes |
| mistralai/Ministral-3-3B-Instruct-2512 (base) | 3,8B | no disponible | original del autor (no disponible) | Apache 2.0 | Hugging Face (Mistral AI), enlace en la model card |
| Otras alternativas de 3B multimodales | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- La informacion disponible cubre la conversion, no las evaluaciones: no hay benchmarks, ni datos de contexto, ni de idiomas, ni de sesgos del modelo base.
- La cuantizacion INT8 weight-only puede introducir degradacion de calidad frente al modelo original; el resultado exacto no esta medido en la model card.
- Las activaciones no estan cuantizadas ("activations as traced"), lo que reduce el ahorro de memoria respecto a una cuantizacion estatica completa.
- Al ser un modelo multimodal, el riesgo de alucinacion sobre detalles finos de imagenes (texto pequeno, cifras, objetos parcialmente ocultos) debe considerarse en produccion; no hay metricas publicadas que lo cuantifiquen.
- Repositorio sin descargas ni likes y creado el mismo dia de su publicacion: no existe validacion de la comunidad ni garantia de mantenimiento.
- No se especifica compatibilidad con GPU, ni requisitos exactos de RAM, ni rendimiento medido en CPU.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y las condiciones de los componentes derivados.
- La model card no documenta soporte multilingue ni tool calling, por lo que no deben asumirse en produccion.

## Enlaces
- Repositorio OpenVINO: https://huggingface.co/Nekodeus/ministral-3-3b-instruct-2512-openvino
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512
