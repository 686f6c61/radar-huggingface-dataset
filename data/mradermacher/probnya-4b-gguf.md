# mradermacher/ProbNya-4B-GGUF

## Resumen

ProbNya-4B-GGUF es la coleccion de cuantizaciones en formato GGUF del modelo ProbNya-4B, publicada por mradermacher (autor especializado en generar versiones cuantizadas de modelos abiertos) a partir del modelo base pipazi/ProbNya-4B. El modelo base es un transformer de aproximadamente 4.205 millones de parametros, etiquetado por su autor como "decision-model" con soporte para "typed-decisions" y "decision-index", lo que sugiere un enfoque orientado a la toma de decisiones estructuradas y tipadas en lugar de la generacion de texto generica.

La relevancia de esta publicacion es practica: permite ejecutar un modelo de 4B parametros en hardware de consumo mediante llama.cpp, Ollama u otros runtimes compatibles con GGUF, con opciones que van desde 2,1 GB (Q2_K) hasta 8,5 GB (f16). El repositorio incluye ademas ficheros mmproj (Q8_0 y f16), lo que apunta a un posible componente multimodal en el modelo base, aunque la model card no lo detalla.

La informacion disponible sobre el modelo base es muy limitada: no se publican datos de arquitectura detallada, datos de entrenamiento, benchmarks ni licencia. Esta ficha refleja unicamente lo que consta en los metadatos del Hub y en la model card de la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalle no disponible) |
| Parametros totales | 4.205.751.296 (aprox. 4,2B) |
| Parametros activos | No aplica (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; mmproj en Q8_0 y f16 |
| Idiomas soportados | Ingles (segun metadatos del modelo base) |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizaciones de safetensors del modelo base) |

## Arquitectura y entrenamiento

El modelo base ProbNya-4B es un transformer de aproximadamente 4,2 mil millones de parametros. Los tags de la model card ("decision-model", "typed-decisions", "decision-index") indican que el modelo esta disenado para producir decisiones tipadas y estructuradas, probablemente mediante algun mecanismo de indexacion de decisiones en la salida. No se dispone de informacion sobre el numero de capas, dimensiones de atencion, mecanismo de atencion (estandar o lineal), funcion de activacion ni sobre si emplea tecnicas como decodificacion especulativa.

No hay datos publicados sobre el corpus de entrenamiento: numero de tokens, composicion del dataset, uso de RLHF, DPO u otras tecnicas de alineacion. Tampoco se documenta el proceso de cuantizacion mas alla de lo que indica la propia model card: cuantizaciones estaticas de tipo "convert_type: hf" con "output_tensor_quantised: 1" y version de cuantizacion 2. El autor de la cuantizacion senala que las cuantizaciones ponderadas o con imatrix no estaban disponibles en el momento de la publicacion, y que podrian solicitarse mediante una discusion en la comunidad.

## Capacidades

- Generacion de texto conversacional (tag "conversational" en los metadatos del Hub).
- Toma de decisiones estructuradas y tipadas, segun los tags del modelo base ("typed-decisions", "decision-index").
- Compatibilidad con endpoints y despliegue en vLLM y runtimes GGUF (tags "vllm" y "endpoints_compatible").
- Soporte aparente de entrada multimodal, a juzgar por la presencia de ficheros mmproj en el repositorio; la model card no documenta que modalidades concretas cubre.
- Idioma principal: ingles.
- Soporte de tool calling, function calling, capacidades de agente o modo de razonamiento extendido: no disponible.

## Casos de uso

- Clasificacion y enrutamiento de decisiones en pipelines de negocio: el modelo puede recibir una consulta y devolver una decision tipada, lo que encaja con el diseno "decision-model" del autor para flujos donde la salida debe ser estructurada y verificable.
- Ejecucion local en estaciones de trabajo sin GPU dedicada: las cuantizaciones Q4_K_S y Q4_K_M (2,7-2,8 GB) permiten inferencia en CPU con llama.cpp u Ollama en equipos con 8-16 GB de RAM.
- Prototipado rapido de asistentes conversacionales en ingles: el tag "conversational" y el tamano de 4B permiten iterar en local con latencia baja antes de escalar a modelos mayores.
- Integracion en servidores de inferencia ligeros: el soporte de vLLM y GGUF permite desplegar el modelo detras de una API compatible con OpenAI en contenedores con una unica GPU de gama media.
- Evaluacion academica de modelos de decision: investigadores que necesiten reproducir o comparar esquemas de decisiones tipadas pueden usar las cuantizaciones para experimentos con presupuesto de VRAM reducido.
- Pruebas de comportamiento multimodal en local: si el mmproj corresponde a un proyector de vision funcional, el modelo podria usarse para tareas experimentales de imagen-texto con las cuantizaciones mmproj-Q8_0 o mmproj-f16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,1 GB con Q2_K; 2,7-2,8 GB con Q4_K_S/IQ4_XS/Q4_K_M; 3,1-3,6 GB con Q5 y Q6; 4,6 GB con Q8_0; 8,5 GB con f16. A estas cifras hay que sumar la cache KV, que depende de la longitud de contexto (no publicada).
- GPU recomendadas: el modelo cabe holgadamente en GPU de consumo como RTX 3060 (12 GB), RTX 4060 Ti (16 GB) o RTX 4090 (24 GB), incluso en f16. En GPUs de datacenter (A100, H100) el cuello de botella seria la ventana de contexto, no el peso del modelo.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU con 6 GB o mas usando cuantizaciones Q4 o Q5.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; vLLM para el modelo base en safetensors (los GGUF no se ejecutan directamente en vLLM).
- Latencia y throughput estimados: no disponible. Como referencia cualitativa, la model card marca Q4_K_S y Q4_K_M como "fast, recommended", pero no aporta numeros.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| ProbNya-4B (este) | ~4,2B | No disponible | No disponible | GGUF (12 cuantizaciones) | Hugging Face, repo de 40,3 GB |
| Modelos de la familia Qwen2.5-3B/7B | 3B-7B | No aplica a esta comparativa (dato no verificado en la fuente) | No disponible en la fuente | GGUF, safetensors | No disponible en la fuente |
| Llama 3.2 3B | 3B | No disponible en la fuente | No disponible en la fuente | GGUF, safetensors | No disponible en la fuente |

No se dispone en la informacion proporcionada de datos verificados de posibles alternativas (parametros, contexto, benchmarks o licencia) para realizar una comparativa cuantitativa fiable; los modelos citados en la tabla son referencias de categoria y sus celdas marcadas como no disponibles indican datos no confirmados en la fuente.

## Limitaciones y advertencias

- La licencia no esta publicada, ni en el repo de cuantizacion ni en los metadatos. Antes de cualquier uso comercial es imprescindible consultar la licencia del modelo base pipazi/ProbNya-4B, ya que la cuantizacion hereda las restricciones del original.
- Idioma: solo se declara ingles; el rendimiento en castellano no esta documentado.
- No hay benchmarks publicados, por lo que no es posible estimar su calidad frente a modelos de 3B-7B establecidos.
- El diseno "decision-model" con decisiones tipadas puede implicar formatos de salida especificos que los runtimes genericos (Ollama, llama.cpp) no apliquen por defecto; conviene revisar la documentacion del modelo base para conocer el formato esperado.
- La naturaleza multimodal es inferida de los ficheros mmproj; no hay documentacion que confirme que modalididades acepta ni como usarlas.
- Riesgo de alucinacion: no documentado; como en cualquier modelo de 4B sin alineacion publicada, debe asumirse riesgo de fabricacion de datos en tareas factuales.
- El repo de 40,3 GB incluye todas las cuantizaciones: para uso en produccion conviene descargar unicamente el fichero GGUF necesario.
- No hay informacion sobre sesgos conocidos ni sobre el proceso de alineacion (RLHF/DPO).

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/ProbNya-4B-GGUF
- Modelo base: https://huggingface.co/pipazi/ProbNya-4B
- Pagina de vision general del autor: https://hf.tst.eu/model#ProbNya-4B-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
