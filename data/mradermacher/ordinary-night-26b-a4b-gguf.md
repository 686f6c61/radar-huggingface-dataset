# mradermacher/Ordinary-Night-26B-A4B-GGUF

## Resumen

Ordinary-Night-26B-A4B-GGUF es una coleccion de cuantizaciones GGUF generadas por mradermacher a partir del modelo base Sorihon/Ordinary-Night-26B-A4B. El modelo base es un merge creado con mergekit, con aproximadamente 25.970 millones de parametros totales segun los metadatos del Hub, y la nomenclatura "A4B" sugiere una arquitectura de mezcla de expertos (MoE) con unos 4.000 millones de parametros activos, aunque este dato no se confirma en la informacion disponible. El repositorio ofrece versiones estaticas en 11 niveles de cuantizacion (desde Q2_K hasta Q8_0, incluyendo IQ4_XS), pensadas para facilitar la ejecucion local en hardware de consumo.

La relevancia de esta publicacion radica en que permite desplegar un modelo de ~26B de parametros en equipos con VRAM limitada mediante cuantizacion agresiva (Q2_K ocupa 10,9 GB y Q4_K_M 17,3 GB), sin necesidad de GPUs de datacenter. El modelo esta etiquetado como conversacional y orientado al ingles, y el repositorio es compatible con endpoints de transformers. No se dispone de informacion sobre licencia, contexto, datos de entrenamiento ni benchmarks en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre "A4B" sugiere MoE, sin confirmar) |
| Parametros totales | 25.971.339.550 (~26B) |
| Parametros activos | no disponible (posiblemente ~4B por la nomenclatura A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | ingles (segun metadatos de la model card) |
| Licencia | no disponible |
| Formato de pesos | GGUF (repo de cuantizaciones); el modelo base en formato transformers/safetensors |

## Arquitectura y entrenamiento

El modelo base Sorihon/Ordinary-Night-26B-A4B es el resultado de un merge realizado con mergekit, segun las etiquetas del repositorio. No se especifica que tecnica de merge (SLERP, TIES, DARE, model stock, etc.) ni que modelos fuente se combinaron. La nomenclatura "26B-A4B" es coherente con un transformer de mezcla de expertos con unos 26.000 millones de parametros totales y aproximadamente 4.000 millones activos por token, pero esta interpretacion no esta confirmada en la informacion disponible.

No hay datos sobre el numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas especificas. El repositorio de mradermacher es exclusivamente de cuantizacion: aplica cuantizacion estatica (quantize_version 2, output_tensor_quantised 1) sobre los pesos del modelo base y genera los ficheros GGUF listados. Existe tambien una variante con cuantizaciones ponderadas/imatrix en mradermacher/Ordinary-Night-26B-A4B-i1-GGUF.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta "conversational" del repositorio.
- Compatibilidad con endpoints de transformers (etiqueta "endpoints_compatible").
- Soporte multilingue limitado al ingles, segun los metadatos de idioma.
- Capacidades de razonamiento, codigo, matematicas, tool calling, agentes o vision: no disponibles en la informacion proporcionada.
- No se mencionan modos especiales (thinking, vision, audio) en la model card.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de consumo: las cuantizaciones Q4_K_S (16,0 GB) y Q4_K_M (17,3 GB) caben en GPUs de 24 GB como la RTX 4090, permitiendo ejecutar un modelo de ~26B en local con llama.cpp u Ollama.
- Prototipado de asistentes conversacionales en ingles: el modelo esta etiquetado como conversacional y puede usarse para experimentar con dialogos multi-turno antes de pasar a un modelo en produccion.
- Evaluacion de merges comunitarios: investigadores que quieran comparar el comportamiento de un merge de mergekit frente a sus modelos fuente pueden cargar las cuantizaciones GGUF sin descargar los pesos completos en safetensors.
- Inferencia en equipos con VRAM muy limitada: la cuantizacion Q2_K (10,9 GB) permite cargar el modelo en GPUs de 12 GB, a costa de una perdida de calidad notable.
- Integracion en pipelines de generacion de texto con transformers: el repositorio es compatible con la libreria transformers y con endpoints, lo que facilita su inclusion en servicios existentes.
- Experimentacion con cuantizaciones IQ frente a K-quants: la disponibilidad de IQ4_XS (14,6 GB) junto a Q4_K_S (16,0 GB) permite comparar calidad y tamano en un mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~10,9 GB; Q3_K_S ~12,6 GB; Q3_K_M ~13,7 GB; Q3_K_L ~14,2 GB; IQ4_XS ~14,6 GB; Q4_K_S ~16,0 GB; Q4_K_M ~17,3 GB; Q5_K_S ~18,6 GB; Q5_K_M ~19,7 GB; Q6_K ~23,3 GB; Q8_0 ~27,7 GB.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M, Q5_K_M y Q6_K; GPUs de 16 GB (RTX 4080, A4000) para Q4_K_S; GPUs de 12 GB (RTX 3060 12GB, RTX 4070) para Q2_K y Q3_K_S; A100/H100 para Q8_0 o para servir en produccion con mayor concurrencia.
- Cabe en GPU de consumo: si, en RTX 3060 12GB (Q2_K/Q3_K_S), RTX 4080 16GB (Q4_K_S) y RTX 4090 24GB (hasta Q6_K).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el modelo base puede servirse con transformers, vLLM o TGI si se dispone de los pesos en safetensors.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas del modelo base, por lo que no es posible establecer una comparativa cuantitativa fiable con alternativas de la misma categoria. Como referencia estructural, un modelo MoE de ~26B totales y ~4B activos se situaria en la misma liga que otros MoE de tamano medio, pero no hay informacion en la documentacion proporcionada para confirmar parametros activos, contexto ni rendimiento.

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ordinary-Night-26B-A4B | ~26B | no disponible | no disponible | no disponible | GGUF en HF |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es imprescindible verificar la licencia del modelo base Sorihon/Ordinary-Night-26B-A4B antes de usarlo en produccion.
- Idioma: solo se declara soporte de ingles; el rendimiento en castellano no esta garantizado.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad (MMLU, HumanEval, GSM8K, etc.) que permita validar el modelo frente a alternativas.
- Riesgo de alucinacion: al no haber datos de entrenamiento ni evaluaciones, no se puede caracterizar la fiabilidad factual del modelo.
- Cuantizaciones agresivas: Q2_K y Q3_K_S reducen notablemente la calidad; para uso serio se recomienda Q4_K_M o superior.
- Modelo merge sin documentacion: al ser un merge de mergekit sin detalle de los modelos fuente, el comportamiento puede ser menos predecible que el de un modelo entrenado de forma nativa.
- Repositorio de cuantizacion: este repo solo contiene GGUF; para fine-tuning o inspeccion de pesos hay que acudir al modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Ordinary-Night-26B-A4B-GGUF
- Modelo base: https://huggingface.co/Sorihon/Ordinary-Night-26B-A4B
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/Ordinary-Night-26B-A4B-i1-GGUF
- Pagina de resumen del autor: https://hf.tst.eu/model#Ordinary-Night-26B-A4B-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- README de referencia para GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
