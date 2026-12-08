# juzbox/Qwen3.8-27B-NVFP4-GDN

## Resumen

Qwen3.8-27B-NVFP4-GDN es una cuantizacion mixta del modelo Qwen/Qwen3.8-27B (27.781 millones de parametros, licencia Apache 2.0), publicada por el usuario juzbox. El checkpoint parte del trabajo de NVIDIA (nvidia/Qwen3.8-27B-NVFP4) y aplica cuantizacion NVFP4 adicional, mediante GPTQ, a las proyecciones de las 48 capas de Gated DeltaNet (atencion lineal), manteniendo el resto de componentes (MLP, lm_head, capas de atencion, embeddings, cabeza MTP y torre de vision) con los tensores originales de NVIDIA.

El objetivo es ocupar un punto intermedio entre el checkpoint de NVIDIA (proyecciones GDN y de atencion en FP8) y las propuestas totalmente NVFP4 con entrenamiento consciente de cuantizacion (QAT), como QUASAR-QAT/Qwen3.8-27B-QUASAR-NVFP4. La hipotesis del autor es que el deterioro en llamadas a herramientas en paralelo proviene de cuantizar las proyecciones de atencion, no las de GDN, de modo que cuantizar solo estas ultimas reduce el peso leido por token sin sacrificar calidad en tool calling.

El modelo es el checkpoint por defecto del motor de inferencia QJet, disenado para ejecutar Qwen3.8-27B en una unica RTX 5090 de 32 GB. Con cache KV en NVFP4 y decodificacion especulativa DFlash2, esa tarjeta alberga una cache de 605K tokens, suficiente para el contexto completo de 262.144 tokens con ocho peticiones concurrentes e imagenes simultaneas. Tambien es compatible con vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con 48 capas de Gated DeltaNet (atencion lineal) y 16 capas de atencion, cabeza MTP y torre de vision; familia qwen3_5 |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | NVFP4 (grupo de 16, escalas e4m3) en MLP, lm_head, proyecciones GDN y embeddings; FP8 en proyecciones de atencion q/k/v/o; formato ModelOpt con quant_method modelopt y MIXED_PRECISION |
| Idiomas soportados | no disponible (la model card menciona japones e ingles en los datos de calibracion y evaluacion, sin lista oficial) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 19,5 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una arquitectura hibrida: 48 capas de Gated DeltaNet, un mecanismo de atencion lineal, combinadas con 16 capas de atencion convencional, ademas de una cabeza MTP (multi-token prediction) para decodificacion especulativa y una torre de vision. Esta ficha describe la cuantizacion, no el entrenamiento original del modelo base, cuyos detalles de preentrenamiento (numero de tokens, composicion del dataset, RLHF/DPO) no se recogen en la informacion disponible.

La cuantizacion parte de los pesos BF16 originales de Qwen/Qwen3.8-27B (revision 1d4bf0f2) y aplica GPTQ con compensacion de error por columnas y damping de 0,01. Las escalas de bloque NVFP4 (16 elementos, e4m3) se eligen por bloque entre los codigos e4m3 proximos a amax/6 (tres por debajo y uno por encima) segun el error ponderado por la Hessiana. La escala global de pesos se comparte entre in_proj_qkv e in_proj_z porque los motores las ejecutan como un unico GEMM y vLLM conserva solo la mayor de las escalas globales de una capa fusionada. Las Hessianas se calcularon con las entradas de cada proyeccion bajo el checkpoint de NVIDIA, con unos 398K tokens de calibracion: documentos tecnicos japoneses no publicos, codigo fuente (C++/CUDA/Python) y peticiones de agentes de codigo con definiciones y llamadas de herramientas; se excluyeron los datos de evaluacion (GSM8K, BFCL, conjuntos needle y japones). Las escalas de activacion (input_scale) se derivan de la escala FP8 calibrada de NVIDIA dividida entre 6.

## Capacidades

- Generacion de texto conversacional y razonamiento, heredadas del modelo base Qwen3.8-27B.
- Generacion de codigo y matematicas (evaluado en GSM8K con modo thinking desactivado).
- Tool calling y function calling, incluida la emision de varias llamadas en paralelo en una misma respuesta (BFCL v3 simple, multiple, parallel y parallel_multiple).
- Capacidades de agente y razonamiento multi-paso, con soporte para definiciones de herramientas en el prompt.
- Procesamiento de imagenes mediante la torre de vision del checkpoint de NVIDIA, conservada sin cambios.
- Contexto largo de hasta 262.144 tokens, con soporte de cache KV en NVFP4 en el motor QJet.
- Decodificacion especulativa mediante la cabeza MTP (3 tokens especulativos en la configuracion de vLLM) y DFlash2 en QJet.
- Idiomas: no se detalla una lista oficial; la calibracion y la evaluacion incluyen prompts en japones e ingles.

## Casos de uso

- Agentes de codigo en local: el modelo es el checkpoint por defecto de QJet y ofrece servidor compatible con OpenAI y Anthropic, por lo que puede conectarse a agentes de programacion que emiten llamadas a herramientas y necesitan contexto largo de repositorio en una sola RTX 5090.
- Automatizacion de tool calling en produccion: mantiene el rendimiento de BFCL del checkpoint de NVIDIA (89,7-89,8% en BFCL v3 all) con un 74% de la ganancia de decodificacion de las variantes totalmente NVFP4, lo que lo hace adecuado para asistentes que encadenan varias funciones por respuesta.
- Atencion al cliente multi-turno: la ventana de 262.144 tokens y la cache KV de 605K tokens en 32 GB permiten mantener historiales largos y ocho conversaciones concurrentes con imagenes adjuntas.
- Analisis de documentos tecnicos y codigo: los datos de calibracion incluyen documentos tecnicos en japones y codigo C++/CUDA/Python, lo que favorece tareas de resumen y extraccion sobre ese tipo de material.
- Procesamiento de imagenes en flujo conversacional: la torre de vision intacta permite responder preguntas sobre capturas, diagramas o imagenes dentro de la misma sesion que el texto.
- Despliegue en una unica GPU de consumo: con 19,5 GB de pesos en safetensors, cabe en una RTX 5090 de 32 GB y deja espacio para cache KV, a diferencia de alternativas en BF16.
- Servicio de inferencia con vLLM: compatible con vLLM v0.29.0, lo que permite integrarlo en infraestructura existente con decodificacion especulativa MTP y decodificacion de 180-205 tok/s en un solo flujo.

## Benchmarks y rendimiento

Resultados publicados por el autor, todos en una RTX 5090 con limite de 400 W, cache KV en FP8 salvo indicacion y decodificacion greedy salvo indicacion.

vLLM v0.29.0, con 3 tokens especulativos MTP:

| Metrica | nvidia | este modelo | QUASAR |
|---|---:|---:|---:|
| GSM8K (300, thinking off) | 94,7% | 95,7% | 95,0% |
| BFCL v3 all (1.000) | 89,1% | 89,8% | 87,5% |
| BFCL simple / multiple / parallel / parallel_multiple | 97,0 / 96,5 / 76,0 / 79,0 | 96,5 / 96,5 / 79,5 / 80,0 | 97,0 / 97,0 / 67,0 / 79,5 |
| Decodificacion tok/s, un flujo (codigo / JSON / prosa) | 156 / 181 / 130 | 180 / 205 / 139 | 151 / 174 / 123 |
| Tiempo hasta el primer token, prompt de 19,5K tokens | 2,62 s | 2,23 s | 2,14 s |
| Decodificacion tok/s en ese contexto | 106 | 102 | 91 |

QJet, motor propio del autor:

| Metrica | nvidia | este modelo | QUASAR |
|---|---:|---:|---:|
| KL frente al original BF16 (35.328 posiciones, prompts ja/en/codigo hasta 16K, KV FP8) | 0,0362 | 0,0445 | 0,0475 |
| BFCL v3 all (1.000) | 90,1% | 89,7% | 87,0% |
| BFCL parallel (200) | 79,0% | 78,5% | 65,5% |
| BFCL parallel + parallel_multiple, temperatura 0,7, 3 semillas (aciertos de 400, media) | 315,0 | 318,0 | 288,7 |
| Decodificacion tok/s sin especulacion (128 / 16K contexto) | 87,1 / 83,5 | 96,6 / 92,2 | 99,9 / 95,1 |
| Prefill tok/s a 19K / 73K / 194K | 9.897 / 7.697 / 5.157 | 10.956 / 8.329 / 5.435 | 11.595 / 8.654 / 5.571 |

En QJet, el modelo alcanza el 74% de la ganancia de decodificacion de QUASAR y el 62-67% de su ganancia de prefill, manteniendo la calidad del checkpoint de NVIDIA en las tareas evaluadas.

## Requisitos de hardware

- Pesos en disco: 19,5 GB en safetensors; el checkpoint de NVIDIA ocupa 21,92 GB y QUASAR 20,56 GB.
- VRAM para inferencia: 19,5 GB de pesos mas cache KV. En QJet con cache KV NVFP4 y decodificacion DFlash2, una RTX 5090 de 32 GB alberga una cache de 605K tokens, suficiente para el contexto completo de 262.144 tokens con ocho peticiones concurrentes e imagenes.
- GPU objetivo: RTX 5090 de 32 GB (unica GPU de consumo soportada de forma nativa por QJet). No se detallan requisitos para A100, H100 u otras GPU profesionales en la informacion disponible.
- Peso leido por token: 14,14 GiB (frente a 16,40 GiB de NVIDIA y 13,46 GiB de QUASAR), lo que explica parte de la mejora de velocidad.
- Despliegue: QJet (servidor compatible con OpenAI y Anthropic, pensado para agentes de codigo) y vLLM v0.29.0 con 3 tokens especulativos MTP. No se mencionan llama.cpp, Ollama ni TGI.
- Rendimiento observado: 180 / 205 / 139 tok/s de decodificacion en un flujo (codigo / JSON / prosa) con vLLM; 1.395 tok/s agregados con ocho peticiones en QJet; prefill de 10.956 tok/s con 19K de contexto en QJet.

## Comparativa con modelos similares

| Modelo | Tamano | GDN | Atencion | lm_head | Licencia | Contexto | BFCL v3 all (QJet) |
|---|---|---|---:|---|---|---:|---:|
| nvidia/Qwen3.8-27B-NVFP4 | 21,92 GB | FP8 | FP8 | NVFP4 | no disponible en la informacion | no disponible | 90,1% |
| juzbox/Qwen3.8-27B-NVFP4-GDN (este modelo) | 19,50 GB | NVFP4 (GPTQ) | FP8 | NVFP4 | apache-2.0 | 262.144 | 89,7% |
| QUASAR-QAT/Qwen3.8-27B-QUASAR-NVFP4 | 20,56 GB | NVFP4 (QAT) | NVFP4 (QAT) | BF16 | no disponible en la informacion | no disponible | 87,0% |

Frente a QUASAR, este modelo elimina el 77% de los bytes de proyeccion que aquel reduce y obtiene la mayor parte de su velocidad, pero conserva la calidad del checkpoint de NVIDIA, especialmente en llamadas a herramientas en paralelo (BFCL parallel: 78,5% frente a 65,5% en QJet; 79,5% frente a 67,0% en vLLM). Frente a NVIDIA, reduce el peso leido por token en 2,4 GB y decodifica mas rapido en vLLM (180/205/139 frente a 156/181/130 tok/s), con un KL ligeramente superior (0,0445 frente a 0,0362).

## Limitaciones y advertencias

- La cuantizacion GPTQ introduce una desviacion medible frente al modelo BF16 original: KL de 0,0445 frente a 0,0362 del checkpoint de NVIDIA, aunque inferior al 0,0475 de QUASAR.
- El autor reconoce que las variantes totalmente NVFP4 pierden capacidad en llamadas a herramientas en paralelo; este modelo mitiga el problema manteniendo la atencion en FP8, pero no se han publicado evaluaciones independientes.
- Los benchmarks proceden del propio autor y se ejecutaron en una unica RTX 5090 con limite de 400 W; no hay resultados de terceros ni en otras GPU.
- No se detalla la lista de idiomas soportados ni evaluaciones multilingues; la calibracion incluye japones e ingles, lo que puede introducir sesgos hacia esos idiomas.
- No se han publicado datos de sesgo, toxicidad o tasas de alucinacion en la informacion disponible.
- La licencia apache-2.0 permite uso comercial, pero el modelo base y el checkpoint de NVIDIA deben verificarse por separado; sus licencias no se detallan en la informacion disponible.
- El soporte principal es QJet, un motor nuevo y de un solo autor; en vLLM la compatibilidad se limita a la version v0.29.0 probada.
- El uso de decodificacion especulativa MTP y cache KV en NVFP4 puede alterar ligeramente las salidas respecto a configuraciones sin especulacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/juzbox/Qwen3.8-27B-NVFP4-GDN
- Modelo base BF16: https://huggingface.co/Qwen/Qwen3.8-27B
- Checkpoint de NVIDIA: https://huggingface.co/nvidia/Qwen3.8-27B-NVFP4
- Alternativa totalmente NVFP4 con QAT: https://huggingface.co/QUASAR-QAT/Qwen3.8-27B-QUASAR-NVFP4
- Motor de inferencia QJet: https://github.com/mkyt/qjet
