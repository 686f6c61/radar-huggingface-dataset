# Nekodeus/gemma-4-12b-it-openvino

## Resumen

Gemma-4-12B-it OpenVINO (INT4) es una conversion a formato OpenVINO IR del modelo multimodal instruct `google/gemma-4-12B-it`, realizada por el usuario Nekodeus con cuantizacion de pesos INT4. El objetivo es permitir la ejecucion del modelo de 12.000 millones de parametros en entornos con 8 GB de VRAM (concretamente Intel Arc A750) y mantener la posibilidad de inferencia en CPU. La tarea declarada es `image-text-to-text`, con soporte para entradas de texto, vision y audio segun la model card.

La relevancia de esta ficha radica en que ofrece una via de despliegue optimizada para hardware Intel mediante OpenVINO, una alternativa a las conversiones GGUF o a la ejecucion con vLLM/TGI que requieren GPUs de mayor VRAM. El repositorio ocupa 1,1 GB en Hugging Face, aunque la model card indica un tamano total de aproximadamente 8,0 GB para el conjunto de submodelos IR. No se han publicado datos de benchmarks ni informacion detallada sobre la arquitectura interna del modelo base en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma 4 multimodal, tipo `gemma4_unified`) |
| Parametros totales | 12B (segun el nombre del modelo base `gemma-4-12B-it`) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 weight-only (NNCF), activaciones segun el trazado |
| Idiomas soportados | no disponible |
| Licencia | gemma |
| Formato de pesos | OpenVINO IR (submodelos: language, text embeddings, vision embeddings, audio embeddings, tokenizer, detokenizer) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base `google/gemma-4-12B-it` mas alla de que se trata de un modelo multimodal instruct con soporte para texto, vision y audio, y que la tarea declarada es `image-text-to-text`. La conversion se realizo con `optimum-intel 2.4.0`, `openvino 2026.5.1` y `transformers 5.15.1`, mediante `optimum-cli export openvino` con `--weight-format int4`, en un kernel de Kaggle solo con CPU.

El proceso de cuantizacion utiliza NNCF para aplicar INT4 solo a los pesos, manteniendo las activaciones tal como se trazaron durante la conversion. El repositorio incluye los submodelos IR separados (lenguaje, embeddings de texto, vision y audio, tokenizer y detokenizer) junto con `preprocessor_config.json`, `processor_config.json`, `tokenizer.json` y `chat_template.jinja`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base utilizo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en modo instruct, con plantilla de chat incluida (`chat_template.jinja`).
- Procesamiento multimodal de imagen y texto (`image-text-to-text`), con submodelos IR dedicados para embeddings de vision.
- Soporte de entradas de audio segun la model card (submodelo IR de embeddings de audio).
- Inferencia en CPU y en GPU Intel mediante OpenVINO, con integracion en `optimum-intel` y en OpenVINO GenAI.
- No se documenta soporte explicito de tool calling, function calling, agentes o modo de razonamiento en la informacion disponible.

## Casos de uso

- Descripcion y analisis de imagenes en local: el modelo puede procesar una imagen junto con una instruccion de texto y generar una descripcion o respuesta, utilizando el submodelo de vision y el pipeline `OVModelForImageTextToText` de `optimum-intel` en un equipo con 8 GB de VRAM.
- Asistentes conversacionales en hardware Intel: al ejecutarse sobre OpenVINO, se puede integrar en aplicaciones de escritorio o servidores con CPU Intel o GPU Arc, usando la plantilla de chat incluida para mantener el formato de turnos.
- Prototipado multimodal en portatiles: la cuantizacion INT4 permite cargar el modelo de 12B en GPUs de consumo con 8 GB, lo que facilita pruebas de concepto de aplicaciones vision-lenguaje sin acceso a GPUs de datacenter.
- Pipelines de inferencia en CPU para entornos sin GPU: la model card indica que el modelo sigue siendo ejecutable en CPU, por lo que es adecuado para despliegues en servidores sin acelerador dedicado.
- Integracion en aplicaciones C++ con OpenVINO GenAI: el ejemplo `ov::genai::VLMPipeline` permite incrustar el modelo en aplicaciones nativas con el runtime de OpenVINO.
- Evaluacion comparativa de cuantizacion: al ser una conversion INT4 de un modelo de 12B, sirve para medir la perdida de calidad frente al modelo original en tareas de imagen-texto antes de adoptarlo en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8 GB en INT4, segun el objetivo declarado por el autor (Intel Arc A750 con 8 GB de VRAM).
- GPU recomendadas: Intel Arc A750 (objetivo declarado); cualquier GPU Intel compatible con OpenVINO; no se documentan requisitos para GPUs NVIDIA o AMD.
- Cabe en GPU de consumo: si, en GPUs con al menos 8 GB de VRAM compatibles con OpenVINO.
- Opciones de despliegue: `optimum-intel` (`OVModelForImageTextToText`), OpenVINO GenAI (`ov::genai::VLMPipeline`), y ejecucion en CPU con OpenVINO.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia cualitativa, las alternativas habituales para un modelo multimodal de 12B en formato optimizado serian conversiones GGUF del mismo modelo base para llama.cpp, o el modelo original `google/gemma-4-12B-it` en precision completa, pero no se dispone de datos comparativos en esta ficha.

## Limitaciones y advertencias

- La cuantizacion INT4 weight-only puede introducir degradacion en la calidad de las respuestas frente al modelo base en precision completa; no se han publicado evaluaciones que cuantifiquen esta perdida.
- No se dispone de informacion sobre sesgos conocidos, riesgo de alucinacion ni limitaciones de contexto o idioma del modelo base.
- La licencia es `gemma`, por lo que el uso comercial esta sujeto a los terminos de la licencia Gemma de Google; es necesario revisar las restricciones antes de un despliegue en produccion.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de validacion por parte de la comunidad.
- El tamano del repositorio en Hugging Face (1,1 GB) no coincide con el tamano total indicado en la model card (aproximadamente 8,0 GB), lo que puede indicar que los archivos IR no estan completos o que la cifra de la model card se refiere al modelo desplegado; conviene verificarlo antes de su uso.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en flujos automatizados que requieran esas capacidades.

## Enlaces

- Hugging Face: https://huggingface.co/Nekodeus/gemma-4-12b-it-openvino
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- OpenVINO: https://github.com/openvinotoolkit/openvino
- Optimum Intel: https://github.com/huggingface/optimum-intel
