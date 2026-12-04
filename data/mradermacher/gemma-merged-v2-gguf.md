# mradermacher/Gemma-Merged-V2-GGUF

## Resumen

Gemma-Merged-V2-GGUF es la distribucion en formato GGUF de NewEden/Gemma-Merged-V2, un modelo resultante de la fusion (merge) de modelos de la familia Gemma mediante la herramienta mergekit. El trabajo de cuantizacion lo firma mradermacher, un autor conocido en Hugging Face por publicar versiones GGUF de modelos de terceros para su uso con llama.cpp y herramientas compatibles. El modelo base no ha sido entrenado desde cero, sino combinado a partir de otros pesos, lo que condiciona tanto sus capacidades como sus limitaciones.

Con aproximadamente 11.766 millones de parametros (11,7B), el modelo se situa en la gama media de la familia Gemma, con una ventana de contexto que no se especifica en la informacion disponible. Su relevancia practica es acotada: se trata de una publicacion con muy poca traccion (22 descargas y 0 likes en el momento de la consulta), sin model card descriptiva del autor original ni benchmarks publicados, y con la licencia sin declarar en los metadatos.

La ficha se centra, por tanto, en lo que si puede verificarse: la naturaleza del artefacto (una cuantizacion estatica de un merge), el catalogo de cuantizaciones disponibles, el tamano real de los pesos y las precauciones que un equipo de ingenieria deberia tomar antes de desplegarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de la familia Gemma; no se detalla en la model card) |
| Parametros totales | 11.766.034.176 (11,7B) |
| Parametros activos | no disponible (no es un modelo MoE segun los metadatos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors |
| Tamano del repositorio | 83,9 GB |
| Modelo base | NewEden/Gemma-Merged-V2 |
| Herramienta de fusion | mergekit |
| Compatibilidad | transformers, llama.cpp y derivados (endpoints_compatible) |

## Arquitectura y entrenamiento

El modelo es un merge: los pesos se obtuvieron combinando dos o mas modelos de la familia Gemma mediante mergekit, sin un entrenamiento adicional documentado. La model card no especifica la receta de fusion (tipo de merge, pesos por capa, modelo o modelos de origen), ni el numero de tokens de entrenamiento, ni si hubo fases de RLHF o DPO. La arquitectura subyacente es la de Gemma (transformer decoder-only con atencion multi-cabeza y RoPE), pero al tratarse de una combinacion de pesos no puede afirmarse que las innovaciones del entrenamiento original de Gemma se conserven de forma verificable.

La aportacion tecnica de este repositorio concreto es la cuantizacion: mradermacher genera cuantizaciones estaticas (no ponderadas ni con imatrix, segun indica el propio autor) en el rango de Q2_K a Q8_0, ademas de los ficheros mmproj en Q8_0 y f16, que son el complemento multimodal necesario para cargar el proyector visual en llama.cpp. La ausencia de cuantizaciones ponderadas o con imatrix implica, en la practica, una calidad algo inferior a igual tamano frente a las versiones IQ del mismo autor para otros modelos.

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta `conversational` del repositorio.
- Razonamiento y respuesta a instrucciones heredados del modelo base, sin garantia documentada de calidad tras el merge.
- Soporte multimodal potencial: la presencia de ficheros mmproj sugiere que el modelo base incorpora un proyector visual, aunque la model card no describe la capacidad de vision.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`), lo que facilita su despliegue en infraestructuras tipo Hugging Face Inference Endpoints o servidores compatibles con la API de OpenAI.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta modo thinking ni capacidades de agente multi-paso.
- Capacidades multilingues limitadas al ingles segun los metadatos.

## Casos de uso

- Prototipado local de asistentes conversacionales en ingles: con la cuantizacion Q4_K_M (7,4 GB) el modelo cabe en GPU de consumo y permite iterar sobre prompts y flujos conversacionales sin coste de API.
- Evaluacion comparativa de merges: util para equipos de investigacion que quieran medir el efecto de la fusion de pesos frente a los modelos Gemma originales en tareas controladas.
- Despliegue en entornos con recursos limitados: la version Q2_K (4,9 GB) permite ejecutar el modelo en GPUs de 6-8 GB de VRAM o incluso en CPU con llama.cpp, a costa de una perdida de calidad notable.
- Generacion de texto offline y procesamiento por lotes: al ser un GGUF estatico, se puede integrar en pipelines de llama.cpp para clasificacion, resumen o extraccion de informacion sobre corpus en ingles.
- Base para experimentos de cuantizacion: los distintos niveles disponibles (de Q2_K a Q8_0) permiten estudiar la degradacion de calidad por nivel de compresion en un modelo de 11,7B.
- Pruebas de integracion multimodal: los ficheros mmproj permiten validar el pipeline de vision de llama.cpp con un modelo pequeno antes de pasar a modelos mayores.
- Docencia y formacion: sirve como ejemplo practico de merge de modelos y de publicacion de cuantizaciones GGUF en un entorno reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni ninguna otra metrica, y el modelo base tampoco aporta datos verificables en los metadatos consultados.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos mas overhead de contexto y cache KV):
  - Q2_K: aproximadamente 5-6 GB.
  - Q4_K_M: aproximadamente 8-9 GB.
  - Q5_K_M: aproximadamente 9-10 GB.
  - Q6_K: aproximadamente 11 GB.
  - Q8_0: aproximadamente 13-14 GB.
  - Los ficheros mmproj anaden 0,7-1,0 GB si se activa la vision.
- GPU recomendadas: RTX 3060 12 GB o RTX 4060 Ti 16 GB para Q4_K_M y Q5_K_M; RTX 4090 24 GB para Q8_0 con contexto amplio; A100 40/80 GB o H100 para despliegues concurrentes con vLLM o TGI (aunque estos motores requieren convertir el GGUF o usar los safetensors del modelo base).
- Cabe en GPU de consumo: si, en modelos con 8 GB o mas de VRAM para cuantizaciones Q2_K a Q4_K_S; en CPU mediante llama.cpp con Q2_K o Q3_K_S.
- Opciones de despliegue: llama.cpp, Ollama (importando el GGUF), LM Studio, servidores compatibles con la API de OpenAI (por la etiqueta `endpoints_compatible`) y transformers con el modelo base en safetensors.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Gemma-Merged-V2-GGUF (este) | 11,7B | no disponible | en | no disponible | GGUF |
| Gemma 2 9B (Google) | 9B | 8.192 tokens | multilingue | Gemma Terms of Use | safetensors, GGUF |
| Gemma 7B (Google) | 7B | 8.192 tokens | multilingue | Gemma Terms of Use | safetensors, GGUF |
| Llama 3.1 8B (Meta) | 8B | 128.000 tokens | multilingue | Llama 3.1 Community License | safetensors, GGUF |

La comparacion es aproximada: el modelo de esta ficha no publica contexto ni licencia, y al ser un merge no puede equipararse en garantias a los modelos oficiales de Google o Meta. Frente a Gemma 2 9B o Llama 3.1 8B, la principal desventaja es la falta de documentacion y de benchmarks; la ventaja es el tamano ligeramente mayor (11,7B) y la disponibilidad inmediata de cuantizaciones GGUF en un rango amplio.

## Limitaciones y advertencias

- Licencia no declarada: no puede asumirse uso comercial permitido; es imprescindible verificar la licencia del modelo base NewEden/Gemma-Merged-V2 y de los modelos Gemma de origen antes de cualquier despliegue en produccion.
- Modelo resultante de un merge sin evaluacion publicada: no hay evidencia de que la fusion mejore a los modelos de partida; puede degradar capacidades respecto a Gemma original.
- Riesgo de alucinacion: sin benchmarks ni evaluaciones de fidelidad, el riesgo es desconocido y potencialmente alto en tareas factuales.
- Idiomas: solo se declara ingles; el rendimiento en castellano no esta verificado y probablemente sea deficiente.
- Contexto no documentado: no se puede planificar el uso con documentos largos sin medir empiricamente la ventana efectiva.
- Cuantizaciones estaticas sin imatrix: a igual tamano, la calidad puede ser inferior a las versiones IQ publicadas por el mismo autor para otros modelos.
- Traccion minima (22 descargas, 0 likes): no hay comunidad que haya validado el modelo, lo que reduce la confianza en su comportamiento.
- La model card no describe el proceso de fusion ni los modelos de origen, lo que dificulta la reproducibilidad.
- El repositorio ocupa 83,9 GB por incluir todas las cuantizaciones; conviene descargar solo el fichero necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Gemma-Merged-V2-GGUF
- Modelo base: https://huggingface.co/NewEden/Gemma-Merged-V2
- Pagina de descargas del autor: https://hf.tst.eu/model#Gemma-Merged-V2-GGUF
- Solicitudes de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Web del patrocinador (nethype GmbH): https://www.nethype.de/
