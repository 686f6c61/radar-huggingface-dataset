# gerlanss/MiniCPM5-15B-A2.5B-ExpertsFirst-IQ2-Mixed-GGUF

## Resumen

MiniCPM5-15B-A2.5B-ExpertsFirst-IQ2-Mixed-GGUF es una cuantizacion experimental en formato GGUF del modelo Mixture-of-Experts MiniCPM5-15B-A2.5B desarrollado por OpenBMB. La publica el usuario gerlanss (Otimitare) y su proposito es reducir un modelo de 15.000 millones de parametros totales a un fichero de apenas 4,64 GiB (5,0 GB de repo), de modo que pueda ejecutarse en GPUs de consumo con 12 GiB de VRAM o menos. La nomenclatura "ExpertsFirst" indica que los tensores de expertos se han reordenado al principio del fichero para favorecer el cacheado de expertos durante la inferencia.

El modelo base es un transformer con arquitectura MoE: 15.002.556.640 parametros totales y aproximadamente 2.500 millones activos por token (de ahi el sufijo A2.5B). Es un modelo exclusivamente de texto, con soporte declarado de ingles y chino, y licencia Apache 2.0. La cuantizacion mezcla precisiones: IQ2_XS en las puertas y proyecciones up de los expertos, IQ2_S en las proyecciones down y Q5_K en embeddings y capa de salida, con una media reportada de 2,6513 bits por peso.

Su relevancia practica es doble: por un lado, demuestra que un MoE de 15B puede comprimirse hasta ~2,65 bits por peso y seguir siendo servible; por otro, el autor ha publicado el soporte necesario para ejecutarlo tanto en una rama propia de RustingStrata (con backend CUDA) como en versiones recientes de llama.cpp (desde b12847). Es, por tanto, una pieza pensada para experimentacion y despliegue en hardware modesto, no una version de referencia de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) |
| Parametros totales | 15.002.556.640 |
| Parametros activos | ~2.500 millones (sufijo A2.5B) |
| Longitud de contexto | 122.880 tokens asignados en la prueba local; el modelo base declara un contexto nativo mayor, no validado en esta cuantizacion |
| Tipos de cuantizacion | IQ2_XS (gate/up de expertos), IQ2_S (down de expertos), Q5_K (embeddings y salida); media 2,6513 bits por peso |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos shards, 4.977.162.752 bytes en total) |

## Arquitectura y entrenamiento

El modelo base es un transformer con capas Mixture-of-Experts: de los 15.000 millones de parametros totales solo se activan aproximadamente 2.500 millones por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano. El autor de la cuantizacion no aporta detalles sobre el dataset de entrenamiento, el numero de tokens vistos ni si hubo fases de RLHF o DPO; esa informacion corresponderia a la model card de OpenBMB, que no forma parte de la informacion proporcionada.

La innovacion tecnica de esta publicacion es el esquema de cuantizacion mixta. Partiendo de la receta Q4_K_M sobre el GGUF oficial en BF16 (SHA-256 `46fafffe...`), se degradan selectivamente los tensores de expertos a IQ2_XS e IQ2_S, manteniendo embeddings y capa de salida en Q5_K para preservar la calidad del vocabulario. La importance matrix procede de la cuantizacion de bartowski (SHA-256 `2028773b...`) y no fue recalculada por este autor. El orden "ExpertsFirst" no altera la arquitectura: solo reordena los tensores en el fichero para que el cacheado de expertos resulte mas eficiente en el runtime.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento de un solo turno y multi-turno con contexto largo (hasta 122.880 tokens asignados en la prueba del autor).
- Soporte de tool calling / function calling, verificado por el autor tanto en streaming como sin streaming, sobre el fichero oficial Q4_K_M y sobre esta release.
- Servicio concurrente de peticiones: la rama de RustingStrata valida seis peticiones simultaneas con estado de slot separado.
- API compatible con OpenAI a traves del servidor de RustingStrata y de llama-server.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito con etiquetas think en la informacion disponible.

## Casos de uso

- Despliegue en GPU de consumo: con 4,64 GiB de pesos, el modelo cabe en una RTX 3060 de 12 GiB junto con cache KV cuantizado a Q8, como demuestra la prueba del autor con contexto de 32.768 tokens.
- Prototipado de agentes con tool calling: la validacion de function calling en streaming permite integrarlo en bucles de agente que consultan APIs externas y devuelven resultados parciales al usuario.
- Servicio conversacional multiusuario en un solo nodo: el soporte de slots concurrentes en RustingStrata permite atender varias conversaciones simultaneas con estado separado, adecuado para demos internas o entornos de staging.
- Procesamiento de documentos largos en ingles o chino: la ventana de contexto de hasta 122.880 tokens (asignada, no validada al maximo) permite resumir o extraer informacion de contratos, informes o hilos de correo extensos.
- Evaluacion de tecnicas de cuantizacion agresiva: util como banco de pruebas para medir la degradacion de un MoE a ~2,65 bits por peso frente al BF16 original en tareas de razonamiento y generacion.
- Backend de bajo coste para pipelines de CI: al integrarse con llama-server y exponer API compatible con OpenAI, puede sustituir a modelos mayores en tests automatizados de integracion donde la latencia importa mas que la calidad maxima.
- Investigacion sobre cacheado de expertos: el orden ExpertsFirst facilita experimentos de swapping y cache de expertos en runtimes que lo soporten, comparando rendimiento con y sin residencia completa en GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor indica explicitamente que no se ha completado ninguna comparacion formal de calidad frente al BF16.

Si se documentan mediciones locales de velocidad en Windows con un i7-9700F, 32 GiB de RAM y una RTX 3060 de 12 GiB, con build CUDA de RustingStrata, 4 hilos, limite del 60% de CPU, contexto de 122.880 tokens asignado, cache KV en Q8, chunk de 4.096, un slot y MTP desactivado:

| Tokens de prompt sintetico | Procesamiento de prompt (media) | Generacion (media) |
|---:|---:|---:|
| 512 | 2.125,2 tokens/s | 125,6 tokens/s |
| 8.192 | 2.297,1 tokens/s | 108,1 tokens/s |
| 32.768 | 1.372,5 tokens/s | 71,7 tokens/s |

Estas cifras corresponden a una medicion pequena y local, no a una garantia de rendimiento general. Los 4.320 expertos residian en GPU durante la prueba; no se ejercieron el host-share ni el intercambio de expertos, y no se hizo comparacion formal en frio frente a caliente.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5 GiB para los pesos; con cache KV en Q8 y contexto de 32.768 tokens la prueba del autor se ejecuto en una RTX 3060 de 12 GiB con margen.
- GPU recomendadas: RTX 3060 12 GiB o superior para contexto moderado; RTX 4090, A100 o H100 si se quiere contexto maximo y mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8-12 GiB de VRAM, ajustando contexto y cache KV.
- Opciones de despliegue: llama.cpp (soporte documentado desde b12847, probado en b12973 con `llama-server`) y RustingStrata con backend CUDA (rama `feat/minicpm5-upstream`, pendiente del PR #285). No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: segun la tabla anterior, entre 71,7 y 125,6 tokens/s de generacion y entre 1.372 y 2.297 tokens/s de procesamiento de prompt en la configuracion descrita.
- Los dos shards deben mantenerse juntos y cargarse desde el primero (`...-00001-of-00002.gguf`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (gerlanss) | 15B totales / ~2,5B activos | 122.880 asignados en prueba | IQ2 mixta, 2,65 bits/peso | Apache 2.0 | GGUF, 5,0 GB |
| openbmb/MiniCPM5-15B-A2.5B | 15B totales / ~2,5B activos | Contexto nativo mayor, no detallado | BF16 | Apache 2.0 | Safetensors y GGUF oficial |
| openbmb/MiniCPM5-15B-A2.5B-GGUF (Q4_K_M) | 15B totales / ~2,5B activos | No disponible | Q4_K_M | Apache 2.0 | GGUF oficial |
| bartowski/MiniCPM5-15B-A2.5B-GGUF | 15B totales / ~2,5B activos | No disponible | Varias, incluye imatrix | Apache 2.0 | GGUF |

La comparativa se limita a variantes del mismo modelo base porque la informacion proporcionada no incluye datos de rendimiento de modelos alternativos de la misma categoria. No hay datos de benchmarks que permitan comparar calidad entre estas versiones.

## Limitaciones y advertencias

- Cuantizacion agresiva y experimental: 2,6513 bits por peso, sin comparacion formal de calidad frente al BF16; es esperable cierta degradacion en tareas de razonamiento y generacion larga.
- La importance matrix no fue calculada por este autor, sino tomada de la publicacion de bartowski; la calibracion puede no estar optimizada para esta receta concreta.
- Solo se declaran ingles y chino; el rendimiento en castellano no esta validado y probablemente sea deficiente.
- El contexto maximo de 122.880 tokens es capacidad asignada, no validada: la prueba mas larga uso prompts sinteticos de 32.768 tokens.
- El soporte en RustingStrata depende de una rama no fusionada (PR #285); la version estable 1.7.0 no incluye MiniCPM5. En llama.cpp se requiere una build desde b12847.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado por la compresion de los tensores de expertos.
- No se documentan sesgos especificos, pero al estar entrenado principalmente en ingles y chino es probable que herede sesgos de esos corpus.
- Licencia Apache 2.0 permite uso comercial, pero siguen aplicando los terminos del modelo original de OpenBMB.
- Verificar la integridad de los ficheros con `SHA256SUMS` antes de desplegar; el autor lo recomienda explicitamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gerlanss/MiniCPM5-15B-A2.5B-ExpertsFirst-IQ2-Mixed-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- GGUF oficial BF16: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-GGUF
- Cuantizacion de bartowski (origen de la imatrix): https://huggingface.co/bartowski/MiniCPM5-15B-A2.5B-GGUF
- PR de RustingStrata con soporte MiniCPM5: https://github.com/RustingStudio/RustingStrata/pull/285
- Rama de RustingStrata del autor: https://github.com/gerlanss/RustingStrata/tree/feat/minicpm5-upstream
- Guia oficial de despliegue en llama.cpp: https://github.com/OpenBMB/MiniCPM/blob/main/docs/deployment/minicpm5-15b-a2.5b/llama_cpp.md
- Apoyo al autor: https://ko-fi.com/otimitare
