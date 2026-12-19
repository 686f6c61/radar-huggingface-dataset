# lokeshe09/gemma-4-E4B-it-SFT-ocr-formatting-eval-INT8

## Resumen

`lokeshe09/gemma-4-E4B-it-SFT-ocr-formatting-eval-INT8` es una version cuantizada a INT8 de un ajuste fino supervisado (SFT) sobre Gemma 4 E4B it, orientado a tareas de evaluacion de examenes: OCR de paginas manuscritas, formateo de texto OCR a JSON estructurado y correccion automatica con puntuacion. El modelo lo publica el usuario `lokeshe09` y se distribuye con licencia Apache 2.0, aunque la propia model card advierte de que se entreno con datos privados de examenes de estudiantes y pide no hacerlo publico.

La cuantizacion se ha realizado con `llmcompressor` en formato compressed-tensors de 8 bits, manteniendo en bf16 el encoder de vision, los embeddings, los embeddings por capa, las normalizaciones y el `lm_head`. El encoder de audio se ha eliminado, por lo que el modelo es exclusivamente texto-imagen. Los metadatos del Hub indican 7.632.344.106 parametros en el checkpoint base y un tamano de repositorio de 11,4 GB.

Es relevante como ejemplo de pipeline completo de cuantizacion de un modelo multimodal pequeno para despliegue en produccion con requisitos de memoria reducidos, aplicado a un caso de uso muy concreto (correccion de examenes) con prompts y limites de generacion predefinidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Gemma 4), con encoder de vision; encoder de audio eliminado |
| Parametros totales | 7.632.344.106 (metadatos del Hub para el modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (llmcompressor / compressed-tensors); vision encoder, embeddings, per-layer embeddings, norms y lm_head en bf16 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `lokeshe09/gemma-4-E4B-it-SFT-ocr-formatting-eval`, un ajuste fino supervisado de Gemma 4 E4B it, y se ha cuantizado a INT8 con `llmcompressor` en el formato compressed-tensors. La cuantizacion afecta a los bloques lineales del transformer, mientras que se preservan en bf16 el encoder de vision, los embeddings de entrada, los embeddings por capa, las capas de normalizacion y la cabeza de salida (`lm_head`), una practica habitual para limitar la degradacion de calidad en modelos multimodales. El encoder de audio se ha retirado por completo, de modo que el modelo solo procesa texto e imagen.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card indica que el ajuste se realizo sobre datos privados de examenes de estudiantes y que el modelo esta pensado para tres tareas concretas: OCR de imagenes de paginas manuscritas (salida `{"content": ...}`), formateo del texto OCR a una lista JSON por numero de pregunta y correccion con una nota JSON que incluye `total_score`. Se recomienda decodificacion greedy, `repetition_penalty=1.0` y los stop tokens de `generation_config.json`, con limites de tokens nuevos de 1500 para OCR, 6144 para formateo y 768 para correccion.

## Capacidades

- Generacion de texto e inferencia multimodal imagen-texto (pipeline `image-text-to-text`).
- OCR de paginas manuscritas con salida JSON estructurada (`{"content": ...}`).
- Formateo de texto OCR a lista JSON organizada por numero de pregunta.
- Correccion automatica con generacion de nota JSON que incluye `total_score`.
- Conversacional, con plantilla de chat compatible con `transformers`.
- Soporte de prompts especificos para cada tarea; para la tarea de correccion se debe construir el prompt con `eval_prompt.py` (`build_messages`).
- Capacidad multilingue limitada al ingles (`language: en`).
- Sin soporte de audio (encoder eliminado).
- No se documenta soporte de tool calling ni de razonamiento multi-paso.

## Casos de uso

- Digitalizacion de examenes manuscritos: el modelo recibe la imagen de una pagina de examen y devuelve un JSON con el contenido extraido, lo que permite alimentar un pipeline posterior de correccion sin transcripcion manual.
- Correccion automatica de examenes: con el prompt generado por `eval_prompt.py`, el modelo produce una nota JSON con `total_score`, util para flujos de evaluacion masiva donde se requiere consistencia y trazabilidad.
- Normalizacion de texto OCR a estructura por preguntas: tras un OCR previo, el modelo reorganiza el texto en una lista JSON indexada por numero de pregunta, facilitando el almacenamiento en base de datos y la comparacion con plantillas de respuesta.
- Asistencia a docentes en evaluacion formativa: integrado en una herramienta interna que sube fotos de examenes y devuelve correcciones preliminares que el profesor revisa, aprovechando el limite de 768 tokens nuevos para respuestas de correccion concisas.
- Pipeline de evaluacion de calidad de OCR: el modelo puede usarse como referencia para comparar la salida de distintos motores de OCR sobre el mismo conjunto de examenes manuscritos.
- Prototipado de sistemas de calificacion en entornos con GPU limitada: al estar cuantizado a INT8 y sin encoder de audio, reduce el consumo de memoria frente al modelo de 16 bits, lo que facilita desplegarlo en una unica GPU consumer o en un servidor modesto.
- Generacion de datasets etiquetados: las salidas JSON de OCR y formateo pueden servir para construir corpus estructurados de examenes anonimizados en investigacion educativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 11,4 GB, por lo que se necesita al menos ese espacio en disco; en VRAM, con pesos INT8 y componentes en bf16 (vision encoder, embeddings, norms, lm_head), se estima un rango aproximado de 9-12 GB para cargar el modelo completo en GPU, dependiendo de la longitud de contexto y del tamano de las imagenes de entrada.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para inferencia comoda; GPUs de 16 GB pueden ser suficientes con longitud de contexto reducida.
- Cabe en GPU consumer: si, en RTX 4090, RTX 4080 (16 GB) y potencialmente en RTX 3090 (24 GB); en GPUs de 12 GB puede requerir descarga parcial a CPU.
- Opciones de despliegue: `transformers` (libreria indicada en la model card), servidores compatibles con `endpoints_compatible`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `lokeshe09/gemma-4-E4B-it-SFT-ocr-formatting-eval-INT8` | 7,63 B (metadatos Hub) | no disponible | imagen-texto (sin audio) | apache-2.0 | Hugging Face, 0 descargas |
| `lokeshe09/gemma-4-E4B-it-SFT-ocr-formatting-eval` | 7,63 B (metadatos Hub) | no disponible | imagen-texto | apache-2.0 | Hugging Face (modelo base, 16 bits) |
| Gemma 4 E4B it (modelo original de la familia) | no disponible en la informacion | no disponible | multimodal | no disponible en la informacion | no disponible en la informacion |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La model card advierte de que el modelo se entreno con datos privados de examenes de estudiantes y solicita explicitamente que no se haga publico; esto plantea un conflicto con la licencia Apache 2.0 publicada y con la propia existencia del repositorio publico en el Hub.
- El modelo solo soporta ingles (`language: en`), por lo que no es adecuado para examenes en castellano u otros idiomas sin un ajuste adicional.
- El encoder de audio se ha eliminado: no procesa audio.
- Riesgo de alucinacion en OCR y en la generacion de notas JSON; se recomienda validar la estructura de salida y revisar manualmente las correcciones.
- Los limites de tokens nuevos (1500 para OCR, 6144 para formateo, 768 para correccion) restringen la longitud de las salidas; examenes largos pueden truncarse.
- La cuantizacion INT8 puede degradar ligeramente la precision respecto al modelo de 16 bits, especialmente en tareas sensibles a la exactitud numerica como la correccion.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de calidad.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere que no ha sido validado por la comunidad.
- No se documenta soporte de tool calling ni de agentes, lo que limita su integracion en flujos automatizados complejos.
- La licencia Apache 2.0 permite uso comercial, pero la advertencia del autor sobre datos privados de estudiantes debe tenerse en cuenta antes de cualquier despliegue en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lokeshe09/gemma-4-E4B-it-SFT-ocr-formatting-eval-INT8
- Modelo base (16 bits): https://huggingface.co/lokeshe09/gemma-4-E4B-it-SFT-ocr-formatting-eval
- Script de prompt para correccion (`eval_prompt.py`): referenciado en la model card del modelo base, no se proporciona URL directa en la informacion disponible.
