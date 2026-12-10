# APLUX-Pandora/Gemma4-E2B-2B

## Resumen

Gemma4-E2B-2B es una adaptación del modelo multimodal google/gemma-4-E2B-it (familia Gemma 4 de Google, variante E2B de 2B parámetros) publicada por APLUX-Pandora. Su particularidad es que no se distribuye como pesos convencionales para GPU, sino empaquetado en el formato AIDEM para ejecutarse sobre la NPU integrada en SoC de Qualcomm (QCS8550, QCS9075, QCS8625 y QCS8275). El modelo acepta entradas de texto, imagen y audio, y se carga mediante el SDK propietario de APLUX junto con el runtime Aidlux LMS, sin necesidad de instalar QNN por separado.

El objetivo es el despliegue de un modelo multimodal de tamaño contenido directamente en dispositivos edge (cámaras inteligentes, pasarelas industriales, equipos de señalización digital), priorizando privacidad —los datos no salen del dispositivo— y latencia reducida al evitar el tránsito por red. El repositorio ocupa 21 GB e incluye los artefactos compilados por target de hardware, no un único conjunto de pesos.

La relevancia es doble: por un lado, muestra la ruta de portabilidad de un modelo de la familia Gemma a aceleradores NPU de Qualcomm; por otro, introduce una licencia propia (aplux-pandora-model-adaptations) que convive con los derechos Apache-2.0 de los ficheros originales. La información pública sobre parámetros exactos, contexto y datos de entrenamiento es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base google/gemma-4-E2B-it; presumiblemente transformer multimodal, sin confirmar) |
| Parametros totales | no disponible (la nomenclatura E2B sugiere ~2B, sin confirmar en la informacion) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (artefactos precompilados para NPU en formato AIDEM; no se documentan niveles de cuantizacion) |
| Idiomas soportados | no disponible |
| Licencia | aplux-pandora-model-adaptations (ficheros originales bajo Apache-2.0) |
| Formato de pesos | AIDEM (cargado por el SDK pandora_gemma4_e2b); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

No se detalla en la model card la arquitectura interna del modelo base más allá de su naturaleza multimodal (texto, imagen y audio de entrada) y su pertenencia a la familia Gemma 4 de Google en la variante E2B. Tampoco se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La adaptación de APLUX-Pandora consiste en la compilación y empaquetado de los pesos para la NPU de Qualcomm en formato AIDEM, con artefactos separados por SoC (qcs8550_qnn248, qcs9075_qnn248, qcs8625_qnn248 y qcs8275_qnn248), lo que sugiere uso del runtime QNN 2.48 de Qualcomm.

La innovación técnica destacable no está en el entrenamiento sino en el despliegue: el modelo se ejecuta en la NPU on-device a través del runtime Aidlux LMS, sin instalación separada de QNN, y se consume desde Python mediante la clase `LanguageModel` del paquete `pandora_gemma4_e2b`. La API expone parámetros de muestreo habituales (do_sample, temperature, top_p, top_k) y devuelve un objeto con `text` y `finish_reason`, lo que facilita la integración en aplicaciones existentes.

## Capacidades

- Generación de texto conversacional multi-turno mediante una API de mensajes con roles.
- Procesamiento de imagen como entrada (pipeline image-text-to-text), lo que habilita descripción, VQA y extracción de información visual.
- Procesamiento de audio como entrada, según la descripción del modelo ("text, image, and audio input").
- Ejecución en NPU on-device de Qualcomm, con la privacidad y latencia que ello implica.
- Control de generación mediante parámetros de muestreo estándar (temperature, top_p, top_k).
- Integración con Python a través del SDK propietario y demo web incluida en el repositorio GitHub.
- Soporte de tool calling, agentes o modo thinking: no disponible en la información proporcionada.
- Cobertura multilingüe: no disponible.

## Casos de uso

- Inspección visual en edge industrial: el modelo recibe imágenes de una cámara conectada al SoC QCS8550 y genera descripciones o alertas en lenguaje natural sin enviar el vídeo a la nube, lo que reduce el ancho de banda y cumple requisitos de confidencialidad.
- Asistencia por voz en dispositivos empotrados: al aceptar audio como entrada, puede transcribir o interpretar comandos hablados en una pasarela QCS9075 y responder con texto, todo dentro del dispositivo.
- Señalización digital interactiva: un kiosco con QCS8625 puede responder preguntas sobre productos a partir de una foto del artículo y del texto del usuario, manteniendo la conversación local.
- Verificación documental en campo: técnicos que fotografían etiquetas o formularios en una tablet con NPU Qualcomm obtienen una lectura estructurada y una respuesta textual sin conexión.
- Automatización de accesibilidad: descripción de escenas o lectura de textos para usuarios con discapacidad visual en un dispositivo portátil, con latencia baja al ejecutarse en NPU.
- Prototipado de aplicaciones multimodales en edge: el SDK de Python y la demo web permiten validar rápidamente flujos texto-imagen-audio antes de llevar la lógica a producción en el parque de dispositivos Qualcomm.
- Procesamiento de audio en entornos sin conectividad: transcripción y respuesta a consultas habladas en equipos desplegados en campo (minería, agricultura, logística) donde no hay red fiable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- SoC soportados: Qualcomm QCS8550, QCS9075, QCS8625 y QCS8275 (carpetas de target específicas en el repositorio).
- Requiere el runtime Aidlux LMS instalado en el dispositivo; la comprobación se realiza con `sudo lms check`.
- No se documenta VRAM ni memoria del sistema necesaria; el modelo se ejecuta en la NPU del SoC, no en GPU de escritorio.
- No hay soporte documentado para GPU de consumo (RTX 4090, etc.), A100, H100 ni para runtimes como vLLM, llama.cpp, Ollama o TGI, dado el formato AIDEM.
- Despliegue mediante el SDK `pandora_gemma4_e2b` (Python) o la demo web del repositorio GitHub.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodalidad | Licencia | Despliegue |
|---|---|---|---|---|---|
| Gemma4-E2B-2B (APLUX-Pandora) | no disponible (~2B por nomenclatura) | no disponible | texto, imagen, audio | aplux-pandora-model-adaptations (originales Apache-2.0) | NPU Qualcomm (AIDEM) |
| google/gemma-4-E2B-it | no disponible | no disponible | texto, imagen, audio | Gemma (terminos de Google) | GPU/CPU convencional |
| Alternativas edge de 2B | no disponible | no disponible | no disponible | no disponible | no disponible |

La información pública no permite una comparación cuantitativa con otras alternativas; la diferencia principal frente al modelo base es el empaquetado para NPU y la licencia específica de la adaptación.

## Limitaciones y advertencias

- La model card no aporta datos sobre sesgos, alucinación ni evaluación de calidad; no hay evidencia pública de rendimiento.
- La licencia aplux-pandora-model-adaptations debe revisarse antes de uso comercial; los ficheros originales conservan Apache-2.0, pero la adaptación tiene términos propios (enlace en LICENSES/Pandora-Model-SDK.en.txt).
- El modelo solo se ejecuta en los SoC Qualcomm listados; no hay ruta documentada para GPU, CPU o Mac.
- Dependencia de un SDK y un runtime propietarios (Aidlux LMS y pandora_gemma4_e2b), lo que limita la portabilidad y la auditabilidad.
- Idiomas soportados no documentados; no se puede garantizar calidad en castellano sin evaluación previa.
- Longitud de contexto no publicada; no se recomienda asumir ventanas largas en producción.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y soporte comunitario inexistentes.
- La demo de grabación está "reservada para una publicación posterior", por lo que no hay evidencia visual de funcionamiento.

## Enlaces

- Hugging Face: https://huggingface.co/APLUX-Pandora/Gemma4-E2B-2B
- Repositorio demo y SDK: https://github.com/APLUX-Pandora/gemma4-e2b-2b-demo
- API de Python del SDK: https://github.com/APLUX-Pandora/gemma4-e2b-2b-demo/blob/main/sdk/PYTHON_API.md
- Ejemplos: https://github.com/APLUX-Pandora/gemma4-e2b-2b-demo/blob/main/examples/README.md
- Licencia Pandora: https://huggingface.co/APLUX-Pandora/Gemma4-E2B-2B/blob/main/LICENSES/Pandora-Model-SDK.en.txt
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
