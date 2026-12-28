# mradermacher/RubricRM-8B-Judge-GGUF

## Resumen

RubricRM-8B-Judge-GGUF es la distribucion en formato GGUF del modelo RubricRM-8B-Judge de OpenRubrics, cuantizada y publicada por mradermacher. Se trata de un modelo de 8,19 mil millones de parametros orientado a tareas de evaluacion y juicio automatico (judge/reward model) en ingles, distribucion y evaluacion de respuestas generadas por modelos de lenguaje.

Esta publicacion concreta no es un modelo nuevo, sino una coleccion de cuantizaciones estaticas del checkpoint original en transformers, pensadas para su uso con llama.cpp, Ollama y otros runners compatibles con GGUF. El repositorio incluye 12 variantes de cuantizacion, desde Q2_K (3,4 GB) hasta f16 (16,5 GB), lo que permite desplegar el modelo en hardware de consumo.

Su relevancia actual radica en la popularidad creciente de los modelos juez para pipelines de RLHF, evaluacion de contenido y validacion automatica de respuestas, donde un juez de 8B cuantizado en Q4 supone un coste de despliegue muy inferior al de evaluaciones con modelos de mayor tamano o con APIs propietarias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer segun libreria transformers) |
| Parametros totales | 8.190.735.360 (8,19B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en safetensors dentro del ecosistema transformers |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del checkpoint base OpenRubrics/RubricRM-8B-Judge: la model card de la cuantizacion no especifica tipo de atencion, numero de capas, dimension de embeddings ni si emplea alguna innovacion como GQA o decodificacion especulativa. Solo se confirma que el modelo es compatible con la libreria transformers y que contiene 8,19 mil millones de parametros.

Tampoco se documentan el corpus de entrenamiento, la composicion del dataset, el numero de tokens vistos ni si se emplearon tecnicas de RLHF o DPO. La unica informacion relevante del proceso de generacion es que las cuantizaciones son estaticas, producidas a partir del checkpoint en formato Hugging Face (convert_type: hf), sin cuantizaciones ponderadas ni imatrix disponibles en el momento de la publicacion.

## Capacidades

- Evaluacion y juicio automatico de respuestas generadas por modelos de lenguaje, segun el proposito inferido del nombre del checkpoint base (RubricRM, rubric reward model) y su uso como juez.
- Generacion de texto en ingles.
- Integracion con pipelines de librerias compatibles con GGUF (llama.cpp, Ollama y afines).
- Compatibilidad con endpoints (etiqueta endpoints_compatible en el Hub).
- Soporte de tool calling, function calling, agentes o razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el modelo esta etiquetado solo en ingles.
- Capacidades de vision, audio o modo reflexivo (thinking): no disponibles.

## Casos de uso

- Evaluacion automatica de respuestas en pipelines de RLHF: el modelo actua como juez para puntuar salidas de un modelo generador y alimentar el bucle de recompensa, con coste de despliegue reducido al correr en cuantizacion Q4 (~5 GB).
- Validacion de calidad en sistemas RAG: se puede invocar el juez para verificar que la respuesta generada es fiel al contexto recuperado antes de mostrarla al usuario.
- Filtrado de contenido en produccion: el modelo puntua respuestas candidatas y descarta las que no cumplen los criterios, reduciendo el volumen que llega a revision humana.
- Benchmarking interno de modelos: comparar generaciones de distintos modelos frente a un juez local sin depender de APIs externas.
- Seleccion de mejores respuestas (best-of-N): dados varios candidatos generados en paralelo, el juez elige la mejor salida para reducir latencia o mejorar la calidad final.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en local con llama.cpp u Ollama, evita enviar conversaciones o datasets de evaluacion a servicios en la nube.
- Generacion de datos sinteticos de entrenamiento: usar el juez para etiquetar ejemplos de alta calidad en un dataset previo a un ajuste supervisado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (peso del archivo, sumando margen de contexto):
  - Q2_K: ~3,4 GB de pesos; ~4 GB de VRAM con contexto corto.
  - Q4_K_M: ~5,1 GB de pesos; ~6 GB de VRAM, calidad recomendada.
  - Q8_0: ~8,8 GB de pesos; ~10 GB de VRAM.
  - f16: ~16,5 GB de pesos; ~18 GB de VRAM.
- GPU recomendadas:
  - Consumer: RTX 3060 12 GB, RTX 4070, RTX 4090 (24 GB) permiten cargar Q4_K_M, Q5 y Q8_0 sin problemas.
  - Profesional: A100 40/80 GB, H100, L40S para despliegues en produccion con f16 o multiples instancias.
- Cabe en GPU de consumo: si, desde GPUs de 8-12 GB (Q2-K/Q3) hasta 24 GB para Q8_0.
- Opciones de despliegue: llama.cpp, Ollama, y runners compatibles con GGUF. TGI y vLLM no estan confirmados para esta publicacion al no ser formatos nativos GGUF; para usar vLLM o TGI conviene el checkpoint original en transformers del autor OpenRubrics.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de informacion consolidada sobre modelos juez comparables en la documentacion proporcionada. Como referencia descriptiva, el modelo se puede comparar con el propio checkpoint base OpenRubrics/RubricRM-8B-Judge: misma arquitectura y parametros, pero en formato safetensors y sin cuantizar, frente a esta publicacion GGUF con 12 variantes de bit-width. Otros modelos juez de 7-8B (por ejemplo, familias conocidas de reward models de 7-8B) no se pueden comparar con numeros al no haber benchmark disponible.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| RubricRM-8B-Judge-GGUF (esta publicacion) | 8,19B | no disponible | no disponible | GGUF | mradermacher |
| OpenRubrics/RubricRM-8B-Judge (base) | 8,19B | no disponible | no disponible | safetensors | OpenRubrics |
| Otros modelos juez 7-8B | comparativa no disponible | no disponible | no disponible | varios | varios |

## Limitaciones y advertencias

- La model card no documenta la licencia del modelo base ni de esta cuantizacion; antes de uso comercial debe consultarse la ficha de OpenRubrics/RubricRM-8B-Judge.
- El modelo esta etiquetado solo en ingles: no hay evidencia de rendimiento en castellano u otros idiomas.
- Al ser un modelo juez, tiene riesgo de alucinacion en forma de puntuaciones o razonamientos de evaluacion inconsistentes; conviene calibrarlo con un conjunto de validacion propio.
- La cuantizacion Q2_K y Q3_K_M pierden calidad segun el propio autor ("lower quality"), por lo que no son recomendables en entornos de produccion sensibles a la precision.
- No hay informacion sobre sesgos conocidos, longitud de contexto maxima ni datos de entrenamiento; hay que asumir un contexto limitado por defecto.
- No se publican benchmarks que respalden el rendimiento frente a alternativas, lo que dificulta su eleccion para produccion sin validacion propia.
- Las cuantizaciones ponderadas (imatrix) no estan disponibles en el momento de la publicacion; el autor indica que pueden solicitarse.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/RubricRM-8B-Judge-GGUF
- Modelo base: https://huggingface.co/OpenRubrics/RubricRM-8B-Judge
- Listado de cuantizaciones (overview): https://hf.tst.eu/model#RubricRM-8B-Judge-GGUF
- Guia de uso de GGUF referenciada: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Grafica comparativa de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Peticiones de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
- Empresa del autor de cuantizaciones: https://www.nethype.de/
