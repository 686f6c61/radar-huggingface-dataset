# jssaluja/granite-speech5-470m-gurmukhi-char-v1-sggs-ccer-train-196521-epochs-10-test-2246

## Resumen

El modelo `jssaluja/granite-speech5-470m-gurmukhi-char-v1-sggs-ccer-train-196521-epochs-10-test-2246` es un ajuste fino (fine-tuning) de `ibm-granite/granite-speech-5.0-470m-turboctc`, el modelo de reconocimiento automatico del habla (ASR) de IBM de la familia Granite Speech 5.0. El autor, `jssaluja`, lo ha especializado para transcripcion de audio en punyabi (codigo ISO `pan`), empleando una cabeza CTC a nivel de caracter sobre el vocabulario gurmukhi. La arquitectura subyacente es la de Granite Speech 5.0 con `turboctc`, un modelo compacto de aproximadamente 440 millones de parametros (439.898.344 segun los pesos safetensors) disenado para inferencia de baja latencia en tareas de ASR.

El modelo se ha entrenado durante 10 epocas sobre un conjunto de datos no identificado en la model card (el campo aparece como `None`), con un total de 122.630 pasos de entrenamiento y un batch efectivo de 16. El resultado final en el conjunto de evaluacion es un WER de 0,3593, un CER de 0,0988 y un CCER de 0,1094, con perdida de validacion de 0,6565. Estos valores sugieren un modelo util para transcripcion de caracteres en punyabi pero con un margen considerable de mejora en la tasa de error a nivel de palabra.

La relevancia de esta ficha es doble: por un lado, documenta un ajuste fino de un modelo ASR de IBM para un idioma de bajos recursos como el punyabi; por otro, sirve como ejemplo de especializacion de la familia Granite Speech 5.0 con licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales. El modelo es pequeno, desplegable en hardware modesto y compatible con la libreria `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer CTC (familia Granite Speech 5.0, variante turboctc) |
| Parametros totales | 439.898.344 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | punyabi (`pan`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `ibm-granite/granite-speech-5.0-470m-turboctc`, un modelo de la familia Granite Speech 5.0 de IBM orientado a reconocimiento automatico del habla con decodificacion CTC (Connectionist Temporal Classification). La variante `turboctc` esta disenada para inferencia rapida y bajo coste computacional, con un tamano de aproximadamente 440 millones de parametros. El ajuste fino anade una cabeza CTC a nivel de caracter sobre el alfabeto gurmukhi, sustituyendo o adaptando la cabeza original del modelo base.

El entrenamiento se realizo con los siguientes hiperparametros: learning rate de 1e-05, batch de entrenamiento de 8 con acumulacion de gradientes de 2 (batch efectivo de 16), optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-08, scheduler lineal con 200 pasos de warmup, semilla 42 y 10 epocas. El conjunto de datos de entrenamiento no se especifica en la model card (aparece como `None`), aunque el nombre del modelo sugiere un dataset con 196.521 ejemplos de entrenamiento y 2.246 de test. No se documenta el uso de RLHF, DPO ni tecnicas de alineacion adicionales, algo coherente con un modelo ASR.

## Capacidades

- Reconocimiento automatico del habla (ASR) en punyabi con salida a nivel de caracter en escritura gurmukhi.
- Transcripcion de audio a texto con metricas de evaluacion reportadas (WER, CER, MER, WIL, CCER, NCER).
- Modelo especializado en un unico idioma (`pan`), sin capacidades multilingues declaradas.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente ASR.
- No dispone de modo de razonamiento (thinking mode), vision ni audio generativo.
- Compatible con la pipeline `automatic-speech-recognition` de `transformers`.
- Etiquetado como `endpoints_compatible`, lo que permite su despliegue en Hugging Face Inference Endpoints.

## Casos de uso

- Transcripcion de reuniones y actas en punyabi: el modelo convierte audio de reuniones en texto gurmukhi, adecuado para generar actas automaticas en entornos donde el punyabi es el idioma de trabajo.
- Subtitulado automatico de videos en punyabi: integrable en pipelines de postproduccion para generar subtitulos en gurmukhi con un CER cercano al 10 %, suficiente para una primera pasada revisable por un humano.
- Digitalizacion de archivos orales: transcripcion de grabaciones historicas o entrevistas en punyabi para su indexacion y busqueda textual en archivos y bibliotecas.
- Atencion al cliente en punyabi: transcripcion de llamadas o mensajes de voz para su analisis posterior, clasificacion o enrutamiento en centros de contacto que atienden a poblacion punyabihablante.
- Accesibilidad: generacion de transcripciones en tiempo casi real para personas con discapacidad auditiva en contextos donde se habla punyabi.
- Investigacion linguistica: creacion de corpus anotados en gurmukhi a partir de audio, con metricas de error conocidas (CER 0,0988) que permiten estimar la calidad del corpus generado.
- Integracion en asistentes de voz locales: al ser un modelo de 440 M de parametros con licencia Apache 2.0, puede desplegarse en infraestructura propia para asistentes de voz que operen en punyabi sin depender de servicios en la nube.

## Benchmarks y rendimiento

Los resultados declarados por el autor en la model card (conjunto de evaluacion, epoca 10) son los siguientes:

| Metrica | Valor |
|---|---|
| Loss (validacion) | 0,6565 |
| WER | 0,3593 |
| WIL | 0,5635 |
| MER | 0,3518 |
| CER | 0,0988 |
| NCER | 0,0618 |
| CCER | 0,1094 |
| Paath NCER | 0,0532 |
| Kirtan NCER | 0,1136 |

Evolucion del WER y CER a lo largo del entrenamiento:

| Epoca | WER | CER | Validation loss |
|---|---|---|---|
| 1 | 0,5753 | 0,1740 | 0,7147 |
| 3 | 0,4234 | 0,1213 | 0,5247 |
| 5 | 0,4125 | 0,1182 | 0,5399 |
| 7 | 0,3680 | 0,1017 | 0,5915 |
| 10 | 0,3593 | 0,0988 | 0,6565 |

El model-index oficial no contiene resultados adicionales (`results: []`), por lo que no se dispone de comparaciones con otros modelos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,8 GB solo para pesos, mas overhead de activaciones y buffers de audio; en la practica, unos 3-4 GB.
- VRAM estimada en fp16/bf16: alrededor de 1 GB para pesos, con un consumo total tipico de 2-3 GB.
- Cabe en GPUs de consumo como RTX 3060 (12 GB), RTX 4060 (8 GB), RTX 4090 (24 GB) y en GPUs integradas con suficiente memoria compartida, aunque con mayor latencia.
- GPUs profesionales recomendadas para produccion: A10G, L4, A100 o H100 para despliegues de alto throughput.
- Opciones de despliegue: `transformers` con pipeline `automatic-speech-recognition`, Hugging Face Inference Endpoints (el modelo esta etiquetado como `endpoints_compatible`), TGI si se adapta la tarea, y exportacion a ONNX para inferencia optimizada.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| `jssaluja/granite-speech5-470m-gurmukhi-char-v1` (este) | 439,9 M | no disponible | punyabi | Apache 2.0 | Ajuste fino CTC a nivel de caracter, CER 0,0988 |
| `ibm-granite/granite-speech-5.0-470m-turboctc` | ~470 M | no disponible | multilingue (segun modelo base) | Apache 2.0 | Modelo base sin ajuste a punyabi |
| Whisper small (OpenAI) | 244 M | 30 s de audio | multilingue | MIT | Referencia ASR generalista, no especializado en gurmukhi |
| Whisper medium (OpenAI) | 769 M | 30 s de audio | multilingue | MIT | Mayor tamano y coste, cobertura multilingue amplia |

La comparacion con Whisper es orientativa: no se dispone de resultados de Whisper en el mismo conjunto de evaluacion, por lo que no es posible establecer una comparacion cuantitativa directa. El modelo base de IBM es la referencia natural, pero la model card no reporta sus metricas en punyabi.

## Limitaciones y advertencias

- El WER de 0,3593 es elevado para produccion sin revision humana; el CER de 0,0988 es mas razonable pero sigue requiriendo validacion en el dominio de destino.
- El conjunto de entrenamiento no esta documentado (aparece como `None`), lo que impide evaluar sesgos de dominio, calidad de las etiquetas o cobertura dialectal.
- Modelo monoidioma: solo soporta punyabi (`pan`); no debe usarse con otros idiomas sin un ajuste adicional.
- No se documentan sesgos conocidos, pero al ser un ajuste sobre datos no identificados existe riesgo de sesgo hacia el registro, dialecto o tematica del corpus de entrenamiento.
- Riesgo de alucinacion en ASR: en segmentos con ruido, musica o habla solapada, el modelo puede generar texto plausible pero incorrecto.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; la model card indica explicitamente "More information needed" en las secciones de descripcion, usos previstos y datos.
- No se especifica la longitud maxima de audio soportada ni la estrategia de chunking, lo que obliga a validar el comportamiento con audios largos antes de desplegarlo.
- El modelo se creo y actualizo en noviembre de 2026 segun los metadatos, con solo 98 descargas y 0 likes, lo que indica una validacion comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jssaluja/granite-speech5-470m-gurmukhi-char-v1-sggs-ccer-train-196521-epochs-10-test-2246
- Modelo base: https://huggingface.co/ibm-granite/granite-speech-5.0-470m-turboctc
- Repositorio de Granite en IBM: https://github.com/ibm-granite
- Documentacion de transformers para ASR: https://huggingface.co/docs/transformers/tasks/asr
- Leaderboard de ASR de Hugging Face: https://huggingface.co/spaces/hf-audio/open_asr_leaderboard
