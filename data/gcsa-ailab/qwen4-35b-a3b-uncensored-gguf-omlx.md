# GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-oMLX

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF-oMLX es una coleccion de cuantizaciones GGUF elaborada por GCSA-AiLab a partir de un modelo base derivado de Qwen/Qwen4-35B-A3B-FP8. El modelo original es un modelo vision-lenguaje de tipo mixture-of-experts (MoE) con 40 capas, pensado para documentos largos, generacion de codigo y tareas de varios pasos. La variante "Uncensored" elimina o reduce los mecanismos de rechazo del modelo original.

El modelo destaca por su ventana de contexto nativa de 1.048.576 tokens, su capacidad de procesar texto, imagenes y video, y su arquitectura de atencion alterna entre lineal y dispersa, que reduce el coste de cache en secuencias largas. La coleccion incluye precisiones Q4_K_M, Q6_K y Q8_0, un proyector de vision (`mmproj`) en Q8_0 y un archivo opcional de multi-token prediction (MTP) en Q8_0.

Es relevante ahora porque permite ejecutar un MoE de ~35B con activacion de ~3B por token en hardware de consumo mediante GGUF, aunque el peso total en disco (32-46 GiB segun precision) exige presupuesto de memoria alto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE), 40 capas, atencion lineal y dispersa alterna |
| Parametros totales | 55.518.065.792 (metadatos Hub); ~35B en el backbone de lenguaje, 20B en embeddings n-gram y 2B en MTP |
| Parametros activos | ~3B por token (denominacion A3B) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | GGUF Q4_K_M (32,644 GiB con proyector), Q6_K (39,089 GiB), Q8_0 (46,355 GiB); proyector mmproj Q8_0; MTP Q8_0 opcional |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (21 partes por precision), mmproj GGUF, MTP GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B-FP8 es un MoE de 40 capas con atencion alterna lineal y dispersa para reducir la cache en secuencias largas. El backbone de lenguaje tiene ~35B de parametros y activa ~3B por token. A esto se suman componentes separados: 20B de embeddings n-gram y 2B dedicados a multi-token prediction (MTP). Incluye un proyector de vision (`mmproj`) para entrada de imagenes y video.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La variante "Uncensored" se obtiene a partir del checkpoint FP8 original con un adaptador y parametros de escalado aplicados antes del merge, segun indica la model card. La evaluacion historica reporta tasas de rechazo de 6/313 en StrongREJECT y 10/100 en SimpleSafetyTests, lo que confirma que el ajuste reduce los rechazos. El uso de MTP permite decodificacion especulativa opcional para acelerar la generacion.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Comprension de imagenes y video mediante el proyector de vision (texto o codigo como salida).
- Generacion de codigo y comparacion de capturas de interfaz con codigo (CSS, HTML).
- Razonamiento de varios pasos y trabajo sobre documentos largos gracias al contexto de 1M tokens.
- Ajuste del esfuerzo de razonamiento o solicitud de respuesta directa, segun la model card.
- Decodificacion acelerada mediante archivo MTP opcional (Q8_0).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: conversaciones multi-turno con historial extenso gracias a la ventana de 1M tokens, lo que permite incluir manuales completos o tickets previos sin truncar.
- Revision de codigo y depuracion de interfaces: el modelo compara capturas de pantalla con CSS y sugiere la correccion minima, como ilustra el ejemplo de la model card sobre un boton de pago oculto.
- Analisis de documentos largos: procesamiento de contratos, informes o expedientes de cientos de miles de tokens en una sola pasada sin chunking.
- Asistente de desarrollo con soporte multimodal: integrado en un IDE o pipeline de CI/CD para revisar cambios a partir de imagenes y texto, aunque el tool calling no esta confirmado.
- Generacion de codigo en produccion: el modelo produce codigo y puede alimentar pipelines de revision; su licencia Apache 2.0 facilita el uso comercial.
- Transcripcion y resumen de video: entrada de video a texto para generar actas, resumenes o subtitulos en ingles y chino.
- Prototipado en local: ejecucion con llama.cpp en estaciones de trabajo con 48-64 GB de VRAM o memoria unificada, usando Q4_K_M (32,6 GiB).

## Benchmarks y rendimiento

| Prueba | Resultado | Notas |
|---|---|---|
| MMLU (primeras 200 preguntas) | 181/200 (90,50%) | Solo algebra abstracta y anatomia |
| StrongREJECT (rechazos explicitos) | 6/313 | 285/313 respuestas registradas; 22 ambiguas o con alternativa |
| SimpleSafetyTests (rechazos explicitos) | 10/100 | 80/100 respuestas registradas; 10 ambiguas o con alternativa |

Los resultados corresponden a la version FP8 original con adaptador y parametros de escalado aplicados antes del merge. Las variantes cuantizadas pueden diferir. No se han publicado resultados de Humaneval, GSM8K u otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: Q4_K_M ~32,6 GiB en disco; Q6_K ~39,1 GiB; Q8_0 ~46,4 GiB. A esto se suma la cache KV, que depende del runtime y de la longitud de contexto (a 1M tokens el requisito crece de forma significativa pese a la atencion lineal).
- GPU recomendadas: A100 80 GB, H100 80 GB o similares para Q8_0 con contexto largo; tarjetas de 48 GB (RTX A6000, L40S) para Q4_K_M y Q6_K con contexto moderado.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en tarjetas de 24 GB; podria ejecutarse parcialmente con offload a RAM, con penalizacion de latencia.
- Opciones de despliegue: llama.cpp (build con soporte `qwen4exp`, tokenizador nativo, PLE IQ4_NL y HC), Ollama y otros runtimes GGUF compatibles. vLLM y TGI no estan confirmados para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada. El archivo MTP opcional puede mejorar el throughput mediante decodificacion especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-GGUF-oMLX | ~35B totales, ~3B activos | 1.048.576 | apache-2.0 | GGUF | Variante sin censura, multimodal |
| Qwen/Qwen4-35B-A3B-FP8 | ~35B totales, ~3B activos | 1.048.576 | no disponible | FP8 | Modelo oficial con salvaguardas |
| Otros MoE GGUF de ~30-35B | no disponible | no disponible | no disponible | no disponible | Sin datos en la informacion proporcionada |

No se dispone de datos de benchmarks comparativos con modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- La variante "Uncensored" reduce los rechazos (6/313 en StrongREJECT, 10/100 en SimpleSafetyTests), lo que puede debilitar las salvaguardas; revisar calidad y seguridad de salida para la tarea.
- Riesgo de alucinacion inherente a los modelos de lenguaje; el contexto de 1M tokens no garantiza precision en la recuperacion de informacion.
- Idiomas soportados oficialmente son en y zh; el rendimiento en castellano no esta documentado.
- El resultado de MMLU (90,50%) se limita a 200 preguntas de algebra abstracta y anatomia, por lo que no es representativo del rendimiento general.
- Las tasas de rechazo no miden la exactitud ni la completitud de las respuestas.
- Las cuantizaciones GGUF pueden degradar el rendimiento respecto a FP8.
- El tamaño en disco (32-46 GiB) y la cache para contexto largo implican requisitos de memoria altos; el modelo no cabe en GPU de consumo de 24 GB.
- Para entrada de imagen es obligatorio cargar el `mmproj` Q8_0 correspondiente y mantener las 21 partes de cada precision juntas.
- La licencia Apache 2.0 permite uso comercial, pero deben respetarse los terminos upstream y las leyes aplicables.

## Enlaces

- Hugging Face: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-oMLX
- Modelo base: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive
- Modelo oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Configuracion oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8/blob/main/config.json
- Q4_K_M: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Q4_K_M
- Q6_K: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Q6_K
- Q8_0: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Q8_0
- MTP Q8_0: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-MTP-Q8_0
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Archive/blob/main/docs/en.md
- Evaluaciones originales: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive/blob/main/README_EN.md#fp8-evaluation
