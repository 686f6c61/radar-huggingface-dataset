# deepseek-community/deepseek-vl2-tiny

## Resumen

DeepSeek-VL2-tiny es el modelo mas pequeno de la familia DeepSeek-VL2, una serie de modelos de vision-lenguaje (VLM) desarrollada por DeepSeek. Este repositorio concreto es una conversion no oficial al formato nativo de Transformers realizada por la comunidad (deepseek-community), con el objetivo de revisar el pull request que anade soporte para DeepSeek-VL2 en la libreria Transformers. Los pesos son identicos a los originales de deepseek-ai/DeepSeek-VL2-tiny, salvo renombrado de claves, y la plantilla de chat reproduce el formato de conversacion original.

El modelo resuelve tareas de image-text-to-text: descripcion de imagenes, respuesta a preguntas visuales, OCR y razonamiento multimodal. Con aproximadamente 3.355 millones de parametros totales (segun los safetensors del repositorio), se posiciona como la variante ligera de la familia, pensada para despliegues con recursos limitados y para validar la integracion en el ecosistema Hugging Face.

Es relevante ahora porque facilita el uso de DeepSeek-VL2 dentro de transformers con `AutoModelForImageTextToText` y `AutoProcessor`, sin depender del codigo original de DeepSeek. No obstante, se trata de una conversion no oficial para revision de un PR, no de un artefacto de produccion respaldado por el autor original. La licencia es la DeepSeek Model License, con restricciones de uso recogidas en el parrafo 5 y el Anexo A.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepSeek-VL2 (vision-lenguaje, transformer multimodal; detalles internos no disponibles en la informacion proporcionada) |
| Parametros totales | 3.355.263.088 (~3,36 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; la model card menciona bf16 para la verificacion) |
| Idiomas soportados | no disponible |
| Licencia | DeepSeek Model License (license_name: deepseek; uso sujeto a restricciones del parrafo 5 y Anexo A) |
| Formato de pesos | safetensors (formato nativo Transformers) |

## Arquitectura y entrenamiento

La informacion disponible confirma que se trata de un modelo de la familia DeepSeek-VL2 orientado a image-text-to-text, con pipeline `image-text-to-text` y arquitectura registrada como `deepseek_vl_v2` en Transformers. El repositorio es una conversion de los pesos originales de deepseek-ai/DeepSeek-VL2-tiny al formato nativo de Transformers mediante el script del pull request huggingface/transformers#51020. Los pesos no se han modificado mas alla del renombrado de claves, y la plantilla de chat reproduce el formato de conversacion original.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas especificas (atencion, decodificacion especulativa, etc.). La verificacion realizada por el autor de la conversion consistio en generacion greedy sobre la imagen de demostracion `monday.jpg` de DeepSeek con el prompt "Describe this image in one sentence.", comparando el resultado con el codigo original de deepseek-ai/DeepSeek-VL2 en bf16 sobre CPU, y los resultados coincidieron.

## Capacidades

- Generacion de texto condicionada por imagen (image-text-to-text).
- Descripcion de imagenes y respuesta a preguntas visuales (VQA).
- Conversacion multimodal multi-turno mediante plantilla de chat que reproduce el formato original.
- Procesamiento de imagenes y texto de forma conjunta a traves de `AutoProcessor` y `AutoModelForImageTextToText`.
- Integracion con el ecosistema Transformers (carga con `device_map="auto"`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (thinking mode, audio, etc.): no disponible en la informacion proporcionada.

## Casos de uso

- Descripcion automatica de imagenes en catalogos: el modelo puede generar descripciones de una frase o parrafo para imagenes de producto, aprovechando su pipeline image-text-to-text y su tamano reducido para procesar lotes en CPU o GPU modesta.
- Respuesta a preguntas sobre documentos escaneados: al aceptar pares imagen-texto, puede responder preguntas concretas sobre capturas o digitalizaciones, util en tareas de extraccion de informacion.
- Accesibilidad: generacion de texto alternativo para imagenes en sitios web y aplicaciones, con un modelo de ~3,36 mil millones de parametros que puede desplegarse en infraestructura limitada.
- Moderacion de contenido visual asistida: clasificacion y descripcion de imagenes subidas por usuarios para revision humana posterior, usando el modelo como primer filtro descriptivo.
- Prototipado e investigacion de VLM: validacion de la integracion de DeepSeek-VL2 en Transformers y experimentacion con la API `AutoModelForImageTextToText` antes de adoptar variantes mayores de la familia.
- Asistentes conversacionales con entrada visual: conversaciones multi-turno donde el usuario adjunta imagenes y formula preguntas de seguimiento, gracias a la plantilla de chat que reproduce el formato original.
- Educacion y tutoria visual: explicacion de diagramas o figuras adjuntas en plataformas de aprendizaje, con respuestas en texto generadas a partir de la imagen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica verificacion documentada es cualitativa: generacion greedy sobre `monday.jpg` con el prompt "Describe this image in one sentence." en bf16 sobre CPU, cuyo resultado coincide con el codigo original de DeepSeek-VL2.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, los pesos en bf16 de ~3,36 mil millones de parametros ocupan aproximadamente 6,7 GB (tamano del repositorio), por lo que se necesita al menos esa cantidad mas el overhead de activaciones y del procesador de vision.
- GPU recomendadas: no especificadas en la informacion proporcionada. La verificacion documentada se realizo en CPU en bf16.
- Cabe en GPU de consumo: previsiblemente si en tarjetas con 8-12 GB o mas de VRAM en bf16, aunque este dato no esta confirmado en la informacion disponible.
- Opciones de despliegue: Transformers con `AutoModelForImageTextToText` y `AutoProcessor`, requiriendo una build de Transformers que incluya soporte para DeepSeek-VL2. No se documentan vLLM, llama.cpp, Ollama ni TGI para esta conversion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| deepseek-community/deepseek-vl2-tiny (esta ficha) | ~3,36 mil millones | no disponible | DeepSeek Model License | Hugging Face (conversion no oficial) | Formato nativo Transformers, requiere build con soporte DeepSeek-VL2 |
| deepseek-ai/DeepSeek-VL2-tiny | no disponible en la informacion proporcionada | no disponible | DeepSeek Model License | Hugging Face (oficial) | Requiere el codigo original de DeepSeek-VL2 |
| Otras variantes de DeepSeek-VL2 | no disponible | no disponible | DeepSeek Model License | Hugging Face | La familia incluye variantes de mayor tamano, sin datos concretos en la informacion disponible |

No se dispone de datos de rendimiento comparativo entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- Conversion no oficial: el repositorio lo mantiene deepseek-community para revisar un pull request de Transformers, no el autor original; no debe tratarse como artefacto respaldado por DeepSeek para produccion.
- Dependencia de version: requiere una build de Transformers que incluya soporte para DeepSeek-VL2 (PR huggingface/transformers#51020); con versiones estables puede no cargar.
- Licencia restrictiva: la DeepSeek Model License impone restricciones de uso recogidas en el parrafo 5 y el Anexo A; es necesario revisarlas antes de cualquier uso comercial o derivado.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada; como todo VLM, puede generar descripciones inexactas de imagenes.
- Limitaciones de contexto e idioma: no disponibles; no se especifican idiomas soportados ni longitud de contexto.
- Verificacion limitada: la unica prueba documentada es una generacion greedy sobre una imagen de demostracion en CPU; no hay evaluacion sistematica publicada.
- Idiomas: al no declararse idiomas soportados, el comportamiento multilingue no esta garantizado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/deepseek-community/deepseek-vl2-tiny
- Modelo original: https://huggingface.co/deepseek-ai/deepseek-vl2-tiny
- Paper DeepSeek-VL2: https://huggingface.co/papers/2412.10302
- Pull request de Transformers (soporte DeepSeek-VL2): https://github.com/huggingface/transformers/pull/51020
- Licencia del modelo: https://github.com/deepseek-ai/DeepSeek-VL2/blob/main/LICENSE-MODEL
- Repositorio DeepSeek-VL2 en GitHub: https://github.com/deepseek-ai/DeepSeek-VL2
- Organizacion DeepSeek en GitHub: https://github.com/deepseek-ai
- Sitio web de DeepSeek: https://www.deepseek.com/
