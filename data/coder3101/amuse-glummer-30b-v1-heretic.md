# coder3101/Amuse-Glummer-30B-v1-heretic

## Resumen

Amuse-Glummer-30B-v1-heretic es una variante "decensored" (abliterada) del modelo TheDrummer/Amuse-Glummer-30B-v1, publicada por el usuario coder3101. El modelo original es un ajuste fino (finetune) de Meta's Muse Glimmer 30B 1.5 orientado a escritura creativa —prosa, narrativa y adherencia de personajes— y a trabajar con temáticas y temas considerados difíciles. La variante heretic aplica una ablación de rango arbitrario (ARA) sobre las capas 23 a 36 para reducir la tasa de rechazos (refusals) manteniendo el comportamiento util del modelo original.

El resultado es un modelo de aproximadamente 29.776 millones de parametros en formato safetensors, con una reduccion medible de rechazos: pasa de 32/100 en el modelo base a 19/100 en esta variante, con una divergencia KL de 0.0094 respecto al original. La model card indica que el proceso es reproducible mediante la carpeta `reproduce` del repositorio.

Es relevante para desarrolladores e investigadores interesados en modelos de escritura creativa sin filtros de rechazo, en tecnicas de abliteration/ARA y en la reproducibilidad de modificaciones sobre modelos base. No obstante, la informacion publicada es escasa: no se detallan arquitectura interna, contexto, licencia ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta de pipeline: muse_glimmer; finetune de Muse Glimmer 30B 1.5) |
| Parametros totales | 29.776.626.688 (~29,8 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (existen cuantizaciones de la familia base, enlazadas en la model card) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible (la model card del modelo base menciona "Contact me for commercial use") |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base (TheDrummer/Amuse-Glummer-30B-v1), solo que es un finetune de "Meta's Muse Glimmer 30B 1.5" y que la etiqueta de pipeline del Hub es `muse_glimmer`. El modelo original se entreno con el objetivo de mejorar la escritura creativa (prosa, narrativa, adherencia de personajes) y ampliar la capacidad de tratar temas dificiles. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica de esta variante es la aplicacion de Arbitrary-Rank Ablation (ARA) mediante Heretic v2.2.0.dev0, una tecnica de abliteration que modifica los pesos de un rango de capas para suprimir el comportamiento de rechazo. Los parametros reportados son: `start_layer_index` 23, `end_layer_index` 36, `preserve_good_behavior_weight` 0.1373, `steer_bad_behavior_weight` 0.0001, `overcorrect_relative_weight` 0.1849 y `neighbor_count` 2. El proceso se documenta como reproducible.

## Capacidades

- Generacion de texto creativo: prosa, narrativa y adherencia de personajes, segun la descripcion del modelo base.
- Razonamiento: la model card del base indica que "reasoning works", aunque el nivel `xhigh` puede presentar problemas.
- Reduccion de rechazos: 19/100 refusals frente a 32/100 del modelo original, segun la tabla de rendimiento publicada.
- Plantilla de chat Muse: el modelo base usa la plantilla Muse chat template, con esfuerzo por defecto en `medium`.
- Soporte de cuantizaciones y adaptadores QAT: la model card enlaza cuantizaciones y adaptadores del modelo base.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Modo thinking: la model card menciona niveles de esfuerzo (`medium`, `xhigh`), pero no se detalla el mecanismo.

## Casos de uso

- Escritura creativa y narrativa: el modelo esta ajustado especificamente para prosa y storywriting, por lo que es adecuado para generar relatos, dialogos y desarrollo de personajes con coherencia estilistica.
- Roleplay y personajes persistentes: la mejora en adherencia de personajes del modelo base lo hace util para aplicaciones de chat de rol con instrucciones de personaje estables.
- Generacion de contenido con tematicas dificiles: la reduccion de rechazos (19/100) permite abordar temas que el modelo original rechazaba, util en ficcion adulta o narrativa oscura, con las advertencias legales y eticas correspondientes.
- Investigacion sobre abliteration y ARA: el repositorio incluye parametros y carpeta `reproduce`, lo que permite reproducir y estudiar el efecto de la ablacion sobre el comportamiento del modelo.
- Evaluacion comparativa de decensoring: sirve como caso de estudio para medir el trade-off entre tasa de rechazos y divergencia KL (0.0094) frente al modelo base.
- Despliegue local con KoboldCPP: la model card recomienda la version v1.127 de KoboldCPP, lo que sugiere un uso orientado a inferencia local de escritura creativa.
- Integracion en pipelines de generacion de texto: al estar en safetensors y disponer de cuantizaciones de la familia base, puede servirse con frameworks estandar de inferencia (no se especifican cuales).

## Benchmarks y rendimiento

| Metrica | Este modelo | Modelo original (TheDrummer/Amuse-Glummer-30B-v1) |
|---|---|---|
| Refusals | 19/100 | 32/100 |
| KL divergence | 0.0094 | 0 (por definicion) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa por tamano (29,8 B parametros), en FP16 requeriria del orden de 60 GB, en 8 bits ~30 GB y en 4 bits ~15-16 GB; estos calculos son estimaciones generales, no datos publicados del modelo.
- GPU recomendadas: no disponible. Por tamano, cabria esperar uso en A100/H100 para precision completa y en RTX 4090 (24 GB) solo con cuantizacion agresiva.
- Cabe en consumer GPU: no confirmado; previsiblemente solo con cuantizacion de 4 bits en GPUs de 24 GB.
- Opciones de despliegue: la model card menciona KoboldCPP (v1.127 o superior) y enlaza cuantizaciones del modelo base; no se detallan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| coder3101/Amuse-Glummer-30B-v1-heretic | ~29,8 B | no disponible | 19/100 refusals, KL 0.0094 | no disponible | Hugging Face (0 descargas, 0 likes) |
| TheDrummer/Amuse-Glummer-30B-v1 | ~29,8 B | no disponible | 32/100 refusals | no disponible (contacto para uso comercial) | Hugging Face |
| Otras variantes abliterated de 30B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con alternativas de la misma categoria mas alla del modelo base.

## Limitaciones y advertencias

- La abliteration reduce los rechazos, lo que implica que el modelo puede generar contenido sensible, ofensivo o inapropiado sin filtros; debe usarse con salvaguardas externas en produccion.
- La divergencia KL de 0.0094 indica un cambio medible respecto al modelo base; puede haber degradacion en algunas capacidades no evaluadas.
- La model card del base advierte que el nivel de esfuerzo `xhigh` puede presentar problemas en el razonamiento.
- No se especifica licencia: el uso comercial es incierto y la model card del base indica "Contact me for commercial use", por lo que conviene contactar con el autor antes de un despliegue comercial.
- No hay informacion sobre sesgos, idiomas soportados ni longitud de contexto, lo que limita la evaluacion para produccion.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de calidad ni de estabilidad.
- El contenido citado de la model card incluye enlaces y avisos del autor original que deben verificarse antes de su uso.

## Enlaces

- Hugging Face: https://huggingface.co/coder3101/Amuse-Glummer-30B-v1-heretic
- Modelo base: https://huggingface.co/TheDrummer/Amuse-Glummer-30B-v1
- Heretic: https://heretic-project.org
- Cuantizaciones del base: https://huggingface.co/models?other=base_model:quantized:TheDrummer/Amuse-Glummer-30B-v1
- Adaptadores QAT del base: https://huggingface.co/models?other=base_model:adapter:TheDrummer/Amuse-Glummer-30B-v1
- KoboldCPP v1.127: https://github.com/LostRuins/koboldcpp/releases/tag/v1.127
- BeaverNet: https://net.beaverai.org/?utm_source=huggingface&utm_medium=badge&utm_campaign=TheDrummer/Amuse-Glummer-30B-v1
- Discord BeaverAI: https://discord.gg/BeaverAI
- Patreon de TheDrummer: https://www.patreon.com/TheDrummer
- Kitani: https://kitani.ai/
- Canales de contacto de TheDrummer: https://linktr.ee/thelocaldrummer
- Feedback (Discord): https://discord.com/channels/1238219753324281886/1584180790705520741
- Samplers crowdsourced: https://docs.google.com/spreadsheets/d/1wil6YEHTnQP3DO9EF35ImQMY3lbmRt5_ns-LJavUqwQ
- Formulario de samplers: https://docs.google.com/forms/d/e/1FAIpQLSfeiOeLbNt-xc8tr0BopJ4KawMm3YrLGD5mYLjZqg8ehl35BQ/viewform
