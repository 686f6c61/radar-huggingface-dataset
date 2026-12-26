# mradermacher/Qwen3.5-9B-RANA-abliterated-GGUF

## Resumen

Qwen3.5-9B-RANA-abliterated-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo abliterant/Qwen3.5-9B-RANA-abliterated, generadas y publicadas por mradermacher. El modelo de partida es una variante "abliterated" de Qwen3.5-9B, derivada de la familia Qwen3.5 de Alibaba, con capacidades de vision-lenguaje y aproximadamente 9.197 millones de parametros. La abliteracion elimina o atenua direcciones de activacion asociadas a rechazos, por lo que el resultado se distribuye como modelo "uncensored" con fines de investigacion.

La aportacion principal de este repositorio es la coleccion de ficheros GGUF listos para ejecutarse en llama.cpp, Ollama, LM Studio y otros motores compatibles, con cuantizaciones que van de 4,1 GB (Q2_K) a 18,5 GB (f16) y suplementos multimodales mmproj en Q8_0 y f16. La licencia del modelo de partida es Apache 2.0 y el repositorio solo declara soporte de ingles (en). El modelo fue publicado el 25 de diciembre de 2026 y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer derivado de la familia Qwen3.5 (no se detalla variante exacta en la model card) |
| Parametros totales | 9.197.093.888 (~9,2 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, mmproj-Q8_0, mmproj-f16 (estaticas, sin imatrix) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (modelo base Hugging Face) y GGUF (cuantizaciones de este repo) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna, el numero de tokens de entrenamiento, la composicion del dataset ni procesos de alineacion como RLHF o DPO. Los metadatos del Hub apuntan a un modelo de ~9,2 mil millones de parametros de la familia Qwen3.5, con etiquetas que indican soporte vision-lenguaje (vision-language) y conversacional (conversational), lo que sugiere un transformer multimodal con adaptador de proyeccion tratado como mmproj en las cuantizaciones GGUF.

La particularidad tecnica de esta derivacion es la abliteracion (abliteration), una tecnica que identifica y elimina o proyecta fuera direcciones de activacion asociadas a respuestas de rechazo en los pesos del modelo. El resultado es una variante "uncensored" que suele reducir la tasa de negativas, a costa de posibles degradaciones en coherencia y seguir instrucciones. Las cuantizaciones de este repo son estaticas (convertidas con unquantised/static); la model card indica que no se han publicado cuantizaciones con imatrix/weighted en el momento de la publicacion.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Procesamiento de entradas multimodales (imagenes) mediante los ficheros suplementarios mmproj (Q8_0 o f16).
- Razonamiento y generacion de codigo, esperables en un modelo de la familia Qwen3.5 (no verificado en la model card).
- Comportamiento "uncensored": reduccion de rechazos a peticiones por efeito de la abliteracion.
- Compatibilidad con endpoints tipo OpenAI (tag endpoints_compatible).
- No se documentan en la model card capacidades especificas de tool calling, agentes, audio, ni modo de razonamiento explicito.

## Casos de uso

- Investigacion sobre alineacion y seguridad: comparar la tasa de rechazo entre el modelo base Qwen3.5-9B y la variante abliterada en un corpus de prompts estandarizado, para medir el efecto de la ablacion de direcciones de rechazo.
- Evaluacion de robustez de cuantizaciones: ejecutar el modelo en distintos niveles (Q2_K a Q8_0) sobre benchmark de perplejidad y calidad para cuantificar la degradacion de las cuantizaciones extremas.
- Experimentacion local en consumidor: ejecutar un modelo de ~9B multimodal con Q4_K_M (5,9 GB) en una GPU de 8-12 GB para prototipar asistentes conversacionales con entrada de imagen sin depender de APIs.
- Analisis multimodal de documentos: usar los ficheros mmproj para extraer descripciones de capturas y diagramas en pipelines de documentacion o investigacion, siempre dentro de un entorno controlado.
- Generacion de contenido sin restricciones estilisticas: redaccion creativa o escenarios de roleplay donde las negativas del modelo base interfieren con la evaluacion.
- Comparativa de formatos GGUF en desarrollo de herramientas: probar cargas en llama.cpp, Ollama o LM Studio para validar exportaciones y suplementos mmproj en flujos propios de integracion.
- Trabajo academico sobre des-rechazo: docencia y demostraciones sobre como una tecnica de intervencion en pesos modifica el comportamiento de un modelo de ~9B, con la cautela de que no hay evaluacion publicada de esta variante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada (con KV cache adicional para contexto, no disponible en la model card):
  - Q2_K (4,1 GB): ~5-6 GB de VRAM.
  - Q4_K_M (5,9 GB): ~7-8 GB de VRAM, opcion recomendada por el autor como rapida.
  - Q8_0 (9,9 GB) y f16 (18,5 GB): 12-24 GB de VRAM segun contexto.
  - mmproj: 0,7 GB (Q8_0) o 1,0 GB (f16) adicionales para vision.
- GPU recomendadas: tarjetas consumer de 8-12 GB (RTX 3060 12 GB, RTX 4070, RTX 4080/4090) para Q4_K_M; A10G/A100/H100 solo necesarias para f16 o contextos largos.
- Cabe en GPU consumer: si, con cuantizaciones Q2_K a Q5_K en GPU de 8-12 GB. Las versiones Q8_0 y f16 requieren GPUs de gama alta o descarga CPU-GPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, KoboldCpp, Jan u otros motores GGUF; el modelo base tambien puede cargarse con la libreria transformers del Hub.
- Latencia y throughput estimados: no disponibles; el autor indica que Q4_K_S y Q4_K_M son las opciones rapidas recomendadas, y Q8_0 como "fast, best quality".

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-RANA-abliterated-GGUF (este) | ~9,2 B | no disponible | sin benchmarks publicados | Apache 2.0 | GGUF en HF (mradermacher) |
| abliterant/Qwen3.5-9B-RANA-abliterated | ~9,2 B | no disponible | sin benchmarks publicados | Apache 2.0 | safetensors en HF |
| Qwen3.5-9B (modelo base de Alibaba) | ~9,2 B | no disponible | no disponible (sin datos en la informacion proporcionada) | Apache 2.0 | no disponible (no se han verificado enlaces) |

La comparativa se limita a las variantes referenciadas por el propio autor; no se dispone de datos de otros modelos de 9B comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteracion elimina pesos asociados al rechazo; esto puede incrementar la probabilidad de generar contenido danos o inapropiado, y reducir la calidad de seguimiento de instrucciones en tareas que requieren negativas.
- Riesgo de alucinacion no evaluado: no hay benchmarks ni evaluaciones publicadas para esta variante.
- Idioma: la model card solo declara ingles (en); el multilingue no esta garantizado en esta derivacion.
- Longitud de contexto y licencia de uso en produccion no estan documentadas en la model card; la licencia del modelo base es Apache 2.0, pero la modificacion abliterada puede tener implicaciones legales y de responsabilidad no aclaradas por el autor.
- Las cuantizaciones Q2_K y Q3_K_M (marcada por el autor como "lower quality") degradan la calidad; Q4_K_M o superior son las opciones mas seguras.
- Solo hay cuantizaciones estaticas; no hay imatrix/weighted quants, lo que puede penalizar la calidad en cuantizaciones bajas.
- Repositorio recien publicado (0 descargas, 0 likes): sin validacion de la comunidad ni de pares.
- Los ficheros mmproj son necesarios para el uso multimodal; las cuantizaciones de texto no incluyen el proyector.
- El tag "uncensored" no implica que el modelo sea seguro; cualquier despliegue en produccion debe acompanarse de filtros y politicas propias.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen3.5-9B-RANA-abliterated-GGUF
- Modelo base: https://huggingface.co/abliterant/Qwen3.5-9B-RANA-abliterated
- Lista de cuantizaciones y descargas: https://hf.tst.eu/model#Qwen3.5-9B-RANA-abliterated-GGUF
- FAQ de peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de perplejidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Comentarios sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Web del autor: https://www.nethype.de/
