# empiriolabsai/speaker-age

## Resumen

Speaker Age es un modelo de clasificacion de audio especializado en estimar el grupo de edad de la persona que habla en un fragmento de voz. Lo desarrolla EmpirioLabs y se distribuye como un fine-tuning del modelo preentrenado facebook/w2v-bert-2.0, con 580.757.344 parametros. Devuelve una distribucion de probabilidad sobre siete bandas de edad: teens, 20s, 30s, 40s, 50s, 60s y 70+.

El modelo resuelve un problema concreto de analitica de voz: inferir la franja de edad del hablante sin necesidad de transcripcion ni de metadatos adicionales. Es relevante porque, segun los datos publicados por el autor, supera con claridad a los modelos abiertos de estimacion de edad evaluados, con un 53,8% de acierto exacto de banda y un 92,9% de acierto dentro de una banda, frente a un maximo del 20,8% y 58,2% respectivamente en los competidores.

Se integra en el pipeline estandar de audio-classification de transformers, trabaja con audio de entrada a 16 kHz y ofrece pesos ONNX en precision completa e int8 para ONNX Runtime y transformers.js, lo que permite ejecucion en navegador. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wav2Vec2-BERT (transformer sobre caracteristicas convolucionales de audio), fine-tuning de facebook/w2v-bert-2.0 |
| Parametros totales | 580.757.344 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX en precision completa e int8 |
| Idiomas soportados | 40 idiomas (ar, ba, bn, ca, ckb, cs, cy, de, en, eo, es, et, eu, fa, fr, fy, gl, hu, it, ja, ka, kab, lg, lv, mhr, nl, pl, pt, ru, rw, sw, ta, th, tr, ug, uk, ur, uz, yue, zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo parte de facebook/w2v-bert-2.0, un modelo de representacion del habla que combina un extractor de caracteristicas convolucionales con un codificador transformer de tipo BERT, preentrenado de forma autosupervisada sobre audio multilingue. Sobre esa base, EmpirioLabs ha realizado un fine-tuning supervisado para la tarea de clasificacion de edad en siete bandas, anadiendo una cabeza de clasificacion que produce una probabilidad por banda.

La model card no detalla el numero de tokens de audio de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (no procede en una tarea de clasificacion). La evaluacion publicada se realizo el 2026-11-24 sobre 56.765 clips de habla leida en 40 idiomas procedentes de 8.065 hablantes no vistos durante el entrenamiento, lo que indica una validacion multilingue y sobre hablantes fuera de muestra. No se especifican innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Clasificacion de edad del hablante en siete bandas: teens, 20s, 30s, 40s, 50s, 60s y 70+, con probabilidad asociada a cada banda.
- Procesamiento de audio a 16 kHz mediante el pipeline estandar audio-classification de transformers, sin codigo personalizado.
- Cobertura multilingue evaluada en 40 idiomas, incluidos idiomas de bajos recursos como baskir, kabyle, kinyarwanda, luganda, mari de los prados y uigur.
- Inferencia en navegador y en runtime ligero gracias a los pesos ONNX en precision completa e int8 y al soporte de transformers.js.
- Complementariedad con Speaker Gender (empiriolabsai/speaker-gender), que etiqueta los mismos clips como female o male en el mismo pipeline.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso; es un clasificador de audio, no un modelo generativo.
- No dispone de vision, audio generativo ni modo de razonamiento explicito.

## Casos de uso

- Analitica de audiencia en medios: clasificar entrevistas, podcasts o llamadas para segmentar la audiencia por franja de edad y ajustar la programacion o la publicidad, aprovechando la cobertura de 40 idiomas.
- Personalizacion de experiencias de voz: en asistentes telefonicos o IVR, adaptar el tono y el contenido segun la banda de edad estimada del interlocutor, con la probabilidad de cada banda como senal de confianza.
- Moderacion y verificacion de edad en plataformas de voz: detectar de forma aproximada si un hablante pertenece a la banda teens en chats de voz, como senal auxiliar y no como unico criterio.
- Investigacion en linguistica y ciencias sociales: analizar corpus de habla leida en multiples idiomas y correlacionar la edad estimada con variables sociolinguisticas, dado el rendimiento documentado por idioma.
- Enriquecimiento de metadatos en pipelines de transcripcion: anadir la banda de edad del hablante a las transcripciones de reuniones o call centers para segmentacion posterior, combinado con Speaker Gender.
- Demos y aplicaciones web sin backend: ejecutar el modelo en el navegador con transformers.js y los pesos int8, por ejemplo en herramientas de analisis de voz en tiempo real o educativas.
- Filtrado y curaduria de datasets de voz: preetiquetar grandes colecciones de audio por banda de edad para equilibrar conjuntos de entrenamiento de otros modelos de habla.

## Benchmarks y rendimiento

Resultados publicados por EmpirioLabs el 2026-11-24 sobre 56.765 clips de habla leida en 40 idiomas de 8.065 hablantes no vistos. Exact es el porcentaje de clips en la banda correcta; within one, el porcentaje a una banda de distancia como maximo; band error es la distancia media en bandas (menor es mejor). Las metricas se promedian sobre las siete bandas.

| Modelo | Exact | Within one | Band error |
|---|---:|---:|---:|
| Speaker Age | 53,8% | 92,9% | 0,56 |
| griko/age_reg_ann_ecapa_librosa_combined | 20,8% | 58,2% | 1,39 |
| griko/age_reg_svr_ecapa_voxceleb2 | 19,0% | 56,6% | 1,43 |
| griko/age_reg_svr_ecapa_librosa_voxceleb2 | 18,9% | 56,1% | 1,43 |
| griko/age_reg_ann_ecapa_timit | 16,1% | 48,3% | 1,83 |
| minato-ryan/cv-age-multi-3epoch | 14,6% | 43,6% | 2,21 |

Referencia: responder siempre 20s, la banda mas frecuente, obtiene un 14,3% exacto y un 42,9% within one. Contando cada clip por igual, Speaker Age acierta la banda en el 52,8% de los clips y esta dentro de una banda en el 93,9%.

Rendimiento por banda:

| Banda | Clips | Exact | Within one |
|---|---:|---:|---:|
| teens | 5.144 | 67,9% | 94,1% |
| 20s | 21.718 | 53,8% | 97,2% |
| 30s | 11.613 | 58,9% | 92,5% |
| 40s | 8.620 | 39,8% | 92,2% |
| 50s | 5.869 | 46,7% | 86,1% |
| 60s | 2.965 | 40,0% | 96,2% |
| 70+ | 836 | 69,7% | 91,7% |

Rendimiento por idioma (exact y within one, promediado sobre las bandas presentes):

| Idioma | Clips | Exact | Within one |
|---|---:|---:|---:|
| Arabe | 398 | 33,5% | 71,5% |
| Baskir | 271 | 46,7% | 87,5% |
| Euskera | 2.249 | 48,8% | 91,2% |
| Bengali | 836 | 37,5% | 99,6% |
| Cantonés (Hong Kong) | 444 | 38,8% | 93,7% |
| Catalan | 8.503 | 52,2% | 92,2% |
| Kurdo central | 477 | 41,3% | 82,8% |
| Chino (Taiwan) | 649 | 48,8% | 95,6% |
| Checo | 383 | 36,4% | 83,2% |
| Neerlandes | 538 | 62,0% | 95,2% |
| Ingles | 12.664 | 50,6% | 90,1% |
| Esperanto | 301 | 35,4% | 91,9% |
| Estonio | 759 | 42,6% | 98,0% |
| Frances | 4.685 | 51,6% | 93,5% |
| Frisio | 317 | 48,2% | 91,0% |
| Gallego | 1.247 | 50,6% | 97,8% |
| Georgiano | 586 | 65,1% | 92,1% |
| Aleman | 3.763 | 50,5% | 90,7% |
| Hungaro | 538 | 55,9% | 96,2% |
| Italiano | 2.048 | 52,0% | 95,3% |
| Japones | 2.325 | 48,5% | 93,1% |
| Kabyle | 322 | 32,9% | 68,2% |
| Kinyarwanda | 171 | 42,7% | 66,7% |
| Leton | 477 | 49,0% | 89,8% |
| Luganda | 402 | 39,2% | 82,4% |
| Mari de los prados | 314 | 46,1% | 91,6% |
| Persa | 951 | 41,3% | 81,2% |
| Polaco | 418 | 51,5% | 92,5% |
| Portugues | 909 | 55,0% | 92,9% |
| Ruso | 1.056 | 57,7% | 95,5% |
| Espanol | 3.906 | 46,2% | 93,9% |
| Suajili | 597 | 31,5% | 76,9% |
| Tamil | 292 | 47,2% | 90,8% |
| Tailandes | 649 | 44,2% | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 2,3 GB solo para los pesos (580 M de parametros). Con activaciones y buffers de audio, el consumo practico ronda los 3-4 GB.
- Con cuantizacion int8 ONNX, el modelo ocupa del orden de 0,6 GB, lo que permite ejecucion en CPU y en navegador.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM para fp32; para int8, CPU moderna o GPU integrada es suficiente.
- Cabe en GPU de consumo: RTX 3060, RTX 4060, RTX 4090 y similares con holgura; tambien en portatiles con GPU de 4 GB.
- Opciones de despliegue: transformers (pipeline audio-classification), ONNX Runtime, transformers.js en navegador. No se documenta soporte especifico de vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos generativos.
- Latencia y throughput: no disponibles en la informacion proporcionada. Al ser un modelo de 580 M de parametros sobre clips de audio cortos, se espera inferencia en decenas o centenas de milisegundos por clip en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exact (banda) | Within one | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Speaker Age (EmpirioLabs) | 580 M | no disponible | 53,8% | 92,9% | Apache 2.0 | transformers, ONNX, transformers.js |
| griko/age_reg_ann_ecapa_librosa_combined | no disponible | no disponible | 20,8% | 58,2% | no disponible | transformers |
| griko/age_reg_svr_ecapa_voxceleb2 | no disponible | no disponible | 19,0% | 56,6% | no disponible | transformers |
| minato-ryan/cv-age-multi-3epoch | no disponible | no disponible | 14,6% | 43,6% | no disponible | transformers |

Los modelos de griko estiman la edad en anos y se mapean a bandas para la comparacion; el de minato-ryan responde con grupos de edad que se mapean a estas bandas. No se dispone de datos de parametros ni de licencia de los competidores en la informacion proporcionada.

## Limitaciones y advertencias

- La exactitud exacta por banda es del 53,8% en promedio, por lo que el modelo se equivoca de banda en casi la mitad de los clips; debe usarse como senal probabilistica, no como verdad absoluta.
- El rendimiento varia mucho por idioma: en kabyle (32,9% exacto), suajili (31,5%), arabe (33,5%) y esperanto (35,4%) es notablemente inferior al de neerlandes (62,0%) o georgiano (65,1%).
- La banda 40s es la mas dificil (39,8% exacto) y la 50s tiene el peor within one (86,1%); la 70+ tiene pocos clips de evaluacion (836), lo que reduce la fiabilidad de esa cifra.
- La evaluacion se realizo sobre habla leida, no sobre habla espontanea, telefonica o con ruido; el rendimiento en condiciones reales de produccion puede degradarse.
- Riesgo de sesgo por edad, genero, acento y calidad de grabacion; no se documentan analisis de equidad por subgrupo demografico.
- No se especifican sesgos conocidos ni limitaciones de contexto en la model card.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre la precision en dominios no evaluados.
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento; cualquier expectativa en ese sentido es incorrecta.
- La fecha de creacion del repositorio (2026-11-24) y la de evaluacion coinciden; conviene verificar actualizaciones posteriores del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/empiriolabsai/speaker-age
- Modelo base: https://huggingface.co/facebook/w2v-bert-2.0
- Modelo complementario Speaker Gender: https://huggingface.co/empiriolabsai/speaker-gender
- Demo en navegador (Speech and text classifiers): https://huggingface.co/spaces/empiriolabsai/speech-and-text-classifiers
- Web de EmpirioLabs: https://empiriolabs.ai
- Todos los modelos de EmpirioLabs: https://huggingface.co/empiriolabsai
- Plataforma: https://platform.empiriolabs.ai
- Discord: https://discord.gg/bM52azW4ZD
- Modelo comparado griko/age_reg_ann_ecapa_librosa_combined: https://huggingface.co/griko/age_reg_ann_ecapa_librosa_combined
- Modelo comparado griko/age_reg_svr_ecapa_voxceleb2: https://huggingface.co/griko/age_reg_svr_ecapa_voxceleb2
- Modelo comparado griko/age_reg_svr_ecapa_librosa_voxceleb2: https://huggingface.co/griko/age_reg_svr_ecapa_librosa_voxceleb2
- Modelo comparado griko/age_reg_ann_ecapa_timit: https://huggingface.co/griko/age_reg_ann_ecapa_timit
- Modelo comparado minato-ryan/cv-age-multi-3epoch: https://huggingface.co/minato-ryan/cv-age-multi-3epoch
