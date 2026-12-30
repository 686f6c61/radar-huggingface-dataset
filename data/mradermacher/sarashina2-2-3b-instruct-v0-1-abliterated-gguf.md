# mradermacher/sarashina2.2-3b-instruct-v0.1-abliterated-GGUF

## Resumen
`mradermacher/sarashina2.2-3b-instruct-v0.1-abliterated-GGUF` es el repositorio de cuantizaciones GGUF generadas por mradermacher a partir del modelo `pimolabs/sarashina2.2-3b-instruct-v0.1-abliterated`, una version "abliterated" (con la direccion de rechazo suprimida mediante tecnicas de abliteration) de la familia Sarashina 2.2 de 3B instruct. El autor de las cuantizaciones es mradermacher (nethype GmbH), que produce conversiones GGUF estaticas listas para su uso en `llama.cpp` y ecosistemas compatibles.

El modelo base cuenta con aproximadamente 3.355.609.600 parametros y esta orientado a uso conversacional e investigacion sobre comportamiento de rechazo (`refusal-direction`, `uncensored`, `research`). Su relevancia practica radica en que ofrece una version de ~3B sin mecanismos de negativa para estudiar alineacion y sesgos, con 12 cuantizaciones distintas (desde Q2_K de 1,4 GB hasta f16 de 6,8 GB) que permiten desplegarlo en hardware muy modico.

El repositorio declarado ocupa 30,1 GB en total y esta publicado bajo licencia MIT. No dispone de pipeline declarado en el Hub, no registra descargas ni likes en el momento de la consulta (2026-12-30) y el unico idioma declarado en la metadata es `en`.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (arquitectura exacta no disponible en la informacion proporcionada) |
| Parametros totales | 3.355.609.600 |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 y f16 (16 bpw) |
| Idiomas soportados | `en` (unico declarado) |
| Licencia | MIT |
| Formato de pesos | GGUF (cuantizaciones estaticas, `quantize_version: 2`, `convert_type: hf`) |

## Arquitectura y entrenamiento
El repositorio no contiene informacion sobre la arquitectura interna del modelo base (capas, dimensiones, mecanismo de atencion ni ventana de contexto). Por los metadatos del Hub y la nomenclatura (Sarashina 2.2 instruct, 3B) se trata de un modelo de lenguaje denso de aproximadamente 3.355 millones de parametros, ajustado para instrucciones y publicado por pimolabs, pero los detalles concretos de arquitectura y entrenamiento no estan disponibles en la informacion proporcionada.

Lo que si documenta la model card es el proceso de cuantizacion: mradermacher genera cuantizaciones estaticas con `quantize_version: 2` y `output_tensor_quantised: 1` a partir de los pesos HF del modelo base. Indica que las cuantizaciones ponderadas/imatrix no estaban disponibles en el momento de la publicacion y que podrian solicitarse mediante discusion comunitaria. El prefijo `abliterated` indica que el modelo base ha sido modificado para suprimir la direccion de rechazo (abliteration), y los tags `refusal-direction`, `uncensored` y `not-for-all-audiences` refuerzan ese proposito. No se detalla el dataset de entrenamiento, el numero de tokens, ni si hubo RLHF o DPO.

## Capacidades
- Generacion de texto conversacional en ingles (unico idioma declarado).
- Modelo de tipo instruct, destinado a seguir instrucciones y mantener conversaciones.
- Comportamiento "abliterated": ausencia o supresion de mecanismos de rechazo, orientado a investigacion sobre direccion de rechazo y alineacion.
- Cuantizaciones GGUF listas para inferencia local en `llama.cpp` y derivados.
- Capacidades explicitas de tool calling, function calling, agentes, vision, audio, razonamiento multi-paso o modo thinking: no disponibles en la informacion proporcionada.
- Capacidades multimodales, matematicas o de codigo especificas: no disponibles en la informacion proporcionada.

## Casos de uso
- Investigacion sobre alineacion y rechazo: comparar las respuestas del modelo con y sin abliteration para estudiar la direccion de rechazo en modelos de 3B, aprovechando los tags `research` y `refusal-direction`.
- Evaluacion de seguridad de filtros de contenido: usar el modelo como generador adversarial controlado para probar clasificadores y guardrails propios, dado que no aplica rechazo.
- Inferencia local en equipos modestos: las cuantizaciones Q4_K_M (2,2 GB) y Q4_K_S (2,1 GB) permiten ejecutar el modelo en portatiles consumer sin GPU dedicada.
- Pruebas de red teaming en pipelines de moderacion: generar contenido de estudio para calibrar detectores de toxicidad o de contenido sensible.
- Experimentos de cuantizacion: comparar la degradacion entre Q2_K (1,4 GB) y Q8_0 (3,7 GB) usando las 12 variantes publicadas para medir perplejidad y calidad.
- Prototipado conversacional en ingles en entornos con restricciones de VRAM, por ejemplo en Raspberry Pi o mini-PC con CPU AVX2 mediante `llama.cpp`.
- Reproducibilidad de evaluaciones academicas sobre modelos "uncensored" de 3B, sirviendo como referencia cuantizada del modelo base `pimolabs/sarashina2.2-3b-instruct-v0.1-abliterated`.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: entre ~1,4 GB (Q2_K) y ~3,7 GB (Q8_0) para pesos en GPU; sumar el espacio de la cache KV, cuyo tamano depende de la longitud de contexto (no disponible).
- Cuantizacion recomendada por el autor: Q4_K_S (2,1 GB) o Q4_K_M (2,2 GB), marcadas como "fast, recommended".
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, cualquier GPU consumer con 4 GB o mas de VRAM puede alojar las cuantizaciones Q4/Q5, y con 8 GB se cubre Q8_0 o f16.
- Cabe en GPU consumer: si. Con Q4_K_M (~2,2 GB) entra holgadamente en GTX 1650, RTX 3050, RTX 4060, RTX 4090 y similares; incluso en iGPU con memoria unificada.
- Despliegue: `llama.cpp` (formato nativo GGUF), Ollama, LM Studio, llama-cpp-python y servidores compatibles con GGUF. El repo tambien declara `endpoints_compatible` y `transformers` como libreria, aunque los GGUF no se cargan directamente con transformers sin conversor.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `mradermacher/sarashina2.2-3b-instruct-v0.1-abliterated-GGUF` | ~3,36B | No disponible | MIT | GGUF (12 quants) | Abliterated, solo `en`, orientado a investigacion |
| `pimolabs/sarashina2.2-3b-instruct-v0.1-abliterated` | ~3,36B | No disponible | No disponible en la info proporcionada | Pesos HF | Modelo base sobre el que se generan las cuantizaciones |
| Sarashina 2.2 3B instruct (sin abliterar) | ~3,36B | No disponible | No disponible en la info proporcionada | Pesos HF / GGUF | Version alineada, no incluida en la informacion proporcionada |
| Otros modelos 3B abliterated de la comunidad | ~3B | No disponible | Variable | GGUF | Categoria generica; no se dispone de comparativa numerica |

No disponible una comparativa con benchmarks cuantitativos por ausencia de datos publicados en la informacion proporcionada.

## Limitaciones y advertencias
- Modelo "abliterated": el autor lo etiqueta como `uncensored`, `not-for-all-audiences` y `refusal-direction`, por lo que puede generar contenido sensible o inapropiado sin rechazo. No es apto para produccion orientada al publico general sin capas de filtrado adicionales.
- Riesgo elevado de alucinacion: al tratarse de un modelo de ~3B, la fidelidad factual es limitada; combinado con la ausencia de rechazo, aumenta el riesgo de respuestas erroneas presentadas con seguridad.
- Idioma: la metadata solo declara `en`. El rendimiento en castellano no esta garantizado ni documentado.
- Longitud de contexto desconocida: no se especifica la ventana maxima, por lo que no debe asumirse un contexto largo en produccion.
- Licencia MIT: permite uso comercial segun el texto de la licencia, pero el propio autor marca el modelo como destinado a investigacion y "not-for-all-audiences"; conviene revisar la model card del modelo base `pimolabs/sarashina2.2-3b-instruct-v0.1-abliterated` para conocer terminos adicionales.
- Cuantizaciones de baja precision: Q2_K y Q3_K_S/M/L degradan notablemente la calidad; el propio autor marca Q3_K_M como "lower quality".
- No dispone de pipeline declarado en el Hub ni de descargas/likes, lo que sugiere un modelo poco validado por la comunidad.
- Ausencia de informacion sobre datos de entrenamiento, sesgos conocidos y evaluaciones de seguridad: no puede certificarse su comportamiento en dominios regulados.
- Las cuantizaciones ponderadas/imatrix no estaban disponibles; no consta una evaluacion de perplejidad por variante.

## Enlaces
- Repositorio GGUF: https://huggingface.co/mradermacher/sarashina2.2-3b-instruct-v0.1-abliterated-GGUF
- Modelo base: https://huggingface.co/pimolabs/sarashina2.2-3b-instruct-v0.1-abliterated
- Listado y descarga de cuantizaciones: https://hf.tst.eu/model#sarashina2.2-3b-instruct-v0.1-abliterated-GGUF
- Solicitudes de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de comparativa de cuants de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Web del autor: https://www.nethype.de/
