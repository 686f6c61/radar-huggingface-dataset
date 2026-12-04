# Chungulus/Qwen4-35B-A3B-Uncensored-Q2_K-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-Q2_K-GGUF es una cuantizacion GGUF en formato Q2_K del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, publicada por el usuario Chungulus. El modelo base es una variante "uncensored" (sin los filtros de seguridad habituales) de la familia Qwen4, con arquitectura Mixture-of-Experts de 35B parametros totales y aproximadamente 3B parametros activos por token, segun indica el propio nombre del modelo. Esta cuantizacion concreta reduce el peso a unos 25,6 GB repartidos en tres ficheros GGUF, pensada para ejecucion en llama.cpp.

La relevancia de esta ficha es doble: por un lado, documenta una cuantizacion de muy baja precision (Q2_K) de un modelo MoE grande, lo que permite ejecutarlo en hardware de consumo con VRAM limitada a costa de una perdida de calidad notable; por otro, el pipeline declarado es image-text-to-text, lo que implica capacidades multimodales (vision) mediante un proyector mmproj separado. El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que se trata de una publicacion reciente y practicamente sin validacion comunitaria.

Conviene senalar que el modelo base no es un lanzamiento oficial de Alibaba/Qwen, sino una modificacion de la comunidad sobre una hipotetica base Qwen4, y que la informacion disponible sobre entrenamiento, benchmarks e idiomas es practicamente nula. Esta ficha se limita a lo que la model card y los metadatos de Hugging Face permiten verificar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer, segun nomenclatura A3B; detalles no disponibles |
| Parametros totales | 20.480.458.752 (~20,5B en safetensors del modelo base; el nombre indica 35B, discrepancia no aclarada) |
| Parametros activos | ~3B por token (indicado por el sufijo A3B); no verificado |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K (este repo); el modelo base admite otras cuantizaciones no listadas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (3 shards) + fichero de embeddings n-gram separado + proyector mmproj F16 |

## Arquitectura y entrenamiento

El modelo base es una arquitectura Mixture-of-Experts con enrutamiento por token, segun el sufijo A3B del nombre (aproximadamente 3B parametros activos sobre un total nominal de 35B). No se dispone de informacion sobre el numero de expertos, la estrategia de enrutamiento, el numero de capas ni la dimension oculta. La model card de esta cuantizacion no aporta ningun dato sobre el entrenamiento del modelo base: no se indica el volumen de tokens, la composicion del dataset, ni si hubo fases de RLHF, DPO o similar. Tampoco se detalla el proceso de "descensurado" aplicado por OpenUncensored.

La innovacion tecnica documentada en esta publicacion es de infraestructura, no de modelado: el GGUF incluye el embedding n-gram original de Qwen4 almacenado en un fichero independiente (ple-Qwen4-35B-A3B-Uncensored-Q4_0.gguf), lo que permite colocarlo en un disco distinto del resto de pesos y cargarlo con el flag `--shard` de llama.cpp. Ademas se proporciona un proyector multimodal mmproj en F16 para entrada de imagenes. El autor afirma haber verificado las codificaciones de tensores, la estructura de ficheros y los digests SHA-256 subidos.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo base Qwen4 (sin datos verificables de rendimiento).
- Entrada multimodal image-text-to-text: acepta imagenes mediante el proyector mmproj F16 y el flag `--image` de llama-cli.
- Modo de razonamiento conmutable: la model card muestra el flag `--reasoning off`, lo que sugiere soporte de etiquetas think y modo thinking activable o desactivable.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no confirmadas.
- Capacidades multilingues: no disponibles; no se declara lista de idiomas.
- Variante "uncensored": se espera menor rechazo de peticiones, aunque el alcance real de la eliminacion de filtros no esta documentado.

## Casos de uso

- Prototipado local de asistentes multimodales: cargando el GGUF Q2_K con el proyector mmproj en llama.cpp, se puede montar un prototipo de chat que describa imagenes o responda preguntas sobre capturas, sin necesidad de GPU de datacenter.
- Evaluacion de cuantizaciones extremas: util para investigadores que quieran medir la degradacion de calidad de un MoE grande al pasar a Q2_K frente a Q4_K_M o Q8_0, usando el mismo prompt set.
- Despliegue en estaciones de trabajo con VRAM limitada: los ~25,6 GB del repo, con offload parcial a CPU, caben en equipos con 24 GB de VRAM mas RAM del sistema, lo que permite ejecutar un modelo nominalmente de 35B en una RTX 4090 con capas en CPU.
- Generacion de texto creativo sin filtros: para casos donde el equipo necesita contenido no restringido por las politicas del modelo original (con las advertencias legales y eticas correspondientes).
- Pruebas de pipelines de vision-lenguaje en CI: al ser un GGUF unico con mmproj, se puede empaquetar en un contenedor y ejecutar tests de regresion de prompts de imagen sin dependencias de frameworks pesados.
- Investigacion sobre embeddings n-gram: el fichero PLE separado permite experimentar con la colocacion en disco y el rendimiento de carga, un caso poco comun en cuantizaciones GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los pesos Q2_K ocupan aproximadamente 25,6 GB en total (tres shards mas PLE y mmproj); con overhead de contexto y cache KV, prever 27-30 GB efectivos si se carga todo en GPU.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para carga completa en VRAM; en RTX 4090 (24 GB) sera necesario offload parcial de capas a CPU.
- Consumer GPU: cabe en RTX 3090/4090 solo con offload parcial; en GPUs de 16 GB o menos, el offload a CPU sera mayoritario y la velocidad caera de forma significativa.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama (importando el GGUF), y cualquier frontend compatible con GGUF; vLLM y TGI no soportan GGUF de forma nativa para este formato.
- Latencia y throughput: no disponibles; en Q2_K con offload parcial se espera un throughput bajo (orden de pocos tokens por segundo), aunque no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored Q2_K (este) | ~35B totales / ~3B activos | no disponible | Apache 2.0 | GGUF Q2_K | Cuantizacion extrema, vision via mmproj |
| Modelo base OpenUncensored/Qwen4-35B-A3B-Uncensored | ~35B / ~3B | no disponible | Apache 2.0 | safetensors | Sin cuantizar, requiere mucha mas VRAM |
| Otras cuantizaciones del mismo base (Q4_K_M, Q8_0) | ~35B / ~3B | no disponible | Apache 2.0 | GGUF | Mayor calidad, mayor tamano en disco |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion Q2_K es una de las mas agresivas de llama.cpp y provoca una degradacion notable de la calidad, especialmente en tareas de razonamiento y codigo; no es recomendable para produccion sin evaluacion previa.
- Existe una discrepancia entre el nombre (35B) y el recuento real de parametros en safetensors (~20,5B); conviene verificar el modelo base antes de asumir capacidades.
- El modelo es una variante "uncensored": puede generar contenido que los modelos alineados rechazarian, con implicaciones legales y de reputacion para quien lo despliegue.
- Riesgo de alucinacion elevado, agravado por la baja precision de la cuantizacion y por la ausencia de datos de evaluacion.
- No se declaran idiomas soportados; el rendimiento en castellano es desconocido.
- La licencia Apache 2.0 permite uso comercial, pero el autor de la cuantizacion no ofrece garantias sobre el modelo base ni sobre el proceso de descensurado.
- Repositorio con 0 descargas y 1 like: sin validacion de la comunidad, sin issues resueltos y sin historial de calidad.
- El pipeline image-text-to-text depende del proyector mmproj; sin el, el modelo solo procesa texto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Chungulus/Qwen4-35B-A3B-Uncensored-Q2_K-GGUF
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Revision concreta del modelo base citada: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored/tree/5b438b32b6332ddaafd8ce9a61ff52c86c2dfcff
- llama.cpp (repositorio): https://github.com/ggml-org/llama.cpp
- Revision de llama.cpp usada: https://github.com/ggml-org/llama.cpp/tree/59b716523f1ba73be12a9f0f51eb4c072b7fa523
