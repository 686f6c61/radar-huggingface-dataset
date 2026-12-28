# mradermacher/Qwen3-8B-Uncensored-GGUF

## Resumen

Qwen3-8B-Uncensored-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo Qwen3-8B-Uncensored, producida por el usuario mradermacher a partir del checkpoint original de hletrd. El modelo subyacente es una variante de Qwen3 de 8B parametros en la que se ha aplicado un proceso de abliteration para eliminar las capas de rechazo del modelo original, orientada a entornos de investigacion y despliegue local sin las restricciones de seguridad alineadas de serie.

El repositorio ofrece 12 cuantizaciones estaticas que cubren desde Q2_K (3,4 GB) hasta f16 (16,5 GB), con opciones intermedias Q4_K_M e IQ4_XS pensadas para GPU de consumo. La relevancia de esta publicacion radica en que facilita ejecutar un modelo de 8B sin censura en hardware modesto mediante llama.cpp, Ollama o vLLM, con compatibilidad con la API de endpoints del Hub.

El modelo hereda la arquitectura y el entrenamiento de Qwen3 en su variante de 8.190.735.360 parametros totales, pero no se dispone en la informacion proporcionada de detalles sobre la longitud de contexto, los idiomas completos o las capacidades especificas declaradas por el autor base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3), derivada mediante abliteration del checkpoint original |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (segun metadatos de la model card); no disponibles el resto |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien disponibles variantes i1 en el repo Qwen3-8B-Uncensored-i1-GGUF) |

## Arquitectura y entrenamiento

El modelo es una derivacion de Qwen3-8B (arquitectura transformer densa de 8,19 mil millones de parametros) transformada por el autor hletrd mediante tecnicas de abliteration: se identifican y modulan las direcciones del espacio de activaciones responsables de los comportamientos de rechazo, de modo que el modelo deja de negarse a responder ante segun que peticiones. No se dispone de informacion sobre el numero de tokens usados en el proceso, la composicion del dataset ni la posible aplicacion de RLHF o DPO adicional.

mradermacher ha generado las cuantizaciones GGUF a partir del checkpoint original en formato transformers, con una version 2 del proceso de cuantizacion y conversiones del tipo hf. Adicionalmente, el autor mantiene un repositorio paralelo con cuantizaciones ponderadas imatrix (i1-GGUF), que suelen ofrecer mejor perplejidad a igual tamano comprimido respecto a las cuantizaciones estaticas de este repositorio.

## Capacidades

- Generacion de texto conversacional en ingles, con plantilla de chat heredada de Qwen3.
- Razonamiento en varios pasos, sujeto al modo de pensamiento del progenitor Qwen3 (no confirmado en la documentacion de esta derivacion).
- Generacion y comprension de codigo, heredada del checkpoint Qwen3-8B.
- Matemáticas y problemas cuantitativos, en la medida de las capacidades del modelo base.
- Funcionamiento sin filtros de rechazo alineados (abliterated), orientado a contenido que el modelo original censura.
- Compatibilidad con vLLM y con la API de endpoints del Hub (etiqueta endpoints_compatible).
- No se declaran capacidades de vision, audio ni tool calling especificas en la model card.

## Casos de uso

- Investigacion en seguridad de IA: ejecutar el modelo en local para estudiar como varia la distribucion de respuestas cuando se eliminan las capas de rechazo, comparando con Qwen3-8B original.
- Generacion creativa sin filtros: escritura de ficcion, guiones o contenidos que el modelo alineado rechazaria, usando la cuantizacion Q5_K_M o Q6_K para mayor calidad.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye 12 variantes aptas para medir perplejidad y calidad percibida en cada formato, con Q4_K_M como opcion recomendada por el autor.
- Despliegue en portatil o estacion de trabajo con GPU modesta: Q4_K_S (4,9 GB) o Q4_K_M (5,1 GB) caben en GPUs de 8 GB de VRAM y se ejecutan via llama.cpp u Ollama.
- Prototipado de asistentes conversacionales en ingles: el modelo acepta turnos multi-turno con la plantilla de chat de Qwen3, aunque la longitud de contexto no esta documentada en esta ficha.
- Pipeline de inferencia en servidor con vLLM: la etiqueta vllm y endpoints_compatible permiten exponer una API compatible con OpenAI para pruebas internas.
- Analisis de sesgos y red teaming: como modelo abliterado, resulta util para red teams que necesitan generar respuestas adversarias sin que el modelo se niegue sistematicamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun tamano de cuantizacion): entre 3,4 GB (Q2_K) y 16,5 GB (f16); Q4_K_M ronda los 5,1 GB de pesos mas la cache KV.
- GPU recomendadas: A100, H100 o L40S para despliegue en servidor; RTX 4090 (24 GB) para f16 o Q8_0 sin problemas.
- GPU de consumo: Q4_K_M (5,1 GB) y Q5_K_M (6,0 GB) caben en RTX 3060/4060 de 8 GB; Q8_0 (8,8 GB) requiere 12 GB o mas (RTX 4070 Ti, 4080, 3090).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, vLLM (etiqueta vllm y endpoints_compatible), y transformers para los pesos f16.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el autor recomienda Q4_K_S y Q4_K_M como opciones rapidas y Q8_0 como mejor calidad manteniendo velocidad aceptable.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato principal |
|---|---|---|---|---|
| Qwen3-8B-Uncensored-GGUF (este) | 8,19B | no disponible | Apache 2.0 | GGUF |
| Qwen3-8B-Uncensored (hletrd) | 8,19B | no disponible | Apache 2.0 | safetensors |
| Qwen3-8B-Uncensored-i1-GGUF (mradermacher) | 8,19B | no disponible | Apache 2.0 | GGUF (imatrix) |

No se dispone de datos de rendimiento comparativo ni de otros modelos abliterados en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion: como cualquier modelo de 8B, puede inventar hechos o citas; no se han publicado evaluaciones de fidelidad en esta derivacion.
- Sin filtros de seguridad: la abliteration elimina los mecanismos de rechazo, por lo que el modelo puede generar contenido inseguro, ilegal o danino. No es apto para productos de cara al usuario final sin moderacion externa.
- Degradacion de calidad: la abliteration tiende a reducir puntuaciones en benchmarks estandar respecto al Qwen3-8B original; no hay datos publicados que cuantifiquen esa caida.
- Idiomas: la model card declara solo ingles; el soporte de otros idiomas de Qwen3 no esta confirmado en esta derivacion.
- Contexto: la longitud de contexto no esta documentada en esta informacion; comprobar la configuracion del progenitor Qwen3 antes de desplegar.
- Licencia Apache 2.0 permite uso comercial, pero el heredero del modelo asume la responsabilidad de moderar las salidas en entornos productivos.
- Algunas cuantizaciones estan marcadas por el autor como de calidad reducida (Q3_K_M); no son recomendables para produccion.
- Los copys del tarjeta original citan FAQ y documentacion de TheBloke, relevantes solo para uso con llama.cpp; no describen capacidades del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/mradermacher/Qwen3-8B-Uncensored-GGUF
- Modelo base cuantizado: https://huggingface.co/hletrd/Qwen3-8B-Uncensored
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Qwen3-8B-Uncensored-i1-GGUF
- Pagina de resumen del autor: https://hf.tst.eu/model#Qwen3-8B-Uncensored-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Referencia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del autor: https://www.nethype.de/
