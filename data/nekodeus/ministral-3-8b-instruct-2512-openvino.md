# Nekodeus/ministral-3-8b-instruct-2512-openvino

## Resumen

Ministral-3-8B-Instruct-2512 OpenVINO (INT8) es una conversion a formato OpenVINO IR del modelo multimodal `mistralai/Ministral-3-8B-Instruct-2512`, publicada por el usuario Nekodeus en Hugging Face. El modelo base es un vision-language model de la familia Mistral3 (`Mistral3ForConditionalGeneration`) con 8,9 mil millones de parametros, orientado a tareas de `image-text-to-text` y generacion conversacional.

La relevancia de esta publicacion radica en que ofrece una alternativa de despliegue en CPU mediante OpenVINO, con cuantizacion INT8 de solo pesos (weight-only, NNCF), lo que reduce el requisito de memoria frente a los pesos en precision completa. La conversion se realizo con `optimum-cli` (optimum-intel 2.4.1, OpenVINO 2026.5.1, transformers 5.15.1) en un entorno sin GPU.

El repositorio incluye los submodelos de IR necesarios (language model, text embeddings, vision embeddings, multi-modal projector, tokenizer y detokenizer) junto con los ficheros de configuracion de preprocesado, procesador, tokenizer y plantilla de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral3 multimodal (Mistral3ForConditionalGeneration): modelo de lenguaje + codificador de vision + proyector multimodal |
| Parametros totales | 8,9 mil millones (modelo base) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | INT8 weight-only (NNCF); activaciones segun el grafo trazado |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | OpenVINO IR (ficheros XML/BIN) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Mistral3 definida por `Mistral3ForConditionalGeneration`, que combina un modelo de lenguaje transformer con un codificador de vision y un proyector multimodal, lo que permite procesar entradas de imagen y texto de forma conjunta. La documentacion disponible indica que el modelo base tiene 8,9 mil millones de parametros y esta orientado a tareas `image-text-to-text` y conversacionales.

La unica optimizacion documentada en esta publicacion es la cuantizacion INT8 weight-only aplicada con NNCF durante la exportacion a OpenVINO IR con `optimum-cli`. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, el uso de RLHF/DPO, el contexto maximo ni innovaciones tecnicas adicionales del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional (etiqueta `conversational`).
- Comprension de imagenes y generacion de texto a partir de imagen y texto (`image-text-to-text`), con pipeline multimodal.
- Compatibilidad con plantilla de chat (`chat_template.jinja`) para formatos de conversacion multi-turno.
- Inferencia en CPU mediante OpenVINO (optimum-intel y OpenVINO GenAI).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Descripcion automatica de imagenes en entornos sin GPU: el modelo puede generar descripciones o captions a partir de imagenes usando el pipeline `VLMPipeline` o `OVModelForImageTextToText`, ejecutandose en CPU gracias a la cuantizacion INT8.
- Asistencia conversacional multimodal: integrado como endpoint de chat que acepta texto e imagenes, adecuado para aplicaciones de atencion al usuario en las que el cliente adjunta una imagen y describe su problema.
- Extraccion de informacion de documentos escaneados: el modelo puede procesar imagenes de documentos o formularios y responder preguntas sobre su contenido en un entorno local sin GPU.
- Despliegue en entornos edge o de escritorio: al ser una conversion OpenVINO con pesos INT8, se puede ejecutar en equipos con CPU convencional, lo que encaja en soluciones on-premise con requisitos de privacidad o sin conexion.
- Prototipado rapido en notebooks (por ejemplo, entornos Kaggle o portatiles): la conversion se puede reproducir con `optimum-cli` en CPU, permitiendo experimentar con el modelo base de Mistral en tareas visuales.
- Aplicaciones industriales locales con integracion en C++: la API `ov::genai::VLMPipeline` permite incrustar el modelo en software nativo para tareas de inspeccion visual o clasificacion asistida por texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 1,0 GB segun la metadata de Hugging Face, pero la model card indica un tamano total de aproximadamente 8,96 GB para la conversion completa. El despliegue esta pensado para CPU mediante OpenVINO, con pesos INT8.
- GPU recomendadas: no disponible; la publicacion se centra en inferencia sobre CPU (la conversion se realizo en un kernel sin GPU).
- Cabe en GPU consumer: no disponible en la informacion proporcionada.
- Opciones de despliegue: `optimum-intel` (`OVModelForImageTextToText`) y OpenVINO GenAI (`ov::genai::VLMPipeline`).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato/despliegue |
|---|---|---|---|---|
| Nekodeus/ministral-3-8b-instruct-2512-openvino | 8,9B | No disponible | Apache-2.0 | OpenVINO IR INT8, CPU |
| mistralai/Ministral-3-8B-Instruct-2512 | 8,9B | No disponible | No disponible en la informacion | Modelo base original |
| Otras conversiones OpenVINO INT8 de modelos VLM | No disponible | No disponible | No disponible | OpenVINO IR INT8 |

La comparativa de rendimiento frente a otros modelos de la misma categoria no esta disponible, ya que no se han facilitado datos de benchmarks ni especificaciones detalladas de los modelos alternativos.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no disponible en la informacion proporcionada; como todo modelo generativo, existe riesgo de generar texto impreciso, por lo que conviene validar las salidas en produccion.
- Limitaciones de contexto o idioma: no se han documentado la longitud maxima de contexto ni los idiomas soportados.
- Licencia: Apache-2.0 en el repositorio de la conversion; para el modelo base deberian verificarse las condiciones originales de Mistral.
- Cuantizacion: la conversion utiliza INT8 weight-only con activaciones segun el grafo trazado, lo que puede introducir perdidas de calidad frente al modelo original; se recomienda evaluar la calidad de las respuestas en las tareas objetivo.
- Publicacion de terceros: el modelo es una conversion no oficial realizada por el usuario Nekodeus; no se ha validado su calidad frente a la version original de Mistral.
- Despliegue: la documentacion solo cubre `optimum-intel` y OpenVINO GenAI; el uso con otros runtimes (vLLM, llama.cpp, Ollama, TGI) requeriria conversiones adicionales no documentadas.
- Conteo de descargas y likes: 0 en el momento de la consulta, sin evidencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Nekodeus/ministral-3-8b-instruct-2512-openvino
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512
