# gerlanss/MiniCPM5-15B-A2.5B-ExpertsFirst-IQ2-Mixed-GGUF

## Resumen

MiniCPM5-15B-A2.5B-ExpertsFirst-IQ2-Mixed-GGUF es una cuantizacion GGUF experimental de precision mixta del modelo OpenBMB MiniCPM5-15B-A2.5B, publicada por el usuario gerlanss. Se trata de una variante de muy baja precision (2,6513 bits por peso de media) pensada para reducir el peso del modelo hasta unos 4,64 GiB, conservando los tensores de expertos en primer lugar para facilitar el almacenamiento en cache de expertos durante la inferencia.

El modelo subyacente es un transformer de tipo mixture-of-experts (MoE) con 15.002.556.640 parametros totales y aproximadamente 2.500 millones de parametros activos por token, segun indica el nombre del modelo base. Es un modelo puramente de texto, orientado a generacion conversacional, con soporte para ingles y chino.

La relevancia de esta publicacion es practica: demuestra que es posible ejecutar un MoE de 15B en una GPU de consumo de 12 GiB como la RTX 3060, a costa de una degradacion de calidad no cuantificada formalmente. El autor advierte explicitamente de que no se ha completado ninguna comparacion de calidad contra el BF16 original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mixture-of-experts (MoE) |
| Parametros totales | 15.002.556.640 |
| Parametros activos | Aproximadamente 2.500 millones (por nombre del modelo base) |
| Longitud de contexto | El modelo base anuncia contexto nativo largo; el autor probo con 122.880 tokens de capacidad asignada y 65.536 en llama.cpp, sin validar el maximo nativo |
| Tipos de cuantizacion | GGUF mixta: IQ2_XS (gate/up de expertos), IQ2_S (down de expertos), Q5_K (embeddings y salida), media de 2,6513 bits por peso |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF, dividido en dos shards (4.977.162.752 bytes en total, 4,64 GiB) |

## Arquitectura y entrenamiento

El modelo base MiniCPM5-15B-A2.5B es un transformer con capa de mixture-of-experts desarrollado por OpenBMB. Esta publicacion concreta no entrena ningun modelo: es una cuantizacion del GGUF oficial en BF16 (SHA-256 `46fafffe4cfa5349e07837399509bcf513628f97df231a13f6815ed9ffceb018`), partiendo de la receta Q4_K_M. Los tensores de expertos gate/up se cuantizan a IQ2_XS, los down de expertos a IQ2_S, y los embeddings de tokens y la capa de salida a Q5_K.

La matriz de importancia (imatrix) utilizada proviene del repositorio de bartowski (SHA-256 `2028773b15ab6750ecae6d08be7c8ec1cf7d714b833db027c99093b2b41387b5`); el autor aclara que la calibracion no fue realizada por el. La ordenacion "ExpertsFirst" coloca los tensores de expertos al principio del archivo para favorecer el cacheado de expertos, pero no modifica la arquitectura original. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y respuesta a instrucciones en el marco de un modelo de chat.
- Soporte de tool calling / function calling, validado por el autor con streaming y sin streaming tanto en el Q4_K_M oficial como en esta release.
- Soporte de peticiones concurrentes con estado de slot separado (validado con seis peticiones simultaneas en el fork de RustingStrata).
- Capacidades multilingues limitadas a ingles y chino.
- API compatible con OpenAI a traves de RustingStrata o llama-server.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido (thinking mode) en la informacion disponible.

## Casos de uso

- Despliegue en GPU de consumo: con 4,64 GiB de pesos, el modelo cabe en una RTX 3060 de 12 GiB junto con cache KV cuantizada a Q8, lo que permite probar un MoE de 15B en hardware de gama media. El autor reporta 125,6 tokens/s de generacion con prompts de 512 tokens en este escenario.
- Prototipado de agentes con tool calling: el modelo soporta function calling con y sin streaming, lo que permite integrarlo en frameworks de agentes que consumen la API compatible con OpenAI en `http://127.0.0.1:8080/v1`.
- Servicio de chat concurrente de bajo coste: el fork de RustingStrata soporta multiples slots con estado separado, validado con seis peticiones simultaneas, adecuado para entornos de desarrollo o demos internas.
- Evaluacion de cuantizaciones agresivas: util como banco de pruebas para investigadores que quieran medir la degradacion de un MoE a 2,65 bits por peso frente al BF16, aunque el autor no haya publicado esa comparacion.
- Procesamiento de contextos largos en local: la configuracion de ejemplo asigna 122.880 tokens de capacidad con cache KV en Q8, lo que permite experimentar con documentos largos en hardware modesto (aunque el benchmark maximo real fue de 32.768 tokens).
- Integracion en pipelines de llama.cpp: compatible con builds de llama.cpp desde b12847 segun OpenBMB, lo que facilita su uso en herramientas existentes como llama-server con `--jinja` y cache KV cuantizada.
- Experimentacion con cacheado de expertos: la ordenacion ExpertsFirst esta pensada para flujos que cachean tensores de expertos, util para quienes investigan tecnicas de offload y swapping en MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor indica explicitamente que no se ha completado ninguna comparacion formal de calidad contra el BF16.

Rendimiento local medido por el autor (Windows, i7-9700F, 32 GiB RAM, RTX 3060 12 GiB, RustingStrata CUDA, 4 hilos, limite del 60% de CPU, contexto de 122.880 tokens asignado, cache KV Q8, chunk 4.096, un slot, MTP desactivado, 128 tokens generados):

| Tokens de prompt | Procesamiento de prompt (tokens/s) | Generacion (tokens/s) |
|---:|---:|---:|
| 512 | 2.125,2 | 125,6 |
| 8.192 | 2.297,1 | 108,1 |
| 32.768 | 1.372,5 | 71,7 |

El autor advierte de que son mediciones locales pequenas, no garantias generales, y que los 4.320 expertos residian en GPU sin ejercitar el swapping a host.

## Requisitos de hardware

- VRAM estimada: los pesos ocupan 4,64 GiB; con cache KV en Q8 y contexto largo la huella crece de forma significativa. El autor ejecuto con exito en una RTX 3060 de 12 GiB con contexto de 122.880 tokens asignado.
- GPU recomendadas: RTX 3060 12 GiB validada por el autor; GPUs con 12 GiB o mas (RTX 4070, RTX 4080, RTX 4090, A100, H100) deberian acomodar el modelo con margen amplio.
- Cabe en GPU de consumo: si, al menos en la RTX 3060 12 GiB probada, con todos los expertos residentes en GPU.
- Opciones de despliegue: RustingStrata (build CUDA personalizado con soporte MiniCPM5, pendiente en el PR #285 del repositorio oficial) y llama.cpp (soporte documentado por OpenBMB desde b12847; el autor probo b12973).
- Latencia y throughput: ver tabla de la seccion anterior; 125,6 tokens/s de generacion con prompts cortos y 71,7 tokens/s con prompts de 32.768 tokens en el hardware descrito.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-ExpertsFirst-IQ2-Mixed (esta ficha) | 15,0B totales / ~2,5B activos | Nativo no validado; probado hasta 122.880 de capacidad | IQ2 mixta (2,65 bpw) | Apache 2.0 | GGUF en HF |
| openbmb/MiniCPM5-15B-A2.5B (BF16) | 15,0B totales / ~2,5B activos | No disponible en la informacion | BF16 | Apache 2.0 | Peso original en HF |
| openbmb/MiniCPM5-15B-A2.5B-GGUF (Q4_K_M oficial) | 15,0B totales / ~2,5B activos | No disponible en la informacion | Q4_K_M | Apache 2.0 | GGUF en HF |
| bartowski/MiniCPM5-15B-A2.5B-GGUF | 15,0B totales / ~2,5B activos | No disponible en la informacion | Varias (fuente de la imatrix) | Apache 2.0 | GGUF en HF |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Cuantizacion agresiva y experimental: 2,6513 bits por peso, sin comparacion formal de calidad contra BF16; es probable una degradacion notable en tareas complejas, aunque no cuantificada.
- La imatrix utilizada proviene de un tercero (bartowski) y su calibracion no fue realizada por el autor de esta release.
- Solo soporta ingles y chino; no hay soporte documentado de otros idiomas.
- El contexto nativo del modelo base no ha sido validado en esta cuantizacion; las cifras de 122.880 tokens son capacidad asignada, no contexto probado.
- Requiere builds no estandar: RustingStrata necesita un fork con soporte MiniCPM5 (PR #285 pendiente de fusion) y llama.cpp necesita versiones desde b12847.
- Los benchmarks de velocidad son una medicion local unica en hardware concreto (RTX 3060, i7-9700F) y no constituyen garantia de rendimiento.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no mitigado ni evaluado en esta release.
- Sesgos conocidos: no documentados en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero se aplican los terminos del modelo original de OpenBMB.
- Verificar la integridad de los archivos con `SHA256SUMS`; los dos shards deben mantenerse juntos y cargarse desde el primero.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gerlanss/MiniCPM5-15B-A2.5B-ExpertsFirst-IQ2-Mixed-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- GGUF oficial BF16: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-GGUF/tree/9f0e57b2c67d789c4d746ea10090653fa37886c9
- GGUF de bartowski (fuente de la imatrix): https://huggingface.co/bartowski/MiniCPM5-15B-A2.5B-GGUF/tree/8af4eab0f09d09d81cfcaaa5b6e6b85be3ee128a
- PR de RustingStrata con soporte MiniCPM5: https://github.com/RustingStudio/RustingStrata/pull/285
- Fork de RustingStrata con soporte MiniCPM5: https://github.com/gerlanss/RustingStrata/tree/feat/minicpm5-upstream
- Guia de despliegue con llama.cpp de OpenBMB: https://github.com/OpenBMB/MiniCPM/blob/main/docs/deployment/minicpm5-15b-a2.5b/llama_cpp.md
