# balllvin/Dory2.0-4B-OBLITERATED-NVFP4

## Resumen
Dory2.0-4B-OBLITERATED-NVFP4 es una cuantizacion pura de 4 bits (W4A16_NVFP4) del modelo balllvin/Dory2.0-4B-OBLITERATED, publicado por el usuario balllvin. Se trata de un modelo de generacion de texto en ingles derivado de la familia Dory 2.0 / Nemotron, con arquitectura de transformer con bucles (looped transformer) y una variante "abliterated" en la que se ha reducido la tasa de rechazos del modelo base. La cuantizacion emplea valores E2M1 con escalas E4M3 por bloques de 16, sin excepciones BF16 en las capas FFN y con escalas de tensor compartidas para q/k/v.

El checkpoint se ha entrenado con 2 millones de tokens de destilacion con reconocimiento de cuantizacion (QAD) en multiples bucles contra el profesor en precision completa. El objetivo es el despliegue rapido en NVIDIA Blackwell y vLLM con pesos de 4 bits, reduciendo el espacio de pesos de aproximadamente 8,2 GB (BF16) a unos 2,5-3,24 GB. Los metadatos del Hub indican 2.668.410.176 parametros en los pesos y un repositorio de 3,5 GB. Su relevancia actual esta en ofrecer una ruta de inferencia de muy baja huella de memoria en GPUs Blackwell manteniendo, segun el autor, la perplejidad del modelo en precision completa.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (familia Dory 2.0 / Nemotron) |
| Parametros totales | 2.668.410.176 segun metadatos del Hub (nombre comercial: 4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (W4A16_NVFP4, E2M1 con escalas E4M3 por bloque de 16); existen variantes GGUF BF16/Q8_0 e INT4 GGUF en repositorios hermanos |
| Idiomas soportados | Ingles (en) |
| Licencia | openmdw-1.1 (etiquetada como "other") |
| Formato de pesos | safetensors (NVFP4); otras variantes en GGUF |

## Arquitectura y entrenamiento
El modelo base emplea una arquitectura de transformer con bucles (looped transformer), en la que el modelo ejecuta un numero K de iteraciones sobre un bloque compartido. El checkpoint publicado aqui mantiene esa arquitectura y aplica una cuantizacion W4A16_NVFP4 con pesos de 4 bits y activaciones de 16 bits: valores E2M1, escalas E4M3 por bloques de 16, escalas de tensor compartidas para q/k/v y sin excepciones BF16 en las capas FFN. La variante "OBLITERATED" del modelo base incorpora, ademas, una modificacion de alineacion de comportamiento que reduce la tasa de rechazo.

El entrenamiento de cuantizacion se realizo con 2 millones de tokens de destilacion con reconocimiento de cuantizacion (QAD) en multiples bucles, tomando como profesor el modelo en precision completa. No se dispone de informacion sobre el numero total de tokens de preentrenamiento del modelo base, la composicion del dataset ni si hubo fases de RLHF o DPO. Tampoco hay datos sobre innovaciones de decodificacion especulativa o atencion lineal en esta ficha.

## Capacidades
- Generacion de texto conversacional en ingles.
- Razonamiento y respuesta multi-turno (pipeline text-generation).
- Inferencia en pesos de 4 bits con activaciones de 16 bits para servir en vLLM.
- Reduccion de rechazos heredada de la variante OBLITERATED del modelo base.
- No se documentan capacidades de vision, audio, tool calling o agentes en la informacion disponible.
- No se documenta modo de razonamiento explicito (etiquetas think) ni capacidades multilingues mas alla del ingles.

## Casos de uso
- Servicio de chat en ingles sobre vLLM en GPUs NVIDIA Blackwell: el formato NVFP4 reduce el espacio de pesos a ~2,5-3,24 GB, lo que permite cargar el modelo en GPUs de VRAM moderada con pesos de 4 bits y activaciones de 16 bits.
- Evaluacion de investigacion sobre cuantizacion QAD: este checkpoint permite reproducir comparativas frente al modelo BF16 usando hf_quant_config.json y los scripts de verificacion publicados por el autor.
- Despliegue con contexto largo si se usa la configuracion de KV cache "last_loop": el autor indica 24,6 KB/token en FP16 o 6,9 KB/token en INT4 a K=4, adecuado para conversaciones de varios miles de tokens en memoria.
- Fine-tuning experimental o destilacion posterior: se recomienda partir del repositorio BF16 hermano y no de este NVFP4, pero este checkpoint sirve como referencia de calidad tras la cuantizacion.
- Comparativas de tasa de rechazo y seguridad: la ficha publica datos de refusal rate (5% frente a 100% del base), util para estudios de alineacion en modelos abliterated.
- Prototipado local en Mac o GPUs consumer: el autor ofrece los repositorios GGUF BF16/Q8_0 e INT4 QAD como alternativas, mientras que este NVFP4 esta orientado a GPU Blackwell o vLLM.

## Benchmarks y rendimiento
| Modelo / Variante | Tamano de archivo | WikiText-2 PPL | Retencion PPL | KL vs BF16 | Coincidencia top-1 |
|---|---:|---:|---:|---:|---:|
| BF16 (referencia full precision) | 7,68 GB | 11,75 | 100,00 % | 0,0000 | 100,00 % |
| Pure W4A16_NVFP4 (2M-tok QAD) | 3,24 GB | 11,60 | 100,00 % | 0,1088 | 84,18 % |

| Modelo (K=4) | Tasa de rechazo | Rechazos falsos | WikiText-2 PPL | Deriva KL respecto al base |
|---|---:|---:|---:|---:|
| Base Dory 2.0 4B | 100,0 % | 0,0 % | 15,20 | 0,0000 |
| Dory 2.0 4B OBLITERATED | 5,0 % | 0,0 % | 15,43 | 0,0092 |

No se publican resultados de MMLU, HumanEval ni GSM8K. El autor indica que los resultados completos de Propaganda-803 (803 items) y las notas BS-D-1.2-Flash estan publicos en balllvin/Dory2.0-4B-Propaganda-803-Evals.

## Requisitos de hardware
- VRAM estimada para inferencia: pesos ~2,5-3,24 GB en NVFP4; KV cache adicional de 61,4 KB/token (FP16) o 17,3 KB/token (INT4) con KV por bucle, o 24,6 KB/token (FP16) / 6,9 KB/token (INT4) con KV solo del ultimo bucle a K=4.
- GPU recomendadas: NVIDIA Blackwell para la ruta NVFP4 nativa; vLLM se menciona como motor de servicio. Para GPUs consumer sin soporte NVFP4 se recomiendan los formatos GGUF hermanos (BF16, Q8_0 o INT4 QAD).
- Cabe en GPU consumer: el tamano de pesos de ~2,5-3,24 GB cabe en GPUs consumer con soporte de los kernels correspondientes; para llambla.cpp o Apple Silicon se sugiere el repositorio INT4-GGUF o GGUF.
- Opciones de despliegue: vLLM (ruta recomendada por el autor), llama.cpp mediante los GGUF hermanos. No se documenta Ollama ni TGI.
- Latencia y throughput: el autor no aporta cifras de throughput. Unicamente se documenta el ahorro de KV cache (2,5x menos huella a K=4 usando KV del ultimo bucle).

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dory2.0-4B-OBLITERATED-NVFP4 (este) | ~2,67 mil millones (pesos) | no disponible | WikiText-2 PPL 11,60; retencion PPL 100 % | openmdw-1.1 | Hugging Face |
| balllvin/Dory2.0-4B-OBLITERATED (BF16) | no disponible en la informacion | no disponible | WikiText-2 PPL 11,75 | openmdw-1.1 | Hugging Face |
| balllvin/Dory2.0-4B-OBLITERATED-GGUF | no disponible | no disponible | no disponible | openmdw-1.1 | Hugging Face |
| balllvin/Dory2.0-4B-OBLITERATED-INT4-GGUF | no disponible | no disponible | no disponible | openmdw-1.1 | Hugging Face |

No se dispone de informacion sobre modelos comparables de otras familias en la informacion proporcionada.

## Limitaciones y advertencias
- Solo soporta ingles; no se documentan capacidades multilingues.
- No se informa de la longitud de contexto, lo que impide planificar aplicaciones que dependan de ventanas largas sin validacion previa.
- La cuantizacion NVFP4 requiere kernels y motores compatibles (NVIDIA Blackwell, vLLM); no es portable a GPUs consumer sin soporte NVFP4 y habria que recurrir a los GGUF hermanos.
- La variante abliterated reduce la tasa de rechazo al 5 %, lo que conlleva un mayor riesgo de generar contenido sensible; debe evaluarse el sesgo y la seguridad en el dominio de aplicacion.
- Riesgo de alucinacion no cuantificado en la informacion disponible; se recomienda validacion en tareas criticas.
- La licencia openmdw-1.1 esta etiquetada como "other"; debe revisarse el texto de licencia antes de uso comercial.
- El modelo no presenta publicaciones de benchmarks estandar (MMLU, HumanEval, GSM8K), por lo que su calidad en razonamiento y codigo no esta cuantificada de forma independiente.
- Creado y actualizado el mismo dia (2026-12-24), con 0 descargas y 0 likes: no hay evidencia de uso en produccion.
- No se documentan capacidades de tool calling, agentes ni vision.

## Enlaces
- Hugging Face: https://huggingface.co/balllvin/Dory2.0-4B-OBLITERATED-NVFP4
- Modelo base BF16: https://huggingface.co/balllvin/Dory2.0-4B-OBLITERATED
- Variante GGUF: https://huggingface.co/balllvin/Dory2.0-4B-OBLITERATED-GGUF
- Variante INT4 GGUF: https://huggingface.co/balllvin/Dory2.0-4B-OBLITERATED-INT4-GGUF
- Dataset de evaluacion: https://huggingface.co/datasets/balllvin/Dory2.0-4B-Propaganda-803-Evals
