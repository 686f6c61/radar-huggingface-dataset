# mradermacher/OAra-Instinct-2-9B-GGUF

## Resumen

OAra-Instinct-2-9B-GGUF es la distribucion en formato GGUF del modelo OAra-Instinct-2-9B, publicada por el usuario mradermacher a partir del checkpoint original de OAraLabs. El modelo base cuenta con 8.953.803.264 parametros (aproximadamente 9B) y esta orientado, segun las etiquetas del repositorio, a casos de uso de "system-1", tool calling y enrutamiento de agentes. La licencia es Apache 2.0 y el unico idioma declarado es ingles.

Esta ficha se centra en la version cuantizada, que es la que se distribuye en este repositorio. Al tratarse de cuantizaciones estaticas generadas con las herramientas habituales de llama.cpp, el objetivo practico es permitir la inferencia local en hardware de consumo: el rango de tamanos va de 4,0 GB (Q2_K) a 18,0 GB (f16), pasando por 5,5-5,8 GB en los cuantos Q4 recomendados por el autor.

La relevancia actual reside en que los modelos de ~9B con capacidad de tool calling y enrutamiento de agentes son candidatos habituales para despliegues en local o en entornos con GPU limitada, donde no es viable servir un modelo de decenas de miles de millones de parametros. La model card disponible no documenta arquitectura, datos de entrenamiento, contexto ni resultados de benchmarks, de modo que esos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer segun la libreria transformers; detalles no publicados en la informacion disponible) |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF estaticos: Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 (no hay quants ponderados/imatrix en este repo) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base OAraLabs/OAra-Instinct-2-9B, segun el tipo de conversion "hf") |

## Arquitectura y entrenamiento

La informacion disponible no documenta la arquitectura interna del modelo base. Los metadatos del Hub indican la libreria transformers y la model card declara conversion desde el checkpoint de Hugging Face con "convert_type: hf", lo que es coherente con un transformer de ~9B, pero no se especifica el numero de capas, dimensiones, mecanismo de atencion, vocabulario ni si hay componentes adicionales (por ejemplo, decodificacion especulativa o atencion lineal).

Tampoco se publican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO o cualquier otro tipo de alineamiento. Las etiquetas del repositorio apuntan a un modelo especializado en "system-1", tool calling y enrutamiento de agentes, lo que sugiere un ajuste orientado a la seleccion rapida de herramientas y a la respuesta de baja latencia en pipelines de agentes, pero no se aportan detalles tecnicos del procedimiento. Los cuantos de este repositorio son cuantizaciones estaticas generadas por mradermacher sin ponderacion ni imatrix, en formato GGUF de llama.cpp.

## Capacidades

- Generacion de texto conversacional en ingles, con specializacion declarada en tool calling y enrutamiento de agentes (tags: tool-calling, agent-routing).
- Orientacion a "system-1": respuestas rapidas y decididas, adecuadas para routing de herramientas y clasificacion de intenciones dentro de un pipeline de agentes.
- Soporte de tool calling / function calling como capacidad principal anunciada, segun las etiquetas del repositorio.
- Integracion en pipelines multi-paso de agentes en la medida en que el modelo base soporte esos protocolos; no hay documentacion adicional en la informacion disponible.
- Uso multilingue limitado al ingles: los metadatos solo declaran "en".
- Uso como modelo conversacional (tag "conversational") y compatible con endpoints (tag "endpoints_compatible").
- No se documentan capacidades de vision, audio, razonamiento explicito ni modo de pensamiento con etiquetas think en la informacion disponible.

## Casos de uso

- Enrutamiento de herramientas en orquestadores de agentes: dado un mensaje del usuario, el modelo decide que herramienta o API invocar. Su especializacion declarada en agent-routing y tool-calling lo hace apropiado para esta tarea, y la cuantizacion Q4_K_M (~5,8 GB) permite servirlo en una GPU de consumo.
- Asistentes locales de desarrollo: integracion en entornos tipo IDE o scripts de automatizacion que necesitan decidir entre ejecutar una herramienta (busqueda, lectura de ficheros, llamada a API) y responder directamente, con la ventaja de no depender de servicios en la nube.
- Clasificacion de intenciones y despacho en sistemas de soporte: el modelo actua como primera capa que separa consultas triviales de aquellas que requieren un modelo mayor o una herramienta externa. El formato GGUF permite ejecutarlo en CPU o en GPU modesta junto al modelo grande.
- Prototipado de flujos agenteicoss en portatiles: gracias a las variantes Q3_K_S (4,4 GB) y Q2_K (4,0 GB), se puede probar un bucle de agente completo en equipos sin GPU dedicada usando llama.cpp u Ollama.
- Inferencia de baja latencia en el borde: la combinacion de 9B parametros y cuantizacion Q4/Q5 reduce el coste por token en comparacion con modelos mayores, util para tareas de routing que se ejecutan muchas veces por sesion.
- Evaluacion comparativa de cuantizaciones: este repositorio ofrece doce variantes del mismo modelo (desde Q2_K hasta f16), lo que permite medir el impacto de la cuantizacion en la calidad del tool calling y en el throughput antes de fijar una configuracion de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio GGUF no incluye tablas de MMLU, HumanEval, GSM8K ni de evaluaciones especificas de tool calling o agent routing, y el repositorio base de OAraLabs no ha sido consultado en esta busqueda.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar KV cache ni overhead de runtime): ~4,0 GB en Q2_K; ~4,4-5,1 GB en Q3_K_S/M/L; ~5,4 GB en IQ4_XS; ~5,5-5,8 GB en Q4_K_S/Q4_K_M; ~6,4-6,6 GB en Q5_K_S/Q5_K_M; ~7,5 GB en Q6_K; ~9,6 GB en Q8_0; ~18,0 GB en f16.
- GPU de consumo: cabe comodamente en tarjetas de 8 GB (RTX 3060 Ti, RTX 4060, RTX 3070) con cuantos Q4 y Q5; en tarjetas de 12 GB (RTX 3060 12GB, RTX 4070) se puede usar Q8_0 con margen; las tarjetas de 16-24 GB (RTX 4070 Ti Super, RTX 4080, RTX 4090) admiten f16 o Q8_0 con contexto largo.
- GPU de centro de datos: A100 (40/80 GB), H100 y L40S sobran para este tamanot; el modelo es pequeno para estas tarjetas y su uso tipico seria como componente auxiliar de routing junto a modelos mayores.
- CPU y Apple Silicon: los cuantos Q4 (~5,8 GB) son viables en CPU con llama.cpp y en Mac con memoria unificada de 16 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y cualquier runtime compatible con GGUF (koboldcpp, text-generation-webui). vLLM y TGI requieren formato safetensors/Hugging Face del modelo base, no GGUF, salvo adaptadores especificos. La model card enlaza a los README de TheBloke para instrucciones de uso y a una pagina de mradermacher (hf.tst.eu) con el listado de descargas.
- Latencia y throughput: no disponibles en la informacion proporcionada. A modo orientativo, el autor marca Q4_K_S y Q4_K_M como "fast, recommended" y describe Q6_K como "very good quality" y f16 como "overkill".

## Comparativa con modelos similares

No se ha proporcionado informacion sobre modelos comparables en esta busqueda, por lo que no es posible construir una comparativa con datos verificados de parametros, contexto, rendimiento y licencia. Los propios cuantos de este repositorio pueden compararse entre si:

| Variante | Tipo | Tamano | Nota del autor |
|---|---|---|---|
| OAra-Instinct-2-9B.Q2_K.gguf | Q2_K | 4,0 GB | sin nota |
| OAra-Instinct-2-9B.Q3_K_S.gguf | Q3_K_S | 4,4 GB | sin nota |
| OAra-Instinct-2-9B.Q3_K_M.gguf | Q3_K_M | 4,8 GB | lower quality |
| OAra-Instinct-2-9B.Q3_K_L.gguf | Q3_K_L | 5,1 GB | sin nota |
| OAra-Instinct-2-9B.IQ4_XS.gguf | IQ4_XS | 5,4 GB | sin nota |
| OAra-Instinct-2-9B.Q4_K_S.gguf | Q4_K_S | 5,5 GB | fast, recommended |
| OAra-Instinct-2-9B.Q4_K_M.gguf | Q4_K_M | 5,8 GB | fast, recommended |
| OAra-Instinct-2-9B.Q5_K_S.gguf | Q5_K_S | 6,4 GB | sin nota |
| OAra-Instinct-2-9B.Q5_K_M.gguf | Q5_K_M | 6,6 GB | sin nota |
| OAra-Instinct-2-9B.Q6_K.gguf | Q6_K | 7,5 GB | very good quality |
| OAra-Instinct-2-9B.Q8_0.gguf | Q8_0 | 9,6 GB | fast, best quality |
| OAra-Instinct-2-9B.f16.gguf | f16 | 18,0 GB | 16 bpw, overkill |

## Limitaciones y advertencias

- Unico idioma declarado: ingles ("en"). El rendimiento en castellano no esta garantizado ni documentado.
- No se dispone de informacion sobre sesgos, datos de entrenamiento ni evaluaciones de alucinacion. Al ser un modelo ajustado para tool calling, existe riesgo de invocar herramientas con argumentos incorrectos o de elegir la herramienta equivocada; se recomienda validar las llamadas en el orquestador.
- No se documenta la longitud de contexto: esto impide asumir ventanas largas en conversaciones multi-turno o en agentes con historial extenso.
- Los cuantos de muy baja precision (Q2_K, Q3_K_M) pueden degradar de forma apreciable la precision del formato de llamada a herramientas; el propio autor marca Q3_K_M como "lower quality".
- No hay quants ponderados ni imatrix publicados en este repositorio; el autor indica que podrian no llegar a publicarse y que se pueden solicitar en la seccion de discusion.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion, pero conviene revisar tambien los terminos del modelo base OAraLabs/OAra-Instinct-2-9B, ya que la informacion disponible no incluye su model card completa.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria temprana.
- El pipeline aparece como "no disponible" en los metadatos del Hub, por lo que no se puede verificar automaticamente la tarea declarada desde la interfaz de transformers.
- El tamano del repositorio es de 81,9 GB porque contiene las doce variantes; al descargar hay que seleccionar un unico fichero GGUF, no clonar el repositorio completo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/OAra-Instinct-2-9B-GGUF
- Modelo base: https://huggingface.co/OAraLabs/OAra-Instinct-2-9B
- Listado de descargas y vision general de mradermacher: https://hf.tst.eu/model#OAra-Instinct-2-9B-GGUF
- Guia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de comparacion de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafica de cuantizaciones (referencia del autor): https://www.nethype.de/huggingface_embed/quantpplgraph.png
