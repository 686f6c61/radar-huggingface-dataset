# mradermacher/Radiant-Dawn-26B-A4B-i1-GGUF

## Resumen

Radiant-Dawn-26B-A4B-i1-GGUF es una colección de cuantizaciones GGUF generadas por mradermacher a partir del modelo Sorihon/Radiant-Dawn-26B-A4B, un modelo de lenguaje de aproximadamente 26.000 millones de parámetros totales (25.971.339.550 según los safetensors del modelo base). La nomenclatura "A4B" sugiere una arquitectura de mezcla de expertos (MoE) con unos 4.000 millones de parámetros activos por token, aunque la model card del repositorio no confirma explícitamente esta cifra de parámetros activos.

El modelo base es a su vez un merge construido con mergekit, según las etiquetas del repositorio, orientado a uso conversacional y entrenado o evaluado principalmente en inglés. Este repositorio no contiene los pesos originales en safetensors, sino únicamente ficheros GGUF cuantizados con la metodología i1 (imatrix) de mradermacher, pensados para su uso en llama.cpp y entornos compatibles con GGUF.

La relevancia de esta ficha radica en que permite ejecutar en hardware de consumo un modelo de ~26B con activación parcial, algo inviable con los pesos completos en BF16 (unos 52 GB). Las cuantizaciones van desde 8,6 GB (IQ1_S) hasta 23,3 GB (Q6_K), lo que abre el despliegue local en GPUs de 12-24 GB de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), inferida de la nomenclatura A4B; no confirmada en la model card |
| Parametros totales | 25.971.339.550 (~26B) |
| Parametros activos | no disponible (la nomenclatura sugiere ~4B activos, sin confirmacion oficial) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, Q2_K_S, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_1, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K (metodologia i1/imatrix) |
| Idiomas soportados | en (ingles) segun la model card |
| Licencia | no disponible |
| Formato de pesos | GGUF (multiples ficheros por cuantizacion) |
| Modelo base | Sorihon/Radiant-Dawn-26B-A4B |
| Tamano del repositorio | 309,0 GB |
| Herramienta de merge | mergekit |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de las etiquetas del repositorio, que indican que se trata de un merge generado con mergekit. La nomenclatura "26B-A4B" sigue el patron habitual de los modelos MoE con parametros totales y activos (por ejemplo, 26B totales y ~4B activos), lo que implicaria un transformer disperso con enrutamiento por token; sin embargo, la model card no confirma el numero de expertos, la top-k de enrutamiento ni la dimension de las capas.

Tampoco se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO o ajuste supervisado. Al ser un merge de mergekit, es probable que combine pesos de varios modelos mediante tecnicas de interpolacion (linear, SLERP, TIES o DARE), pero no se documenta cual se uso. Las cuantizaciones de este repositorio emplean imatrix (importance matrix) calculada sobre el modelo base, lo que mejora la fidelidad de las cuantizaciones de baja precision respecto a las estaticas.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta "conversational" del repositorio.
- Razonamiento y respuesta multi-turno (inferido del uso conversacional; no documentado explicitamente).
- Capacidades multilingues limitadas: la model card solo declara ingles.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible"), lo que facilita su despliegue en infraestructuras tipo Hugging Face Inference Endpoints.
- Soporte de tool calling, agentes o modo thinking: no disponible en la informacion proporcionada.
- Vision o audio: no disponible.

## Casos de uso

- Asistente conversacional local: con cuantizaciones de 16-17 GB (Q4_K_S, Q4_K_M) puede ejecutarse en una RTX 4090 o en dos GPUs de 12 GB, ofreciendo respuestas conversacionales sin depender de la nube.
- Prototipado en estaciones de trabajo sin GPU dedicada de gran memoria: las variantes IQ3_M (12,8 GB) o IQ4_XS (14,4 GB) permiten cargar el modelo en GPUs consumer de gama media-alta con calidad aceptable.
- Evaluacion comparativa de merges: al ser un merge de mergekit, sirve para medir en local si la combinacion de pesos del modelo base mejora a sus progenitores en tareas conversacionales.
- Despliegue en entornos con llama.cpp u Ollama: el formato GGUF multi-parte permite servir el modelo en CPUs con suficiente RAM (a partir de ~16 GB para Q4_K_S), util para demos y pruebas internas.
- Generacion de texto en pipelines de bajo coste: la activacion parcial (si se confirma MoE) reduce el coste computacional por token frente a un denso de 26B, lo que abarata el throughput en servidores modestos.
- Fine-tuning ligero sobre la base cuantizada: las variantes Q5_K_M y Q6_K (19,7 y 23,3 GB) preservan mas fidelidad y pueden servir como referencia para comparar contra adaptadores LoRA entrenados sobre el modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~9 GB (IQ1_S, 8,6 GB de fichero) hasta ~24 GB (Q6_K, 23,3 GB); se recomienda dejar margen para el contexto KV.
- Cuantizaciones recomendadas por el autor: i1-Q4_K_M (17,3 GB, "fast, recommended") y i1-Q4_K_S (16,0 GB, "optimal size/speed/quality").
- GPU recomendadas: RTX 4090 (24 GB) para Q5_K_M/Q6_K; RTX 4080/4070 Ti Super (16 GB) para Q4_K_S/Q4_K_M; GPUs de 12 GB (RTX 3060 12 GB, RTX 4070) para IQ3_M/IQ3_S; A100/H100 para despliegues concurrentes con contexto largo.
- Cabe en GPU consumer: si, en la mayoria de variantes hasta Q5_K_M; Q6_K requiere 24 GB o reparto entre dos GPUs.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, servidores compatibles con GGUF; el modelo base admite transformers y endpoints compatibles.
- Latencia y throughput: no disponibles; dependeran del hardware y de si la arquitectura MoE se aprovecha en el backend.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Radiant-Dawn-26B-A4B (este) | ~26B totales (activos no confirmados) | no disponible | no disponible | GGUF | Merge de mergekit, solo ingles declarado |
| Mixtral 8x7B | 46,7B totales / 12,9B activos | 32k | Apache 2.0 | safetensors, GGUF | MoE de referencia, mas grande y con licencia permisiva |
| Qwen2.5-32B | 32,5B densos | 128k | Apache 2.0 | safetensors, GGUF | Denso, contexto largo, buen multilingue |
| Gemma 2 27B | 27B densos | 8k | Gemma Terms | safetensors, GGUF | Tamano similar, licencia con restricciones de uso |

La comparativa es orientativa: no hay datos publicados de rendimiento para Radiant-Dawn-26B-A4B que permitan situarlo frente a estas alternativas.

## Limitaciones y advertencias

- La licencia no esta declarada en el repositorio, lo que impide confirmar si el uso comercial esta permitido; hay que consultar el modelo base Sorihon/Radiant-Dawn-26B-A4B antes de desplegarlo en produccion.
- Solo se declara soporte de ingles; el rendimiento en castellano no esta verificado y probablemente sea inferior.
- Al ser un merge de mergekit sin documentacion de entrenamiento, el riesgo de alucinacion y de comportamientos inconsistentes es mayor que en modelos con fases de alineacion documentadas.
- La model card no confirma la arquitectura MoE ni los parametros activos; las estimaciones de coste computacional basadas en "A4B" son inferencias.
- Las cuantizaciones de muy baja precision (IQ1_S, IQ1_M, IQ2_XXS) degradan notablemente la calidad; el propio autor las etiqueta como "for the desperate" o "very low quality".
- El repositorio ocupa 309 GB y los ficheros GGUF pueden estar partidos en varias partes; es necesario descargar todas las partes de la cuantizacion elegida.
- No hay informacion sobre sesgos, contexto maximo ni rendimiento en tareas de codigo o matematicas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Radiant-Dawn-26B-A4B-i1-GGUF
- Modelo base: https://huggingface.co/Sorihon/Radiant-Dawn-26B-A4B
- Cuantizaciones estaticas del mismo modelo: https://huggingface.co/mradermacher/Radiant-Dawn-26B-A4B-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Radiant-Dawn-26B-A4B-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
