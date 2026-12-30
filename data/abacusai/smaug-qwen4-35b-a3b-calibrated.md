# abacusai/Smaug-Qwen4-35B-A3B-calibrated

## Resumen

Smaug-Qwen4-35B-A3B-calibrated es un ajuste fino del modelo Qwen/Qwen4-35B-A3B, desarrollado por Abacus.AI, que incorpora un DIAL (Dynamic Inference-Time Activation Levels): un conjunto de niveles de activacion de 21 MB fusionado directamente en los pesos. El objetivo del ajuste no es aumentar el conocimiento del modelo, sino reducir su tasa de alucinacion calibrando su tendencia a reconocer cuando no sabe algo.

El modelo conserva la arquitectura MoE del base, con 35.000 millones de parametros totales y 3.000 millones activos por token, y anade etiquetas para vision (pipeline image-text-to-text). Segun la model card, la tasa de alucinacion en el benchmark AA-Omniscience baja del 20,3% al 15,0%, mientras la precision se mantiene (18,7% → 20,0%) y el indice Omniscience sube de 2,2 a 8,0 a temperatura 1,0.

Es relevante ahora porque demuestra que la calibracion puede aplicarse como una modificacion quirurgica de pesos (80 tensores en las capas de expertos) sin dao a la precisión ni cambios en la arquitectura, y porque el base Qwen4-35B-A3B tenia, a fecha de 23 de diciembre de 2026, el mayor Omniscience Index entre los modelos abiertos de 40B o menos encontrados en el tablero de Artificial Analysis. La licencia es Apache 2.0 y los pesos completos ocupan 113,7 GB en bf16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe, Qwen4), con soporte multimodal (image-text-to-text) y cabezal MTP para decodificacion especulativa |
| Parametros totales | 56.823.261.843 segun metadatos del Hub; la model card declara 35B totales y 3B activos |
| Parametros activos | 3B |
| Longitud de contexto | 65.536 tokens (max-model-len usado en la receta de vLLM; `-c 32768` en el ejemplo de llama.cpp) |
| Tipos de cuantizacion | bf16 (pesos originales); GGUF IQ4_XS, Q4_K_M, Q5_K_M, Q6_K y Q8_0; cuantizaciones del cabezal MTP en Q4_K_M y Q8_0; proyector multimodal en F16 |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio principal, 113,7 GB); GGUF (repositorio abacusai/Smaug-Qwen4-35B-A3B-calibrated-GGUF) |

## Arquitectura y entrenamiento

El modelo es un MoE de 40 capas de decodificador de Qwen4, con 35B parametros totales y 3B activos por token, tal como describe la model card. No se ha realizado un fine-tune adversarial ni un entrenamiento adicional sobre el base: el DIAL es un archivo de niveles de activacion de 21 MB que modifica el comportamiento sin adaptador ni prompt de sistema, y va fusionado en los pesos. Segun el aviso de ficheros modificados, los pesos `experts.down_proj` y `shared_expert.down_proj` de las 40 capas (80 tensores) fueron reescalados; el resto de tensores, el tokenizador, la plantilla de chat, el procesador, la configuracion y el codigo son identicos al base en la revision c93e56b88723044caa5fb44d752795e41f7a0cc8.

No se publican datos sobre el corpus de entrenamiento del base (numero de tokens, composicion del dataset ni uso de RLHF/DPO). Como innovacion destacable, la model card describe un modo de razonamiento con `reasoning_effort` configurable (xhigh es el ajuste usado en todas las cifras reportadas) y la presencia de dos ficheros `mtp-` correspondientes al cabezal de multi-token prediction, que se usan como modelos draft para acelerar la decodificacion con `-md` en llama.cpp.

## Capacidades

- Generacion de texto y razonamiento con modo thinking activado por defecto y `reasoning_effort` adjustable (`xhigh` es el ajuste de referencia para las cifras publicadas).
- Comprension de imagenes (pipeline image-text-to-text); el repositorio GGUF incluye `mmproj-Smaug-Qwen4-35B-A3B-calibrated-F16.gguf` de 0,90 GB para habilitar la entrada multimodal.
- Calibracion de la incertidumbre: el DIAL hace al modelo mas dispuesto a declarar que no sabe en lugar de adivinar, con una reduccion de 5,3 puntos en tasa de alucinacion a temperatura 1,0 y de 6,8 puntos a temperatura 0,6.
- Capacidad de calibracion contrastada en el benchmark AA-Omniscience de Artificial Analysis, con 300 preguntas publicas y evaluacion por su modelo de grading.
- Soportado en vLLM (con `--reasoning-parser qwen4` y `--trust-remote-code`) y en llama.cpp, Ollama y LM Studio mediante los ficheros GGUF.
- Decodificacion especulativa gracias a los ficheros MTP draft (Q4_K_M de 1,29 GB y Q8_0 de 2,02 GB).
- Soporte de tool calling, agentes, multi-step reasoning y multilingue: no documentado en la model card; no disponible.

## Casos de uso

- Atencion al cliente con mayor honestidad: en escenarios donde el coste de una respuesta inventada es alto (politicas de devolucion, estados de pedido), el DIAL reduce la tasa de alucinacion de 20,3% a 15,0% sin sacrificar precision (18,7% → 20,0%), gracias a su comportamiento calibrado.
- Sistemas RAG con deteccion de huecos de conocimiento: cuando el contexto recuperado no cubre la pregunta, el modelo declara incertidumbre con mayor frecuencia; su ventana de 65.536 tokens permite inyectar muchos documentos antes de decidir.
- Analisis de documentos e imagenes combinadas: el pipeline image-text-to-text y el proyector F16 GGUF permiten procesar capturas, figuras o formularios junto con texto en un mismo prompt.
- Evaluacion de modelos y estudios de calibracion: el repositorio incluye tambien abacusai/Qwen4-35B-A3B-GGUF, el base sin modificar a los mismos niveles de cuantizacion, lo que permite comparativas A/B controladas.
- Despliegue en GPU de consumo con llama.cpp u Ollama: el GGUF Q4_K_M (36,01 GB, 21,8 GiB de VRAM a 32K de contexto) o IQ4_XS (31,02 GB, 19,5 GiB) caben en tarjetas de 24 GB con contexto limitado, y con los draft MTP se acelera la generacion.
- Servicio de inferencia a escala con vLLM: la receta publicada usa imagen nocturna de vLLM, dtype bfloat16, `--trust-remote-code`, parser de razonamiento qwen4 y `--max-model-len 65536`; adecuado para APIs compatibles con OpenAI.
- Generacion de codigo y tareas tecnicas con razonamiento largo: `max_tokens=60000` con `reasoning_effort: xhigh` permite cadenas de razonamiento extensas antes de la respuesta final.
- Desactivacion del modo thinking para latencia baja: `{"enable_thinking": false}` en los kwargs de la plantilla de chat permite respuestas directas en tareas simples.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre las 300 preguntas publicas del AA-Omniscience, con el modelo de grading del propio benchmark, `reasoning_effort` en `xhigh` y dos ejecuciones por pregunta.

| Metrica | Modelo base | Con DIAL | Cambio |
|---|---:|---:|---:|
| Omniscience Index, temperatura 1.0 (mas alto mejor) | 2,2 | 8,0 | +5,8 |
| Tasa de alucinacion, temperatura 1.0 (mas bajo mejor) | 20,3% | 15,0% | −5,3 puntos |
| Precision, temperatura 1.0 | 18,7% | 20,0% | mantenida |
| Omniscience Index, temperatura 0.6 (mas alto mejor) | −0,3 | 5,0 | +5,3 |
| Tasa de alucinacion, temperatura 0.6 (mas bajo mejor) | 22,6% | 15,9% | −6,8 puntos |

No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- Inflacion en bf16: 113,7 GB de pesos, por lo que no cabe en GPU de consumo; requiere una GPU de 80 GB (A100 80GB, H100) o reparto tensor-parallel en varias GPU.
- GGUF Q4_K_M: 36,01 GB de fichero y 21,8 GiB de VRAM a 32K de contexto; IQ4_XS ocupa 31,02 GB y 19,5 GiB. Q5_K_M: 40,84 GB y 25,0 GiB; Q6_K: 51,01 GB y 28,5 GiB; Q8_0: 59,40 GB y 36,2 GiB.
- Cabe en GPU de consumo en cuantizaciones IQ4_XS y Q4_K_M con contexto de 32K ajustando el limite de memoria; en tarjetas de 16 GB habra que reducir el contexto o recurrir a offload.
- Opciones de despliegue documentadas: vLLM (imagen nightly-fc6955592016cc3ab267446c9613936ef35e7823, `--dtype bfloat16 --trust-remote-code --reasoning-parser qwen4 --max-model-len 65536`), llama.cpp (llama-server con `--jinja`), Ollama (ollama run hf.co/abacusai/Smaug-Qwen4-35B-A3B-calibrated-GGUF:Q4_K_M) y LM Studio. Se requiere `--trust-remote-code` porque el tokenizador y el procesador del base son codigo personalizado.
- Latencia y throughput: no disponibles; la model card menciona que los ficheros MTP draft permiten acelerar la decodificacion con `-md`, sin cifras concretas.
- El proyector multimodal F16 ocupa 0,90 GB y solo es necesario si se procesan imagenes.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Rendimiento (AA-Omniscience) | Licencia | Disponibilidad |
|---|---|---|---:|---|---|---|
| Smaug-Qwen4-35B-A3B-calibrated | 35B (56,8B en metadatos del Hub) | 3B | 65.536 | Indice 8,0 a T=1,0; alucinacion 15,0% | Apache 2.0 | Hugging Face (safetensors y GGUF) |
| Qwen/Qwen4-35B-A3B (base) | 35B | 3B | no disponible | Indice 2,2 a T=1,0; alucinacion 20,3% | Apache 2.0 | Hugging Face |
| Otros modelos abiertos ≤40B del tablero de Artificial Analysis | variado | variado | variado | Por debajo del base segun la model card (23 de diciembre de 2026) | variado | variado |
| Alternativas concretas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card solo afirma que el base tenia el mayor Omniscience Index entre los modelos abiertos de 40B o menos encontrados en el tablero de Artificial Analysis el 23 de diciembre de 2026; no nombra esos modelos ni sus cifras.

## Limitaciones y advertencias

- El propio benchmark reporta una tasa de alucinacion del 15,0% a temperatura 1,0; el modelo sigue inventando respuestas en una parte relevante de los casos.
- La evaluacion se limita a 300 preguntas publicas del AA-Omniscience con un modelo de grading concreto y `reasoning_effort` fijado en `xhigh`; no se han publicado resultados en otros dominios ni en tareas de codigo o matematicas.
- La cifra de precision es baja en terminos absolutos (20,0% con DIAL, 18,7% en el base), por lo que el resultado debe leerse como reduccion de alucinaciones, no como mejora de conocimiento.
- El beneficio del DIAL es mayor a temperatura 0,6 (indice de −0,3 a 5,0) que a 1,0; el comportamiento fuera de esos ajustes de muestreo no esta documentado.
- Idiomas soportados no disponibles; tampoco hay datos de sesgos.
- Requiere `--trust-remote-code` para cargar el tokenizador y el procesador personalizados, lo que implica ejecutar codigo del repositorio.
- Licencia Apache 2.0 con la obligacion de la seccion 4b de senalar los ficheros modificados; el repositorio incluye `LICENSE` y `NOTICE`. La model card indica que no respalda al modelo base (texto truncado en la informacion proporcionada).
- Los ficheros MTP solo son utiles para decodificacion especulativa; no se especifican sus requisitos de memoria ni su ganancia de velocidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abacusai/Smaug-Qwen4-35B-A3B-calibrated
- GGUF calibrado: https://huggingface.co/abacusai/Smaug-Qwen4-35B-A3B-calibrated-GGUF
- GGUF del base sin modificar (comparativa): https://huggingface.co/abacusai/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Organizacion Abacus.AI en Hugging Face: https://huggingface.co/abacusai
- Homepage de Abacus.AI: https://abacus.ai
- Benchmark AA-Omniscience (Artificial Analysis): https://artificialanalysis.ai/ (referencia citada en la model card)
