# blaj/PE-I2I-Heretic-OpenVINO-INT8

## Resumen

PE-I2I Heretic OpenVINO INT8 es una conversión al formato OpenVINO con compresión de pesos INT8 del checkpoint darrellbest/Qwen-Image-2.1-PE-I2I-Heretic, un ajuste fino derivado de la familia Qwen-Image 2.1. El modelo no genera imágenes: su función es reescribir instrucciones de edición de imagen (prompt rewriting para flujos image-to-image), transformando peticiones en lenguaje natural en JSON estructurado que describe la edición solicitada. El autor de la conversión es el usuario blaj, y la publicación tiene fecha de diciembre de 2026.

La relevancia de esta ficha es acotada y conviene subrayarla: se trata de un artefacto de conversión (INT8, OpenVINO) de un modelo de nicho orientado a investigación, con cero descargas y cero likes en el momento de la consulta. El repositorio ocupa 9,5 GB y el pipeline declarado es image-text-to-text, lo que encaja con un modelo multimodal que recibe una imagen de referencia y texto y produce texto (el JSON de edición), no píxeles.

La model card es explícita sobre el alcance de la validación: el autor solo confirma que OpenVINO GenAI nightly sobre GPU Intel con caché KV en FP16 produjo JSON de edición válido para dos referencias de prueba (preservar un cuadrado rojo o azul y solicitar un borde negro). Esa prueba valida la ruta de reescritura, no el comportamiento de rechazo del modelo. La licencia es qwen-research, con restricción a uso de investigación o evaluación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de Qwen-Image 2.1; la model card no detalla la arquitectura interna) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | INT8 (compresión de pesos vía Optimum Intel); caché KV en FP16 en la prueba del autor |
| Idiomas soportados | no disponible |
| Licencia | qwen-research (etiqueta `license: other`, `license_name: qwen-research`); restringida a investigación o evaluación |
| Formato de pesos | OpenVINO IR (librería `openvino`); repo de 9,5 GB |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base. Los metadatos indican que deriva de Qwen-Image 2.1 a través del checkpoint darrellbest/Qwen-Image-2.1-PE-I2I-Heretic, un ajuste fino con la etiqueta "heretic", término habitual en la comunidad para checkpoints sometidos a un proceso de ablación o reducción de comportamientos de rechazo. El pipeline declarado, image-text-to-text, es coherente con un modelo multimodal que consume una imagen de referencia más una instrucción textual y emite texto estructurado.

El proceso de conversión documentado por el autor incluye la compresión de pesos INT8 mediante Optimum Intel, la verificación de integridad de los shards de origen mediante SHA-256, la normalización de un recuento de capas MTP nulo a cero en la configuración de staging y la eliminación de la ruta local de staging en la configuración OpenVINO. No se detallan el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La model card indica que el prompt de sistema incluido es obligatorio para el funcionamiento correcto del modelo.

## Capacidades

- Reescritura de instrucciones de edición de imagen: convierte peticiones en lenguaje natural en JSON estructurado de edición image-to-image.
- Conservación de referencias visuales: en las pruebas del autor, preserva correctamente un cuadrado rojo o azul presente en la imagen de referencia.
- Composición de instrucciones de edición: genera peticiones como añadir un borde negro manteniendo el contenido original.
- Entrada multimodal: acepta imagen y texto (pipeline image-text-to-text).
- Salida estructurada: produce JSON de edición, apto para consumo por un pipeline posterior.
- Ejecución en OpenVINO: compatible con el runtime OpenVINO GenAI (el autor usó la build nightly sobre GPU Intel).
- Soporte de tool calling, agentes, razonamiento multi-paso, matemáticas o código: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo thinking, visión general o audio: no disponible.

## Casos de uso

- Preprocesado de prompts en pipelines de edición de imagen: el modelo se sitúa delante de un generador image-to-image, recibe la instrucción del usuario junto con la imagen de referencia y emite el JSON de edición que consume el generador. Es su función declarada y la única validada por el autor.
- Normalización de instrucciones heterogéneas: en un producto donde los usuarios escriben peticiones libres, el modelo las convierte a un esquema JSON fijo, lo que simplifica la validación y el enrutado aguas abajo.
- Preservación de elementos de referencia: en edición de producto o diseño gráfico, permite instruir cambios de estilo (por ejemplo, añadir un borde) sin alterar el sujeto principal, según la validación con los cuadrados de color.
- Prototipado en hardware Intel: al estar en formato OpenVINO INT8, permite desplegar el flujo en GPU Intel integradas o dedicadas sin depender de CUDA, útil para entornos de desarrollo con ese hardware.
- Evaluación de investigación sobre reescritura de prompts: su licencia qwen-research lo hace apto para experimentos académicos sobre calidad de reescritura y fidelidad a la referencia.
- Integración en cadenas de conversión de formatos: sirve como ejemplo reproducible de conversión de un checkpoint Qwen-Image a OpenVINO INT8 con verificación SHA-256, reutilizable para otros modelos de la familia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única evidencia de funcionamiento es cualitativa: dos pruebas de edición (preservar cuadrado rojo o azul y solicitar borde negro) con OpenVINO GenAI nightly sobre GPU Intel con caché KV en FP16, que produjeron JSON válido. El autor aclara que esto valida la ruta de reescritura, no el comportamiento de rechazo.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repo pesa 9,5 GB en INT8, por lo que se necesita al menos ese orden de magnitud de memoria para cargar los pesos, más la caché KV en FP16 y el procesamiento de la imagen de entrada.
- GPU recomendadas: el autor validó sobre GPU Intel con OpenVINO GenAI nightly; no hay datos sobre otras GPU.
- GPU de consumo: no confirmado; el formato OpenVINO está pensado para hardware Intel (iGPU y GPU dedicadas), pero no se especifica qué modelos concretos funcionan.
- Opciones de despliegue: OpenVINO GenAI (build nightly en la validación del autor); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| blaj/PE-I2I-Heretic-OpenVINO-INT8 | no disponible | no disponible | OpenVINO IR INT8 | qwen-research (investigación) | Hugging Face, 0 descargas |
| darrellbest/Qwen-Image-2.1-PE-I2I-Heretic (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Qwen-Image 2.1 (familia original) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento ni de especificaciones detalladas de las alternativas en la información proporcionada, por lo que la comparación cuantitativa no es posible.

## Limitaciones y advertencias

- El modelo no renderiza imágenes: solo reescribe instrucciones de edición. Cualquier expectativa de generación visual es incorrecta.
- El prompt de sistema incluido es obligatorio; sin él, el comportamiento no está garantizado.
- La validación es mínima: dos casos de prueba cualitativos. No hay evidencia sobre robustez, sesgos ni tasas de error.
- El comportamiento de rechazo no está validado; el ajuste "heretic" sugiere una reducción deliberada de rechazos, lo que puede implicar respuestas menos restrictivas de lo esperado en entradas sensibles.
- Licencia qwen-research: restringe el uso a investigación o evaluación; el uso comercial no está permitido sin revisar los términos del LICENSE incluido.
- Idiomas soportados no documentados; no se puede asumir un buen rendimiento en castellano.
- Artefacto de conversión con cero adopción: sin issues, sin descargas y sin mantenimiento conocido; el riesgo de abandono es alto.
- La dependencia de OpenVINO GenAI nightly implica posible inestabilidad de API y compatibilidad limitada a hardware Intel.
- Riesgo de alucinación en la generación de JSON: no se documentan mecanismos de validación de esquema ni de fidelidad a la imagen más allá de las dos pruebas citadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/blaj/PE-I2I-Heretic-OpenVINO-INT8
- Checkpoint base: https://huggingface.co/darrellbest/Qwen-Image-2.1-PE-I2I-Heretic
- Revisión concreta del checkpoint base citada por el autor: https://huggingface.co/darrellbest/Qwen-Image-2.1-PE-I2I-Heretic/tree/0402e068524500b29633ccc4f85b90779fe73092
- Licencia: LICENSE incluido en el repositorio del modelo
- Optimum Intel: no se proporciona enlace en la información disponible
- OpenVINO GenAI: no se proporciona enlace en la información disponible
