# mradermacher/hofgelehrter-i1-GGUF

## Resumen

`mradermacher/hofgelehrter-i1-GGUF` es un repositorio de cuantizaciones GGUF del modelo base `kakanien/hofgelehrter`, publicadas por el usuario mradermacher mediante su pipeline habitual de cuantizacion con imatrix (quantize_version 2, convert_type hf). El modelo original tiene 14.768.307.200 parametros segun los metadatos del Hub (aproximadamente 14,8 mil millones), lo que lo situa en la categoria de modelos de ~14B-15B, un rango intermedio que permite despliegue en GPU de consumo con cuantizaciones agresivas y en servidores con cuantizaciones de mayor precision.

La relevancia de este repositorio es puramente practica: ofrece el modelo en mas de veinte variantes GGUF (desde Q2_K_S e IQ1_S hasta Q6_K, pasando por Q4_K_M, IQ4_XS, Q5_K_M, etc.), lo que permite ejecutarlo en llama.cpp, Ollama y otros runners compatibles con GGUF en hardware muy diverso. La model card no documenta la arquitectura, los datos de entrenamiento, los idiomas ni la licencia del modelo original, por lo que esta ficha refleja unicamente lo verificable en los metadatos y en la informacion del repositorio.

El repositorio se creo el 2 de enero de 2027 y ocupa 34,5 GB en total, coherente con el conjunto de mas de veinte ficheros GGUF de un modelo de ~14,8B parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 14.768.307.200 (segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q2_K, Q2_K_S, IQ1_M, IQ1_S, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, Q4_K_S, Q4_K_M, small-IQ4_NL, IQ4_XS, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones derivadas de pesos en formato Hugging Face, convert_type hf) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base `kakanien/hofgelehrter`: la model card del repositorio GGUF no describe si se trata de un transformer denso, un modelo MoE o una arquitectura hibrida, ni detalla el numero de capas, dimensiones o mecanismo de atencion. Los metadatos del Hub indican 14.768.307.200 parametros totales y no hay indicio de parametros activos, lo que sugiere un modelo denso, aunque no puede confirmarse.

Tampoco se documentan los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) ni innovaciones tecnicas. Lo unico verificable es el proceso de cuantizacion: el repositorio se genero con el pipeline de mradermacher (quantize_version 2, output_tensor_quantised 1) empleando cuantizaciones ponderadas con imatrix, lo que habitualmente mejora la calidad de las cuantizaciones de baja precision (IQ2/IQ3) respecto a cuantizaciones sin calibracion. La etiqueta `conversational` en el Hub indica que el modelo esta orientado a uso conversacional.

## Capacidades

- Generacion de texto en formato conversacional (etiqueta `conversational` en el Hub).
- Compatibilidad con endpoints de inferencia (etiqueta `endpoints_compatible`).
- Ejecucion local mediante runners GGUF (llama.cpp, Ollama y similares).
- El resto de capacidades (razonamiento, codigo, matematicas, tool calling, agentes, multilingue, vision o modo de pensamiento) no esta documentado en la informacion disponible.

## Casos de uso

- Despliegue local en estacion de trabajo: cargar la variante Q4_K_M o IQ4_XS en llama.cpp para un asistente conversacional offline sin depender de APIs externas, gracias a su tamano manejable (~14,8B parametros) y a la disponibilidad de cuantizaciones de 4 bits.
- Prototipado en portatil con GPU de consumo: usar Q3_K_M o IQ3_M para pruebas rapidas de prompts y ajuste de flujos conversacionales antes de pasar a cuantizaciones mayores.
- Servidor con memoria limitada: emplear Q5_K_M o Q6_K en un servidor con una sola GPU de 24 GB para obtener la maxima fidelidad posible respecto al modelo original en formato GGUF.
- Integracion en aplicaciones de chat: el modelo puede servirse a traves de endpoints compatibles con la API de OpenAI (etiqueta `endpoints_compatible`) y consumirse desde clientes existentes sin cambios de codigo.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye mas de veinte variantes, lo que permite medir la degradacion de calidad entre IQ2, Q3, Q4 y Q6 sobre el mismo modelo base en tareas conversacionales.
- Pipelines de generacion de texto por lotes: ejecutar la cuantizacion Q4_K_S en CPU con llama.cpp para tareas de generacion masiva donde la latencia no es critica y el coste de GPU es prohibitivo.
- Experimentacion en investigacion: usar el modelo como base para estudios de cuantizacion con imatrix, comparando IQ4_XS frente a Q4_K_M o small-IQ4_NL en el mismo entorno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (14,8B parametros, aproximada segun cuantizacion): ~5-6 GB en Q2/IQ2, ~7-8 GB en Q3/IQ3, ~9-10 GB en Q4, ~11-12 GB en Q5 y ~13-14 GB en Q6, mas overhead de contexto KV.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 para Q5_K_M/Q6_K con contexto amplio; RTX 4080/4070 Ti (16 GB) para Q4_K_M; GPUs de 8-12 GB (RTX 3070, RTX 4060 Ti 16 GB) para Q3/IQ3 o Q4 con contexto reducido.
- Cabe en GPU de consumo: si, en todas las variantes hasta Q4_K_M en GPUs de 12 GB o mas, y en Q2/Q3 en GPUs de 8 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, KoboldCpp y cualquier runtime compatible con GGUF; tambien servidores con endpoints compatibles con la API de OpenAI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| mradermacher/hofgelehrter-i1-GGUF | 14.768.307.200 | no disponible | no disponible | GGUF (multiples cuantizaciones) | Cuantizaciones imatrix de kakanien/hofgelehrter |
| kakanien/hofgelehrter | no disponible (modelo base) | no disponible | no disponible | safetensors (formato Hugging Face, inferido de convert_type hf) | Modelo original del que derivan las cuantizaciones |
| Otros modelos de ~14B en GGUF | ~14B | no disponible | variable | GGUF | Categoria generica; no se dispone de datos concretos para una comparativa numerica |

No se dispone de datos de rendimiento ni de especificaciones suficientes para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- La licencia del modelo no esta indicada en el repositorio: no puede asumirse uso comercial sin verificar la licencia del modelo base `kakanien/hofgelehrter`.
- La model card no documenta sesgos, idiomas soportados ni datos de entrenamiento, por lo que no es posible evaluar riesgos de sesgo ni de alucinacion.
- No se conoce la longitud de contexto soportada; usar contextos largos puede degradar la calidad o exceder la memoria disponible.
- Las cuantizaciones de 2 y 3 bits (IQ1, IQ2, Q2, Q3) introducen perdida de calidad frente al modelo original; para produccion se recomienda como minimo Q4_K_M o IQ4_XS.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de calidad ni de estabilidad.
- El tamano total del repo (34,5 GB) implica descargar varias variantes o seleccionar cuidadosamente el fichero concreto con el parametro adecuado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/hofgelehrter-i1-GGUF
- Modelo base: https://huggingface.co/kakanien/hofgelehrter
