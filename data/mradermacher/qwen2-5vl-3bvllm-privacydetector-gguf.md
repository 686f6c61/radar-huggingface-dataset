# mradermacher/qwen2.5VL-3bvllm-privacydetector-GGUF

## Resumen

`mradermacher/qwen2.5VL-3bvllm-privacydetector-GGUF` es una coleccion de cuantizaciones GGUF estaticas del modelo `cborg/qwen2.5VL-3bvllm-privacydetector`, un modelo multimodal derivado de Qwen2.5-VL de 3.000 millones de parametros especializado en deteccion de privacidad. El modelo base ha sido ajustado por cborg a partir de Qwen2.5-VL-3B, mientras que las versiones GGUF han sido generadas por mradermacher para facilitar su despliegue en entornos con recursos limitados mediante llama.cpp y herramientas compatibles.

La relevancia de estos pesos GGUF radica en que permiten ejecutar un detector multimodal de privacidad en GPU de consumo (a partir de unos 2 GB de VRAM con cuantizacion Q4_K_M) sin necesidad de infraestructura de datacenter. Esto resulta especialmente util para pipelines de redaccion de informacion sensible en imagenes y texto dentro de flujos de trabajo locales.

El repositorio incluye once variantes de cuantizacion que van desde Q2_K (1,4 GB) hasta f16 (6,3 GB), todas bajo licencia Apache 2.0. El modelo esta etiquetado como conversacional, de generacion de texto e integrable con text-generation-inference y transformers. La fecha de creacion del repositorio es el 12 de abril de 2025 y su ultima actualizacion data del 29 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basada en Qwen2.5-VL (vision + lenguaje) |
| Parametros totales | 3.085.938.688 (aprox. 3,09 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de origen con safetensors) |

## Arquitectura y entrenamiento

El modelo base es un ajuste fino de Qwen2.5-VL-3B, un transformer multimodal que combina un codificador de vision con un decodificador de lenguaje, disenado para procesar imagenes y texto conjuntamente. El ajuste realizado por cborg se orienta a la deteccion de informacion sensible o privada (PII en texto e imagenes), pero no se dispone de datos publicos sobre el dataset de entrenamiento, el numero de tokens utilizados, la metodologia de RLHF/DPO ni innovaciones tecnicas especificas del ajuste.

Las cuantizaciones de mradermacher corresponden a conversiones estaticas desde los pesos Hugging Face del modelo original (`convert_type: hf`, `quantize_version: 2`, `output_tensor_quantised: 1`). No se han publicado variantes ponderadas ni imatrix para este modelo en el momento de redactar esta ficha.

## Capacidades

- Generacion de texto y procesamiento multimodal (imagen + texto), heredadas de Qwen2.5-VL.
- Deteccion y clasificacion de informacion potencialmente privada o sensible, segun el ajuste fino del modelo base.
- Formato conversacional (etiqueta `conversational`).
- Compatible con text-generation-inference y transformers.
- Soporte de function calling / tool calling: no disponible en la informacion proporcionada.
- Modo de razonamiento extendido o thinking mode: no disponible.
- Soporte multilingue adicional al ingles: no disponible.

## Casos de uso

- Redaccion automatizada de PII en imagenes: el modelo puede analizar capturas de pantalla o documentos escaneados para localizar y marcar informacion sensible antes de publicarla, aprovechando su capacidad multimodal Qwen2.5-VL.
- Auditoria de datasets: ejecucion local en GPU de consumo para detectar datos personales en corpus de entrenamiento, usando las cuantizaciones Q4_K_M (2,0 GB) en equipos modestos.
- Filtrado en tiempo real de contenido generado por usuarios: integracion en backends de moderacion donde se procesan imagenes y texto para evitar la exposicion de datos privados.
- Cumplimiento normativo (GDPR): apoyo en revisiones internas de ficheros y registros para identificar identificadores personales antes del archivado.
- Preprocesado en pipelines de OCR: deteccion previa de zonas sensibles en documentos antes de pasar por OCR o sistemas de extraccion.
- Prototipado en estaciones de trabajo sin GPU dedicada o con GPU de 4-8 GB, gracias a las variantes Q3_K_S (1,6 GB) o Q4_K_S (1,9 GB) ejecutables con llama.cpp.
- Evaluacion comparativa de detectores en entornos de investigacion, sirviendo como linea base cuantizada reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre aproximadamente 1,6 GB y 3,6 GB segun la cuantizacion (Q2_K ~1,4 GB, Q4_K_M ~2,0 GB, f16 ~6,3 GB), anadiendo el overhead del runtime y del codificador de vision.
- GPU recomendadas: RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4090 (24 GB) para ejecucion holgada; GPUs profesionales como A100 o H100 no son necesarias para un modelo de 3 B.
- Cabe en GPU de consumo ampliamente: cualquier GPU con 8 GB o mas ejecuta las cuantizaciones Q4_K_M y superiores sin problemas; GPUs de 4-6 GB pueden usar Q2_K o Q3_K.
- Opciones de despliegue: llama.cpp, Ollama, text-generation-inference (TGI), transformers; las etiquetas del repositorio incluyen `endpoints_compatible` y `unsloth`.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.
- Espacio en disco: el repositorio completo ocupa 27,9 GB, aunque cada fichero GGUF individual pesa entre 1,4 GB y 6,3 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen2.5VL-3bvllm-privacydetector-GGUF (este) | ~3,09 B | No disponible | No disponibles | Apache 2.0 | Hugging Face (GGUF) |
| Qwen2.5-VL-3B-Instruct | ~3 B | No disponible en esta ficha | No disponibles | Apache 2.0 | Hugging Face |
| Qwen2.5-VL-7B-Instruct | ~7 B | No disponible en esta ficha | No disponibles | Apache 2.0 | Hugging Face |
| cborg/qwen2.5VL-3bvllm-privacydetector (original safetensors) | ~3,09 B | No disponible | No disponibles | Apache 2.0 | Hugging Face |

Comparativa orientativa basada en datos publicos de los repositorios: la variante GGUF mantiene el mismo tamano de parametros que el modelo original, pero ofrece formatos cuantizados que reducen el consumo de VRAM a costa de una posible perdida de precision. Los modelos Qwen2.5-VL de referencia no incorporan el ajuste especifico de deteccion de privacidad.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada; al estar ajustado sobre Qwen2.5-VL, heredara los sesgos del modelo base.
- Riesgo de alucinacion: presente como en cualquier modelo generativo; en tareas de deteccion de privacidad, las falsas negativas y los falsos positivos son un riesgo critico.
- Limitacion de idioma: la model card indica unicamente ingles; no hay garantia de buen rendimiento en castellano u otros idiomas.
- Cuantizacion: las variantes de baja precision (Q2_K, Q3_K_S) pueden degradar la calidad de la deteccion; se recomienda Q4_K_M o superior para uso en produccion.
- No hay imatrix ni variantes ponderadas publicadas para este modelo, lo que puede reducir la calidad relativa de las cuantizaciones bajas.
- Licencia Apache 2.0 permite uso comercial, pero debe verificarse el cumplimiento de las condiciones de atribucion.
- No se dispone de longitud de contexto documentada ni de resultados de evaluacion: conviene validar el modelo con datos propios antes de integrarlo en un flujo productivo.
- El repositorio ocupa 27,9 GB por acumulacion de cuantizaciones; es necesario descargar solo el fichero GGUF deseado.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/mradermacher/qwen2.5VL-3bvllm-privacydetector-GGUF
- Modelo base: https://huggingface.co/cborg/qwen2.5VL-3bvllm-privacydetector
- Pagina de descargas de mradermacher para este modelo: https://hf.tst.eu/model#qwen2.5VL-3bvllm-privacydetector-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Referencia de uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Nota sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Grafica de comparacion de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Perfil de agradecimiento (nicoboss): https://huggingface.co/nicoboss
- Web de nethype GmbH: https://www.nethype.de/
