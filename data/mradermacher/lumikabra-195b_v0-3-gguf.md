# mradermacher/lumikabra-195B_v0.3-GGUF

## Resumen

lumikabra-195B_v0.3 es un modelo de lenguaje de gran escala (195 000 millones de parametros segun el nombre del checkpoint) publicado por el usuario schnapper79 y del que esta ficha documenta la cuantizacion GGUF realizada por mradermacher. El modelo se genero mediante mergekit, es decir, es el resultado de una fusion de pesos de otros modelos, y el repositorio de cuantizaciones incluye ficheros estaticos en distintos niveles de compresion para su uso con llama.cpp y herramientas compatibles.

La ficha corresponde a la variante GGUF, que redistribuye el checkpoint original en formatos que van de Q2_K (71,7 GB) a Q8_0 (206,9 GB), todos ellos divididos en ficheros multiparte. El modelo esta etiquetado unicamente en ingles y su licencia es la Mistral AI Research Licence (MRL-0.1), lo que condiciona el uso comercial.

Su relevancia practica es limitada pero especifica: permite ejecutar en local, con cuantizaciones de 2 a 8 bits, un modelo de 195B que en precision completa requeriria hardware muy superior, y ofrece una alternativa de despliegue via llama.cpp/Ollama frente a la carga en transformers del checkpoint original. No se dispone de informacion publicada sobre arquitectura interna, contexto, datos de entrenamiento ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla la configuracion; ficha etiquetada con transformers y mergekit) |
| Parametros totales | 195B (segun denominacion del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estaticas); versiones ponderadas/imatrix en repositorio separado i1-GGUF |
| Idiomas soportados | Ingles (en) |
| Licencia | Mistral AI Research Licence (MRL-0.1) |
| Formato de pesos | GGUF (multiparte); checkpoint original en transformers |

Tamano del repositorio GGUF: 1320,2 GB en total.

## Arquitectura y entrenamiento

No se han publicado detalles de la arquitectura interna, el numero de capas, el tipo de atencion ni si se trata de un modelo denso o MoE. Las etiquetas del repositorio incluyen `mergekit`, lo que indica que el modelo base original fue generado por fusion de pesos de otros modelos, pero no se especifica el metodo de merge, los modelos de origen ni sus proporciones. Tampoco se indica la longitud de contexto nativa del modelo.

Respecto al entrenamiento y ajuste, no hay informacion disponible sobre volumen de tokens, composicion del dataset, tecnicas de alineado (RLHF, DPO) ni innovaciones tecnicas. El trabajo de mradermacher consiste exclusivamente en la cuantizacion del checkpoint original: la model card indica cuantizacion estatica con `quantize_version: 2` y el tensor de salida cuantizado, y remite a un repositorio i1-GGUF para variantes con imatrix. El autor incluye la recomendacion habitual de preferir cuantizaciones IQ de tamano comparable a las no-IQ.

## Capacidades

- Generacion de texto en ingles, capacidad inferida por el tipo de modelo; no se documentan tareas evaluadas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Multilingue: no; el modelo esta etiquetado solo en ingles.
- Capacidades especiales (vision, audio, modo de razonamiento): no disponibles.
- Compatilibidad declarada: `endpoints_compatible` en las etiquetas del repositorio.
- Uso con llama.cpp mediante ficheros GGUF multiparte, con instrucciones de concatenacion remitidas a los README de TheBloke.

## Casos de uso

- Inferencia local de un modelo de 195B en hardware de estacion de trabajo: el formato GGUF permite cargar la cuantizacion Q2_K (71,7 GB) en un servidor con 4 GPU de 24 GB o 2 de 48 GB, evitando la carga en precision completa del checkpoint original.
- Servicios en entornos con aceleradores Apple Silicon: las cuantizaciones Q2_K a Q4_K_M son las unicas opciones realisticas para ejecutar un modelo de este tamano en memoria unificada de 64 a 256 GB mediante llama.cpp.
- Evaluacion comparativa de tecnicas de cuantizacion: la disponibilidad de 11 cuantizaciones estaticas y un repositorio i1 aparte permite medir la perdida de perplejidad entre Q2_K y Q8_0 sobre el mismo checkpoint base.
- Pipelines de investigacion con restricciones de licencia: la MRL-0.1 encaja en entornos academicos y de investigacion no comercial, que es el marco de uso que la licencia contempla.
- Despliegue en nodos sin acceso a infraestructura de transformadores: al ser `endpoints_compatible` y estar en GGUF, el modelo se integra con servidores de inferencia basados en llama.cpp.
- Prototipado de asistentes en ingles: con contexto e instrucciones segun la plantilla del modelo base, aunque no hay datos que permitan validar calidad o ventana de contexto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada (solo pesos, sin overhead de KV cache): 71,7 GB (Q2_K), 83,9 GB (Q3_K_S), 93,8 GB (Q3_K_M), 102,5 GB (Q3_K_L), 104,8 GB (IQ4_XS), 110,4 GB (Q4_K_S), 116,3 GB (Q4_K_M), 133,9 GB (Q5_K_S), 137,3 GB (Q5_K_M), 159,7 GB (Q6_K), 206,9 GB (Q8_0).
- GPU recomendadas: reparto en 4 x A100 80 GB, 2 x H100 80 GB o 1 x H200 para Q5_K_M/Q6_K; 4 x RTX 4090 24 GB (96 GB) para Q2_K a Q3_K_M con overhead reducido.
- No cabe en una GPU de consumo individual: incluso Q2_K exige 71,7 GB de pesos, por encima de la VRAM de una RTX 4090 (24 GB). Si es posible con varias GPU de consumo con tensor split en llama.cpp, o con sistemas de memoria unificada de 128 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama y otros servidores basados en GGUF; para el checkpoint original en transformers, vLLM o TGI solo con hardware de muy alta capacidad.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| lumikabra-195B_v0.3 (esta ficha, GGUF) | 195B | no disponible | Mistral AI Research Licence (MRL-0.1) | GGUF multiparte | Fusion mergekit, solo ingles |
| Checkpoint original schnapper79/lumikabra-195B_v0.3 | 195B | no disponible | Mistral AI Research Licence (MRL-0.1) | transformers | Precision sin cuantizar |
| mradermacher/lumikabra-195B_v0.3-i1-GGUF | 195B | no disponible | Mistral AI Research Licence (MRL-0.1) | GGUF con imatrix | Cuantizacion ponderada |
| Otros modelos de ~180-200B | no disponible | no disponible | no disponible | no disponible | No hay datos comparables en la informacion proporcionada |

No se dispone de cifras de rendimiento para establecer una comparativa cuantitativa con modelos de la misma categoria.

## Limitaciones y advertencias

- Licencia MRL-0.1 (Mistral AI Research Licence): restringe el uso comercial; revisar los terminos completos antes de cualquier despliegue en produccion.
- Idioma: etiquetado unicamente en ingles; no hay evidencia de calidad en castellano ni en otros idiomas.
- Alucinacion: al desconocerse los datos de entrenamiento y no haber benchmarks, el riesgo de alucinacion no puede acotarse empiricamente.
- Modelo generado por mergekit: los merges de pesos pueden producir degradaciones dificiles de predecir, y no hay evaluacion publicada del checkpoint base.
- Longitud de contexto desconocida: no debe asumirse una ventana superior a la de los modelos de origen, que no se enumeran.
- Cuantizaciones Q2_K y Q3: el propio autor advierte de calidad reducida en Q3_K_M y remite a graficas de perplejidad; en Q2_K la perdida es mayor.
- Repositorio grande (1320,2 GB): las 11 cuantizaciones se reparten en ficheros de 2 a 5 partes que deben concatenarse antes de cargarlas; no descargar todas si solo se necesita una.
- Codigo de ejemplo del repo (formato de prompt): al ser una fusion, la plantilla de chat correcta no esta especificada; debe tomarse del modelo base.
- Sin descargas ni likes registrados en el momento de consulta: no hay evidencia comunitaria de validacion practica.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/lumikabra-195B_v0.3-GGUF
- Modelo base: https://huggingface.co/schnapper79/lumikabra-195B_v0.3
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/lumikabra-195B_v0.3-i1-GGUF
- Vista de ficheros y descargas: https://hf.tst.eu/model#lumikabra-195B_v0.3-GGUF
- Licencia MRL-0.1: https://mistral.ai/licenses/MRL-0.1.md
- Peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de perplejidad por tipo de cuantizacion: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
