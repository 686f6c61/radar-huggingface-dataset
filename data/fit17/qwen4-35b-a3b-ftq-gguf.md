# FIT17/Qwen4-35B-A3B-FTQ-GGUF

## Resumen

Qwen4-35B-A3B-FTQ-GGUF es una cuantizacion en formato GGUF del modelo base ukisai/Swift-Qwen4-35B-A3B, una variante afinada del Qwen4-35B-A3B con arquitectura Mixture-of-Experts (MoE). Lo publica el usuario FIT17 bajo el metodo FTQ (Fast/Tuned Quantization, segun el repositorio enlazado en la model card), con el objetivo de reducir el peso del backbone de texto a 10,02 GiB incluyendo el modulo MTP (Multi-Token Prediction), un 85,0% menos que los 66,86 GiB del modelo original en BF16. La cuantizacion esta disenada para ejecutarse en GPUs de consumo mediante una rama especifica de llama.cpp.

El modelo conserva capacidad de entrada texto e imagen (pipeline image-text-to-text), con un encoder de vision separado en formato mmproj. La ficha tecnica del autor reporta una tasa de acuerdo Top-1 del 88,54% frente al modelo BF16 de referencia en posiciones de respuesta, y un 79,275% en WikiText-2, con un backbone de 2,30 bits por peso (bpw). Es relevante ahora porque permite desplegar un MoE de 35.000 millones de parametros totales (3.000 millones activos) en un espacio de 10 GiB, algo impracticable con cuantizaciones convencionales de 2 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con modulo MTP (Multi-Token Prediction); backbone de texto mas encoder de vision separado |
| Parametros totales | 35.037.607.040 pesos en el backbone de texto (segun la model card); 20.480.458.752 parametros reportados en metadatos del Hub |
| Parametros activos | 3.000 millones (segun el sufijo A3B del nombre; no confirmado en la informacion disponible) |
| Longitud de contexto | 4096 tokens en el ejemplo de ejecucion proporcionado (`-c 4096`); no se especifica el maximo nativo |
| Tipos de cuantizacion | FTQ 10GiB (2,30 bpw), FTQ8_0, FTQ6_0, FTQ4_0 (encoder de vision); IQ4_NL para la tabla n-gram |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp, rama `ftq`) |

## Arquitectura y entrenamiento

El modelo parte de ukisai/Swift-Qwen4-35B-A3B, una variante de Qwen4-35B-A3B orientada a razonar con menos tokens. La arquitectura es un transformer Mixture-of-Experts con 35.037.607.040 pesos en el backbone de texto (incluyendo embeddings de tokens y cabeza de salida) y un modulo MTP para decodificacion especulativa. El encoder de vision se distribuye por separado en formato mmproj, en dos variantes: BF16 (861 MiB) y FTQ8_0 (443 MiB).

La cuantizacion FTQ reduce el backbone a 2,30 bits por peso (excluyendo MTP y la tabla n-gram), con un archivo principal de 10,02 GiB. Incluyendo la tabla n-gram compartida, los pesos de texto ocupan 20,75 GiB, un 80,2% menos que los 105,01 GiB del Swift BF16. El autor reporta que FTQ mantiene un 88,54% de acuerdo Top-1 con BF16 en 206.439 posiciones de respuesta (95 muestras validas de 100), frente al 85,23% de IQ2_XXS. No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO).

## Capacidades

- Generacion de texto y razonamiento con menos tokens que el modelo Qwen4 base, segun la model card del modelo Swift.
- Comprension de imagenes (image-text-to-text) mediante encoder de vision separado en formato mmproj.
- Decodificacion especulativa con MTP (`--spec-type draft-mtp --spec-draft-n-max 1`), con tasa de acierto Top-1 del borrador del 82,86% en FTQ frente al 80,05% en Swift BF16.
- Ejecucion local en llama.cpp mediante la rama `ftq`, con soporte de `llama-server` y endpoint HTTP compatible.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de chat local en GPU de consumo: el archivo principal de 10,02 GiB mas la tabla n-gram de 10,73 GiB permiten ejecutar un MoE de 35B en GPUs con 24 GB de VRAM (RTX 4090, RTX 3090) mediante llama-server, con contexto de 4096 tokens.
- Analisis de imagenes en local: con el encoder mmproj FTQ8_0 (443 MiB) o BF16 (861 MiB) se puede procesar entrada imagen-texto en el mismo servidor llama.cpp, util para tareas de descripcion, OCR o respuesta visual sin enviar datos a la nube.
- Despliegue en entornos con restricciones de memoria: la reduccion del 85,0% respecto al BF16 (66,86 GiB a 10,02 GiB) permite servir el modelo en estaciones de trabajo con una sola GPU de 16-24 GB, donde el modelo original no cabe.
- Prototipado de decodificacion especulativa: el modulo MTP incluido y la rama `ftq` de llama.cpp permiten experimentar con `--spec-type draft-mtp` para acelerar la generacion, con tasas de acierto del borrador medidas (82,86% Top-1 en FTQ).
- Evaluacion comparativa de cuantizaciones: el autor publica metricas de acuerdo Top-1, KL, JSD y TVD frente a BF16, IQ2_XXS, IQ2_S y Q4_K_M, lo que permite usar el modelo como referencia en estudios de degradacion por cuantizacion.
- Integracion en pipelines de CI/CD o servicios internos: al exponer `llama-server` en `http://127.0.0.1:8080` con API compatible, puede conectarse a herramientas que consuman endpoints de chat sin depender de infraestructura cloud.
- Razonamiento con presupuesto de tokens reducido: al estar basado en Swift, orientado a razonar con menos tokens, es adecuado para aplicaciones donde el coste por token generado es critico.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad frente al modelo BF16 de referencia (no benchmarks de tareas como MMLU o HumanEval, que no estan disponibles en la informacion proporcionada):

| Variante | Tamano modelo principal (con MTP) | bpw del backbone | Acuerdo Top-1 en respuesta | Acuerdo Top-1 WikiText-2 |
|---|---:|---:|---:|---:|
| FTQ 10GiB | 10,02 GiB | 2,30 | 88,54% | 79,275% |
| GGUF IQ2_XXS | 11,06 GiB | 2,60 | 85,23% | 76,94% |
| GGUF IQ2_S | 13,06 GiB | 3,09 | 88,42% | 81,20% |
| GGUF Q4_K_M | 22,04 GiB | 5,27 | 94,57% | 90,70% |
| Swift BF16 | 66,86 GiB | 16,00 | 100% (referencia) | 100% (referencia) |

Comparacion FTQ frente a Unsloth UD-IQ1_M a ~10 GiB (mismas 206.439 posiciones de respuesta, referencia Swift BF16):

| Modelo | Tamano | Top-1 | KL | JSD | TVD |
|---|---:|---:|---:|---:|---:|
| FTQ 10GiB | 10,02 GiB | 88,54% | 0,15839 | 0,04499 | 0,10808 |
| Unsloth UD-IQ1_M | 10,08 GiB | 86,19% | 0,20187 | 0,06229 | 0,13709 |

Tasa de acierto del borrador MTP (Top-1 hit rate entre borrador y backbone):

| Modelo (backbone + MTP) | Top-1 hit rate | KL | JSD | TVD |
|---|---:|---:|---:|---:|
| Swift BF16 | 80,05% | 0,54742 | 0,11928 | 0,19739 |
| FTQ 10GiB | 82,86% | 0,34979 | 0,09512 | 0,17492 |

Error del encoder de vision (32 imagenes MathVista, computo BF16, comparado con el encoder original de Swift):

| Encoder | Tamano | MSE | Similitud coseno |
|---|---:|---:|---:|
| FTQ8_0 | 443 MiB | 4,9123 x 10^-6 | 0,999446 |
| Swift GGUF Q8_0 | 467 MiB | 7,1170 x 10^-6 | 0,999198 |
| ggml-org GGUF Q8_0 | 586 MiB | 6,0788 x 10^-6 | 0,999315 |
| FTQ4_0 | 231 MiB | 4,7701 x 10^-5 | 0,994617 |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo principal (10,02 GiB) mas la tabla n-gram obligatoria (10,73 GiB) suman 20,75 GiB de pesos de texto; el encoder de vision anade 443 MiB (FTQ8_0) o 861 MiB (BF16). Con overhead de contexto de 4096 tokens, se necesita aproximadamente 22-24 GB de VRAM.
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB) o GPUs profesionales con 24 GB o mas (A5000, A6000). En GPUs de 16 GB no caben ambos archivos simultaneamente.
- Cabe en consumer GPU: si, en GPUs de 24 GB; no en GPUs de 8-16 GB con la configuracion completa texto+vision.
- Opciones de despliegue: llama.cpp en la rama `ftq` (repositorio `lifeiteng/llama.cpp/tree/ftq`), con `llama-server` y endpoint HTTP en `http://127.0.0.1:8080`. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El modulo MTP permite decodificacion especulativa (`--spec-type draft-mtp --spec-draft-n-max 1`), que puede reducir la latencia de generacion, pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FIT17/Qwen4-35B-A3B-FTQ-GGUF | 35B totales (3B activos, segun nombre) | 4096 en ejemplo | 10,02 GiB (principal) + 10,73 GiB (n-gram) | Apache 2.0 | GGUF, llama.cpp rama ftq |
| ukisai/Swift-Qwen4-35B-A3B-GGUF (IQ2_XXS) | 35B | no disponible | 11,06 GiB | Apache 2.0 | GGUF, llama.cpp estandar |
| ukisai/Swift-Qwen4-35B-A3B-GGUF (Q4_K_M) | 35B | no disponible | 22,04 GiB | Apache 2.0 | GGUF, llama.cpp estandar |
| unsloth/Qwen4-35B-A3B-GGUF (UD-IQ1_M) | 35B | no disponible | 10,08 GiB | Apache 2.0 | GGUF, llama.cpp estandar |
| ukisai/Swift-Qwen4-35B-A3B (BF16) | 35B | no disponible | 66,86 GiB | Apache 2.0 | safetensors |

## Limitaciones y advertencias

- Requiere la rama `ftq` de llama.cpp; no es compatible con el llama.cpp principal ni, presumiblemente, con Ollama, LM Studio o vLLM sin adaptacion.
- La tabla n-gram (`ngram-Qwen4-35B-A3B-IQ4_NL.gguf`, 10,73 GiB) es obligatoria tanto para texto como para imagen y debe cargarse con `--ple`; sin ella el modelo no funciona.
- Perdida de fidelidad frente a BF16: 88,54% de acuerdo Top-1 en respuestas y 79,275% en WikiText-2, inferior al Q4_K_M (94,57% y 90,70%).
- El acuerdo Top-1 se midio en 95 de 100 muestras; 5 muestras tuvieron generaciones incompletas, lo que indica riesgo de degradacion en algunas entradas.
- La cuantizacion a 2,30 bpw puede aumentar el riesgo de alucinacion y de errores en tareas de razonamiento o codigo frente al modelo BF16, aunque no se publican benchmarks de tarea para cuantificarlo.
- El contexto del ejemplo es de 4096 tokens; no se especifica la longitud maxima nativa ni el comportamiento con contextos largos.
- Idiomas soportados no disponibles; no se puede confirmar el rendimiento multilingue.
- El modelo esta basado en Swift-Qwen4-35B-A3B, una variante afinada, no en Qwen4-35B-A3B original; los resultados de benchmarks del modelo Swift deben consultarse en su model card.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse las condiciones de la licencia del modelo base y del modelo Swift.
- El repositorio tiene 4 descargas y 0 likes en el momento de la consulta; es un modelo reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/FIT17/Qwen4-35B-A3B-FTQ-GGUF
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Benchmarks del modelo Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B#benchmarks
- Cuantizaciones GGUF de Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GGUF
- Evaluacion de cuantizacion de UkisAI: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GGUF#quantization-quality--full-18-quant-kld-vs-swift-bf16-parent
- Repositorio FTQ: https://github.com/lifeiteng/FTQ
- Rama ftq de llama.cpp: https://github.com/lifeiteng/llama.cpp/tree/ftq
- Perfil del autor en X: https://x.com/FeitengLi
- Cuantizacion Unsloth comparable: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/main/UD-IQ1_M
- Encoder de vision ggml-org: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF/blob/main/mmproj-Qwen4-35B-A3B-Q8_0.gguf
