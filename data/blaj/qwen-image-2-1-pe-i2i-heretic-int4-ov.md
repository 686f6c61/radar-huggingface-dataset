# blaj/Qwen-Image-2.1-PE-I2I-Heretic-int4-ov

## Resumen

PE-I2I Heretic OpenVINO INT4 es una conversión a formato OpenVINO con compresión de pesos INT4 del checkpoint `darrellbest/Qwen-Image-2.1-PE-I2I-Heretic`, que a su vez deriva de la familia Qwen-Image 2.1. El modelo resultante es un modelo de lenguaje multimodal (pipeline `image-text-to-text`) especializado en una tarea muy concreta: reescribir instrucciones de edición de imagen (image-to-image) a partir de una imagen de referencia y un prompt del usuario, generando una salida estructurada en JSON que describe la edición solicitada.

La conversión la firma el usuario `blaj` y emplea Optimum Intel con compresión INT4 de pesos, empaquetando el resultado en un repositorio de 6,1 GB. El modelo no genera imágenes: su función es la reescritura y normalización de instrucciones de edición, actuando como un paso previo (prompt rewriting) dentro de un pipeline mayor de edición de imágenes. El autor indica que requiere un system prompt específico incluido en el repositorio y que la validación realizada se limita a comprobar que la ruta de reescritura produce JSON válido, no el comportamiento de rechazo.

Se trata de un modelo con muy poca tracción (12 descargas, 0 likes en el momento de la consulta) y una licencia de investigación que restringe el uso a fines de investigación o evaluación, lo que limita seriamente su adopción en producción. La información pública disponible es escasa: no hay datos de benchmarks, idiomas soportados ni detalles del entrenamiento original del checkpoint base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia Qwen-Image 2.1; tag `qwen3_5` en Hugging Face) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 (compresión de pesos con Optimum Intel); KV cache en FP16 en la validación del autor |
| Idiomas soportados | no disponible |
| Licencia | `qwen-research` (etiquetada como `other`); restringe el uso a investigación o evaluación |
| Formato de pesos | OpenVINO (IR); repositorio de 6,1 GB |
| Pipeline | image-text-to-text |
| Libreria | openvino |
| Modelo base | darrellbest/Qwen-Image-2.1-PE-I2I-Heretic |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base Qwen-Image 2.1 ni del checkpoint Heretic intermedio. El tag `qwen3_5` sugiere una base de la familia Qwen 3.5, pero no se confirma en la model card. Lo que sí documenta el autor es el proceso de conversión: se partió del checkpoint de `darrellbest`, se verificaron los shards de origen mediante SHA-256 y se aplicó compresión INT4 de pesos con Optimum Intel. Durante el staging, la configuración normalizó a cero un recuento de capas MTP (multi-token prediction) que venía a nulo, y la configuración OpenVINO final elimina la ruta de staging local.

No hay información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. El sufijo "Heretic" en el nombre del checkpoint base sugiere un ajuste orientado a eliminar comportamientos de rechazo (refusal), pero el autor de esta conversión advierte explícitamente que su validación comprueba únicamente la ruta de reescritura, no el comportamiento de rechazo. La innovación técnica documentada se limita a la cuantización INT4 para inferencia en hardware Intel.

## Capacidades

- Reescritura de instrucciones de edición de imagen: dado un prompt del usuario y una imagen de referencia, produce JSON estructurado que describe la edición solicitada.
- Procesamiento image-text-to-text: acepta entrada conjunta de imagen y texto.
- Generación de salida estructurada en JSON para encadenar con un renderizador de imágenes posterior.
- Modo conversacional según el tag `conversational` de Hugging Face.
- Requiere un system prompt específico incluido en el repositorio; sin él, el comportamiento no está garantizado.
- No renderiza imágenes: es un componente de prompt rewriting, no un modelo de difusión.
- Soporte de tool calling: no disponible.
- Capacidades de agente multi-paso: no disponibles.
- Capacidades multilingües: no disponibles.
- Modo thinking, visión general o audio: no disponibles.

## Casos de uso

- Preprocesado en pipelines de edición de imágenes: el modelo normaliza instrucciones ambiguas del usuario a JSON estructurado antes de pasarlas a un modelo de difusión, reduciendo fallos de interpretación en el renderizador.
- Edición iterativa con imagen de referencia: en flujos image-to-image donde el usuario aporta una imagen y pide cambios concretos (por ejemplo, preservar un objeto y añadir un borde), el modelo genera la especificación de edición que el renderizador ejecuta.
- Investigación sobre prompt rewriting multimodal: útil para estudiar cómo los modelos de lenguaje reformulan instrucciones visuales en representaciones estructuradas, gracias a su licencia de investigación.
- Evaluación de cuantización INT4 en hardware Intel: sirve como banco de pruebas para medir la degradación de calidad al comprimir un modelo multimodal a INT4 con Optimum Intel en GPU Intel.
- Prototipado de asistentes de edición fotográfica: integrado en una interfaz donde el usuario describe cambios en lenguaje natural y el sistema los convierte en operaciones editables verificables.
- Filtrado y validación de instrucciones: el JSON de salida permite validar programáticamente que la instrucción del usuario es coherente con la imagen de referencia antes de consumir recursos de generación.
- Cadena de agentes de edición por pasos: como primer eslabón que traduce la intención del usuario a un formato que otros componentes del pipeline pueden interpretar y ejecutar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo documenta una validación cualitativa: con OpenVINO GenAI nightly en GPU Intel y KV cache en FP16, el modelo produjo JSON de edición válido para dos referencias, preservando correctamente un cuadrado rojo o azul y solicitando un borde negro. No hay métricas de MMLU, HumanEval, GSM8K ni de calidad de reescritura.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 6,1 GB en INT4, por lo que se necesita al menos esa cantidad de memoria más el espacio para el KV cache en FP16 y buffers de activación; el total real no está documentado.
- GPU recomendadas: el autor valida el modelo en GPU Intel con OpenVINO GenAI nightly; no hay datos de funcionamiento en GPU NVIDIA o AMD.
- GPU de consumo: por tamaño (6,1 GB en INT4) podría caber en GPUs de consumo con 8 GB o más, pero no está verificado ni documentado por el autor.
- Opciones de despliegue: OpenVINO GenAI (nightly) es la vía validada; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (reescritura de instrucciones de edición de imagen en formato OpenVINO INT4) con datos verificables de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Licencia `qwen-research`: restringe el uso a investigación o evaluación; el uso comercial no está permitido sin autorización adicional.
- El modelo no genera imágenes; solo reescribe instrucciones de edición. Usarlo como generador de imágenes produciría resultados inválidos.
- Requiere el system prompt incluido en el repositorio; su omisión puede degradar o invalidar la salida.
- La validación del autor es muy limitada (dos referencias) y no cubre el comportamiento de rechazo ni la robustez ante prompts adversarios.
- El sufijo "Heretic" del checkpoint base sugiere un ajuste para reducir rechazos, lo que puede implicar menor alineación de seguridad; no verificado en esta conversión.
- Riesgo de alucinación en la interpretación de la imagen de referencia y en la generación de JSON: no hay evaluación cuantitativa de fidelidad.
- Idiomas soportados no documentados; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Tracción mínima (12 descargas, 0 likes): sin comunidad que valide el modelo ni reporte de errores.
- Dependencia de OpenVINO GenAI nightly: una build nocturna puede cambiar de comportamiento entre versiones.
- La normalización del recuento de capas MTP a cero durante el staging podría afectar a funcionalidades del modelo base no documentadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/blaj/Qwen-Image-2.1-PE-I2I-Heretic-int4-ov
- Modelo base (checkpoint Heretic): https://huggingface.co/darrellbest/Qwen-Image-2.1-PE-I2I-Heretic
- Revisión concreta del checkpoint base referenciada por el autor: https://huggingface.co/darrellbest/Qwen-Image-2.1-PE-I2I-Heretic/tree/0402e068524500b29633ccc4f85b90779fe73092
- Optimum Intel: no disponible en la información proporcionada
- OpenVINO GenAI: no disponible en la información proporcionada
