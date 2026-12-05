# mradermacher/Goodfellows-26B-A5.2B-GGUF

## Resumen

Goodfellows-26B-A5.2B es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por pinkachu y distribuido en formato GGUF por mradermacher. El modelo original cuenta con aproximadamente 26 mil millones de parametros totales, de los cuales alrededor de 5.2 mil millones estan activos por token, lo que lo situa en la categoria de modelos MoE de tamano medio con un coste de inferencia comparable a un modelo denso de ~5B. Se trata de un merge construido con mergekit, segun las etiquetas de la model card.

La version aqui documentada es la cuantizacion estatica en GGUF realizada por mradermacher, que incluye ficheros como Q2_K (10.9 GB) y Q4_K_S (16.0 GB), ademas de otras variantes listadas en los metadatos (Q3_K, Q5_K, Q6_K, Q8_0, IQ4_XS). Esta orientada a su uso con llama.cpp y herramientas compatibles, lo que facilita el despliegue en hardware de consumo.

El modelo esta etiquetado unicamente para ingles y como "conversational", y el repositorio base es pinkachu/Goodfellows-26B-A5.2B. No se dispone de informacion publica sobre licencia, datos de entrenamiento ni resultados de benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), derivada de un merge con mergekit (detalles de la arquitectura base no disponibles) |
| Parametros totales | 25.971.339.550 (~26B) |
| Parametros activos | ~5.2B (segun el nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS, x-f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en formato transformers/safetensors |

## Arquitectura y entrenamiento

El modelo es un merge construido con mergekit a partir de componentes no especificados en la informacion disponible. La nomenclatura "A5.2B" indica una arquitectura Mixture of Experts con aproximadamente 5.2 mil millones de parametros activos por token sobre un total de ~26B, lo que reduce el coste computacional de inferencia respecto a un modelo denso equivalente. No se dispone de detalles sobre el numero de expertos, la estrategia de enrutamiento ni la arquitectura base subyacente.

No hay informacion publica en la model card sobre el volumen de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas especificas (atencion lineal, decodificacion especulativa, etc.). Las cuantizaciones GGUF son estaticas, sin versiones ponderadas/imatrix disponibles en el momento de la publicacion.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta "conversational" del repositorio.
- Razonamiento y generacion de codigo: capacidad esperable por su naturaleza de modelo de lenguaje, aunque no documentada explicitamente.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Asistentes conversacionales en ingles: el modelo puede gestionar dialogos multi-turno en ingles gracias a su naturaleza conversacional, con un coste de inferencia reducido al activar solo ~5.2B parametros por token.
- Despliegue en hardware de consumo: las cuantizaciones Q4_K_S (16.0 GB) y Q2_K (10.9 GB) permiten ejecutar el modelo en GPUs consumer de 16-24 GB de VRAM mediante llama.cpp u Ollama.
- Prototipado rapido de chatbots: la disponibilidad de multiples cuantizaciones GGUF facilita iterar entre calidad y velocidad segun el hardware disponible.
- Generacion de texto en entornos con presupuesto de computo limitado: la relacion 26B totales / 5.2B activos ofrece una calidad potencialmente superior a un denso de 5B con un coste de inferencia similar.
- Evaluacion comparativa de merges MoE: util para investigadores que quieran estudiar el comportamiento de merges MoE frente a modelos densos equivalentes.
- Inferencia en CPU o configuraciones hibridas: el formato GGUF y la cuantizacion Q2_K (10.9 GB) permiten ejecucion parcial o total en CPU con llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~10.9 GB (Q2_K), ~16.0 GB (Q4_K_S), y hasta ~28-30 GB para Q8_0 o f16 (estimacion por tamano de fichero; la f16 no figura en la lista de cuantizaciones proporcionadas).
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_S; A100/H100 para cuantizaciones superiores o mayor contexto; GPUs de 16 GB (RTX 4080, 4060 Ti 16GB) para Q4_K_S con contexto reducido.
- Cabe en GPU consumer: si, en modelos con 16 GB o mas de VRAM para Q4_K_S; Q2_K cabe en GPUs de 12 GB.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base en transformers es compatible con vLLM y TGI (no verificado).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Goodfellows-26B-A5.2B | ~26B | ~5.2B | no disponible | no disponible | GGUF, safetensors |
| Mixtral 8x7B | ~46.7B | ~12.9B | 32K | Apache 2.0 | safetensors, GGUF |
| Qwen1.5-MoE-A2.7B | ~14.3B | ~2.7B | 32K | Apache 2.0 | safetensors, GGUF |

La comparativa se ofrece como referencia de categoria (MoE de tamano medio); no se dispone de datos de rendimiento del modelo para una comparacion cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un merge sin model card detallada, no hay evaluacion de sesgos publicada.
- Riesgo de alucinacion: no evaluado; los merges sin entrenamiento posterior pueden presentar comportamientos inconsistentes.
- Limitaciones de idioma: solo ingles segun la model card; el rendimiento en castellano no esta garantizado.
- Restricciones de licencia: licencia no disponible, lo que impide confirmar si el uso comercial esta permitido; se recomienda contactar con el autor antes de usarlo en produccion.
- Cuantizaciones estaticas: no hay versiones ponderadas/imatrix, lo que puede reducir la calidad respecto a cuantizaciones optimizadas.
- Modelo sin descargas ni likes en el momento de la consulta: ausencia de validacion comunitaria.
- Sin datos de benchmarks ni de contexto: no se puede garantizar su idoneidad para tareas de contexto largo.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/mradermacher/Goodfellows-26B-A5.2B-GGUF
- Modelo base: https://huggingface.co/pinkachu/Goodfellows-26B-A5.2B
- Pagina de descargas de mradermacher: https://hf.tst.eu/model#Goodfellows-26B-A5.2B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- mergekit: https://github.com/arcee-ai/mergekit
