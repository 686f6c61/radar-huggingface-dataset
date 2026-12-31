# mradermacher/Potential-Unleashed-26B-A4B-GGUF

## Resumen

Potential-Unleashed-26B-A4B-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo Sorihon/Potential-Unleashed-26B-A4B, publicada por mradermacher, un autor conocido por generar versiones cuantizadas de modelos abiertos para su uso con llama.cpp y herramientas derivadas. El modelo base es un merge (fusion) creado con mergekit, no un entrenamiento desde cero, y tiene aproximadamente 25.233 millones de parametros segun los metadatos del Hub, por lo que se trata de un modelo denso de ~25B (no un MoE con 4B activos, a pesar de la nomenclatura "A4B" del nombre, que no se puede confirmar como MoE con la informacion disponible).

El publicador no documenta la arquitectura interna, el contexto, la licencia ni el proceso de fusion en la model card; la informacion se limita a los datos de las cuantizaciones y a los metadatos del repositorio. Es relevante para desarrolladores que ya trabajan con el modelo base y necesitan versiones GGUF ligeras para inferencia en local con llama.cpp, Ollama o LM Studio, sin re-cuantizar ellos mismos.

La informacion disponible es muy escasa: no se publican resultados de benchmarks, no se especifica la longitud de contexto y la licencia aparece como "no disponible", lo que debe tenerse en cuenta antes de un uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base creado con mergekit; detalles de arquitectura no especificados) |
| Parametros totales | 25.233.142.046 (~25,2B) |
| Parametros activos | No disponible (no se confirma que sea MoE pese a la nomenclatura "A4B") |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS, x-f16; suplementos multimodales mmproj en Q8_0 y f16 |
| Idiomas soportados | Ingles (etiqueta "en") |
| Licencia | No disponible |
| Formato de pesos | GGUF (con archivos mmproj para multimodalidad); el modelo base esta en formato transformers/Hugging Face |

## Arquitectura y entrenamiento

El modelo base Sorihon/Potential-Unleashed-26B-A4B fue generado mediante mergekit, segun las etiquetas del repositorio ("mergekit", "merge"). Esto implica que es el resultado de una fusion de pesos de otros modelos, no de un entrenamiento adicional documentado. No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset original, ni sobre procesos de RLHF o DPO.

La model card del autor de las cuantizaciones no describe innovaciones tecnicas de la arquitectura. Los archivos mmproj presentes sugieren que el modelo base es multimodal (probablemente vision-lenguaje), aunque no hay confirmacion explicita de ello en la informacion proporcionada. La nomenclatura "26B-A4B" sugiere una arquitectura de mezcla de expertos (MoE) con 4B parametros activos, pero los metadatos de pesos completos (~25,2B) no permiten confirmarlo y la model card no lo aclara; por tanto, se debe tratar como "no disponible" a efectos tecnicos.

## Capacidades

- Generacion de texto en ingles.
- Posible capacidad multimodal (vision) por la presencia de archivos mmproj (multi-modal supplement) en Q8_0 y f16; no confirmada en la model card.
- Compatible con endpoints (etiqueta "endpoints_compatible"), lo que indica uso via API de inferencia tipo TGI/TEI/Hugging Face.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, agentes, matematicas, programacion ni modo "thinking".
- No hay informacion sobre capacidades multilingues mas alla del ingles.

## Casos de uso

- Inferencia local en equipos de desarrollador: usar la cuantizacion Q4_K_S (15,6 GB) o Q6_K (22,7 GB) con llama.cpp u Ollama para ejecutar un modelo de ~25B en estaciones de trabajo con 16-24 GB de VRAM, evitando costes de API.
- Experimentacion rapida con merges: evaluar el efecto de la fusion realizada en el modelo base comparando distintas cuantizaciones (Q2_K, Q3_K_M, Q4_K_S, Q6_K) para medir la degradacion de calidad frente al tamaño de archivo.
- Prototipado de aplicaciones de vision-lenguaje: si se confirma la capacidad multimodal mediante los archivos mmproj, cargar el modelo con llama.cpp (llava) o LM Studio para tareas de descripcion de imagenes y preguntas visuales basicas en local.
- Despliegue en entornos sin conexion: al ser GGUF autocontenido y no requerir servicios externos, sirve para demos internas y pruebas de concepto en entornos air-gapped.
- Evaluacion comparativa de cuantizaciones: servirse de las multiples variantes IQ y K-quant publicadas por mradermacher para estudios de trade-off calidad/memoria en pipelines de investigacion sobre cuantizacion.
- Integracion via endpoints compatibles: la etiqueta "endpoints_compatible" permite desplegar el modelo en infraestructuras gestionadas que aceptan pesos en formato transformers, como paso previo a cuantizar o al uso de GGUF para ajustes de rendimiento.
- Generacion de texto en ingles para tareas generales (resumen, redaccion): uso doméstico con LM Studio o Ollama cuando no se dispone de GPU de alta gama, eligiendo Q4_K_S como opcion de compromiso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion (a partir de los tamaños de archivo publicados):
  - Q2_K: ~10,7 GB.
  - Q3_K_M: ~13,4 GB.
  - Q4_K_S: ~15,6 GB.
  - Q6_K: ~22,7 GB.
  - Q8_0 y f16: no figuran sus tamaños en el extracto, pero el repositorio completo ocupa 184,9 GB, lo que indica presencia de versiones f16/x-f16 muy grandes.
  - Suplementos multimodales: mmproj-Q8_0 (0,9 GB) y mmproj-f16 (1,3 GB).
- GPU recomendadas: no especificadas por el autor. Por tamaño, Q4_K_S y Q2_K son adecuados para GPU de consumo con 16-24 GB (RTX 4090, RTX 3090, RTX 4080); Q6_K requiere 24 GB o más; versiones Q8_0/f16 requieren GPU de centro de datos (A100 80 GB, H100) o inferencia en CPU con mucha RAM.
- Cabe en GPU de consumo: si, en cuantizaciones Q2_K, Q3_K_M y Q4_K_S con GPU de 16 GB o mas; Q6_K con 24 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio (formato GGUF); el modelo base en formato transformers puede servirse con vLLM o TGI, aunque no se documenta soporte especifico.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Potential-Unleashed-26B-A4B-GGUF | ~25,2B | No disponible | No disponible | GGUF | Hugging Face |
| Sorihon/Potential-Unleashed-26B-A4B (base) | ~25,2B | No disponible | No disponible | transformers | Hugging Face |
| Potential-Unleashed-26B-A4B-i1-GGUF (variante i1 de mradermacher) | ~25,2B | No disponible | No disponible | GGUF (imatrix) | Hugging Face |
| Modelos comparables de ~25B con licencia abierta (p. ej. series Qwen o Mistral) | No disponible | No disponible | No disponible | No disponible | No disponible |

No hay datos de rendimiento ni especificaciones suficientes para establecer una comparativa cuantitativa con modelos de la misma categoria; los unicos comparables directos identificados son el modelo base y la variante i1 del mismo autor.

## Limitaciones y advertencias

- Licencia no disponible: no se puede determinar si el uso comercial esta permitido; es imprescindible consultar el modelo base (Sorihon/Potential-Unleashed-26B-A4B) antes de cualquier despliegue en produccion.
- El modelo es un merge con mergekit sin documentacion del proceso de fusion; el comportamiento puede ser menos predecible que el de un modelo entrenado de forma nativa.
- Solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta documentado y probablemente sea deficiente.
- No hay benchmarks publicados; no se puede verificar la calidad del modelo ni compararlo con alternativas.
- Riesgo de alucinacion inherente a los modelos de lenguaje; sin datos de evaluacion no se puede acotar.
- La etiqueta "A4B" podria sugerir arquitectura MoE, pero los metadatos (25,2B parametros totales) no lo confirman; la arquitectura real no esta verificada.
- El repositorio tiene 184,9 GB de tamaño total; descargarlo completo es costoso y solo son utiles las variantes concretas que se vayan a usar.
- La capacidad multimodal no esta confirmada por la model card, solo inferida por los archivos mmproj.
- No se documentan capacidades de tool calling, razonamiento multi-paso ni uso como agente, por lo que no debe asumirse su disponibilidad en pipelines de produccion.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/mradermacher/Potential-Unleashed-26B-A4B-GGUF
- Modelo base: https://huggingface.co/Sorihon/Potential-Unleashed-26B-A4B
- Variante i1 (imatrix): https://huggingface.co/mradermacher/Potential-Unleashed-26B-A4B-i1-GGUF
- Pagina de descargas de mradermacher para este modelo: https://hf.tst.eu/model#Potential-Unleashed-26B-A4B-GGUF
- FAQ y peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre cuantizacion de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
