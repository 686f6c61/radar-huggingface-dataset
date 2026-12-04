# argonautlabsai/Ergo-2bit-Argodrive

## Resumen

Ergo-2bit-Argodrive es una re-cuantización de 2 bits del modelo Amazon Ergo, desarrollada por el colectivo independiente argonautlabsai. No se trata de un lanzamiento oficial de Amazon: parte de la versión MXFP4 de 4 bits publicada como Amazon-FMR/Ergo y reduce la precisión de los expertos enrutados menos utilizados a unos 2 bits mediante una matriz de importancia, manteniendo intactos los expertos más usados y todos los componentes no enrutados (atención, expertos compartidos, routers, normas, embedding y cabeza de salida). El resultado ocupa 390,9 GiB frente a los 583 GiB de la versión original, lo que permite leer menos bytes por token y acelerar la inferencia en configuraciones con expertos almacenados en disco.

El modelo es una arquitectura de mezcla de expertos (MoE) con un total de 16.128 expertos enrutados, de los cuales 3.226 conservan el formato MXFP4 original y 12.902 se re-cuantizan con los tipos IQ2_XXS (matriz up) y Q2_K (matriz down). Se distribuye con un formato de pesos propietario denominado Argodrive, que no es GGUF porque permite que las dos matrices de un mismo experto tengan tipos de cuantización distintos, algo que GGUF no puede expresar al imponer un único tipo por tensor.

La relevancia de esta variante reside en su equilibrio entre tamaño y fidelidad: según las mediciones del autor, la perplejidad en prosa inglesa aumenta un 5,7 % respecto a la versión MXFP4, la divergencia KL en las posiciones que el modelo escribe es de 0,158 y coincide en el token más probable en el 89,4 % de los casos. Es una opción pensada para despliegues con GPUs de gama profesional y almacenamiento rápido, donde el cuello de botella es el ancho de banda de lectura de expertos desde disco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, derivada de Amazon-FMR/Ergo |
| Parametros totales | no disponible |
| Parametros activos | no disponible (16.128 expertos enrutados en el modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (expertos conservados y componentes no enrutados), IQ2_XXS (matriz up de expertos re-cuantizados), Q2_K (matriz down de expertos re-cuantizados) |
| Idiomas soportados | en (ingles) |
| Licencia | amazon-ergo-open-weight-license (otra, definida por Amazon) |
| Formato de pesos | Argodrive (layout propio, no GGUF) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo Amazon Ergo, una mezcla de expertos con 16.128 expertos enrutados, expertos compartidos, routers, capas de atención y normas. Esta variante no reentrena el modelo: es una re-cuantización derivada que modifica únicamente la precisión de los expertos enrutados. Los componentes no enrutados (atención, expertos compartidos, routers, normas, embedding y cabeza) conservan exactamente los bytes de la versión MXFP4 original.

El proceso de construcción se basó en una matriz de importancia calculada ejecutando la versión original sobre 80.758 tokens de prompts de calibración en el formato de chat de Ergo (razonamiento activado y desactivado; revisión de código, transcripciones de agentes con llamadas a herramientas, tareas de prosa, traducción, matemáticas y ciencia, contexto largo; varios idiomas), construidos a partir del dataset imatrix del proyecto ds4. Para cada experto enrutado se sumaron los cuadrados de las columnas de entrada de su matriz up y de su matriz down, esta última ponderada por el cuadrado del cociente entre el peso de ruta y la RMS de la salida del experto. Se alcanzaron 16.126 de los 16.128 expertos. El 20 % de expertos más usados concentra el 52 % de todos los usos, y ese 20 % se mantuvo en MXFP4; el resto se re-cuantizó a 2 bits. No se menciona en la información disponible ningún proceso de RLHF, DPO ni ajuste fino adicional.

## Capacidades

- Generación de texto conversacional y de prosa en inglés.
- Razonamiento explícito: la model card menciona prompts con razonamiento activado y desactivado, y respuestas con razonamiento previo a la generación final.
- Revisión de código y tareas de programación, evaluadas en los conjuntos de calibración y en las comparaciones cualitativas.
- Uso de herramientas y transcripciones de agentes con llamadas a herramientas (tool calling) en los datos de calibración.
- Traducción entre idiomas, según los prompts de calibración multilingües.
- Matemáticas y preguntas de ciencia.
- Manejo de contexto largo, presente en los conjuntos de evaluación.
- Decodificación especulativa mediante el drafter Amazon-FMR/Ergo-dspark, que incrementa el throughput según las mediciones del autor.

## Casos de uso

- Revisión de código automatizada: el modelo se ha calibrado con transcripciones de revisión de código y puede integrarse en pipelines de integración continua para señalar problemas en diffs, siempre que se despliegue con el motor Argodrive y almacenamiento rápido para los expertos.
- Agentes con llamadas a herramientas: los datos de calibración incluyen transcripciones de agentes con tool calls, por lo que el modelo es adecuado para orquestar flujos multi-paso donde el router activa expertos especializados bajo demanda.
- Generación de prosa y documentación técnica: la perplejidad en prosa inglesa medida (5,183) y la fidelidad al token más probable (89,4 %) lo hacen viable para redacción asistida donde se tolera una ligera degradación respecto al original.
- Traducción asistida: los prompts de calibración incluyen tareas de traducción y las comparaciones cualitativas del autor reportan respuestas correctas y cercanas a la versión original.
- Razonamiento matemático y científico de soporte: útil en asistentes de estudio o análisis donde el coste de un error es moderado y se aprovecha el modo de razonamiento.
- Despliegue en clústeres con GPUs profesionales y almacenamiento NVMe: con dos RTX PRO 6000 Blackwell Max-Q (96 GB cada una) y un array de almacenamiento de 22-26 GiB/s, el autor mide 7,9 tok/s sin drafter y 11,3 tok/s con drafter, lo que encaja en entornos de inferencia por lotes o internos.
- Experimentación e investigación sobre cuantización extrema: el layout Argodrive y el informe de calidad frente a la versión MXFP4 lo convierten en una referencia para estudiar el impacto de la cuantización selectiva por experto.

## Benchmarks y rendimiento

Calidad frente a la versión MXFP4 original, medida por el autor sobre prompts no vistos por la calibración:

| Variante | Tamano | Perplejidad prosa | KL (posiciones que escribe) | Mismo token mas probable |
|---|---|---|---|---|
| Amazon-FMR/Ergo (MXFP4) | 583,0 GiB | 4,904 | 0 | 100 % |
| Cambio mínimo (un experto raro en 2 bits) | 583,0 GiB | 4,903 | 0,028 | 97,0 % |
| Todos los expertos enrutados en 2 bits | 342,8 GiB | 5,354 (+9,2 %) | 0,232 | 87,8 % |
| 10 % más usado como publicado | 366,8 GiB | 5,276 (+7,6 %) | 0,173 | 89,1 % |
| **20 % más usado como publicado (este repo)** | **390,9 GiB** | **5,183 (+5,7 %)** | **0,158** | **89,4 %** |
| 30 % más usado como publicado | 414,9 GiB | 5,145 (+4,9 %) | 0,139 | 90,7 % |

Sobre todas las posiciones, la KL de esta variante es 0,187 y coincide en el token más probable el 88,7 % de las veces.

Prueba de continuación alojada del proyecto ds4 (112 prompts, 2.591 tokens de respuesta):

| Variante | Tamano | Perplejidad de respuesta (modelo alojado: 1,040) | Mismo primer token de respuesta |
|---|---|---|---|
| Amazon-FMR/Ergo (MXFP4), motor del autor | 583,0 GiB | 1,058 | 98,7 % |
| **Este repositorio**, motor del autor | **390,9 GiB** | **1,140** | **96,7 %** |
| GGUF 2-bit del proyecto ds4, su motor (publicado) | 343 GiB | 1,292 | 93,7 % |

Rendimiento medido en dos NVIDIA RTX PRO 6000 Blackwell Max-Q (96 GB cada una), expertos leídos de un array de almacenamiento a 22-26 GiB/s, prompt de chat de 65 tokens y 47 tokens generados en arranque en frío:

| Variante | GiB leídos por token generado | Generación | Con drafter (Ergo-dspark) |
|---|---|---|---|
| Amazon-FMR/Ergo (MXFP4) | 3,30 | 5,2 tok/s | 5,8 tok/s |
| Este repositorio | 1,54 | 7,9 tok/s | 11,3 tok/s |
| Todos los expertos enrutados en 2 bits | 0,71 | 11,7 tok/s | 15,2 tok/s |

## Requisitos de hardware

- VRAM estimada: el modelo completo ocupa 390,9 GiB en el formato Argodrive; no cabe en una sola GPU de consumo. El autor lo ejecuta en dos NVIDIA RTX PRO 6000 Blackwell Max-Q de 96 GB cada una, con los expertos leídos desde almacenamiento.
- GPUs recomendadas: NVIDIA RTX PRO 6000 Blackwell Max-Q (96 GB) en configuraciones multi-tarjeta; el motor Argodrive es CUDA y requiere una o más tarjetas NVIDIA. No se especifican A100 ni H100 en la información disponible, aunque por capacidad de memoria serían candidatas.
- Cabe en GPU de consumo: no. El tamaño de 390,9 GiB excede la VRAM de cualquier GPU de consumo actual.
- Almacenamiento: crítico. El autor mide el rendimiento con un array de almacenamiento de 22-26 GiB/s; con almacenamiento más lento la ganancia de velocidad se reduce porque el rendimiento depende principalmente de la lectura de expertos.
- Opciones de despliegue: exclusivamente el motor Argodrive para Ergo (`ds4-ergo-cuda MODEL_DIR --ids ... --tp --tp-dense own`). No es compatible con llama.cpp, Ollama, vLLM ni TGI, ya que el layout no es GGUF.
- Latencia y throughput: 7,9 tok/s sin drafter y 11,3 tok/s con drafter en la configuración descrita; 1,54 GiB leídos por token generado.

## Comparativa con modelos similares

| Modelo | Tamano | Formato | Perplejidad prosa | Mismo token mas probable | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Amazon-FMR/Ergo (MXFP4) | 583,0 GiB | MXFP4 | 4,904 | 100 % | amazon-ergo-open-weight-license | Hugging Face (Amazon) |
| Este repositorio (20 % MXFP4) | 390,9 GiB | Argodrive | 5,183 (+5,7 %) | 89,4 % | amazon-ergo-open-weight-license | Hugging Face (argonautlabsai) |
| GGUF 2-bit del proyecto ds4 | 343 GiB | GGUF (IQ2_XXS / Q2_K) | no disponible | 93,7 % (primer token de respuesta) | no disponible | Publicado por el proyecto ds4 |
| Todos los expertos en 2 bits (referencia del autor) | 342,8 GiB | Argodrive | 5,354 (+9,2 %) | 87,8 % | amazon-ergo-open-weight-license | No publicado como repo |

## Limitaciones y advertencias

- No es un lanzamiento de Amazon: es una re-cuantización derivada de un tercero, y todos los créditos del modelo base corresponden a Amazon.
- Las salidas difieren de forma medible de la versión MXFP4: perplejidad un 5,7 % superior en prosa, KL de 0,158 en las posiciones que escribe y coincidencia del token más probable del 89,4 %.
- El autor reporta al menos un caso de una palabra suelta en otro alfabeto aparecida en el razonamiento previo a un relato corto, lo que indica riesgo de artefactos en la generación.
- Solo soporta inglés según la model card; los prompts de calibración incluían varios idiomas, pero el idioma declarado es únicamente `en`.
- El formato Argodrive no es GGUF y solo se ejecuta con el motor propietario del autor, lo que limita la portabilidad y las herramientas disponibles.
- El rendimiento depende críticamente del almacenamiento: con discos más lentos que 22-26 GiB/s la ventaja de velocidad frente a la versión MXFP4 se reduce.
- La licencia amazon-ergo-open-weight-license es de tipo "other"; es imprescindible revisar LICENSE.md antes de cualquier uso comercial.
- No se dispone de datos sobre sesgos, contexto máximo ni parámetros totales/activos en la información proporcionada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño reportado de 0,0 GB, lo que puede indicar que los pesos aún no están completamente subidos o que la métrica no refleja el contenido real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/argonautlabsai/Ergo-2bit-Argodrive
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo
- Drafter: https://huggingface.co/Amazon-FMR/Ergo-dspark
- Repositorio del motor y especificación del layout: https://github.com/argonautlabsai/argodrive-ds4-kimi-k3.1 (ver `tools/ergo/README.md`, sección "The 2-bit variant")
- Licencia: LICENSE.md en el repositorio de Hugging Face
