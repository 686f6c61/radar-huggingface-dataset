# lingwy/Huihui-Qwen3.5-4B-abliterated-GGUF

## Resumen

Huihui-Qwen3.5-4B-abliterated-GGUF es la version cuantizada en formato GGUF del modelo Huihui-Qwen3.5-4B-abliterated, una variante "abliterated" (con las direcciones de rechazo suprimidas mediante la tecnica de abliteration) del Qwen3.5 de 4B de Alibaba. El repositorio lo publica lingwy, aunque las conversiones estan atribuidas a mradermacher, que es el autor de las cuantizaciones estaticas y de las versiones con imatrix. El modelo base tiene 4.205.751.296 parametros y se distribuye bajo licencia Apache 2.0.

El modelo esta pensado para inferencia local en equipos de consumo: las cuantizaciones GGUF permiten ejecutarlo desde 1,9 GB (Q2_K) hasta 8,5 GB (f16), junto con dos ficheros mmproj (visor multimodal) opcionales. Al proceder de un modelo abliterated, su principal atractivo es que reduce los rechazos del modelo original, algo relevante para investigacion sobre alineacion, red teaming y aplicaciones creativas sin capas de censura impuestas por el autor original.

La ficha se basa unicamente en los metadatos del Hub y en la model card del repositorio; no se dispone de informacion sobre arquitectura interna, contexto, datos de entrenamiento ni benchmarks del modelo original Qwen3.5-4B, por lo que esos apartados quedan explicitamente marcados como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla en la informacion disponible) |
| Parametros totales | 4.205.751.296 (~4,2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj en Q8_0 y f16; imatrix i1 disponibles en repo separado |
| Idiomas soportados | Ingles (segun metadatos) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Tamano del repositorio | 39,7 GB |
| Modelo base | huihui-ai/Huihui-Qwen3.5-4B-abliterated |
| Libreria | transformers |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del Qwen3.5-4B original ni del proceso de abliteration aplicado por huihui-ai. Los metadatos indican unicamente que se trata de un transformer de aproximadamente 4,2B de parametros, con soporte multimodal (existen ficheros mmproj de 0,5 GB en Q8_0 y 0,8 GB en f16, lo que sugiere capacidad de vision).

El proceso de cuantizacion lo realizo mradermacher con su pipeline estandar (quantize_version 2, salida en formato hf convertida a GGUF). El repo ofrece cuantizaciones estaticas y un repositorio aparte con cuantizaciones ponderadas por imatrix (i1-GGUF), que suelen conservar mejor la calidad por tamano que las cuantizaciones estaticas equivalentes. No hay informacion sobre el dataset de entrenamiento, tokens procesados ni tecnicas de alineacion del modelo base.

## Capacidades

- Generacion de texto conversacional en ingles (pipeline conversacional segun tags).
- Capacidad multimodal indicada por la presencia de ficheros mmproj (visor), aunque no se documenta el tipo exacto (vision, audio u otro).
- Modelo abliterated: suprime las capas de rechazo del modelo original, lo que reduce la negativa a responder solicitudes filtradas.
- Compatible con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de tool calling, razonamiento multi-paso ni modo de pensamiento en la informacion disponible.

## Casos de uso

- Investigacion sobre alineacion y red teaming: el modelo permite estudiar el comportamiento de un LLM sin capas de rechazo, comparando sus respuestas con las del Qwen3.5-4B original para evaluar el impacto de la abliteration.
- Generacion creativa sin censura: escritura de ficcion, guiones o narrativa con tematicas sensibles que habitualmente el modelo original rechaza, ejecutandose en local con llama.cpp.
- Despliegue local en equipos de consumo: con la cuantizacion Q4_K_M (2,8 GB) el modelo cabe en cualquier GPU consumer de 8 GB o en CPU con 4 GB de RAM, lo que permite probarlo sin infraestructura cloud.
- Prototipado de aplicaciones conversacionales: el tag `endpoints_compatible` y el formato GGUF facilitan desplegarlo en Ollama o llama.cpp y exponerlo mediante una API compatible con OpenAI para pruebas de conceptos.
- Analisis multimodal ligero: usando los ficheros mmproj (0,5-0,8 GB) junto con la cuantizacion del modelo se puede procesar imagenes en local, aunque la calidad y el tipo de tarea no estan documentados.
- Educacion y demostraciones tecnicas: por su tamano reducido (1,9 GB en Q2_K) es adecuado para analizar en clase como funciona la cuantizacion GGUF y los efectos de la abliteration en la distribucion de respuestas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Ni la model card del repositorio ni los metadatos del Hub incluyen datos de MMLU, HumanEval, GSM8K ni de ninguna otra evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del fichero GGUF mas un margen para el contexto activo. Q4_K_M (2,8 GB) requiere en torno a 3,5-4 GB de VRAM; Q8_0 (4,6 GB) en torno a 5-5,5 GB; f16 (8,5 GB) en torno a 10 GB.
- Cuantizaciones minimas: Q2_K (1,9 GB) y Q3_K_S (2,2 GB) caben en GPUs consumer de 4 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer de 8 GB o mas (RTX 3060 Ti, RTX 4060 Ti 16 GB, RTX 4090) ejecuta Q6_K y Q8_0 con comodidad; GPUs de datacenter (A100, H100) no son necesarias y estan sobredimensionadas para este modelo.
- Tambien es viable en CPU con llama.cpp o Ollama, con al menos 4-8 GB de RAM segun cuantizacion.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF. El tag `transformers` indica que el repo tambien se puede cargar mediante la libreria transformers si se usa un backend que soporte GGUF.
- Latencia y throughput: no se han publicado cifras en la informacion disponible.
- Nota: si se usa la capacidad multimodal hay que sumar 0,5-0,8 GB de VRAM adicionales para el fichero mmproj.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| lingwy/Huihui-Qwen3.5-4B-abliterated-GGUF | ~4,2B | no disponible | GGUF | Apache 2.0 | Cuantizaciones estaticas de huihui-ai/Huihui-Qwen3.5-4B-abliterated |
| mradermacher/Huihui-Qwen3.5-4B-abliterated-GGUF | ~4,2B | no disponible | GGUF | Apache 2.0 | Fuente original de las conversiones; incluye mmproj |
| mradermacher/Huihui-Qwen3.5-4B-abliterated-i1-GGUF | ~4,2B | no disponible | GGUF (imatrix) | Apache 2.0 | Cuantizaciones ponderadas por imatrix, mayor calidad por tamano |
| huihui-ai/Huihui-Qwen3.5-4B-abliterated | ~4,2B | no disponible | safetensors | Apache 2.0 | Modelo base sin cuantizar |

No hay datos de benchmarks que permitan comparar el rendimiento real entre estas variantes; las diferencias se limitan al formato y al metodo de cuantizacion.

## Limitaciones y advertencias

- Al ser un modelo abliterated, se ha reducido deliberadamente la capacidad de rechazo, lo que aumenta el riesgo de generar contenido sensible o inapropiado sin advertencias. No es adecuado para aplicaciones orientadas al publico general sin filtros adicionales.
- Riesgo de alucinacion no evaluado; no se han publicado benchmarks de fidelidad factual.
- Idiomas: los metadatos solo indican ingles; el soporte de castellano no esta documentado, aunque el modelo original Qwen es multilingue.
- La longitud de contexto no esta documentada en la informacion disponible, por lo que no se puede garantizar el manejo de conversaciones largas.
- El proceso de abliteration puede degradar el rendimiento general del modelo en comparacion con el Qwen3.5-4B original, pero no hay datos para cuantificar esta perdida.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S) tienen perdida de calidad significativa; se recomienda Q4_K_M o superior para uso real.
- Aunque la licencia es Apache 2.0, el uso comercial debe respetar las condiciones de la misma y las del modelo original Qwen3.5-4B.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion de la comunidad sobre su funcionamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lingwy/Huihui-Qwen3.5-4B-abliterated-GGUF
- Modelo base (sin cuantizar): https://huggingface.co/huihui-ai/Huihui-Qwen3.5-4B-abliterated
- Repositorio original de cuantizaciones de mradermacher: https://huggingface.co/mradermacher/Huihui-Qwen3.5-4B-abliterated-GGUF
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Huihui-Qwen3.5-4B-abliterated-i1-GGUF
- Pagina de vision general de cuantizaciones: https://hf.tst.eu/model#Huihui-Qwen3.5-4B-abliterated-GGUF
- Licencia del modelo original Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
- Guia de uso de ficheros GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
