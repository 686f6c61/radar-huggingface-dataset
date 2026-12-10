# mradermacher/Kitsune-Tales-E4B-EN-i1-GGUF

## Resumen

Kitsune-Tales-E4B-EN-i1-GGUF es una coleccion de cuantizaciones GGUF, generadas con imatrix, del modelo Kitsune-Tales-E4B-EN, un ajuste fino (LoRA) del modelo base whoashish115/Kitsune-Tales-E4B-EN orientado a escritura creativa, novelas ligeras, fantasia y estetica anime. El trabajo de cuantizacion lo firma mradermacher, un autor habitual en el ecosistema de GGUF, mientras que el modelo original procede del usuario whoashish115. El modelo cuenta con 7.463.013.674 parametros totales segun los pesos en safetensors del modelo base y se distribuye bajo licencia Apache 2.0.

El modelo esta especializado en generacion de texto narrativo en ingles: su dataset de ajuste fino, whoashish115/Kitsune-Tales-EN-Fantasy-SFT, es de tipo sintetico y esta centrado en fantasia. La etiqueta gemma4 sugiere que el modelo base pertenece a la familia Gemma, aunque la informacion disponible no confirma la arquitectura exacta ni la longitud de contexto. El pipeline no esta declarado en la ficha de Hugging Face.

La relevancia de esta publicacion es practica: ofrece el modelo especializado en una amplia gama de cuantizaciones (desde IQ1_S de 3,4 GB hasta Q6_K de 6,3 GB), lo que permite ejecutarlo en hardware de consumo. Es un ejemplo tipico de modelo de nicho para escritura creativa que llega al usuario final mediante el trabajo de cuantizacion de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta gemma4; no confirmada en la informacion) |
| Parametros totales | 7.463.013.674 |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, Q2_K_S, Q2_K, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (variantes i1 con imatrix) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base. La etiqueta gemma4 apunta a la familia Gemma de Google, y el tamano de 7.463.013.674 parametros es coherente con un transformer denso de aproximadamente 7,5 mil millones de parametros, pero no se confirma el tipo de atencion, la ventana de contexto ni la composicion exacta del corpus de preentrenamiento.

El modelo se obtuvo mediante un ajuste fino con LoRA sobre whoashish115/Kitsune-Tales-E4B-EN, usando el dataset whoashish115/Kitsune-Tales-EN-Fantasy-SFT, descrito como datos sinteticos de fantasia. No se especifican el numero de tokens de entrenamiento, la mezcla del dataset, ni si hubo etapas de RLHF o DPO. La innovacion tecnica de esta publicacion concreta es la cuantizacion con imatrix (importancia matricial), que mejora la calidad de las cuantizaciones de baja precision respecto a las estaticas; el autor indica que las variantes IQ suelen ser preferibles a las no-IQ de tamano similar.

## Capacidades

- Generacion de texto narrativo en ingles: ficcion, fantasia, novelas ligeras y estilo anime.
- Escritura creativa conversacional y continuacion de historias con coherencia estilistica.
- Generacion de dialogos y descripciones dentro de generos de fantasia.
- Uso como modelo de chat conversacional (etiqueta conversational).
- Inferencia local mediante GGUF en llama.cpp y derivados.
- No se documentan capacidades de tool calling, agentes, vision, audio, matematicas avanzadas ni razonamiento multi-paso.

## Casos de uso

- Escritura asistida de novelas ligeras: el modelo esta ajustado especificamente con datos de fantasia y estilo anime, por lo que puede generar capitulos y dialogos coherentes con ese genero en ingles.
- Generacion de ficcion por entregas: con las cuantizaciones Q4_K_M o Q5_K_M (5,4-5,8 GB) se puede ejecutar en una GPU de consumo y mantener sesiones de escritura largas sin coste por token.
- Prototipado de videojuegos narrativos: integracion en motores de dialogo para generar respuestas de personajes con tono de fantasia, usando llama.cpp como backend local.
- Creacion de contenido para comunidades de fanfiction: generacion de escenas y variaciones estilisticas a partir de premisas, con la ventaja de que el modelo corre en local y no envia texto a servicios externos.
- Experimentacion academica con cuantizaciones: la amplia matriz de variantes (de IQ1_S a Q6_K) permite estudiar el impacto de la cuantizacion en la calidad narrativa de un modelo de 7,5B.
- Despliegue en entornos con recursos limitados: las variantes IQ2/IQ3 (3,6-4,8 GB) permiten ejecutar el modelo en GPUs con 6-8 GB de VRAM o en CPU, a costa de calidad.
- Generacion de material de rol de mesa: descripciones de escenarios y PNJ con estetica de fantasia, ejecutandose en un portatil con GPU integrada mediante las cuantizaciones mas pequenas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 4 y 7 GB segun cuantizacion (IQ2_XXS ~3,6 GB, Q4_K_M ~5,4 GB, Q6_K ~6,3 GB), mas overhead de contexto y cache KV.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para las variantes mayores; A100/H100 no son necesarias para un modelo de 7,5B.
- Cabe en GPU de consumo: si, en practicamente todas las tarjetas con 6 GB o mas de VRAM para cuantizaciones IQ3/IQ4; las variantes IQ1/IQ2 pueden ejecutarse incluso en GPUs de 4-6 GB o en CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python y otros frontends compatibles con GGUF. No se indica soporte de vLLM o TGI para estos pesos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| Kitsune-Tales-E4B-EN (este) | 7,46B | no disponible | Escritura creativa, fantasia, anime | apache-2.0 | GGUF, safetensors |
| whoashish115/Kitsune-Tales-E4B-EN (base) | 7,46B | no disponible | Escritura creativa, fantasia, anime | apache-2.0 | safetensors |
| mradermacher/Kitsune-Tales-E4B-EN-GGUF (cuantizaciones estaticas) | 7,46B | no disponible | Mismo modelo, cuantizacion sin imatrix | apache-2.0 | GGUF |

No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado en ingles: no se declara soporte de castellano ni de otros idiomas, por lo que su uso en espanol producira resultados de calidad inferior.
- Riesgo de alucinacion: al ser un modelo de generacion creativa, no esta orientado a tareas factuales y puede inventar datos sin advertirlo.
- Sesgos: no se documentan evaluaciones de sesgo; un dataset sintetico de fantasia puede reproducir estereotipos de genero y culturales propios del genero.
- Contexto: se desconoce la longitud de contexto soportada, lo que limita la planificacion de casos de uso con documentos largos.
- Calidad en cuantizaciones bajas: las variantes IQ1/IQ2 y Q2_K degradan notablemente la calidad; el propio autor las etiqueta como "for the desperate" o "very low quality".
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar la licencia del modelo base original y de los datos sinteticos de entrenamiento, no detallada en la informacion disponible.
- Sin garantias de produccion: no hay benchmarks publicados que respalden el rendimiento del modelo en tareas medibles.

## Enlaces

- Repositorio Hugging Face de esta cuantizacion: https://huggingface.co/mradermacher/Kitsune-Tales-E4B-EN-i1-GGUF
- Modelo base: https://huggingface.co/whoashish115/Kitsune-Tales-E4B-EN
- Dataset de ajuste fino: https://huggingface.co/datasets/whoashish115/Kitsune-Tales-EN-Fantasy-SFT
- Cuantizaciones estaticas del mismo modelo: https://huggingface.co/mradermacher/Kitsune-Tales-E4B-EN-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Kitsune-Tales-E4B-EN-i1-GGUF
- Preguntas frecuentes y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
