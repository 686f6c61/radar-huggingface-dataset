# mrtoots/Hy4-flash-mlx-6Bit-oQ6e

## Resumen

Hy4-flash es un modelo multimodal de tipo image-text-to-text desarrollado por Tencent, publicado originalmente en BF16 bajo la licencia Tencent Hy. Esta ficha describe la conversión comunitaria a MLX de 6 bits realizada por el usuario mrtoots, que cuantizó los pesos oficiales directamente en un Mac Studio con chip M2 Ultra usando oMLX 0.8.4 y su preset oQ6e, manteniendo la visión habilitada.

La relevancia de esta versión radica en que permite ejecutar un modelo de aproximadamente 219.400 millones de parámetros en hardware Apple Silicon con un formato nativo de MLX, algo inviable con los pesos BF16 originales. El repositorio ocupa 184,6 GB y emplea safetensors en formato MLX con configuraciones de cuantización por capa.

No se dispone de información sobre arquitectura interna, datos de entrenamiento, benchmarks ni idiomas soportados en la información proporcionada; esta ficha se limita a lo que la model card del autor y los metadatos de Hugging Face permiten afirmar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal Hy4-flash de Tencent) |
| Parametros totales | 219.405.515.525 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits (preset oQ6e de oMLX, precisión mixta calibrada por capa) |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (Tencent Hy License) |
| Formato de pesos | safetensors en formato MLX |
| Tamano del repositorio | 184,6 GB |
| Libreria | mlx |
| Pipeline | image-text-to-text |
| Modelo base | tencent/Hy4-flash (revision 1e3e4005da28b6ef7f53c1298b09c8e00bfc659e) |
| Herramienta de conversion | oMLX 0.8.4 |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base Hy4-flash en la documentación proporcionada. El pipeline declarado es image-text-to-text, lo que confirma que se trata de un modelo multimodal capaz de procesar imágenes y texto. El autor indica que la conversión se realizó a partir del checkpoint BF16 oficial de Tencent, manteniendo la visión habilitada durante la cuantización.

El proceso de conversión consistió en transformar los shards de pesos a safetensors MLX y actualizar la configuración del modelo con los ajustes de cuantización por capa de oMLX. El preset oQ6e es una cuantización de 6 bits de precisión mixta calibrada, en la que distintos tensores pueden retener precisiones diferentes; la calibración se realizó con los datos internos de oMLX, transmitidos capa a capa desde BF16. No se detallan datos de entrenamiento, número de tokens, composición del dataset ni técnicas de alineación como RLHF o DPO.

## Capacidades

- Generación multimodal image-text-to-text: procesa entradas de imagen y texto de forma conjunta.
- Conversación multi-turno: la etiqueta conversational del repositorio indica soporte de diálogo.
- Capacidades de visión preservadas: el autor confirma que la cuantización se hizo con visión habilitada.
- Generación de texto y razonamiento: presumible por el tipo de modelo, aunque no se detalla en la información disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Análisis de documentos con imágenes: el modelo puede recibir capturas o escaneos junto con preguntas en texto para extraer información, aprovechando su pipeline image-text-to-text.
- Asistencia visual conversacional en local: al ejecutarse en MLX sobre Apple Silicon, permite desplegar un asistente multimodal en un Mac Studio sin depender de servicios en la nube.
- Prototipado de aplicaciones multimodales en macOS: desarrolladores que trabajan con el stack MLX pueden integrar el modelo en aplicaciones nativas de Apple sin conversiones adicionales.
- Evaluación de modelos de gran tamaño en hardware de consumo profesional: sirve para medir el comportamiento de un modelo de 219.400 millones de parámetros cuantizado a 6 bits en un M2 Ultra.
- Descripción y etiquetado de imágenes por lotes: el modelo puede generar descripciones textuales de imágenes para tareas de catalogación, con la ventaja de ejecutarse en hardware local.
- Investigación sobre cuantización: el repositorio documenta el preset oQ6e y permite comparar el rendimiento de la versión de 6 bits frente al BF16 original en tareas multimodales.
- Experimentación con privacidad de datos: al ejecutarse en local, los datos de imagen y texto no salen del equipo, lo que resulta adecuado para entornos con requisitos de confidencialidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 184,6 GB, por lo que se necesita espacio en disco equivalente o superior para descargarlo y cargarlo.
- La conversión se realizó y se validó en un Mac Studio con chip M2 Ultra; se requiere memoria unificada suficiente para alojar los pesos de 6 bits, en el entorno de los 180 GB o más.
- No cabe en GPUs de consumo convencionales (RTX 4090, 24 GB) ni en la mayoría de configuraciones de una sola GPU de 80 GB sin técnicas adicionales de offload.
- Despliegue previsto mediante la librería MLX y el ecosistema oMLX; no se documentan opciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mrtoots/Hy4-flash-mlx-6Bit-oQ6e | 219.405.515.525 | no disponible | MLX safetensors 6 bits | Tencent Hy License | Hugging Face |
| tencent/Hy4-flash (BF16) | 219.405.515.525 | no disponible | safetensors BF16 | Tencent Hy License | Hugging Face |
| Otros modelos multimodales de tamano comparable | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre alternativas comparables en la documentación proporcionada.

## Limitaciones y advertencias

- La cuantización a 6 bits con precisión mixta puede introducir degradación en la calidad de las respuestas frente al modelo BF16 original; no se han publicado evaluaciones comparativas.
- El modelo base es de gran tamaño (219.400 millones de parámetros) y su ejecución requiere hardware con memoria unificada muy elevada, lo que limita su uso a equipos de gama alta.
- La licencia Tencent Hy License es de tipo "other"; es imprescindible revisar sus términos antes de cualquier uso comercial.
- No se dispone de información sobre sesgos, riesgo de alucinación ni limitaciones idiomáticas del modelo base.
- Esta es una conversión comunitaria no oficial; el autor no es Tencent y no se ofrece garantía de soporte ni mantenimiento.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de validación por parte de la comunidad.
- No se documentan requisitos de contexto, idiomas ni comportamientos específicos en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mrtoots/Hy4-flash-mlx-6Bit-oQ6e
- Modelo base en Hugging Face: https://huggingface.co/tencent/Hy4-flash
- Revisión fijada del modelo base: https://huggingface.co/tencent/Hy4-flash/tree/1e3e4005da28b6ef7f53c1298b09c8e00bfc659e
- Licencia: https://huggingface.co/tencent/Hy4-flash/blob/1e3e4005da28b6ef7f53c1298b09c8e00bfc659e/LICENSE
- Proyecto oMLX: https://github.com/jundot/omlx
- Guía de cuantización oMLX 0.8.4: https://github.com/jundot/omlx/blob/v0.8.4/docs/oQ_Quantization.md
- Perfil del autor: https://huggingface.co/mrtoots
- Organización Tencent en Hugging Face: https://huggingface.co/tencent
