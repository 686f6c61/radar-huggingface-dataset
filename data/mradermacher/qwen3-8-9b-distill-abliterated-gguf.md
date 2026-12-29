# mradermacher/Qwen3.8-9B-Distill-abliterated-GGUF

## Resumen

Qwen3.8-9B-Distill-abliterated-GGUF es la publicacion en cuantizacion GGUF de un modelo derivado de la familia Qwen3.8, concretamente de la variante destilada de 9B con "abliteration" (eliminacion de rechazos) realizada por el usuario orztrickster. El autor de la cuantizacion es mradermacher, conocido por publicar versiones GGUF de modelos populares para su uso en llama.cpp y herramientas compatibles. El modelo base tiene 9.197.093.888 parametros (aproximadamente 9,2 mil millones) y esta etiquetado con los identificadores qwen3_5, qwen3.8, abliterated, uncensored y refusal-removal.

La relevancia de esta ficha radica en dos aspectos: por un lado, ofrece una version cuantizada de un modelo de ~9B con licencia Apache 2.0, lo que facilita su despliegue en hardware de consumo; por otro, incorpora la tecnica de abliteration que modifica los pesos para reducir la tasa de rechazos del modelo, algo relevante para casos de uso que requieren respuestas sin filtros de seguridad del modelo original. La informacion disponible procede casi exclusivamente de la model card de la cuantizacion y de los metadatos del Hub; no se proporcionan detalles sobre datos de entrenamiento, contexto maximo ni benchmarks.

Esta ficha documenta la version GGUF publicada por mradermacher, que incluye cuantizaciones desde Q2_K hasta f16, ademas de archivos mmproj para capacidades multimodales (aunque la model card no detalla el soporte multimodal mas alla de los ficheros mmproj). El repo ocupa 85,6 GB en total y acumula 3.185 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.8; detalles de capas no disponibles) |
| Parametros totales | 9.197.093.888 (~9,2B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj en Q8_0 y f16 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizacion de pesos safetensors originales) |

## Arquitectura y entrenamiento

El modelo pertenece a la familia Qwen3.8, denominacion/tag qwen3_5 y qwen3.8, con una arquitectura basada en transformer de aproximadamente 9,2 mil millones de parametros. Es una destilacion (distill) de un modelo mayor de la misma familia, segun se desprende del nombre "Qwen3.8-9B-Distill". Sobre esta variante se aplico "abliteration", una tecnica de modificacion de pesos que suele emplear direcciones de activacion para reducir la tendencia del modelo a rechazar peticiones (refusal-removal). No se proporcionan detalles sobre el dataset de destilacion, el numero de tokens de entrenamiento, ni si hubo etapas de RLHF o DPO.

La model card de esta cuantizacion no describe innovaciones tecnicas del modelo base. Los detalles disponibles indican unicamente que el autor de la cuantizacion (mradermacher) genero cuantizaciones estaticas de tipo GGUF (quantize_version: 2, output_tensor_quantised: 1), con archivos mmproj para un componente multimodal, lo que sugiere que el modelo base podria tener capacidad de procesamiento de imagenes, aunque no se documenta explicitamente. El modelo base procede de orztrickster/Qwen3.8-9B-Distill-abliterated.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Conversaciones multi-turno (etiqueta conversational).
- Reduccion de rechazos mediante abliteration, orientada a respuestas sin las restricciones de seguridad del modelo original.
- Posible soporte multimodal dada la presencia de archivos mmproj (Q8_0 y f16), aunque no se documenta el tipo de modalidad soportada (vision no confirmada).
- Compatibilidad con endpoints (tag endpoints_compatible) para despliegue como servicio.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking o etiquetas think: no disponible.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el efecto de la abliteration comparando sus respuestas frente a las del modelo Qwen3.8 original, analizando que tipos de peticiones dejan de rechazarse y con que coste en calidad.
- Generacion de texto creativo sin restricciones editoriales: para proyectos de ficcion, guiones o roleplay donde se requiere que el modelo no aplique filtros de contenido; su tamano de ~9B permite ejecutarlo en GPU de consumo con cuantizaciones Q4_K_M.
- Asistentes conversacionales en ingles y chino: la etiqueta conversational y el soporte de ambos idiomas lo hacen adecuado para chatbots bilingues en entornos controlados, con despliegue via llama.cpp u Ollama.
- Evaluacion de cuantizaciones: la disponibilidad de 12 tipos de cuantizacion (de Q2_K a f16) permite medir el impacto de la compresion en tareas concretas de generacion, comparando perplejidad y calidad de salida.
- Inferencia local en portatiles o equipos con GPU de 6-8 GB: las cuantizaciones Q3_K_S (4,5 GB) y Q4_K_S (5,6 GB) permiten ejecutar el modelo en hardware modesto para pruebas de concepto y prototipado.
- Procesamiento de contenido sensible en entornos de investigacion: al no rechazar peticiones, puede emplearse en analisis de texto que el modelo original bloquearia, siempre con las salvaguardas legales y eticas correspondientes y bajo responsabilidad del operador.
- Experimentos de destilacion y fine-tuning: al estar en Apache 2.0, el modelo puede servir como base para experimentos de ajuste fino en dominios especificos, aprovechando el formato GGUF para evaluacion rapida antes de trabajar con pesos completos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de la cuantizacion no incluye metricas de MMLU, HumanEval, GSM8K ni de perplejidad comparada. Tampoco se documenta el efecto de la abliteration sobre el rendimiento en tareas estandar.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (tamanos de archivo del repo):
  - Q2_K: 4,1 GB.
  - Q3_K_S: 4,5 GB; Q3_K_M: 4,9 GB; Q3_K_L: 5,3 GB.
  - IQ4_XS: 5,5 GB; Q4_K_S: 5,6 GB; Q4_K_M: 5,9 GB.
  - Q5_K_S: 6,6 GB; Q5_K_M: 6,8 GB.
  - Q6_K: 7,7 GB.
  - Q8_0: 9,9 GB.
  - f16: 18,5 GB.
  - mmproj: 0,7 GB (Q8_0) o 1,0 GB (f16), a sumar si se usa la parte multimodal.
- GPU recomendadas: no hay recomendaciones oficiales. Por tamano, las cuantizaciones Q4-Q5 caben en RTX 4060/4070 (8-12 GB); Q8_0 requiere ~10 GB (RTX 3080 10 GB, RTX 4070 Ti o superiores); f16 requiere ~20 GB (RTX 4090 24 GB, A100 40 GB, H100 80 GB).
- Cabe en GPU de consumo: si, en cuantizaciones Q2_K a Q5_K_M con GPUs de 6-8 GB; Q6_K y Q8_0 en GPUs de 10-12 GB.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, y cualquier runtime compatible con GGUF; el tag endpoints_compatible sugiere despliegue como servicio, aunque no se detalla la plataforma. Los archivos mmproj permiten carga multimodal en llama.cpp.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.8-9B-Distill-abliterated-GGUF (este) | ~9,2B | No disponible | Apache 2.0 | GGUF, 12 cuantizaciones | Version abliterated; sin benchmarks publicados |
| Modelo base orztrickster/Qwen3.8-9B-Distill-abliterated | ~9,2B (pesos safetensors) | No disponible | Apache 2.0 | Pesos HF | Mismo modelo sin cuantizar; referencia para comparar el efecto de la cuantizacion |
| mradermacher/Qwen3.8-9B-Distill-abliterated-i1-GGUF | ~9,2B | No disponible | Apache 2.0 | GGUF con cuantizaciones con imatrix | Variante de cuantizacion con matriz de importancia; misma base |

No se dispone de informacion suficiente para comparar con modelos de otros desarrolladores (por ejemplo, alternativas de ~9B con abliteration de otras familias) sin inventar datos.

## Limitaciones y advertencias

- La abliteration reduce los rechazos del modelo, pero no elimina los sesgos subyacentes ni garantiza la correccion de las respuestas; puede aumentar la probabilidad de generar contenido danino o inapropiado, por lo que su uso en produccion debe acompanarse de filtros y supervision humana.
- No hay benchmarks publicados: se desconoce el impacto de la destilacion y de la abliteration en tareas de razonamiento, codigo o matematicas.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- La longitud de contexto no esta especificada en la informacion disponible, lo que impide planificar usos con ventanas largas sin verificar el modelo base.
- Ausencia de datos sobre licencia del modelo base mas alla de la etiqueta Apache 2.0: el uso comercial esta permitido por la licencia declarada, pero el autor de la abliteration no documenta posibles restricciones adicionales; conviene revisar la model card del modelo base antes de uso comercial.
- La cuantizacion Q3_K_M esta marcada en la model card del autor como "lower quality"; para usos criticos se recomienda Q4_K_M hacia arriba.
- La presencia de archivos mmproj sugiere soporte multimodal, pero no esta documentado; no asumir capacidades de vision sin probarlas.
- El repo pesa 85,6 GB en total; descargar solo la cuantizacion necesaria.
- La model card de la cuantizacion es escasa: faltan datos de entrenamiento, contexto, prompt template y comportamiento esperado.

## Enlaces

- Hugging Face (cuantizacion GGUF): https://huggingface.co/mradermacher/Qwen3.8-9B-Distill-abliterated-GGUF
- Modelo base: https://huggingface.co/orztrickster/Qwen3.8-9B-Distill-abliterated
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/Qwen3.8-9B-Distill-abliterated-i1-GGUF
- Pagina de resumen y lista de descargas: https://hf.tst.eu/model#Qwen3.8-9B-Distill-abliterated-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
