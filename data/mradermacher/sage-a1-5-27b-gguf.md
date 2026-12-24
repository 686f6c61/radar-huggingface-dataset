# mradermacher/Sage-A1.5-27B-GGUF

## Resumen

Sage-A1.5-27B-GGUF es la version cuantizada en formato GGUF del modelo InternScience/Sage-A1.5-27B, un modelo de lenguaje multimodal (VLM) de 27.320.697.856 parametros desarrollado por InternScience y convertido a cuantizacion estatica por mradermacher. El modelo esta disenado para tareas agente, generacion de codigo, uso de herramientas (tool-use) y comprension de vision e imagen, con licencia Apache 2.0.

La relevancia de esta publicacion radica en que permite ejecutar un modelo de casi 27.300 millones de parametros en hardware local mediante llama.cpp y otros runners compatibles con GGUF, con cuantizaciones desde Q2_K (11,4 GB) hasta Q8_0 (29,2 GB), ademas de ficheros mmproj para el modulo multimodal. El modelo base soporta solo ingles segun los metadatos del repositorio.

Al tratarse de una conversion realizada el 24 de diciembre de 2026 y con cero descargas y cero likes en el momento de redactar esta ficha, no existen datos publicados sobre benchmarks ni sobre el proceso de entrenamiento del modelo base. Esta ficha se limita a documentar lo que consta en los metadatos y la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal VLM con soporte de vision, segun etiquetas) |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estaticas); variantes imatrix i1 en repositorio separado |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (mas mmproj Q8_0 y f16 para el modulo multimodal) |

Tabla de ficheros GGUF disponibles:

| Fichero | Tipo | Tamano (GB) | Notas |
|---|---|---|---|
| mmproj-Q8_0.gguf | mmproj Q8_0 | 0,7 | suplemento multimodal |
| mmproj-f16.gguf | mmproj f16 | 1,0 | suplemento multimodal |
| Q2_K | Q2_K | 11,4 | — |
| Q3_K_S | Q3_K_S | 12,4 | — |
| Q3_K_M | Q3_K_M | 13,8 | calidad inferior |
| Q3_K_L | Q3_K_L | 15,1 | — |
| Q4_K_S | Q4_K_S | 16,0 | rapida, recomendada |
| Q4_K_M | Q4_K_M | 17,1 | rapida, recomendada |
| Q5_K_S | Q5_K_S | 19,1 | — |
| Q5_K_M | Q5_K_M | 19,8 | — |
| Q6_K | Q6_K | 22,6 | muy buena calidad |
| Q8_0 | Q8_0 | 29,2 | rapida, mejor calidad |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base InternScience/Sage-A1.5-27B. Las etiquetas del repositorio (vlm, vision, agentic, code, tool-use) indican que se trata de un modelo de lenguaje multimodal con capacidad de procesamiento de imagen, orientado a tareas agenticas y de programacion, con soporte de uso de herramientas. El repositorio incluye ficheros mmproj (Q8_0 y f16) que confirman la existencia de un modulo de proyeccion multimodal separado del modelo de lenguaje.

No constan datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal. El proceso de cuantizacion es una conversion estatica (convert_type: hf, quantize_version: 2, output_tensor_quantised: 1) realizada por mradermacher a partir de los pesos originales; las variantes ponderadas con imatrix se publican en el repositorio mradermacher/Sage-A1.5-27B-i1-GGUF.

## Capacidades

- Generacion de texto conversacional en ingles.
- Comprension de imagen y vision (modelo VLM con modulo mmproj).
- Generacion de codigo (etiqueta "code").
- Soporte de tool calling y uso de herramientas (etiqueta "tool-use").
- Capacidades agenticas y razonamiento multi-paso (etiqueta "agentic").
- Compatible con APIs de tipo endpoints (etiqueta "endpoints_compatible").
- No se documentan capacidades de audio, modo thinking ni otros idiomas distintos del ingles.

## Casos de uso

- Asistentes de programacion en local: el modelo puede autocompletar y generar codigo en ingles con soporte de llamadas a herramientas, ejecutandose en estaciones de trabajo con GPU consumer mediante Q4_K_M (17,1 GB) o Q5_K_M (19,8 GB).
- Automatizacion agentica de tareas de desarrollo: gracias a las etiquetas agentic y tool-use, puede encadenar llamadas a funciones en flujos de integracion continua (por ejemplo, ejecutar comandos, consultar repositorios o abrir pull requests) desde un runner local con llama.cpp.
- Analisis de documentos con imagenes: con el fichero mmproj-f16 (1,0 GB) se pueden procesar capturas de pantalla, diagramas o fotografias junto con texto, util para revision de incidencias o extraccion de datos de interfaces.
- Prototipado de agentes en entornos sin conexion: la cuantizacion Q2_K (11,4 GB) o Q3_K_S (12,4 GB) permite desplegar el modelo en equipos con VRAM limitada para pruebas de concepto de flujos multi-paso.
- Atencion tecnica en ingles con acceso a herramientas: el soporte de tool calling posibilita conectar el modelo a bases de datos o APIs internas para responder consultas tecnicas con datos en tiempo real.
- Evaluacion comparativa de cuantizaciones: al ofrecer diez niveles de cuantizacion estatica, el repositorio sirve para medir el impacto de la compresion en tareas de codigo y vision antes de elegir un despliegue definitivo.
- Generacion de codigo en pipelines de CI/CD: integrado via llama.cpp o servidores compatibles con OpenAI, puede revisar diffs o generar pruebas unitarias en entornos donde no se permite enviar codigo a servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia del modelo de lenguaje: aproximadamente 11,4 GB (Q2_K) hasta 29,2 GB (Q8_0); a esto hay que sumar entre 0,7 y 1,0 GB si se activa el modulo multimodal mmproj.
- GPU recomendadas: H100 o A100 de 40/80 GB para Q8_0 o Q6_K con contexto largo; A6000/RTX 6000 Ada de 48 GB o RTX 4090 de 24 GB para Q4_K_M (17,1 GB) y Q5_K_M (19,8 GB).
- Cabe en GPU consumer: si, en tarjetas de 16 GB con Q2_K o Q3_K_S (11,4-12,4 GB), y en tarjetas de 24 GB (RTX 4090, RTX 3090) con Q4_K_M, Q5_K_M o Q6_K, siempre que el contexto elegido no consuma el margen restante.
- Opciones de despliegue: llama.cpp y sus derivados (Ollama, LM Studio, kobold.cpp) son los runners naturales para GGUF; los ficheros mmproj Q8_0/f16 son necesarios para habilitar la vision segun el flujo habitual de llama.cpp.
- Latencia y throughput: no disponibles; dependen de la cuantizacion, la GPU y la longitud de contexto.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones del modelo base que permitan una comparativa cuantitativa fiable con alternativas de la misma categoria.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Sage-A1.5-27B-GGUF (este) | 27.320.697.856 | no disponible | apache-2.0 | GGUF | conversion de InternScience/Sage-A1.5-27B |
| InternScience/Sage-A1.5-27B | 27.320.697.856 | no disponible | apache-2.0 | safetensors (presumible) | modelo base |
| Sage-A1.5-27B-i1-GGUF | 27.320.697.856 | no disponible | apache-2.0 | GGUF imatrix | variante ponderada del mismo autor |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no se documenta analisis de sesgos del modelo base.
- Riesgo de alucinacion: no se han publicado evaluaciones de fiabilidad ni tasas de alucinacion; en tareas agenticas y de tool calling conviene validar las llamadas a herramientas antes de ejecutarlas.
- idioma: los metadatos declaran unicamente ingles (en); el rendimiento en castellano u otros idiomas no esta garantizado.
- Contexto: la longitud de contexto no esta disponible, por lo que no se puede asumir una ventana larga sin verificarlo en la model card del modelo base.
- Licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion, con las obligaciones habituales de atribucion y aviso de licencia; el modelo base es de InternScience y la cuantizacion de mradermacher.
- Cuantizaciones muy bajas: Q2_K y Q3_K_M reducen la calidad de forma apreciable segun las notas del propio repositorio (Q3_K_M marcada como "lower quality"); las variantes imatrix del repositorio i1 suelen comportarse mejor a igual tamano.
- Modelo recien publicado: registro creado el 24 de diciembre de 2026 con cero descargas y cero likes; no hay validacion comunitaria ni informes de uso.
- Vision en GGUF: para usar imagen es obligatorio descargar el fichero mmproj correspondiente; algunos runners no soportan el modulo multimodal y fallaran al procesar imagenes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Sage-A1.5-27B-GGUF
- Modelo base: https://huggingface.co/InternScience/Sage-A1.5-27B
- Variante imatrix: https://huggingface.co/mradermacher/Sage-A1.5-27B-i1-GGUF
- Descarga de mmproj Q8_0: https://huggingface.co/mradermacher/Sage-A1.5-27B-GGUF/resolve/main/Sage-A1.5-27B.mmproj-Q8_0.gguf
- Descarga de mmproj f16: https://huggingface.co/mradermacher/Sage-A1.5-27B-GGUF/resolve/main/Sage-A1.5-27B.mmproj-f16.gguf
- Pagina de resumen del cuantizador: https://hf.tst.eu/model#Sage-A1.5-27B-GGUF
- Guia de uso de ficheros GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de tipos de cuantizacion: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
