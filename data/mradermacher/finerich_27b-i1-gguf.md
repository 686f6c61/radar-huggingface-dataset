# mradermacher/finerich_27B-i1-GGUF

## Resumen

`mradermacher/finerich_27B-i1-GGUF` es una coleccion de cuantizaciones GGUF del modelo `inclusionAI/finerich_27B`, un modelo multimodal de 26.895.998.464 parametros (aproximadamente 27B) orientado a comprension de documentos, reconocimiento optico de caracteres (OCR), grounding visual y respuesta a preguntas sobre imagenes. El modelo base lo desarrolla inclusionAI y esta entrenado con GRPO (Group Relative Policy Optimization), una tecnica de aprendizaje por refuerzo, segun las etiquetas de la model card.

La relevancia de esta publicacion es practica: mradermacher genera cuantizaciones con imatrix (importancia matricial) para reducir el peso del modelo a formatos ejecutables en hardware de consumo mediante llama.cpp y derivados, manteniendo el pipeline de visual-question-answering. El repositorio ocupa 23,9 GB e incluye un fichero imatrix de 0,1 GB y cuantizaciones como i1-Q2_K de 11,2 GB, ademas de una lista de tipos de cuantizacion previstos (IQ1, IQ2, IQ3, IQ4, Q2 a Q6, Q4_0, Q4_1).

El modelo esta etiquetado unicamente en ingles (`en`), con licencia no disponible en la informacion proporcionada, y su fecha de creacion en el Hub es 2026-12-23.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal de comprension visual; arquitectura interna no detallada en la informacion) |
| Parametros totales | 26.895.998.464 (~27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-Q2_K (11,2 GB publicado); previstos: IQ1_M, IQ1_S, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_XS, IQ4_NL (small-IQ4_NL), Q2_K, Q2_K_S, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones imatrix); el modelo base en safetensors/transformers |
| Tamano del repositorio | 23,9 GB |
| Fichero imatrix | 0,1 GB (para crear cuantizaciones propias) |
| Pipeline | visual-question-answering |
| Libreria | transformers |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna del modelo base en la informacion proporcionada: no se especifica si es un transformer denso, MoE o hibrido, ni el numero de capas, dimensiones de atencion o mecanismo de integracion visual. Lo que si consta es que se trata de un modelo multimodal de ~27B parametros orientado a tareas de vision-lenguaje (document understanding, OCR, visual grounding y VQA).

En cuanto al entrenamiento, la etiqueta `grpo` indica el uso de Group Relative Policy Optimization, una variante de RLHF/RL que optimiza respuestas comparando grupos de muestras generadas. No se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases adicionales de SFT o DPO. El repositorio de cuantizacion emplea cuantizacion ponderada con imatrix (importancia matricial) y `output_tensor_quantised`, lo que mejora la fidelidad de las cuantizaciones de baja precision respecto a cuantizaciones estaticas.

## Capacidades

- Comprension de documentos: extraccion e interpretacion de contenido en imagenes de documentos.
- Reconocimiento optico de caracteres (OCR): transcripcion de texto presente en imagenes.
- Visual grounding: localizacion de elementos visuales referenciados en texto.
- Visual question answering (VQA): respuesta a preguntas sobre imagenes, pipeline declarado del modelo.
- Generacion conversacional: etiqueta `conversational` en el Hub.
- Capacidades multilingues: limitadas al ingles segun la etiqueta `language: en`.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Modo de razonamiento explicito (thinking): no disponible en la informacion.

## Casos de uso

- Digitalizacion de documentos escaneados: uso del pipeline VQA/OCR para extraer texto y campos estructurados de facturas, formularios y contratos, aprovechando que el modelo esta entrenado especificamente para document understanding.
- Automatizacion de atencion al cliente con imagenes adjuntas: el modelo puede responder preguntas sobre capturas o fotos enviadas por usuarios (por ejemplo, errores en pantalla o recibos) en un flujo conversacional.
- Extraccion de informacion de tablas e imagenes tecnicas: visual grounding permite localizar y referenciar regiones concretas de una imagen al responder consultas.
- Accesibilidad: generacion de descripciones y respuestas sobre imagenes para usuarios con discapacidad visual, integrado en aplicaciones de asistencia.
- Analisis de documentacion en pipelines de back-office: clasificacion y extraccion de datos de expedientes escaneados en entornos con GPU de consumo gracias a las cuantizaciones GGUF de 11,2 GB (i1-Q2_K).
- Prototipado local de asistentes visuales: despliegue en estaciones de trabajo con llama.cpp para pruebas de concepto sin depender de APIs externas, usando los ficheros GGUF imatrix.
- Verificacion de calidad documental: comprobacion de que un documento contiene los campos o sellos esperados mediante preguntas dirigidas sobre la imagen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: la cuantizacion i1-Q2_K ocupa 11,2 GB en disco; en ejecucion hay que sumar el overhead de contexto y del proyector multimodal (mmproj, ubicado en el repositorio estatico), por lo que se recomienda al menos 12-16 GB de VRAM para Q2_K.
- Cuantizaciones mayores (Q4_K_M, Q5_K_M, Q6_K) escalaran proporcionalmente hacia ~16-22 GB, no disponibles aun en el repositorio i1 en el momento de la consulta.
- GPU recomendadas: A100/H100 para el modelo base en precision completa; RTX 4090 (24 GB) para cuantizaciones Q4-Q6; RTX 3090/4080 (16-24 GB) para Q2-Q4.
- Cabe en GPU de consumo: si, con cuantizaciones bajas (i1-Q2_K de 11,2 GB) en tarjetas de 12-16 GB o superiores.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio) para GGUF; vLLM/TGI para el modelo base en transformers. El repositorio es `endpoints_compatible`.
- Latencia y throughput: no disponible en la informacion.
- Nota: los ficheros mmproj (proyector visual) no estan en este repositorio i1; se indica que estan en el repositorio estatico `mradermacher/finerich_27B-GGUF`.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia estructural, el modelo base `inclusionAI/finerich_27B` (27B, multimodal, GRPO) seria el punto de comparacion directo frente a esta version cuantizada, que mantiene parametros pero reduce precision y tamano en disco.

## Limitaciones y advertencias

- Idioma: solo ingles segun la etiqueta del Hub; el rendimiento en castellano no esta garantizado.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es imprescindible consultar la licencia del modelo base `inclusionAI/finerich_27B` antes de usarlo en produccion.
- Riesgo de alucinacion: como todo modelo generativo, puede inventar contenido en OCR o VQA, especialmente con imagenes de baja calidad o documentos densos.
- Cuantizacion agresiva: i1-Q2_K es una cuantizacion de muy baja precision (2 bits); la propia model card sugiere que IQ3_XXS es probablemente mejor. Para produccion se recomienda Q4 o superior.
- Ficheros mmproj ausentes en este repositorio: para usar la parte visual hay que descargarlos del repositorio estatico.
- Sin datos de contexto: se desconoce la longitud maxima de contexto, lo que limita la planificacion de casos con documentos largos.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento en la informacion disponible.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: cuantizacion recien publicada, sin validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/finerich_27B-i1-GGUF
- Modelo base: https://huggingface.co/inclusionAI/finerich_27B
- Repositorio de cuantizaciones estaticas (incluye mmproj): https://huggingface.co/mradermacher/finerich_27B-GGUF
- Pagina de resumen y descargas del autor: https://hf.tst.eu/model#finerich_27B-i1-GGUF
- Guia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos del autor: https://huggingface.co/mradermacher/model_requests
