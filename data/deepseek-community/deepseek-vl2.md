# deepseek-community/deepseek-vl2

## Resumen

DeepSeek-VL2 es un modelo de lenguaje y vision (vision-language model, VLM) desarrollado por DeepSeek. Este repositorio concreto, `deepseek-community/deepseek-vl2`, es una conversion no oficial del modelo original `deepseek-ai/deepseek-vl2` al formato nativo de Transformers, realizada con el script de conversion del pull request huggingface/transformers#51020, que anade soporte para DeepSeek-VL2 en la libreria. Los pesos son identicos a los originales salvo renombrado de claves y la division de la proyeccion qkv fusionada del vision tower en q, k y v; la plantilla de chat reproduce el formato de conversacion original.

El modelo resuelve tareas de image-text-to-text (descripcion de imagenes, respuesta a preguntas visuales, razonamiento sobre documentos e imagenes) y esta pensado para desarrolladores que quieran integrarlo en pipelines de Transformers sin depender del codigo de inferencia propio de DeepSeek. Cuenta con 27.464.895.896 parametros totales (aproximadamente 27,5 mil millones) segun los pesos en safetensors, y el repositorio ocupa 54,9 GB.

Es relevante ahora porque permite evaluar la integracion upstream de DeepSeek-VL2 en Transformers con pesos reales, y porque el modelo base original esta publicado bajo la licencia DeepSeek Model License, con restricciones de uso recogidas en el parrafo 5 y el anexo A de dicha licencia. El paper asociado es arXiv:2412.10302.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language model (vision tower + modelo de lenguaje); arquitectura interna detallada no disponible en la informacion proporcionada |
| Parametros totales | 27.464.895.896 (segun safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos del repo estan en safetensors; la model card no detalla cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | DeepSeek Model License (license: other, license_name: deepseek) |
| Formato de pesos | safetensors (formato nativo de Transformers) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de que se trata de un modelo image-text-to-text con un vision tower cuya proyeccion qkv fusionada ha sido dividida en q, k y v durante la conversion a Transformers. El modelo combina un codificador visual con un modelo de lenguaje, pero no se especifican en la informacion proporcionada el numero de capas, la dimension oculta, el tipo de atencion ni si emplea mezcla de expertos (MoE). Tampoco se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO.

La innovacion tecnica destacable de este repositorio es la propia conversion: los pesos son identicos a los originales salvo renombrado de claves y la mencionada division de la proyeccion qkv del vision tower, y la plantilla de chat reproduce el formato de conversacion original. Segun la model card, una rebanada de dos capas de estos pesos produce los mismos tokens greedy que el codigo original de deepseek-ai/DeepSeek-VL2 en bf16 sobre CPU, lo que sirve como verificacion de equivalencia.

## Capacidades

- Generacion de texto e image-text-to-text: descripcion de imagenes y respuesta a preguntas sobre contenido visual.
- Conversacion multi-turno con imagenes, gracias a la plantilla de chat que reproduce el formato original.
- Razonamiento sobre imagenes y texto combinados (por ejemplo, lectura de texto en imagenes, como demuestra el ejemplo de la model card con la imagen `monday.jpg`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (thinking mode, vision, audio): vision confirmada por el pipeline image-text-to-text; thinking mode y audio no disponibles.

## Casos de uso

- Descripcion automatica de imagenes: el modelo genera descripciones en una frase o parrafos a partir de una imagen, como se muestra en la model card con la imagen de demostracion `monday.jpg`. Es adecuado para catalogacion de contenido visual y accesibilidad.
- Respuesta a preguntas visuales (VQA): permite formular preguntas sobre una imagen y obtener respuestas en lenguaje natural, util en asistentes de documentacion tecnica o soporte.
- Analisis de documentos con imagenes: al combinar vision y lenguaje, puede procesar capturas, diagramas o paginas escaneadas y responder sobre su contenido.
- Moderacion y etiquetado de contenido visual: clasificacion y descripcion de imagenes en pipelines de revision, aprovechando la salida en texto estructurado.
- Integracion en aplicaciones de Transformers: al estar en formato nativo, se puede cargar con `AutoModelForImageTextToText` y `AutoProcessor` para prototipado rapido en entornos Python.
- Evaluacion de la integracion upstream: sirve para validar el soporte de DeepSeek-VL2 en builds de Transformers que incluyan dicho soporte, comparando salidas con el codigo original de DeepSeek.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 27,5 mil millones de parametros, en bf16 los pesos ocupan aproximadamente 55 GB, por lo que se requiere hardware de gama alta o cuantizacion.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, se necesitan GPUs con memoria suficiente para los pesos completos (por ejemplo, A100/H100 de 80 GB) o configuraciones multi-GPU.
- Cabe en consumer GPU: no con los pesos completos en bf16; requeriria cuantizacion, cuyos formatos no estan documentados en la informacion disponible.
- Opciones de despliegue: Transformers (con `device_map="auto"`), segun la model card. Otras opciones como vLLM, llama.cpp, Ollama o TGI no estan confirmadas en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos comparables de la misma categoria.

## Limitaciones y advertencias

- Conversion no oficial: este repositorio es una conversion no oficial para revisar el pull request de Transformers; no es la publicacion oficial de DeepSeek.
- Requiere una build de Transformers que incluya soporte para DeepSeek-VL2; no funciona con versiones estandar sin dicho soporte.
- Licencia DeepSeek Model License: el uso del modelo y de cualquier derivado esta sujeto a las restricciones de uso del parrafo 5 y el anexo A de la licencia, por lo que debe revisarse antes de un uso comercial.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como modelo generativo de lenguaje y vision, es un riesgo a evaluar en produccion.
- Limitaciones de contexto e idioma: no disponibles.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que sugiere poca validacion externa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/deepseek-community/deepseek-vl2
- Modelo original: https://huggingface.co/deepseek-ai/deepseek-vl2
- Paper: https://huggingface.co/papers/2412.10302
- Pull request de Transformers: https://github.com/huggingface/transformers/pull/51020
- Licencia del modelo: https://github.com/deepseek-ai/DeepSeek-VL2/blob/main/LICENSE-MODEL
- Repositorio del modelo en GitHub: https://github.com/deepseek-ai/DeepSeek-VL2
- Web de DeepSeek: https://deepseek.com/en/index.html
- Plataforma de API de DeepSeek: https://platform.deepseek.com/
