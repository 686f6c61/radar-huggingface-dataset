# mradermacher/Kolibri-1-BF16-i1-GGUF

## Resumen

Kolibri-1-BF16-i1-GGUF es una colección de cuantizaciones GGUF generadas por mradermacher a partir del modelo base Aleph-Alpha/Bienenelfe-1-BF16, un modelo de lenguaje de arquitectura MoE (mixture of experts) con 78.103.074.560 parámetros totales (aproximadamente 78,1 mil millones). El trabajo de mradermacher no entrena el modelo, sino que produce versiones comprimidas con cuantización de tipo imatrix (i1), lo que permite ejecutar el modelo en hardware con recursos limitados usando llama.cpp y ecosistemas compatibles con GGUF.

El modelo base está etiquetado como orientado a razonamiento (reasoning) y conversación, con soporte declarado para alemán e inglés, y se distribuye bajo licencia Apache 2.0. La relevancia de esta ficha radica en que ofrece una vía práctica para desplegar un modelo de gran tamaño en entornos locales o de servidor con GPUs de consumo, mediante cuantizaciones que van desde 16 GB (IQ1_S) hasta 64,3 GB (Q6_K).

Es importante subrayar que esta publicación es un artefacto de cuantización, no el modelo original: los pesos en BF16 del modelo base no se incluyen aquí, y las capacidades reales (contexto, idiomas, entrenamiento) dependen del modelo Aleph-Alpha/Bienenelfe-1-BF16, del cual esta ficha solo puede reflejar los datos disponibles en la model card del cuantizador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), transformer; detalles de capas y expertos no disponibles |
| Parametros totales | 78.103.074.560 (~78,1 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K; ademas se incluye el fichero imatrix |
| Idiomas soportados | aleman (de), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base esta en BF16 |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Aleph-Alpha/Bienenelfe-1-BF16 mas alla de la etiqueta "moe" (mixture of experts) y "reasoning". No se especifican el numero de capas, el numero de expertos, el tamano de los expertos ni la dimension oculta. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o instruccion tuning. Estos datos corresponden al modelo original y no estan incluidos en la model card del cuantizador.

La innovacion tecnica de esta publicacion concreta es el uso de cuantizacion imatrix (i1), que emplea una matriz de importancia calculada a partir de datos de calibracion para asignar mas precision a los pesos mas relevantes. Segun la propia model card, las cuantizaciones i1 suelen superar en calidad a las cuantizaciones estaticas de tamano similar, y en la tabla de variantes se indica que IQ3_S "beats Q3_K*" y que IQ3_M es preferible a Q3_K_L. El repositorio incluye el fichero imatrix (1,0 GB) para que terceros puedan generar sus propias cuantizaciones.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun la etiqueta "conversational" de la model card.
- Razonamiento (reasoning), segun la etiqueta explicita del repositorio; no se detalla si existe un modo de pensamiento con etiquetas think.
- Soporte declarado de aleman e ingles.
- Arquitectura MoE, que en teoria permite activar solo una fraccion de los parametros por token, aunque el numero de parametros activos no esta disponible.
- No se documenta soporte de tool calling o function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso mas alla de la etiqueta "reasoning".
- No se documentan capacidades de vision, audio ni otras modalidades.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible") y con la libreria transformers.

## Casos de uso

- Despliegue local de un modelo de ~78 mil millones de parametros en estaciones de trabajo con GPU de consumo: las cuantizaciones Q4_K_M (47,6 GB) o IQ4_XS (41,9 GB) permiten ejecutar el modelo en configuraciones con 48 GB de VRAM o mediante offloading parcial a CPU con llama.cpp.
- Generacion de texto en aleman e ingles para documentacion tecnica: el soporte nativo de ambos idiomas y la licencia Apache 2.0 facilitan su uso en pipelines de redaccion asistida sin restricciones comerciales.
- Razonamiento asistido en entornos con requisitos de privacidad: al poder ejecutarse en local con llama.cpp, los datos no salen de la infraestructura del usuario, lo que encaja en sectores regulados.
- Prototipado e investigacion sobre modelos MoE: la disponibilidad de 23 variantes de cuantizacion permite estudiar el impacto de la compresion en la calidad de las respuestas con un mismo modelo base.
- Servicio de chat conversacional de bajo coste en servidores con una sola GPU: las variantes IQ2_M (25,7 GB) o Q3_K_M (37,6 GB) reducen los requisitos de memoria a costa de cierta perdida de calidad, documentada en la propia tabla del autor.
- Evaluacion comparativa de tecnicas de cuantizacion: el fichero imatrix incluido permite reproducir y comparar cuantizaciones i1 frente a las estaticas del repositorio Kolibri-1-BF16-GGUF.
- Fine-tuning o destilacion sobre el modelo base: quien necesite los pesos completos puede partir del BF16 original de Aleph-Alpha y usar estas cuantizaciones solo para inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion (tamano del fichero GGUF): IQ1_S 16,0 GB; IQ1_M 17,8 GB; IQ2_XXS 20,7 GB; IQ2_XS 23,1 GB; IQ2_S 23,4 GB; IQ2_M 25,7 GB; Q2_K_S 26,8 GB; Q2_K 28,7 GB; IQ3_XXS 30,3 GB; IQ3_XS 32,2 GB; Q3_K_S 34,0 GB; IQ3_S 34,0 GB; IQ3_M 34,5 GB; Q3_K_M 37,6 GB; Q3_K_L 40,7 GB; IQ4_XS 41,9 GB; Q4_0 44,5 GB; Q4_K_S 44,7 GB; Q4_K_M 47,6 GB; Q4_1 49,2 GB; Q5_K_S 54,0 GB; Q5_K_M 55,7 GB; Q6_K 64,3 GB.
- A estas cifras hay que sumar la memoria para el contexto KV cache, que depende de la longitud de contexto configurada (no documentada).
- GPU recomendadas: para las cuantizaciones de mayor tamano (Q5_K_M, Q6_K) se requiere una GPU de 80 GB como A100 o H100, o bien varias GPUs. Las variantes Q4_K_M e IQ4_XS encajan en una RTX 4090 (24 GB) solo con offloading parcial a CPU, o en GPUs profesionales de 48 GB como A6000 o L40S.
- En GPU de consumo: ninguna variante cabe integra en 24 GB; IQ1_S (16 GB) e IQ1_M (17,8 GB) caben en una RTX 4090, pero el autor las describe como "for the desperate" y "mostly desperate", respectivamente, lo que anticipa una calidad muy degradada.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF; el modelo base es compatible con transformers y con endpoints.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Kolibri-1-BF16-i1-GGUF (esta ficha) | ~78,1 mil millones | no disponible | Apache 2.0 | GGUF (i1) | Cuantizaciones imatrix de un MoE; 23 variantes |
| Kolibri-1-BF16-GGUF (mismo autor) | ~78,1 mil millones | no disponible | Apache 2.0 | GGUF (estaticas) | Mismo modelo base, cuantizaciones sin imatrix |
| Aleph-Alpha/Bienenelfe-1-BF16 (modelo base) | ~78,1 mil millones | no disponible | Apache 2.0 | BF16 (safetensors) | Pesos completos; requiere mucho mas hardware |

No se dispone de datos de benchmarks ni de otros modelos comparables de la misma categoria en la informacion proporcionada, por lo que no es posible establecer una comparativa de rendimiento con alternativas.

## Limitaciones y advertencias

- Las cuantizaciones de muy baja precision (IQ1_S, IQ1_M, Q2_K_S) degradan notablemente la calidad; el propio autor las etiqueta como "for the desperate", "mostly desperate" o "very low quality".
- La cuantizacion introduce perdida de informacion respecto al BF16 original; los resultados pueden diferir del modelo base, especialmente en tareas de razonamiento y codigo.
- No se documentan sesgos conocidos del modelo base en la informacion disponible.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay evaluaciones publicadas que lo cuantifiquen.
- Solo se declaran aleman e ingles; el rendimiento en castellano no esta garantizado.
- La longitud de contexto no esta documentada, lo que impide planificar despliegues con ventanas largas.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Aleph-Alpha/Bienenelfe-1-BF16 antes de un uso comercial, ya que esta publicacion es una derivada.
- El repositorio ocupa 825,8 GB en total; descargar todas las variantes no es practico y conviene seleccionar solo la cuantizacion necesaria.
- Al ser un artefacto de cuantizacion, no debe citarse como el modelo original en publicaciones o evaluaciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Kolibri-1-BF16-i1-GGUF
- Modelo base: https://huggingface.co/Aleph-Alpha/Bienenelfe-1-BF16
- Cuantizaciones estaticas del mismo modelo: https://huggingface.co/mradermacher/Kolibri-1-BF16-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Kolibri-1-BF16-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
