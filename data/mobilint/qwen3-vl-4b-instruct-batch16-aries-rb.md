# mobilint/Qwen3-VL-4B-Instruct-Batch16-aries-rb

## Resumen

Qwen3-VL-4B-Instruct-Batch16-aries-rb es una compilacion del modelo multimodal Qwen3-VL-4B-Instruct de Alibaba Qwen, adaptada por Mobilint para su acelerador NPU propio. No se trata de un modelo entrenado desde cero, sino de una version cuantizada y empaquetada para el stack de inferencia de Mobilint, identificada con el sufijo "aries-rb" (probablemente el nombre en clave del hardware) y "batch16" (optimizacion para lotes de 16 muestras). El modelo base resuelve tareas de imagen-a-texto: descripcion de imagenes, respuesta a preguntas visuales, OCR y razonamiento multimodal.

La relevancia de esta ficha es acotada: el repositorio no documenta el proceso de cuantizacion, los formatos de pesos internos ni los benchmarks. La model card se limita a indicar que el modelo esta compilado y optimizado para hardware NPU de Mobilint y que debe usarse dentro de ese entorno. Para cualquier otro hardware, el modelo de referencia es el original Qwen/Qwen3-VL-4B-Instruct.

El numero de parametros reportado por safetensors (391.315.456) no coincide con el nombre "4B" del modelo base, lo que sugiere que el checkpoint contiene solo un subconjunto de tensores o pesos en formato propietario parcialmente compatible. Esta discrepancia debe tenerse en cuenta antes de cualquier despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje), compilado para NPU Mobilint; detalles no disponibles |
| Parametros totales | 391.315.456 segun safetensors (el modelo base se denomina 4B; discrepancia no explicada) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el tag indica "quantized" respecto al base) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors con custom_code; libreria mobilint |

## Arquitectura y entrenamiento

El modelo base Qwen3-VL-4B-Instruct es un transformer multimodal que combina un codificador visual con un modelo de lenguaje para tareas de imagen-a-texto. Mobilint ha tomado ese checkpoint y lo ha compilado para su NPU, con una configuracion orientada a lotes de 16 (batch16). El repositorio requiere `custom_code` y la libreria `mobilint`, lo que implica que la carga no es posible con transformers estandar ni con llama.cpp.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, el proceso de alineacion (RLHF/DPO) ni las innovaciones tecnicas del modelo base en la informacion proporcionada. Tampoco se documenta el metodo de cuantizacion aplicado ni el esquema de precision resultante.

## Capacidades

- Generacion de texto a partir de imagenes (image-text-to-text) y conversacion multimodal.
- Respuesta a preguntas visuales (VQA) y descripcion de contenido de imagenes.
- Capacidades heredadas del base Qwen3-VL-4B-Instruct: razonamiento visual, OCR y comprension de documentos, aunque no verificadas en esta compilacion.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas a ingles segun el tag de idioma del repositorio.
- Modo thinking, vision o audio adicional: no disponible.

## Casos de uso

- Despliegue en appliances con NPU Mobilint: el modelo esta pensado para ejecutarse en el stack de aceleracion de Mobilint; su uso principal es la inferencia por lotes de 16 en ese hardware.
- Procesamiento por lotes de imagenes en servidor: la configuracion batch16 sugiere escenarios de clasificacion o descripcion masiva de imagenes donde el throughput importa mas que la latencia individual.
- Moderacion de contenido visual: analisis de imagenes subidas por usuarios para detectar contenido no permitido, siempre que el modelo se ejecute en el hardware objetivo.
- Extraccion de texto de documentos escaneados (OCR): el base Qwen3-VL soporta OCR; en esta compilacion habria que validar la calidad tras la cuantizacion.
- Asistentes de accesibilidad: descripcion de imagenes para usuarios con discapacidad visual en entornos con hardware Mobilint.
- Prototipado de pipelines multimodales en entornos edge: evaluacion del stack Mobilint con un modelo pequeno antes de escalar a variantes mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU de Mobilint (familia "aries-rb"), no GPU convencional.
- VRAM estimada: no aplicable; el modelo se ejecuta en el acelerador NPU, no en memoria de GPU.
- GPU recomendadas: no disponible; no se documenta compatibilidad con CUDA.
- Compatibilidad con GPU de consumo: no disponible; el repositorio requiere la libreria `mobilint` y `custom_code`.
- Opciones de despliegue: exclusivamente el stack de inferencia de Mobilint; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la configuracion batch16 sugiere optimizacion para throughput en lotes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mobilint/Qwen3-VL-4B-Instruct-Batch16-aries-rb | 391M segun safetensors (base 4B) | no disponible | apache-2.0 | Solo stack Mobilint NPU |
| Qwen/Qwen3-VL-4B-Instruct | 4B (nominal) | no disponible en esta ficha | apache-2.0 | Hugging Face, transformers |
| Otros modelos VL de ~4B (p. ej. variantes Qwen2.5-VL) | ~3-4B | variable | variable | Hugging Face, multiples runtimes |

La comparativa se limita al modelo base y a alternativas de la misma familia; no se dispone de datos de rendimiento para comparar numericamente.

## Limitaciones y advertencias

- Dependencia total del hardware y la libreria de Mobilint: no es portable a GPU estandar ni a runtimes convencionales.
- Discrepancia entre el numero de parametros reportado (391M) y el nombre del base (4B); verificar el contenido real del checkpoint antes de usarlo.
- Solo idioma ingles declarado; el rendimiento en castellano no esta garantizado.
- Sin benchmarks publicados: no hay evidencia de la perdida de calidad introducida por la cuantizacion.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no mitigado ni documentado en esta compilacion.
- Sesgos del modelo base no evaluados en esta version.
- Licencia apache-2.0 permite uso comercial, pero la practica depende de la disponibilidad del hardware Mobilint.
- Repositorio con 39 descargas y 0 likes: ecosistema muy limitado, soporte comunitario practicamente inexistente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mobilint/Qwen3-VL-4B-Instruct-Batch16-aries-rb
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Sitio de Mobilint: https://mobilint.com
