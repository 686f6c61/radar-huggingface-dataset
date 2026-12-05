# blaj/PE-I2I-OpenVINO-INT4

## Resumen

PE-I2I OpenVINO INT4 es una conversión al formato OpenVINO con compresión de pesos INT4 del checkpoint Qwen Image 2.1 PE-I2I, un modelo de reescritura de prompts condicionado por imagen desarrollado por el equipo Qwen (Alibaba). El modelo no genera imágenes: recibe una imagen de referencia junto con una instrucción de edición y produce un JSON de reescritura de prompt que identifica los elementos relevantes de la imagen y selecciona parámetros válidos (como la relación de aspecto) para un posterior modelo de edición de imagen.

Este repositorio, publicado por el usuario blaj, contiene únicamente los ficheros IR generados con Optimum Intel mediante compresión de pesos INT4 estándar, pensados para ejecución en hardware Intel a través de OpenVINO GenAI. El autor declara que los pesos de origen no se modificaron y que se normalizó a cero el recuento de capas MTP nulas de la configuración durante la exportación.

La relevancia de esta ficha es acotada: se trata de un artefacto de despliegue de un componente intermedio de un pipeline de edición de imagen, con licencia qwen-research restringida a investigación y evaluación, sin descargas ni validación comunitaria y sin benchmarks publicados. No es un modelo de propósito general ni sustituye al modelo de generación de imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (base Qwen Image 2.1 PE-I2I); detalles de capas y atencion no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 (compresion de pesos estandar de Optimum Intel); cache KV en FP16 en las pruebas del autor |
| Idiomas soportados | no disponible |
| Licencia | qwen-research (etiquetada como "other" en Hugging Face); uso restringido a investigacion o evaluacion |
| Formato de pesos | OpenVINO IR (.xml/.bin), generado con Optimum Intel; tamano del repo 6.1 GB |

## Arquitectura y entrenamiento

El modelo base es Qwen Image 2.1 PE-I2I, descrito en la model card como un reescritor de prompts de edición condicionado por imagen, independiente del generador de imágenes. La arquitectura subyacente es de tipo transformer multimodal con pipeline image-text-to-text, pero la información disponible no detalla número de capas, dimensión oculta, mecanismo de atención ni el codificador visual empleado.

No se dispone de datos sobre el volumen de entrenamiento, la composición del dataset, ni sobre si hubo fases de RLHF o DPO. La conversión a OpenVINO se realizó con compresión INT4 de pesos sin calibración adicional documentada; el autor indica que normalizó a cero el recuento de capas MTP nulas en la configuración de exportación y que verificó los pesos de origen antes de la conversión. Las pruebas se hicieron con OpenVINO GenAI nightly sobre GPU Intel y caché KV en FP16.

## Capacidades

- Reescritura de prompts de edición de imagen: dada una imagen de referencia y una instrucción de edición, genera un JSON parseable con el prompt reescrito.
- Identificación de atributos visuales: en las pruebas del autor, con imágenes de referencia roja y azul, el JSON resultante identificó correctamente el color.
- Selección de parámetros de generación: el JSON incluye campos válidos como la relación de aspecto.
- Entrada multimodal imagen-texto con salida estructurada en JSON.
- No renderiza ni genera la imagen editada: solo produce la instrucción reescrita para un modelo posterior.
- Soporte de tool calling, agentes, modo thinking, audio o capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Preprocesado en pipelines de edición de imagen: el modelo se coloca antes del generador para transformar instrucciones ambiguas del usuario en prompts estructurados y JSON válidos, reduciendo la variabilidad de la entrada al modelo de difusión.
- Normalización de parámetros de generación: al seleccionar campos como la relación de aspecto a partir de la imagen de referencia, evita configuraciones inconsistentes en el pipeline de edición.
- Despliegue en infraestructura Intel: al estar en formato OpenVINO IR INT4, encaja en servidores con GPU Intel o CPU con aceleración OpenVINO, sin necesidad de stack CUDA.
- Prototipado de asistentes de edición fotográfica: permite construir una capa intermedia que traduzca peticiones en lenguaje natural a especificaciones técnicas de edición.
- Evaluación comparativa de reescritores de prompt: útil en investigación para medir la calidad de la reescritura condicionada por imagen frente a alternativas, siempre dentro de los términos de la licencia qwen-research.
- Integración en herramientas de diseño asistido: como componente de un flujo que recibe una imagen de referencia y una orden de cambio y devuelve la especificación de edición lista para consumo por otro servicio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo documenta una prueba cualitativa con dos imágenes de referencia (roja y azul) que produjeron JSON parseable con el color correcto y un campo de relación de aspecto válido, sin métricas numéricas ni comparación con otros modelos.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repo ocupa 6.1 GB en INT4, por lo que el peso de los pesos ronda esa cifra y el consumo total dependerá de la caché KV y del runtime.
- GPU recomendadas: GPU Intel con soporte OpenVINO GenAI (el autor probó con OpenVINO GenAI nightly); no se documentan pruebas en A100, H100 ni RTX 4090.
- GPU de consumo: probablemente viable en iGPU Intel recientes y en GPU discretas Intel Arc, dado el tamaño en INT4; no confirmado por el autor.
- Opciones de despliegue: OpenVINO GenAI con los ficheros IR; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no consumen directamente este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| blaj/PE-I2I-OpenVINO-INT4 | no disponible | no disponible | OpenVINO IR INT4 | qwen-research | Hugging Face, 0 descargas |
| Qwen/Qwen-Image-2.1-PE-I2I (base) | no disponible | no disponible | safetensors (presumible) | qwen-research | Hugging Face, checkpoint oficial |
| Otros reescritores de prompt condicionados por imagen | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para comparar rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- Licencia qwen-research: uso restringido a investigación o evaluación; no apta para uso comercial sin revisar los términos del fichero LICENSE incluido.
- El modelo solo reescribe instrucciones; no genera ni renderiza la imagen editada, por lo que no debe presentarse como un modelo de edición de imagen completo.
- No es un fine-tune sin censura: el autor lo señala explícitamente; es el checkpoint oficial convertido.
- Artefacto de conversión sin validación comunitaria: 0 descargas y 0 likes en el momento de la consulta, y pruebas limitadas a dos casos cualitativos.
- Dependencia de OpenVINO GenAI nightly: la versión nightly puede cambiar y romper la compatibilidad del IR o del runtime.
- Sin datos sobre sesgos, riesgo de alucinación, cobertura idiomática ni robustez ante instrucciones adversariales.
- La normalización del recuento de capas MTP a cero durante la exportación es una modificación de configuración, no de pesos, pero conviene verificarla si se reproduce el pipeline.
- Sin benchmarks ni métricas de latencia: no recomendable para decisiones de producción sin evaluación propia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/blaj/PE-I2I-OpenVINO-INT4
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1-PE-I2I
- Revisión concreta del checkpoint base citada en la model card: https://huggingface.co/Qwen/Qwen-Image-2.1-PE-I2I/tree/72927bc08afc99b7888ceb7d7d51a12db3700bbd
- Optimum Intel (herramienta de exportación): no disponible enlace en la información proporcionada
- OpenVINO GenAI: no disponible enlace en la información proporcionada
