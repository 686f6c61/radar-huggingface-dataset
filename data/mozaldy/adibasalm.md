# mozaldy/AdibasaLM

## Resumen

AdibasaLM v3 es un modelo de lenguaje conversacional de pequeno tamano (2.500 millones de parametros) derivado de `google/gemma-4-E2B-it`, desarrollado por el usuario mozaldy para el proyecto Adibasa. Su proposito es la conversacion en ngoko arekan, la variante dialectal del javanes hablada en Surabaya y Sidoarjo, un registro practicamente ausente en los modelos generalistas. El modelo esta disenado para ejecutarse en dispositivos moviles, con un GGUF de 1,29 GiB calibrado con imatrix.

Tecnicamente parte de Gemma 4 E2B (5.123,2 M de parametros) y aplica una poda agresiva del 51,2 %: elimina las torres de vision (168,5 M) y audio (307,2 M) para dejar un `Gemma4ForCausalLM` puramente textual, y reduce el vocabulario de 262.144 a 57.344 tokens mediante poda BPE con cierre de merges, conservando exactamente los IDs 0..493 y logrando una diferencia maxima de logits de 0,000000 en los tokens retenidos antes del ajuste fino.

La relevancia del modelo es doble: demuestra una receta de compresion reproducible (poda de vocabulario + destilacion de torres multimodales + LoRA en BF16) y cubre una lengua de bajos recursos con un despliegue movil realista. El ajuste fino se realizo sobre 4.539 ejemplos multiturno (1.900 dialogos unicos) en un Colab L4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4 E2B podado, `Gemma4ForCausalLM`) |
| Parametros totales | 2.497,9 M (base podada); base original 5.123,2 M |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la configuracion de ejemplo usa `-c 4096`) |
| Tipos de cuantizacion | IQ4_XS-PLE4 (recomendada), Q4_K_M, IQ3_XS-PLE3, BF16 (adaptador LoRA) |
| Idiomas soportados | javanes (jv, ngoko arekan de Surabaya/Sidoarjo), indonesio (id), ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF, safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only derivado de Gemma 4 E2B. La transformacion clave es la poda: se eliminan las torres de vision y audio, y se reduce el vocabulario de 262.144 a 57.344 tokens mediante poda BPE con cierre de merges, lo que elimina 2.149,6 M de parametros de embeddings (mas los embeddings por capa). El tokenizer resultante es trilingue (JV/ID/EN) y conserva los IDs originales 0..493, lo que permite reutilizar pesos preentrenados sin desalineacion.

El ajuste fino v3 se realizo con LoRA en BF16 puro (`r=16, alpha=32`, 35 capas) sobre Colab L4, con 4.539 ejemplos multiturno combinados: 1.900 dialogos unicos que agregan pares fundamentados de v1, banter de persona sobre 25 temas de v2 y conversaciones de 8-10 turnos de v3 sembradas con humanos reales (memoria, negacion, aclaraciones). Se incluye una importance matrix bilingue arekan/indonesio (`-c 768`, solo entrenamiento) para recuantizacion. No se documenta uso de RLHF ni DPO.

## Capacidades

- Generacion de texto conversacional multiturno en ngoko arekan, indonesio e ingles.
- Razonamiento y comprension de contexto conversacional (memoria de hechos del usuario, negacion, aclaraciones) segun el diseno del dataset v3.
- Soporte de plantilla de chat de Gemma 4 incluida en el repositorio.
- Capacidades multilingues limitadas a jv, id y en; el modelo esta especializado en el registro arekan.
- Capacidad de ejecucion en dispositivos moviles via llama.cpp (build GGUF de 1,29 GiB).
- No conserva vision ni audio: las torres correspondientes fueron eliminadas en la poda.
- No se documenta soporte de tool calling ni de agentes multi-paso.
- El modo de razonamiento debe desactivarse (`--reasoning off`) para el uso conversacional previsto.

## Casos de uso

- Asistente conversacional movil en javanes arekan: el GGUF de 1,29 GiB y ~74 tok/s en Apple M5 Metal permiten ejecucion local en telefono o portatil sin conexion, atendiendo a hablantes de Surabaya/Sidoarjo en su registro cotidiano.
- Preservacion linguistica y educacion: el modelo puede generar y mantener dialogos en ngoko arekan, util para materiales didacticos o corpus de una variedad con poca representacion digital.
- Chatbot de atencion al cliente local: con contexto de 4.096 tokens y memoria de hechos del usuario inyectada en el system prompt, puede gestionar conversaciones multi-turno de un comercio o servicio municipal en la zona.
- Prototipado de personajes y banter: el entrenamiento sobre 25 temas de persona permite construir agentes conversacionales con personalidad consistente para demos o juegos.
- Investigacion en compresion de modelos: la receta de poda de vocabulario con cierre de merges y la matriz de importancia publicada sirven como referencia reproducible para reducir modelos multimodales a texto.
- Fine-tuning y recuantizacion: el adaptador LoRA en BF16 (100 MiB) y la importance matrix permiten a otros equipos adaptar el modelo a variantes dialectales cercanas o reempaquetar a otras cuantizaciones.
- Evaluacion de bajos recursos: util como baseline para medir comprension y generacion en javanes frente a modelos generalistas como Qwen3.5-0.8B o Gemma 4 E2B sin ajustar.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 100 pruebas de comprension retenidas y 100 respuestas en arekan:

| Modelo | Tamano | Token-F1 comp. | Velocidad (M5 Metal) | Fugas a JV central | Fugas de IA |
|---|---:|---:|---:|---:|---:|
| Qwen3.5-0.8B sin ajustar | ~0,5 GB | 0,245 | no disponible | no disponible | no disponible |
| Gemma 4 E2B sin ajustar (5,12B) | 3,04 GiB | 0,432 | no disponible | 22/100 | no disponible |
| Gemma 4 E2B etapa 1 (v1) | 3,04 GiB | 0,638 | no disponible | 3/100 | alta |
| v3 podado 2,50B (BF16 fusionado) | 5,00 GB | 0,6629 | no disponible | 0/212 | 0/212 |
| v3 podado 2,50B (Q4_K_M + imatrix) | 1,54 GiB | 0,6430 | 74,7 tok/s | 0/100 | 0/100 |
| v3 podado 2,50B (IQ4_XS-PLE4) | 1,29 GiB | 0,6447 | 74,2 tok/s | 0/100 | 0/100 |
| v3 podado 2,50B (IQ3_XS-PLE3) | 1,02 GiB | 0,5890 | 64,8 tok/s | 0/100 | 0/100 |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: ~1,3-1,6 GB para IQ4_XS-PLE4 y Q4_K_M; ~1,0 GB para IQ3_XS-PLE3; ~5 GB para BF16 fusionado.
- Cabe en cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4090, Apple Silicon) y en moviles de gama alta; el benchmark del autor se ejecuto en Apple M5 con Metal.
- Despliegue mediante llama.cpp (`llama-server`), con `-ngl 99` para descargar todas las capas en GPU y `--reasoning off` para uso conversacional.
- Muestreo recomendado: `--temp 0.6 --top-p 0.9 --repeat-penalty 1.08`.
- Throughput medido: 74,2 tok/s (IQ4_XS-PLE4) y 64,8 tok/s (IQ3_XS-PLE3) en M5 Metal; no se dispone de datos para otras GPU.
- Para conversaciones de mas de 10 turnos se recomienda ventana deslizante de los ultimos 10-12 mensajes e inyeccion de hechos persistentes del usuario en el system prompt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---:|---|---|---|---|
| AdibasaLM v3 | 2,50 B | no disponible | Apache-2.0 | Conversacion arekan movil | GGUF + LoRA en HF |
| Gemma 4 E2B-it | 5,12 B | no disponible | Apache-2.0 | Multimodal generalista | HF (Google) |
| Qwen3.5-0.8B | ~0,8 B | no disponible | no disponible | Generalista pequeno | HF |

Frente a Gemma 4 E2B sin ajustar, AdibasaLM v3 mejora el Token-F1 de comprension de 0,432 a 0,6447 y elimina las fugas hacia javanes central (0/100 frente a 22/100), con un coste de menos de la mitad de parametros y menos de la mitad de tamano en disco. Frente a Qwen3.5-0.8B sin ajustar (0,245), la mejora es aun mayor. No se dispone de comparativas con otros modelos especializados en javanes.

## Limitaciones y advertencias

- Especializado en ngoko arekan de Surabaya/Sidoarjo; puede degradarse fuera de ese registro o en javanes central/formal.
- Solo cubre jv, id y en; no es un modelo multilingue general.
- Las torres de vision y audio fueron eliminadas: no procesa imagenes ni audio.
- El modo de razonamiento debe desactivarse; el modelo no esta pensado para tareas de razonamiento complejo o cadenas largas.
- Riesgo de alucinacion en hechos del mundo; el entrenamiento se centra en estilo conversacional y memoria de dialogo, no en conocimiento factual.
- Contexto efectivo limitado en la practica: el ejemplo usa 4.096 tokens y se recomienda ventana deslizante para conversaciones largas.
- El autor reporta cero fugas de IA en el conjunto de prueba, pero el modelo se entreno con datos sinteticos localizados; puede reproducir sesgos de los datasets semilla (Taskmaster, MultiWOZ, SODA, Synthetic-Persona-Chat).
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las atribuciones de los datasets semilla (CC-BY-4.0 y MIT) si se redistribuyen derivados.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mozaldy/AdibasaLM
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Repositorio de codigo y evaluacion: https://github.com/adibasa-id/AdibasaLM
