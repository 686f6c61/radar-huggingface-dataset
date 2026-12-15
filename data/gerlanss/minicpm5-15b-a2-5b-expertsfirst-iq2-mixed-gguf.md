# gerlanss/MiniCPM5-15B-A2.5B-ExpertsFirst-IQ2-Mixed-GGUF

## Resumen

MiniCPM5-15B-A2.5B-ExpertsFirst-IQ2-Mixed-GGUF es una cuantizacion experimental en formato GGUF del modelo MoE openbmb/MiniCPM5-15B-A2.5B, publicada por el usuario gerlanss. El modelo base es un transformer de mezcla de expertos con 15.002.556.640 parametros totales y aproximadamente 2,5 mil millones de parametros activos por token, orientado a generacion de texto conversacional en ingles y chino. Esta version concreta reduce el peso a unos 4,64 GiB repartidos en dos shards, lo que permite ejecutar un modelo de 15B en GPU de gama de consumo.

La relevancia de esta ficha radica en que combina dos tecnicas poco habituales: cuantizacion mixta agresiva (IQ2_XS en gates y up de expertos, IQ2_S en down, Q5_K en embeddings y salida, con una media reportada de 2,6513 bits por peso) y una ordenacion "ExpertsFirst" de los tensores de expertos pensada para facilitar el cacheado de expertos en inferencia. Es una publicacion de nicho, con 190 descargas, sin comparativa formal de calidad frente al BF16 original, por lo que debe tratarse como material de evaluacion mas que como artefacto listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), modelo base MiniCPM5-15B-A2.5B |
| Parametros totales | 15.002.556.640 |
| Parametros activos | ~2,5B (segun nombre del modelo base) |
| Longitud de contexto | Hasta 122.880 tokens asignados en la prueba local; el modelo base anuncia contexto nativo mayor, no validado en este release |
| Tipos de cuantizacion | Mixta: IQ2_XS (expert gate/up), IQ2_S (expert down), Q5_K (embeddings de tokens y salida); media reportada de 2,6513 bits por peso |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos shards, 4.977.162.752 bytes en total, 4,64 GiB) |

## Arquitectura y entrenamiento

El modelo base, openbmb/MiniCPM5-15B-A2.5B, emplea una arquitectura de mezcla de expertos con 15B parametros totales y unos 2,5B activos por token. Los detalles concretos de la arquitectura interna (numero de capas, numero de expertos, dimension de atencion) no estan disponibles en la informacion proporcionada. Tampoco se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion de este release no esta en la arquitectura, sino en el proceso de cuantizacion. Se parte del GGUF oficial en BF16 (SHA-256 46fafffe4cfa5349e07837399509bcf513628f97df231a13f6815ed9ffceb018) y se aplica una receta basada en Q4_K_M modificada: los tensores gate y up de los expertos pasan a IQ2_XS, los tensores down a IQ2_S, y los embeddings de tokens y la capa de salida se mantienen en Q5_K. La matriz de importancia (imatrix) procede del repositorio bartowski/MiniCPM5-15B-A2.5B-GGUF (SHA-256 2028773b15ab6750ecae6d08be7c8ec1cf7d714b833db027c99093b2b41387b5), no fue calibrada por el autor de este release. La ordenacion "ExpertsFirst" reordena los tensores de expertos para favorecer el cacheado de expertos; no altera la arquitectura original.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento y generacion de codigo: el modelo base es un LLM generalista, aunque no se documentan capacidades especificas de codigo en esta ficha.
- Tool calling: el autor reporta pruebas de tool calls en streaming y no streaming tanto sobre el Q4_K_M oficial como sobre esta cuantizacion ExpertsFirst.
- Soporte de API compatible con OpenAI mediante servidores como RustingStrata y llama.cpp.
- Capacidades multilingues limitadas a en y zh segun los metadatos.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Asistente conversacional local en GPU de gama media: con 4,64 GiB de pesos y cuantizacion IQ2, el modelo cabe en una RTX 3060 12 GiB y puede servir como chatbot privado en ingles o chino sin depender de la nube.
- Evaluacion de cuantizaciones agresivas: util como banco de pruebas para medir la perdida de calidad de IQ2_XS/IQ2_S frente al BF16 original en tareas de generacion y tool calling.
- Experimentacion con cacheado de expertos: la ordenacion ExpertsFirst permite estudiar el impacto del layout de tensores en el rendimiento de inferencia MoE con swapping de expertos.
- Prototipado de agentes con tool calling: el modelo soporta llamadas a herramientas en streaming, lo que permite integrarlo en bucles de agente multi-paso en entornos de desarrollo.
- Despliegue en entornos con RAM limitada: los dos shards de 4,64 GiB en total permiten ejecutar un MoE de 15B en equipos con 32 GiB de RAM y GPU consumer, como demuestra la prueba local del autor.
- Servidor OpenAI-compatible para pruebas de integracion: mediante RustingStrata o llama.cpp se expone un endpoint /v1 que puede conectarse a clientes existentes para validar pipelines antes de pasar a un modelo mayor.
- Generacion de texto en chino e ingles en aplicaciones de bajo presupuesto: para casos donde no se requiere calidad maxima pero si un modelo multilingue ejecutable en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor indica explicitamente que no se ha completado ninguna comparacion formal de calidad frente al BF16.

El unico dato de rendimiento disponible es una medicion local del autor en Windows con i7-9700F, 32 GiB de RAM y RTX 3060 12 GiB, usando RustingStrata con CUDA, 4 hilos, limite del 60% de CPU, contexto asignado de 122.880 tokens, cache KV en Q8, chunk de 4.096, un slot y MTP desactivado:

| Tokens de prompt sintetico | Procesamiento medio de prompt | Generacion media |
|---:|---:|---:|
| 512 | 2.125,2 tokens/s | 125,6 tokens/s |
| 8.192 | 2.297,1 tokens/s | 108,1 tokens/s |
| 32.768 | 1.372,5 tokens/s | 71,7 tokens/s |

Estas cifras corresponden a una medicion pequena y no constituyen una garantia general de velocidad. Los 4.320 expertos estuvieron residentes en GPU durante la prueba; no se ejercio el host-share ni el intercambio de expertos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,64 GiB solo para pesos; con cache KV en Q8 y contexto de 122.880 tokens hay que sumar varios GiB adicionales, por lo que se recomienda al menos 8-12 GiB de VRAM para contextos largos.
- GPU recomendadas: RTX 3060 12 GiB (validada por el autor), RTX 4070/4080/4090, A100, H100. Cualquier GPU con 8 GiB o mas puede ejecutar el modelo con contextos moderados.
- Cabe en GPU consumer: si, en RTX 3060 12 GiB y superiores; en GPUs de 8 GiB puede requerir reducir el contexto o usar cache KV en Q4.
- Opciones de despliegue: RustingStrata 1.8.4 o superior (soporte MiniCPM5 MoE desde 1.8.3, PR #285), llama.cpp desde b12847 (probado localmente con b12973), y servidores compatibles con GGUF que soporten MiniCPM5 MoE.
- Latencia y throughput estimados: segun la medicion local, 125,6 tokens/s de generacion con prompt de 512 tokens y 71,7 tokens/s con prompt de 32.768 tokens en RTX 3060 12 GiB con limite de CPU del 60%.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-ExpertsFirst-IQ2-Mixed-GGUF (este) | 15B totales, ~2,5B activos | Hasta 122.880 asignados en prueba; nativo mayor no validado | Apache 2.0 | GGUF (2 shards, 4,64 GiB) | Cuantizacion IQ2 mixta experimental, sin comparativa de calidad |
| openbmb/MiniCPM5-15B-A2.5B (BF16) | 15B totales, ~2,5B activos | Contexto nativo anunciado por el modelo base | Apache 2.0 | BF16 / safetensors | Modelo original de referencia, mayor huella de memoria |
| openbmb/MiniCPM5-15B-A2.5B-GGUF (Q4_K_M oficial) | 15B totales, ~2,5B activos | Igual que el base | Apache 2.0 | GGUF | Cuantizacion oficial con tool calling probado en PR #285 |
| bartowski/MiniCPM5-15B-A2.5B-GGUF | 15B totales, ~2,5B activos | Igual que el base | Apache 2.0 | GGUF | Fuente de la imatrix usada en este release |

## Limitaciones y advertencias

- Cuantizacion agresiva y experimental: IQ2_XS e IQ2_S pueden degradar notablemente la calidad respecto al BF16, y no se ha realizado comparacion formal.
- Sin garantia de calidad: el autor no ha validado el modelo frente a benchmarks estandar; usarlo en produccion sin evaluacion previa es arriesgado.
- Riesgo de alucinacion: como cualquier LLM cuantizado a baja precision, la probabilidad de alucinacion aumenta, especialmente en tareas de razonamiento y matematicas.
- Idiomas limitados a ingles y chino; no se garantiza un rendimiento correcto en castellano ni en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los terminos del modelo base siguen aplicandose y deben revisarse.
- La imatrix no fue calibrada por el autor de este release; la calidad de la cuantizacion depende de la calibracion de terceros.
- El contexto nativo del modelo base no ha sido validado en esta cuantizacion; la prueba local solo cubrio prompts de hasta 32.768 tokens.
- El rendimiento medido es una observacion local pequena, no una garantia; el host-share y el intercambio de expertos no se ejercieron.
- Verificar la integridad de los archivos con SHA256SUMS antes de usar el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/gerlanss/MiniCPM5-15B-A2.5B-ExpertsFirst-IQ2-Mixed-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- GGUF oficial BF16: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-GGUF/tree/9f0e57b2c67d789c4d746ea10090653fa37886c9
- Imatrix de bartowski: https://huggingface.co/bartowski/MiniCPM5-15B-A2.5B-GGUF/tree/8af4eab0f09d09d81cfcaaa5b6e6b85be3ee128a
- RustingStrata 1.8.3 (soporte MiniCPM5 MoE): https://github.com/RustingStudio/RustingStrata/releases/tag/v1.8.3
- RustingStrata PR #285: https://github.com/RustingStudio/RustingStrata/pull/285
- RustingStrata 1.8.4: https://github.com/RustingStudio/RustingStrata/releases/tag/v1.8.4
- Notas del modelo MiniCPM5 en RustingStrata: https://github.com/RustingStudio/RustingStrata/blob/v1.8.4/docs/MODELS.md#minicpm5-15b-a25b
- Guia de despliegue llama.cpp de OpenBMB: https://github.com/OpenBMB/MiniCPM/blob/main/docs/deployment/minicpm5-15b-a2.5b/llama_cpp.md
- Ko-fi del autor: https://ko-fi.com/otimitare
