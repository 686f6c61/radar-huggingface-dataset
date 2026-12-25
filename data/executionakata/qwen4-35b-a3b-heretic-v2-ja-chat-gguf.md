# executionakata/Qwen4-35B-A3B-Heretic-v2-ja-chat-GGUF

## Resumen

Qwen4-35B-A3B-Heretic-v2-ja-chat-GGUF es una distribucion en formato GGUF del modelo Qwen4-35B-A3B, un transformer de arquitectura MoE (Mixture of Experts) con 35B de parametros totales y A3B de parametros activos, publicado por el usuario executionakata sobre las variantes no censuradas de OS-Software. El modelo se orienta a chat y prosa creativa en japones, e incorpora una optimizacion sin entrenamiento (conditioned output.weight optimization aplicada mediante el toolkit Qwen4-35B-A3B-ja-kit v0.5.0) que modifica unicamente la matriz de salida para reducir fugas de idioma extranjero, simplificado chino y rutas de escape basadas en simbolos.

La intervencion no altera las capas del transformer ni la segunda mitad del embedding PLE: los pesos de todas las capas (blk.0 a blk.39) coinciden bit a bit con el modelo base. El objetivo practico es que, manteniendo la recomendacion de muestreo oficial con temperature=1.0, el modelo produzca texto en japones con muy pocas incursiones en ingles, chino o simbolos no deseados, algo especialmente util en tareas de prosa larga y roleplay.

Es relevante ahora porque combina una arquitectura MoE de ultima generacion con una licencia Apache-2.0 permisiva y una distribucion pensada para ejecucion local con llama.cpp, LM Studio, Ollama y el Toolkit Strata. El repositorio incluye tres cuantizaciones (UD-Q4_K_XL, UD-Q5_K_XL y UD-Q8_K_XL) con K-quant por capa, orientadas a equipos con GPU de gama alta o servidores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts), base Qwen4-35B-A3B |
| Parametros totales | 35B nominales (A3B); metadatos del Hub: 56.376.690.560 parametros en pesos |
| Parametros activos | A3B (~3B activos por token, segun nombre del modelo) |
| Longitud de contexto | No disponible (la model card menciona pruebas con entradas de 12.369 tokens; no declara el maximo oficial) |
| Tipos de cuantizacion | UD-Q4_K_XL (output Q6_K, PLE IQ4_NL, 36,24 GB), UD-Q5_K_XL (output Q8_0, PLE Q5_1, 43,20 GB), UD-Q8_K_XL (Q8_0/Q8_0, 62,29 GB) |
| Idiomas soportados | Japones y ingles (objetivo primario: japones) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (dos shards por cuantizacion, con PLE en el segundo shard) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) donde el numero "A3B" indica aproximadamente 3.000 millones de parametros activos por token de un total nominal de 35.000 millones. Incluye una segunda matriz de embedding PLE (per-layer token embedding) que vive en el segundo shard del GGUF. La distribucionls, `Heretic-v2`, se apoya en una variante no censurada del base publicada por OS-Software.

Sobre ese base no se ha realizado fine-tuning adicional: el autor aplica una ruta sin entrenamiento que modifica unicamente `output.weight`, con 53.492 filas llevadas a cero (incluidas 252 claves con prefijo UTF-8 estatico), 134.316 filas escritas con atenuacion condicional (escape en ingles, acentos europeos, prefijos UTF-8 suaves, chino del grupo A) y 60.512 filas preservadas por completo (vocabulario japones, abreviaturas cotidianas y tokens especiales). La tecnica se implementa a traves del kit `executionakata/Qwen4-35B-A3B-ja-kit v0.5.0` con el perfil `--profile novel` y una sonda especifica `probe_ja_v2_heretic.npz`; CVEC se desactiva. La validacion se realizo mediante verificacion difusa de las 248.320 filas del archivo de salida (errores cero) en todas las cuantizaciones, aunque solo UD-Q4_K_XL fue medida en GPU real.

## Capacidades

- Generacion de texto y prosa creativa larga en japones, con control de fugas hacia ingles y chino.
- Roleplay y chat conversacional con preservacion de terminos cotidianos (`LINE`, `SNS`, `Wi-Fi`, `500kcal`, `1920x1080`, `Tōkyō`).
- Capacidad de modo de razonamiento con etiquetas think, ajustable mediante `reasoning_budget_tokens` en Strata.
- Soporte de cuantizacion agresiva (K-quants) orientada a ejecucion local con llama.cpp, LM Studio y Ollama.
- Mantiene las capacidades del base Qwen4-35B-A3B en codigo, agentes y llamada a herramientas, aunque el ajuste de salida penaliza el vocabulario no japones (el propio autor recomienda, para coding/general, el repositorio `Qwen4-35B-A3B-ja-coding-GGUF`).
- Multilingue limitado a ja y en. No se han declarado capacidades multimodales adicionales; el repo sugiere usar el `mmproj` de la variante no modificada de OS-Software si se desea vision.

## Casos de uso

- Generacion de novelas y prosa larga en japones: el ajuste de salida reduce las fugas a chino simplificado y simbolos, lo que permite generar pasajes de mas de 8.000 caracteres con fidelidad idiomatica.
- Roleplay y personajes conversacionales en japones: la preservacion de vocabulario cotidiano y la supresion de rutas de escape evitan que la salida caiga en ingles cuando se fija un tono coloquial o mas libre.
- Chatbot japones en produccion local con llama-server: unica dependencia en runtime (shards GGUF + llama.cpp), latencia conocida (~12-13 tok/s en UD-Q4_K_XL) y licencia Apache-2.0.
- Escritura asistida con restricciones de formato: combinado con `reasoning_budget_tokens=1536-2048` se puede controlar longitud sin disparar el modo de razonamiento.
- Evaluacion de mitigacion de deriva linguistica en modelos MoE: el repositorio publica metricas de fuga (Top-64 prohibidos 0/5.994, fugas 0/0 en 40 respuestas a cuatro temperaturas) que sirven como referencia reproducible.
- Prototipado en Strata: el toolkit permite aplicar el perfil `--profile novel` y acepta doble parche rechazado, util para comparar contra el base sin recompilar.
- Fine-tuning posterior sobre el base: al haberse tocado solo `output.weight`, el resto de la red es identico al base, por lo que un ajuste adicional (por ejemplo, sobre un corpus japones) parte de pesos sin deuda de entrenamiento.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (sobre UD-Q4_K_XL, `quant_quality.py`, 5.994 posiciones, frente al base `Heretic-v2` sin modificar, CVEC OFF):

| Metrica | Modelo (v0.5.0 Track B) | Base `Heretic-v2` |
|---|---|---|
| `code` Top-1 / KL / PPL | 98,30% / 0,00246 / 1,973 | Top-1 no disponible; KL/PPL base 1,980 (sobre esta metrica) |
| `english` Top-1 / KL / PPL | 97,40% / 0,00180 / 5,482 | No disponible |
| `agent` Top-1 / KL | 99,30% / 0,00216 | No disponible |
| `ja_novel` PPL | 36,684 (-6,36%) | 39,177 |
| `ja_novel` ingles por 1k tokens (k=20) | 0,58 (-81,8%) | 3,18 |
| Top-64 palabras prohibidas | 0 / 5.994 | 1.361 |

Resultados adicionales con PLE Q8_0 (21,76 GB) combinado con UD-Q4_K_XL en Strata: PPL ja_novel 36,754, fugas de ingles 0,38/1k (-85,4%), prohibidos 0/5.994. En pruebas de generacion a cuatro temperaturas (0,1 / 0,6 / 0,8 / 1,0) sobre 40 respuestas y 107.964 tokens generados: idiomas extranjeros 0/0, escapes por simbolos 0/40, `latin_ext` 0/40 y `U+FFFD` 0/40.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- UD-Q4_K_XL: 36,24 GB en dos shards. Cabe en GPUs con 48 GB o mas (A6000, L40S, RTX 6000 Ada, A100 40 GB ajustando contexto y batch).
- UD-Q5_K_XL: 43,20 GB. Necesita 48 GB o mas (A100 80 GB, H100, L40S 48 GB).
- UD-Q8_K_XL: 62,29 GB. Requiere A100 80 GB, H100 80 GB, o configuraciones multi-GPU. No cabe en consumer.
- No cabe en GPUs de consumo de 24 GB (4090, 3090) a estas cuantizaciones. Para ese perfil seria necesario un GGUF menor (por ejemplo Q4_K_M de la linea `Qwen4-35B-A3B-JA-SelfCleanV2-u65-GGUF`, 0.6.0) o descarga en CPU.
- Despliegue: llama.cpp (llama-server CUDA13 2.86.1), LM Studio y Ollama (tags del repo), y el toolkit Strata del autor.
- Rendimiento medido en UD-Q4_K_XL: 6,5 s de carga, 12,2-13,0 tok/s en GPU, y 114-124 tok/s en modo benchmark corto (segun la model card).
- Recomendacion del autor: usar top_k=20 o min_p>=0.01 y temperature=1.0 para evitar repeticiones de simbolos en contextos largos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Qwen4-35B-A3B-Heretic-v2-ja-chat-GGUF (este) | 35B (A3B) | No declarado | Apache-2.0 | Chat y prosa en japones, salida ajustada sin entrenamiento |
| OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v2-GGUF | 35B (A3B) | No disponible | Apache-2.0 | Base no censurado sin ajuste de salida japones |
| executionakata/Qwen4-35B-A3B-ja-coding-GGUF | 35B (A3B) | No disponible | Apache-2.0 | Enfoque coding y general, ajuste de salida distinto |
| executionakata/Qwen4-35B-A3B-SC117-JA-SelfCleanV2-u65-GGUF (0.6.0) | 35B (A3B) | No disponible | Apache-2.0 | Version 0.6.0 con LoRA japones SelfClean v2 u65 y cabezas dedicadas |

No se dispone de datos de benchmarks comparativos cruzados entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Ajuste especifico para japones: penaliza vocabulario no japones, por lo que tareas de codigo o agentes con terminologia tecnica en ingles sufren regresion. Para esos casos el autor recomienda usar la distribucion ja-coding.
- El modo thinking del base presenta tendencia a alargar las etiquetas think; se debe acotar con `reasoning_budget_tokens` (1536-2048 en tareas cortas, 4096 en largas). CVEC debe permanecer desactivado.
- El muestreo recomendado (temperature=1.0, top_k=20) es sensible: bajar a 0.6 en contextos de 12K+ puede provocar bucles de simbolos.
- La censura esta eliminada en el base Heretic-v2, lo que implica riesgo de contenido inapropiado para despliegues publicos o regulados. Apache-2.0 permite uso comercial, pero no exime de aplicar politicas de contenido en produccion.
- La validacion en GPU real solo cubrio UD-Q4_K_XL; UD-Q5_K_XL y UD-Q8_K_XL solo se verificaron de forma difusa en archivo.
- No se declara longitud maxima de contexto oficial, por lo que el techo de la atencion debe validarse empiricamente antes de fijar politicas de truncado.
- El modelo base es una variante no censurada de Qwen4-35B-A3B; los sesgos y alucinaciones potenciales del base se heredan intactos, dado que no hay fine-tuning adicional.
- Repositorio muy grande (141,7 GB en total), lo que exige planificar el almacenamiento antes de descargar la cuantizacion deseada.

## Enlaces

- Repositorio principal: https://huggingface.co/executionakata/Qwen4-35B-A3B-Heretic-v2-ja-chat-GGUF
- Base no censurado (OS-Software): https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v2-GGUF
- Base original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Toolkit ja-kit: https://huggingface.co/executionakata/Qwen4-35B-A3B-ja-kit
- Release v0.6.0 del toolkit: https://github.com/executionakata/Qwen4-35B-A3B-ja-kit/releases/tag/v0.6.0
- Variante coding: https://huggingface.co/executionakata/Qwen4-35B-A3B-ja-coding-GGUF
- Linea 0.6.0 SelfCleanV2 (estandar): https://huggingface.co/executionakata/Qwen4-35B-A3B-JA-SelfCleanV2-u65-GGUF
- Linea 0.6.0 SelfCleanV2 SC117: https://huggingface.co/executionakata/Qwen4-35B-A3B-SC117-JA-SelfCleanV2-u65-GGUF
