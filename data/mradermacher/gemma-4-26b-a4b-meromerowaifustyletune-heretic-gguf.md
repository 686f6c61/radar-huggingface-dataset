# mradermacher/Gemma-4-26B-A4B-MeroMeroWaifuStyleTune-Heretic-GGUF

## Resumen

`Gemma-4-26B-A4B-MeroMeroWaifuStyleTune-Heretic-GGUF` es una coleccion de cuantizaciones en formato GGUF del modelo base `Paugens/Gemma-4-26B-A4B-MeroMeroWaifuStyleTune-Heretic`, publicada por el usuario mradermacher, conocido por generar versiones cuantizadas de modelos open source para inferencia local. El modelo original es un ajuste fino (fine-tune) de la familia Gemma 4 de Google, con 25.971.339.550 parametros totales y una nomenclatura `A4B` que, por convencion habitual en modelos MoE, sugiere aproximadamente 4.000 millones de parametros activos por token.

Se trata de un ajuste de estilo conversacional y de personaje ("waifu style tune", con la etiqueta "heretic" que en la comunidad suele indicar la eliminacion o relajacion de salvaguardas de contenido), orientado a generar respuestas con una personalidad y un registro especificos en lugar de seguir el comportamiento por defecto del modelo base. Su relevancia practica reside en que las cuantizaciones GGUF permiten ejecutar un modelo de ~26.000 millones de parametros en hardware de consumo o en servidores modestos mediante llama.cpp, Ollama o servidores compatibles con la API de OpenAI (`endpoints_compatible` en los tags).

La informacion publicada no detalla la arquitectura interna, el dataset de entrenamiento, la longitud de contexto ni la licencia, por lo que la evaluacion debe apoyarse en los metadatos disponibles y en las caracteristicas heredadas del modelo base, que no se documentan en la ficha proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (se infiere familia Gemma 4 de Google; los metadatos no confirman si es densa o MoE pese a la nomenclatura A4B) |
| Parametros totales | 25.971.339.550 (~26B) |
| Parametros activos | no disponible (la nomenclatura "A4B" sugiere ~4B activos, pero no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en (ingles unicamente, segun metadatos) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizacion estatica; vocabulario/gramatica GGUF) |
| Tamano del repositorio | 187,7 GB (10 archivos GGUF) |
| Libreria declarada | transformers |
| Modelo base | Paugens/Gemma-4-26B-A4B-MeroMeroWaifuStyleTune-Heretic |
| Fecha de creacion | 2027-01-01 |
| Fecha de actualizacion | 2027-01-01 |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna en la ficha proporcionada. Los metadatos no indican si el modelo base es un transformer denso o un modelo de mezcla de expertos (MoE), aunque el sufijo "A4B" en la nomenclatura de Gemma 4 designa convencionalmente a los modelos MoE de Google con ~4B de parametros activos, y los 25.971.339.550 parametros de los pesos completos son coherentes con un MoE de ~26B. Tampoco se informa del numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO o ajuste por instrucciones.

El modelo original (`Paugens/Gemma-4-26B-A4B-MeroMeroWaifuStyleTune-Heretic`) es un fine-tune de estilo y personaje sobre Gemma 4. El termino "heretic" en el nombre, habitual en la comunidad, alude a un proceso de atenuacion de las salvaguardas del modelo. La model card de la cuantizacion solo describe el proceso de cuantizacion estatica a GGUF (con version de cuantizacion 2), la lista de archivos generados y referencias a la guia de uso de TheBloke y a la comparativa de cuantizaciones de ikawrakow y Artefact2. No incluye informacion sobre el entrenamiento del modelo base ni innovaciones tecnicas especificas.

## Capacidades

- Generacion de texto conversacional: el modelo esta etiquetado como `conversational` y disenado para mantenimiento de personaje y estilo de respuesta en ingles.
- Ajuste de estilo de personaje ("waifu style tune"), orientado a dialogos con una personalidad y registro caracteristicos.
- Ajuste con salvaguardas relajadas ("heretic"), lo que amplia el rango de temas que el modelo puede abordar en conversacion.
- Capacidades derivadas de la familia Gemma 4 (razonamiento, codigo y matematicas): no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; el modelo declara unicamente ingles.
- Capacidades de vision o audio: no disponibles.
- Modo de razonamiento ("thinking"): no disponible.

## Casos de uso

- Desarrollo de personajes conversacionales para videojuegos o aplicaciones de ocio: el fine-tune esta orientado a mantener una personalidad y un registro consistentes, y la cuantizacion Q4_K_M (17,3 GB) permite ejecutar el modelo en un servidor con una GPU de gama alta o incluso en local con una unica GPU de 24 GB de VRAM.
- Chatbot experimental en ingles con foco en estilo: la naturaleza conversacional del modelo y la relajacion de salvaguardas lo hacen apto para prototipos de dialogo donde se prioriza la libertad creativa, siempre con filtros propios si el despliegue es publico.
- Investigacion sobre estilos de ajuste fino (style tuning) y su interaccion con cuantizaciones: la existencia de 10 cuantizaciones con distintos niveles de precision permite estudiar la degradacion de calidad del estilo conversacional desde Q2_K (10,9 GB) hasta Q8_0 (27,7 GB).
- Procesamiento local de conversaciones en entornos sin conexion: al ser GGUF, el modelo puede ejecutarse con llama.cpp u Ollama en estaciones de trabajo locales, util para pruebas de privacidad o entornos air-gapped.
- Generacion de dialogos sinteticos para datasets de entrenamiento en ingles: el estilo de personaje del modelo puede emplearse para producir corpus conversacionales con un registro especifico, siempre revisando su contenido dado el caracter "heretic".
- Evaluacion comparativa de cuantizaciones en pipelines de investigacion: la cuantizacion estatica (frente a los quants con imatrix publicados en el repo -i1-GGUF) permite medir el impacto de la cuantizacion en perplejidad y calidad conversacional con una referencia reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 11 GB para Q2_K, 14-19 GB para Q3_K/Q4_K, 20-24 GB para Q5_K/Q6_K y ~28 GB para Q8_0, sumando overhead de contexto (el contexto no esta documentado).
- GPU recomendadas: configuraciones con 24 GB de VRAM o mas (RTX 4090, RTX 3090) para Q4_K a Q6_K; A6000, A100, H100 o multiples GPU para Q8_0 y contextos largos.
- Cabe en GPU de consumo: si, en tarjetas con 16-24 GB para cuantizaciones Q2_K a Q4_K_M; en tarjetas de 8-12 GB solo con Q2_K/Q3_K_S y contextos reducidos, con riesgo de degradacion de calidad.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, servidores con API compatible con OpenAI (el modelo esta etiquetado como `endpoints_compatible`); el repo declarado como transformers no es aplicable al uso directo de los GGUF.
- Latencia y throughput estimados: no disponibles.
- Nota de memoria: el repo completo ocupa 187,7 GB; descargar solo el archivo de la cuantizacion deseada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Rendimiento en benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-MeroMeroWaifuStyleTune-Heretic-GGUF (este) | 25,97B | no disponible | no disponible | no disponible | GGUF, 10 cuantizaciones |
| Paugens/Gemma-4-26B-A4B-MeroMeroWaifuStyleTune-Heretic (base) | 25,97B | no disponible | no disponible | no disponible | pesos completos en el Hub |
| Gemma 4 26B A4B oficial (familia Gemma) | ~26B | no disponible | no disponible | no disponible | no disponible |
| Quants con imatrix (mradermacher/...-i1-GGUF) | ~26B | no disponible | no disponible | no disponible | no disponible |

No hay mas modelos comparables identificados en la informacion proporcionada.

## Limitaciones y advertencias

- Idioma: el modelo declara soporte unicamente de ingles; el rendimiento en castellano no esta documentado.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; debe verificarse en el repositorio del modelo base antes de cualquier despliegue productivo.
- Riesgo de alucinacion: no hay benchmarks ni evaluaciones publicadas que cuantifiquen la fiabilidad factual del ajuste.
- El proceso "heretic" sugiere salvaguardas de contenido atenuadas: existe riesgo de generar contenido inapropiado o daninos; se recomienda monitorizacion y filtros en produccion.
- Contexto desconocido: no se puede garantizar el comportamiento en conversaciones largas ni el uso de.contexto extendido.
- Cuantizaciones de baja precision (Q2_K, Q3_K_S) degradan la calidad; la model card recomienda Q4_K_S/Q4_K_M ("fast, recommended") y Q8_0 para la mejor calidad.
- Los metadatos indican 0 descargas y 1 like en el momento de la consulta: el modelo es de reciente publicacion y no tiene validacion practica de la comunidad.
- No se especifica la arquitectura ni el numero de parametros activos: si es realmente un MoE de ~4B activos, las expectativas de velocidad y memoria deben ajustarse en consecuencia, pero no esta confirmado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Gemma-4-26B-A4B-MeroMeroWaifuStyleTune-Heretic-GGUF
- Modelo base: https://huggingface.co/Paugens/Gemma-4-26B-A4B-MeroMeroWaifuStyleTune-Heretic
- Quants con imatrix (mismo autor): https://huggingface.co/mradermacher/Gemma-4-26B-A4B-MeroMeroWaifuStyleTune-Heretic-i1-GGUF
- Lista de descargas del autor para este modelo: https://hf.tst.eu/model#Gemma-4-26B-A4B-MeroMeroWaifuStyleTune-Heretic-GGUF
- Guia de uso de GGUF (TheBloke, referencia citada en la model card): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de tipos de cuantizacion (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes de cuantizacion (mradermacher): https://huggingface.co/mradermacher/model_requests
