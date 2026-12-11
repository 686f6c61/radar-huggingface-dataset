# mradermacher/cloudmini-3.0-base-GGUF

## Resumen

cloudmini-3.0-base-GGUF es la version cuantizada en formato GGUF del modelo waddie/cloudmini-3.0-base, publicada por mradermacher. Se trata de un modelo de lenguaje de aproximadamente 7.463 millones de parametros (7,46B) derivado de la familia Gemma, segun se desprende del enlace a la licencia de Gemma 4 incluido en la model card. La publicacion ofrece una bateria completa de cuantizaciones estaticas K-quant, desde Q2_K hasta f16, ademas de dos variantes mmproj para capacidades multimodales.

El modelo base ha sido sometido a un proceso de "abliteration" o decensurado (etiquetado como heretic, uncensored, decensored y abliterated), empleando los datasets mlabonne/harmful_behaviors y mlabonne/harmless_alpaca para eliminar los mecanismos de rechazo del modelo original. Esto lo hace relevante para investigadores interesados en estudiar el comportamiento de modelos sin alineamiento de seguridad y en tecnicas de modificacion de pesos.

La relevancia practica de esta ficha radica en que el repositorio GGUF permite desplegar el modelo en hardware de consumo mediante llama.cpp u Ollama, con cuantizaciones que van desde 4,5 GB (Q2_K) hasta 15 GB (f16). No obstante, la ausencia de datos de benchmarks, de informacion sobre la longitud de contexto y de documentacion tecnica detallada en la model card limita la evaluacion rigurosa de su rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Gemma, segun license_link); detalles no disponibles |
| Parametros totales | 7.463.013.674 (7,46B) |
| Parametros activos | no disponible (no es MoE segun los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; mmproj-f16 y mmproj-Q8_0 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 (con license_link a Gemma 4 license) |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base waddie/cloudmini-3.0-base mas alla de que es un transformer de 7,46B parametros. El enlace de licencia apunta a la licencia de Gemma 4, lo que sugiere que el modelo base deriva de la familia Gemma de Google, aunque no se confirma explicitamente en la model card. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset original ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica documentada es el proceso de abliteration o decensurado, que modifica los pesos del modelo para eliminar las respuestas de rechazo. Para ello se emplearon los datasets mlabonne/harmful_behaviors y mlabonne/harmless_alpaca, un enfoque habitual en la comunidad para estudiar direcciones de activacion asociadas al alineamiento de seguridad. La model card indica que el proceso es "reproducible". La cuantizacion se realizo con quantize_version 2 y output_tensor_quantised 1, con convert_type hf, y no se generaron cuantizaciones ponderadas/imatrix en el momento de la publicacion.

## Capacidades

- Generacion de texto conversacional en ingles, segun el tag conversational.
- Capacidades multimodales: el repositorio incluye ficheros mmproj (f16 y Q8_0) que permiten el procesamiento de imagenes en llama.cpp, aunque no se detalla el alcance exacto.
- Modelo sin censura (uncensored/abliterated): responde a peticiones que el modelo original rechazaria.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte explicito de agentes o razonamiento multi-paso.
- Soporte multilingue limitado al ingles (language: en).
- No se documenta modo thinking ni capacidades de audio.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar como la abliteration afecta a las direcciones de activacion y a la tasa de rechazo, comparando respuestas con el modelo base original.
- Despliegue local en hardware de consumo: con la cuantizacion Q4_K_M (5,4 GB) se puede ejecutar en GPUs con 8 GB de VRAM mediante llama.cpp u Ollama, lo que facilita prototipado sin infraestructura cloud.
- Generacion de texto creativo sin filtros: util para escritura de ficcion que requiera tematicas sensibles, donde el modelo original aplicaria rechazos.
- Analisis de sesgos y contenido nocivo: investigadores pueden generar respuestas a prompts del dataset harmful_behaviors para auditar el comportamiento del modelo decensurado.
- Experimentos de cuantizacion: el repositorio ofrece 11 variantes de cuantizacion, lo que permite medir el impacto de la cuantizacion en la perplejidad y la calidad de las respuestas.
- Procesamiento de imagenes en local: los ficheros mmproj permiten integrar el modelo en pipelines multimodales con llama.cpp para tareas de descripcion de imagenes, aunque el alcance no esta documentado.
- Base para fine-tuning adicional: al ser un modelo base (no instruct), sirve como punto de partida para entrenamiento supervisado en dominios especificos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,5 GB (Q2_K), 5,4 GB (Q4_K_M), 6,3 GB (Q6_K), 8,1 GB (Q8_0) y 15 GB (f16), segun los tamanos de fichero del repositorio.
- GPU recomendadas: RTX 3060 12 GB o RTX 4060 Ti 16 GB para cuantizaciones Q4-Q8; RTX 4090 24 GB para f16; A100 o H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: si, desde Q2_K hasta Q8_0 en GPUs con 8-12 GB de VRAM; f16 requiere 16 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el tag endpoints_compatible sugiere compatibilidad con endpoints de Hugging Face.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| cloudmini-3.0-base-GGUF | 7,46B | no disponible | apache-2.0 | GGUF | Decensurado, multimodal (mmproj) |
| Mistral-7B-Instruct-v0.3 | 7,25B | 32K | apache-2.0 | safetensors, GGUF | Alineado, ampliamente soportado |
| Llama-3.1-8B-Instruct | 8,03B | 128K | Llama 3.1 license | safetensors, GGUF | Alineado, contexto largo |
| Gemma-2-9B | 9,24B | 8K | Gemma license | safetensors, GGUF | Base de la familia, alineado |

La comparativa se limita a parametros y licencia porque no hay datos de rendimiento del modelo evaluado. La principal diferencia es su condicion de decensurado, que lo aleja de los modelos alineados de la tabla.

## Limitaciones y advertencias

- Modelo decensurado: la abliteration elimina los mecanismos de rechazo, por lo que puede generar contenido nocivo, ofensivo o ilegal sin filtros.
- Riesgo elevado de alucinacion: al ser un modelo base (no instruct) y sin datos de evaluacion, la fiabilidad factual no esta garantizada.
- Idiomas: solo se declara soporte de ingles; el rendimiento en castellano no esta documentado y probablemente sea deficiente.
- Longitud de contexto desconocida: no se puede garantizar el manejo de conversaciones largas o documentos extensos.
- Licencia: aunque el repositorio declara apache-2.0, el license_link apunta a la licencia de Gemma 4, lo que puede imponer restricciones adicionales de uso comercial. Conviene verificar los terminos reales antes de un despliegue en produccion.
- Sin benchmarks: no hay evidencia publicada de calidad, por lo que no se recomienda su uso en produccion sin evaluacion previa.
- Cuantizaciones Q2_K y Q3_K_M degradan la calidad de forma notable segun las notas del autor.
- Sin cuantizaciones ponderadas/imatrix: el autor indica que pueden no estar disponibles.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/cloudmini-3.0-base-GGUF
- Modelo base: https://huggingface.co/waddie/cloudmini-3.0-base
- Pagina de descargas del autor: https://hf.tst.eu/model#cloudmini-3.0-base-GGUF
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Dataset harmful_behaviors: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset harmless_alpaca: https://huggingface.co/datasets/mlabonne/harmless_alpaca
