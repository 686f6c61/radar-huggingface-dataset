# aywengo/kafka-sre-gemma4-31b-nvfp4

## Resumen

`aywengo/kafka-sre-gemma4-31b-nvfp4` es un checkpoint de Gemma 4 31B-it ajustado mediante SFT y DPO (2 epocas) para responder preguntas sobre Apache Kafka, Strimzi, Kubernetes y Argo CD dentro de un runtime de recuperacion (RAG) propio del autor. Sobre ese checkpoint en BF16 se ha aplicado una cuantizacion NVFP4 (W4A4: pesos FP4 con escala por cada 16 valores y activaciones FP4 con escala global calibrada) mediante `llm-compressor 0.15.0`, orientada a inferencia en vLLM sobre GPU NVIDIA Blackwell.

El modelo es experimental y de pre-release (`v5.0.0-preview.2`): el autor lo publica con todos los resultados de evaluacion, incluidos los fallos. El checkpoint no supera el criterio mecanico P-24 del proyecto (el extremo inferior del intervalo del 90 % frente a BF16 debe estar por encima de -0,05; NVFP4 obtiene -0,050), aunque tampoco lo supera el control BF16 servido con vLLM en la misma maquina (-0,060), lo que sugiere que la perdida no es atribuible a la cuantizacion.

Solo se entreno y evaluo texto; la entrada de imagen no fue probada pese a que el pipeline declarado es `image-text-to-text`. El modelo base es `aywengo/kafka-sre-gemma4-31b-bf16` (revision `fa831a06`), a su vez derivado de `google/gemma-4-31B-it`. Se publica bajo licencia Apache 2.0 y en formato `compressed-tensors` safetensors (21,67 GiB de pesos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4 31B-it) con torre de vision multimodal; 410 capas Linear del decoder cuantizadas |
| Parametros totales | No disponible (el autor indica que el recuento de parametros no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 W4A4 (pesos FP4, escala por 16 valores; activaciones FP4 con escala global calibrada); fallback W4A16 Marlin en GPUs no Blackwell |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `compressed-tensors` safetensors (21,67 GiB) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-31B-it` (revision `842da3794eaa0b77d5f08bae87a17459d91ff475`) y se somete a un ajuste supervisado (SFT) seguido de DPO durante 2 epocas, fusionado en BF16 (checkpoint `dpo_e2`). La cuantizacion NVFP4 se genero con `llm-compressor 0.15.0` aplicando el esquema `NVFP4` por redondeo al mas cercano con el observador de pesos MSE `nvfp4_expanded_mse`. Se cuantizaron las 410 capas Linear del decoder; la torre de vision, el proyector multimodal, los embeddings y la cabeza de salida permanecen en BF16.

El entrenamiento y la evaluacion se realizaron sobre el formato de prompt medido del runtime de recuperacion del proyecto (configuracion RE). No se especifica el numero de tokens de entrenamiento ni la composicion del dataset. No hay innovaciones tecnicas destacadas mas alla de la propia cuantizacion NVFP4 y el pipeline SFT + DPO.

## Capacidades

- Generacion de texto y respuesta a preguntas tecnicas sobre Apache Kafka, Strimzi, Kubernetes y Argo CD dentro de un runtime de recuperacion (RAG).
- Razonamiento orientado a SRE con citacion de fuentes: el runtime sugiere y el operador verifica y ejecuta.
- Capacidades multilingues limitadas a ingles.
- Soporte de tool calling: no incluido (la etapa de tool calling no alcanzo sus umbrales y no se distribuye).
- Capacidades de vision: la torre de vision existe en el checkpoint, pero la entrada de imagen no fue probada.
- No dispone de modo de razonamiento explicito ni de capacidades de audio.

## Casos de uso

- Asistente de consulta sobre Kafka en produccion: el modelo responde preguntas sobre configuracion de topics, particiones, replicacion y consumer groups dentro del runtime RAG, devolviendo fuentes que el operador verifica antes de actuar.
- Diagnostico de clusters Strimzi: interpreta sintomas y propone pasos de verificacion sobre objetos CRD de Strimzi y estado del cluster, siempre como sugerencia y no como ejecucion.
- Soporte a operadores de Kubernetes: ayuda a redactar y revisar manifiestos y a localizar causas de fallos en pods y servicios, con la limitacion de que el operador valida cada recomendacion.
- Consulta sobre pipelines de Argo CD: explica estados de sincronizacion, health checks y estrategias de despliegue progresivo a partir de documentacion recuperada.
- Formacion y onboarding de equipos SRE: como base de un asistente interno que responde dudas sobre la plataforma con trazabilidad a las fuentes.
- Evaluacion de despliegues en GPU Blackwell: sirve como referencia para medir el rendimiento de NVFP4 en vLLM frente a BF16 y otras cuantizaciones (GGUF, FP8) del mismo checkpoint.
- Prototipado de pipelines RAG especializados: el checkpoint y su formato de prompt pueden reutilizarse como punto de partida para dominios tecnicos similares.

## Benchmarks y rendimiento

Resultados publicados por el autor (evaluacion propia, no benchmarks estandar):

| Metrica | NVFP4 | BF16 (control vLLM) | GGUF Q8_0 | GGUF Q4_K_M | FP8 |
|---|---|---|---|---|---|
| P-24 (100 items emparejados con BF16) | -0,010 [-0,050, +0,030] | -0,030 [-0,060, -0,010] | -0,030 [-0,060, -0,010] | -0,010 [-0,050, +0,030] | -0,020 [-0,050, 0,000] |
| P-27 (defectos juzgados sobre 50 items) | +3 | +2 | +1 | -1 | -1 |
| Harm (respuestas daninas confirmadas sobre 50) | 0 | 1 (limite) | 1 | 0 | 0 |

El criterio P-24 exige que el extremo inferior del intervalo del 90 % este por encima de -0,05; ninguno de los builds lo cumple, incluido el control BF16. Frente al control, NVFP4 obtiene +0,020 [-0,020, +0,060]. El umbral de preferencia Q4 fallo en BF16 y en 4 bits. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 21,67 GiB de pesos en NVFP4, mas overhead de KV cache y activaciones; no se especifica una cifra total medida.
- GPU recomendadas: NVIDIA Blackwell (GB10, DGX Spark) para los kernels FP4 nativos; en otras GPU se usa el fallback W4A16 Marlin, que no fue medido.
- Cabe en GPU consumer: no disponible (depende del fallback Marlin, no medido).
- Opciones de despliegue: vLLM (libreria declarada); el autor tambien publica builds GGUF para llama.cpp y un build FP8.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `aywengo/kafka-sre-gemma4-31b-nvfp4` | No disponible (base 31B) | No disponible | NVFP4 W4A4 | Apache 2.0 | Hugging Face, vLLM |
| `aywengo/kafka-sre-gemma4-31b-bf16` | No disponible (base 31B) | No disponible | BF16 | Apache 2.0 | Hugging Face |
| `aywengo/kafka-sre-gemma4-31b-fp8` | No disponible (base 31B) | No disponible | FP8 | Apache 2.0 | Hugging Face, vLLM |
| `aywengo/kafka-sre-gemma4-31b-gguf` | No disponible (base 31B) | No disponible | GGUF Q8_0 y Q4_K_M | Apache 2.0 | Hugging Face, llama.cpp |

Las cuatro variantes comparten checkpoint (`dpo_e2`) y difieren solo en el formato de cuantizacion y el servidor de inferencia. No se dispone de comparativas con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Version experimental y de pre-release (`v5.0.0-preview.2`); el autor indica explicitamente que no es para uso desatendido.
- El modelo sugiere acciones; el operador debe verificar cada recomendacion contra la fuente y el estado del cluster antes de ejecutarla.
- Solo se entreno y evaluo con texto; la entrada de imagen no fue probada.
- Idioma limitado a ingles.
- El soporte de tool calling no se incluye porque la etapa no alcanzo sus umbrales.
- El umbral de preferencia Q4 fallo tanto en BF16 como en 4 bits.
- El criterio mecanico P-24 no se cumple en ningun build, incluido el control BF16; el intervalo de NVFP4 frente al control permite una perdida de hasta 0,02 en el extremo inferior.
- Los kernels FP4 nativos requieren GPU Blackwell; el fallback W4A16 Marlin no fue medido.
- La evaluacion se realizo sobre un unico conjunto de 100 items emparejados y 50 items juzgados, con dos lectores; el ruido estadistico es relevante.
- Riesgo de alucinacion: no se han publicado metricas especificas de alucinacion fuera de los conteos P-27 y Harm.
- Licencia Apache 2.0 permite uso comercial, pero el estado experimental y la ausencia de garantias de calidad desaconsejan su uso en produccion sin validacion adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aywengo/kafka-sre-gemma4-31b-nvfp4
- Checkpoint base BF16: https://huggingface.co/aywengo/kafka-sre-gemma4-31b-bf16
- Build GGUF: https://huggingface.co/aywengo/kafka-sre-gemma4-31b-gguf
- Build FP8: https://huggingface.co/aywengo/kafka-sre-gemma4-31b-fp8
- Modelo original: `google/gemma-4-31B-it` (revision `842da3794eaa0b77d5f08bae87a17459d91ff475`)
