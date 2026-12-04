# mradermacher/XORTRON-AgentRICO-i1-GGUF

## Resumen

XORTRON-AgentRICO-i1-GGUF es la versión cuantizada con imatrix del modelo darkc0de/XORTRON-AgentRICO, publicada por el cuantizador mradermacher. Se trata de un modelo de lenguaje y visión (vision-language model) de aproximadamente 27.320 millones de parámetros, afinado con la librería unsloth y orientado explícitamente a casos de uso sin censura ("uncensored", "abliterated", "heretic"), según las etiquetas declaradas por el autor. El repositorio ofrece una batería de cuantizaciones GGUF en formato i1 (imatrix) pensadas para ejecución local con llama.cpp y derivados.

El modelo base fue entrenado sobre el dataset darkc0de/The-Mind-of-XORTRON y está etiquetado como experimental y no apto para todos los públicos ("not-for-all-audiences"). Su relevancia práctica reside en que permite desplegar un modelo multimodal de ~27B en hardware de consumo mediante cuantizaciones que van desde los 11,0 GB (i1-Q2_K) hasta los 22,5 GB (i1-Q6_K), manteniendo el componente de visión a través de los ficheros mmproj publicados en el repositorio estático del mismo autor.

La ficha se limita a los datos verificables del repositorio y de la model card; no se dispone de información publicada sobre arquitectura interna, longitud de contexto, licencia ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer de tipo vision-language; detalles no publicados) |
| Parametros totales | 27.320.697.856 (~27,3B) |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1 (imatrix): Q2_K, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K; tambien se ofrecen cuantizaciones estaticas en repositorio aparte |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones i1/imatrix); fichero imatrix incluido para generar cuantizaciones propias |

## Arquitectura y entrenamiento

No se han publicado detalles sobre la arquitectura interna en la informacion disponible. La model card identifica el modelo como vision-language model, afinado con unsloth, y lo etiqueta como "abliterated" y "heretic", terminos que en la practica habitual designan ajustes que eliminan o atenuan mecanismos de rechazo en las respuestas. El modelo base es darkc0de/XORTRON-AgentRICO y el dataset de entrenamiento declarado es darkc0de/The-Mind-of-XORTRON.

El repositorio que nos ocupa no contiene el modelo original, sino sus cuantizaciones ponderadas con matriz de importancia (imatrix), generadas por mradermacher con la herramienta de cuantizacion de llama.cpp. La model card indica que los ficheros mmproj necesarios para la parte de vision, si existen, se alojan en el repositorio estatico mradermacher/XORTRON-AgentRICO-GGUF, no en este. No se dispone de informacion sobre volumen de tokens de entrenamiento, composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles, con etiquetas de plantilla de chat propias del modelo base.
- Procesamiento de imagen y texto (vision-language), siempre que se utilice el fichero mmproj correspondiente del repositorio estatico.
- Respuestas sin censura orientadas a contenido sensible, segun la declaracion explicita del autor ("uncensored", "toxic", "harmful").
- Compatibilidad con endpoints y text-generation-inference, segun las etiquetas del repositorio.
- Ejecucion local mediante llama.cpp y sus derivados al estar en formato GGUF.
- No se documentan capacidades de tool calling, agentes multi-paso, audio ni modo de razonamiento explicito.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el comportamiento de sistemas "abliterated" frente a modelos alineados, comparando tasas de rechazo y tipos de respuesta en condiciones controladas.
- Evaluacion de cuantizaciones: los distintos niveles i1 (de Q2_K a Q6_K) permiten medir la degradacion de calidad y perplexidad segun el tamano del fichero, usando el grafico de ikawrakow citado en la model card como referencia.
- Despliegue local de un modelo multimodal de ~27B: con cuantizaciones de 15,9-16,9 GB (Q4_K_S y Q4_K_M) puede ejecutarse en GPUs de consumo con 24 GB de VRAM, manteniendo la capacidad de analisis de imagenes si se carga el mmproj.
- Experimentacion con contenido creativo sin filtros: generacion de narrativa o dialogos en dominios donde los modelos alineados rechazan peticiones, siempre en entornos de prueba y con las advertencias de la seccion de limitaciones.
- Pruebas de robustez y red teaming: el caracter experimental y sin censura lo hace util como objetivo de pruebas para clasificadores de toxicidad y sistemas de moderacion.
- Prototipado de asistentes conversacionales en ingles sobre hardware modesto: la cuantizacion Q3_K_M (13,6 GB) cabe en GPUs de 16 GB y permite iterar rapidamente en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~11,0 GB (i1-Q2_K) hasta ~22,5 GB (i1-Q6_K); las opciones recomendadas por el autor son i1-Q4_K_M (~16,9 GB) e i1-Q4_K_S (~15,9 GB).
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 para las cuantizaciones Q4-Q5; A100/H100 para Q6_K con contexto largo o para servir a varios usuarios.
- GPU de consumo: si cabe en RTX 4090, RTX 3090 y, en cuantizaciones Q2/Q3, en tarjetas de 12-16 GB (RTX 4070 Ti, RTX 4080, RTX 4060 Ti 16 GB). Las cuantizaciones de 11-13 GB pueden requerir offload parcial a CPU en GPUs de 8-12 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; tambien text-generation-inference segun las etiquetas del repositorio, aunque la via natural es llama.cpp.
- Latencia y throughput: no disponibles; dependen del hardware y de la cuantizacion elegida. Como referencia general, un modelo denso de ~27B en Q4_K_M suele requerir 24 GB de VRAM para residir completo en GPU.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de sus cuantizaciones, por lo que la comparacion se limita a caracteristicas estructurales.

| Modelo | Parametros | Contexto | Vision | Licencia | Formato |
|---|---|---|---|---|---|
| XORTRON-AgentRICO-i1-GGUF | ~27,3B | no disponible | si (mmproj aparte) | no disponible | GGUF |
| darkc0de/XORTRON-AgentRICO (base) | ~27,3B | no disponible | si | no disponible | safetensors |
| mradermacher/XORTRON-AgentRICO-GGUF (estatico) | ~27,3B | no disponible | si | no disponible | GGUF |

No se identifican en la informacion proporcionada alternativas comparables con datos verificables de rendimiento.

## Limitaciones y advertencias

- Modelo explicitamente etiquetado como "uncensored", "abliterated", "toxic" y "harmful": puede generar contenido ofensivo, ilegal o peligroso sin filtros. No apto para produccion orientada al publico general.
- Etiqueta "not-for-all-anchored" en la model card: restringe su uso a audiencias adultas y contextos de investigacion.
- Licencia no disponible: no puede confirmarse el uso comercial; debe consultarse el repositorio del modelo base antes de cualquier despliegue productivo.
- Solo idioma ingles declarado; el rendimiento en castellano no esta garantizado.
- Riesgo elevado de alucinacion y de respuestas factualmente incorrectas, agravado por la falta de benchmarks publicados.
- Modelo experimental: sin garantias de estabilidad, soporte ni mantenimiento.
- La parte de vision requiere descargar los ficheros mmproj del repositorio estatico, no incluidos en este repositorio.
- El repositorio ocupa 218,6 GB en total; conviene descargar solo la cuantizacion necesaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/XORTRON-AgentRICO-i1-GGUF
- Modelo base: https://huggingface.co/darkc0de/XORTRON-AgentRICO
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/XORTRON-AgentRICO-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#XORTRON-AgentRICO-i1-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/darkc0de/The-Mind-of-XORTRON
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
