# blaj/Qwen-Image-2.1-PE-I2I-int4-ov

## Resumen

PE-I2I OpenVINO INT4 es una conversión al formato OpenVINO del checkpoint Qwen Image 2.1 PE-I2I, un modelo de reescritura de prompts condicionado por imagen desarrollado dentro del ecosistema Qwen. No se trata de un modelo generador de imágenes, sino de un componente auxiliar que recibe una imagen de referencia y una instrucción de edición en lenguaje natural, y devuelve una reescritura estructurada en JSON de dicha instrucción, identificando elementos como el color del objeto y el campo de relación de aspecto válido. La conversión la firma el usuario blaj y se distribuye bajo la licencia qwen-research, restringida a investigación y evaluación.

El modelo base pertenece a la familia Qwen Image 2.1, con arquitectura de tipo transformer multimodal (procesa entrada image-text y produce salida de texto), y esta versión concreta ha sido comprimida a pesos INT4 mediante Optimum Intel para su ejecución sobre OpenVINO, reduciendo el repositorio a 6,1 GB. La información pública disponible es muy limitada: no se detallan el número de parámetros, la longitud de contexto, los idiomas soportados ni los datos de entrenamiento.

Su relevancia es acotada pero específica: permite desplegar en hardware Intel (GPU con OpenVINO GenAI) un paso de preprocesado de prompts para pipelines de edición de imágenes, sin necesidad de infraestructura CUDA. Es un artefacto de integración más que un modelo de propósito general, y así debe evaluarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 (compresión de pesos estándar de Optimum Intel); caché KV en FP16 |
| Idiomas soportados | no disponible |
| Licencia | qwen-research (etiquetada como "other" en Hugging Face); uso restringido a investigación o evaluación |
| Formato de pesos | OpenVINO IR (generado con Optimum Intel); repositorio de 6,1 GB |
| Modelo base | Qwen/Qwen-Image-2.1-PE-I2I |
| Libreria | openvino |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del checkpoint original más allá de su naturaleza multimodal image-text-to-text dentro de la familia Qwen Image 2.1. Se trata de un reescritor de prompts condicionado por imagen ("image-conditioned edit prompt rewriter"), es decir, un modelo que consume una imagen de referencia más una petición de edición y emite una reescritura en JSON. El autor indica explícitamente que es el checkpoint oficial y no un fine-tune sin censura.

Respecto al proceso de conversión, el autor señala que los ficheros IR se generaron con Optimum Intel aplicando compresión de pesos INT4 estándar, que el recuento de capas MTP nulo de la configuración se normalizó a cero para la exportación (sin modificar los pesos del checkpoint fuente, verificados antes de la conversión) y que la configuración OpenVINO exportada sustituye la ruta de staging local por la atribución a la fuente. No hay información sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Reescritura de prompts de edición de imagen: recibe una imagen de referencia y una instrucción, y devuelve un JSON parseable con la instrucción reformulada.
- Identificación de atributos visuales: en las pruebas del autor, con imágenes de referencia roja y azul, el modelo identificó correctamente el color en el JSON de salida.
- Selección de campos estructurados: el autor reporta que el modelo eligió un campo de relación de aspecto válido en la salida.
- Entrada multimodal image-text y salida de texto, según el pipeline declarado.
- No renderiza la imagen editada: la model card lo indica de forma explícita; solo reescribe instrucciones.
- Soporte de tool calling, agentes, modo thinking, visión avanzada o audio: no disponible en la información proporcionada.

## Casos de uso

- Preprocesado en pipelines de edición de imágenes: colocar el modelo como primer paso que normaliza la petición del usuario a un JSON estructurado antes de pasarla a un modelo generador o editor de imágenes, aprovechando su función específica de reescritura.
- Despliegue en infraestructura Intel: ejecutar el paso de reescritura sobre GPU Intel con OpenVINO GenAI, sin depender de CUDA, en entornos donde el hardware disponible es exclusivamente Intel.
- Herramienta interna de investigación en edición guiada por lenguaje: usar el modelo para estudiar cómo traduce instrucciones ambiguas a parámetros estructurados (color, relación de aspecto) en experimentos académicos.
- Prototipado de asistentes de edición fotográfica: integrar el reescritor para convertir peticiones coloquiales en campos parseables que alimenten una interfaz de edición.
- Evaluación comparativa de cuantizaciones: emplear esta versión INT4 frente al checkpoint original para medir la degradación de la calidad de reescritura introducida por la compresión.
- Validación de pipelines OpenVINO: servir como caso de prueba reproducible de conversión Optimum Intel con caché KV FP16 en GPU Intel antes de adoptar el flujo en producción.
- Filtrado y normalización de instrucciones en lote: procesar lotes de peticiones de edición y descartar aquellas que no produzcan JSON parseable, usando la parseabilidad como criterio de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta una prueba cualitativa: con el system prompt incluido y la misma petición de edición, dos imágenes de referencia (roja y azul) produjeron JSON de reescritura parseable que identificaba el color correcto y seleccionaba un campo de relación de aspecto válido. El entorno de prueba fue GPU Intel con OpenVINO GenAI nightly y caché KV FP16.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 6,1 GB en INT4, por lo que la huella de pesos en memoria es del orden de esa cifra, más la caché KV en FP16 y los buffers de runtime.
- GPU recomendadas: GPU Intel según la model card (probado en GPU Intel con OpenVINO GenAI nightly). No se mencionan modelos concretos.
- GPU de consumo: no confirmado; la ejecución está orientada a OpenVINO sobre hardware Intel, no a CUDA.
- Opciones de despliegue: OpenVINO GenAI (librería declarada: openvino). No se indica soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| blaj/Qwen-Image-2.1-PE-I2I-int4-ov | no disponible | no disponible | OpenVINO IR INT4 | qwen-research | Conversión INT4 para OpenVINO; solo reescritura de prompts |
| Qwen/Qwen-Image-2.1-PE-I2I | no disponible | no disponible | no disponible | qwen-research | Checkpoint original; sin compresión INT4 |
| Otras alternativas de reescritura de prompts | no disponible | no disponible | no disponible | no disponible | No se dispone de datos para una comparación cuantitativa |

No hay información suficiente para comparar rendimiento con modelos de la misma categoría.

## Limitaciones y advertencias

- Licencia qwen-research: el uso está restringido a investigación o evaluación; no se autoriza uso comercial sin revisar el LICENSE incluido.
- No genera ni renderiza imágenes: solo reescribe instrucciones; confundir su función llevaría a un diseño de pipeline erróneo.
- La model card advierte de que es el checkpoint oficial y no un fine-tune sin censura; no debe tratarse como un modelo con filtros eliminados.
- Información técnica muy escasa: sin datos de parámetros, contexto, idiomas ni dataset, la evaluación de idoneidad para producción queda limitada a pruebas propias.
- Riesgo de alucinación no cuantificado: la salida es JSON estructurado y puede contener campos o valores inventados; se recomienda validación de esquema y descarte de salidas no parseables.
- Dependencia de OpenVINO GenAI nightly en las pruebas: el comportamiento en versiones estables no está documentado.
- Solo se reportan pruebas cualitativas con dos imágenes; no hay evidencia de robustez ante variedad de instrucciones, idiomas o dominios visuales.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Advertencia de reproducibilidad: la conversión normalizó el recuento de capas MTP nulo a cero en la configuración; conviene verificar la equivalencia funcional frente al checkpoint original en el propio pipeline.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/blaj/Qwen-Image-2.1-PE-I2I-int4-ov
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1-PE-I2I
- Revisión concreta del checkpoint base citada en la model card: https://huggingface.co/Qwen/Qwen-Image-2.1-PE-I2I/tree/72927bc08afc99b7888ceb7d7d51a12db3700bbd
- Optimum Intel (herramienta de conversión): no se proporciona enlace en la información disponible
- OpenVINO GenAI: no se proporciona enlace en la información disponible
