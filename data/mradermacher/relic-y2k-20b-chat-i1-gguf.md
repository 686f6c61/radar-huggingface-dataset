# mradermacher/Relic-Y2K-20B-Chat-i1-GGUF

## Resumen

Relic-Y2K-20B-Chat-i1-GGUF es una coleccion de cuantizaciones GGUF con importancia matricial (imatrix) del modelo GeneralReasoning/Relic-Y2K-20B-Chat, publicada por mradermacher. El modelo base pertenece a la familia "Relic", orientada a tareas de point-in-time (conocimiento acotado a una fecha concreta, en este caso en torno al ano 2000) y forecasting historico, segun las etiquetas de la model card. El nombre indica un modelo de 20.000 millones de parametros en variante chat, aunque el recuento de parametros de la ficha de Hugging Face no esta verificado.

La aportacion de este repositorio no es el modelo en si, sino el conjunto de cuantizaciones de bajo bit que permiten ejecutar un modelo de 20B en hardware de consumo. Se ofrecen 27 variantes GGUF con calidades y tamanos desde 11,3 GB (IQ1_S, IQ1_M, IQ2_XXS) hasta 21,3 GB (Q6_K), generadas con imatrix y etiquetadas como "i1". Para desarrolladores e investigadores que trabajan con modelos de razonamiento temporal, este repositorio es la via practica para desplegarlo con llama.cpp, Ollama u otros runtimes GGUF. Publicado el 25 de diciembre de 2026, cuenta con 3.090 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada del modelo base; no disponible el detalle en la informacion proporcionada) |
| Parametros totales | 20B segun el nombre del modelo; recuento sin verificar en la informacion proporcionada |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 27 variantes GGUF i1 con imatrix: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K; mas el archivo imatrix |
| Idiomas soportados | Ingles (segun la model card); otros idiomas no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones del modelo base en formato Transformers) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna, los datos de entrenamiento, el numero de tokens vistos ni si se aplico RLHF o DPO. El modelo base, GeneralReasoning/Relic-Y2K-20B-Chat, esta etiquetado con los terminos "relic", "point-in-time", "historical", "y2k" y "forecasting", lo que sugiere un entrenamiento orientado a fijar el conocimiento del modelo a un corte temporal alrededor del ano 2000 (contexto Y2K) y a tareas de prediccion basadas en ese punto de referencia.

El proceso de cuantizacion de mradermacher usa importance matrix (imatrix) con la variante "i1" (output_tensor_quantised: 1, convert_type: hf), lo que mejora la calidad respecto a cuantizaciones estaticas equivalentes en tamano, especialmente en niveles bajos como IQ3_S, que segun la tabla del autor supera a Q3_K*. El repositorio incluye tambien el archivo .imatrix.gguf de 0,1 GB para generar cuantizaciones propias. Existe una version estatica de quants en mradermacher/Relic-Y2K-20B-Chat-GGUF.

## Capacidades

- Generacion de texto conversacional en ingles (variante chat del modelo base).
- Razonamiento con conocimiento acotado a un punto temporal concreto (point-in-time), orientado a consultas historicas con corte Y2K.
- Tareas de forecasting historico, segun las etiquetas del modelo.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling, uso de agentes, modo thinking ni soporte multilingue distinto del ingles.
- El modelo base incluye la etiqueta "conversational", por lo que se espera uso en dialogos multi-turno; la longitud de contexto soportada no esta especificada.

## Casos de uso

- Analisis historico con corte temporal: el modelo esta entrenado para razonar dentro de un marco de conocimiento limitado al periodo y2k, lo que permite simulaciones contrafactuales sobre informacion disponible antes del ano 2000.
- Generacion de texto conversacional en ingles: su etiqueta "chat" lo hace adecuado para prototipos de asistentes en ingles ejecutados en local, con cuantizaciones Q4_K_M (15,1 GB) o Q5_K_M (16,3 GB) como compromiso entre calidad y tamano.
- Investigacion en forecasting temporal: util como linea base experimental para comparar modelos "point-in-time" frente a modelos con conocimiento actualizado, evitando sesgo de informacion futura.
- Evaluacion de cuantizaciones: el repositorio incluye 27 niveles GGUF, lo que permite a investigadores medir la degradacion de calidad de IQ1/IQ2 hasta Q6_K sobre una misma tarea, de forma reproducible con el archivo imatrix incluido.
- Despliegue en local para pruebas de NLP historico: con la variante IQ3_S (11,6 GB) o IQ4_XS (11,8 GB) puede ejecutarse en una GPU de consumo de 12-16 GB mediante llama.cpp u Ollama.
- Generacion de cuantizaciones propias: el archivo imatrix de 0,1 GB permite generar nuevos niveles o formatos GGUF a partir del modelo base en Transformers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de rendimiento publicada es la comparativa cualitativa de calidades entre niveles de cuantizacion de la tabla del autor (por ejemplo, IQ3_S "beats Q3_K*", Q4_K_M "fast, recommended"), sin valores numericos de perplexidad ni de tareas estandar.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantizacion elegida. Entre 11,3 GB (IQ1_S/IQ1_M/IQ2_XXS) y 13,1 GB (Q3_K_L/Q4_1), 14,1-16,3 GB en la horquilla recomendada (Q4_K_S 14,1 GB, Q4_K_M 15,1 GB, Q5_K_M 16,3 GB) y 21,3 GB para Q6_K, siempre mas el overhead de contexto KV que no se especifica.
- GPU recomendadas: A100, H100 o similares para las variantes altas y contextos largos; para uso individual, RTX 4090 (24 GB) puede alojar hasta Q6_K.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB (RTX 4060 Ti 16GB, RTX 4080) con cuantizaciones Q4_K_S/Q4_K_M y en tarjetas de 12 GB (RTX 3060 12GB, RTX 4070) con Q3_S/IQ3_M/IQ4_XS, con cuidado por el contexto KV. Las variantes IQ1/IQ2 son marginales en calidad ("mostly desperate", "for the desperate" en la tabla del autor).
- Opciones de despliegue: llama.cpp y cualquier runtime GGUF (Ollama, LM Studio, text-generation-webui); la etiqueta endpoints_compatible sugiere compatibilidad con endpoints tipo TGI; el modelo base en Transformers puede servir con vLLM si se dispone de la version sin cuantizar.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No hay en la informacion disponible datos de rendimiento ni especificaciones de modelos comparablesde la categoria point-in-time/Y2K, por lo que no se puede establecer una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Relic-Y2K-20B-Chat-i1-GGUF (este) | 20B (sin verificar) | no disponible | Apache 2.0 | GGUF i1 (27 quants) | Cuantizacion imatrix del modelo base |
| Relic-Y2K-20B-Chat-GGUF | 20B (sin verificar) | no disponible | Apache 2.0 | GGUF estatico | Misma fuente, cuantizaciones estaticas |
| GeneralReasoning/Relic-Y2K-20B-Chat | 20B (sin verificar) | no disponible | Apache 2.0 | Transformers | Modelo base sin cuantizar |

## Limitaciones y advertencias

- Riesgo de alucinacion: el modelo esta disenado para un conocimiento acotado temporalmente (Y2K), por lo que puede inventar o confundir datos fuera de ese marco; no debe usarse como fuente factica.
- Sesgos conocidos: no disponibles en la informacion proporcionada; se asume la herencia del modelo base.
- Idioma: solo se declara ingles; el castellano no esta soportado explicitamente.
- Contexto: la longitud de contexto no esta documentada; en despliegues con las cuantizaciones mayores conviene verificar el limite efectivo antes de asumir conversaciones largas.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar el modelo base por si anade terminos adicionales (no documentados aqui).
- Recomendacion tecnica de cuantizacion: el autor desaconseja los niveles IQ1/IQ2 de forma explicita ("for the desperate", "very low quality") y recomienda Q4_K_M ("fast, recommended") o Q5_K_M; los quants i1 inferiores a IQ4_XS degradan la calidad por debajo de los equivalentes Q3_K.
- El recuento de parametros no esta verificado en la ficha de Hugging Face; las cifras de VRAM asumen el tamano nominal de 20B.
- No se documentan capacidades de tool calling ni de agentes: no es un candidato directo para pipelines que dependan de ellas sin validacion previa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Relic-Y2K-20B-Chat-i1-GGUF
- Modelo base: https://huggingface.co/GeneralReasoning/Relic-Y2K-20B-Chat
- Version estatica de cuantizaciones: https://huggingface.co/mradermacher/Relic-Y2K-20B-Chat-GGUF
- Pagina de resumen de descargas: https://hf.tst.eu/model#Relic-Y2K-20B-Chat-i1-GGUF
- Solicitudes de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
- Grafica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Analisis de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Nota sobre papers, blogs y demos: no disponibles en la informacion proporcionada.
