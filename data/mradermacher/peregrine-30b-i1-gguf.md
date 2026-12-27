# mradermacher/Peregrine-30B-i1-GGUF

## Resumen

Peregrine-30B-i1-GGUF es la publicacion de cuantizaciones GGUF con imatrix del modelo Negix/Peregrine-30B, realizada por el usuario mradermacher, especialista habitual en cuantizacion de modelos abiertos. Se trata de un modelo de 27.854.794.240 parametros (aproximadamente 27,9 mil millones) con licencia Apache 2.0, orientado a generacion conversacional, programacion y salida estructurada.

El modelo base esta etiquetado con los identificadores muse_glimmer, verified-rsi, lora-merged, coding, structured-output y cybersoc, lo que sugiere un entrenamiento con fusion de adaptadores LoRA y un enfoque en tareas de codigo y seguridad operativa. La model card indica que es un modelo de vision, con archivos mmproj disponibles en el repositorio estatico hermano.

Su relevancia practica radica en la disponibilidad de cuantizaciones con imatrix en un rango muy amplio de tamanos (desde 6,6 GB en IQ1_S hasta 23,0 GB en Q6_K), lo que permite ejecutar un modelo de casi 28 mil millones de parametros en hardware de consumo con llama.cpp y Ollama. El repositorio acumula 5597 descargas y fue creado y actualizado el 24 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta muse_glimmer; transformer segun la libreria transformers) |
| Parametros totales | 27.854.794.240 (aprox. 27,9 B) |
| Parametros activos | no disponible (no indicado como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | imatrix; IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio estatico hermano con safetensors/modelo original en Negix/Peregrine-30B) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base. La libreria declarada es transformers y la etiqueta principal es muse_glimmer, sin especificar si se trata de un transformer denso, un MoE o una arquitectura hibrida. Con 27.854.794.240 parametros y la etiqueta lora-merged, se infiere que el modelo fue obtenido fusionando adaptadores LoRA sobre un modelo preentrenado, aunque no se indica el modelo origen.

Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La etiqueta verified-rsi apunta a un proceso de entrenamiento o verificacion con reinforcement learning con self-improvement, pero la model card no aporta detalles. La cuantizacion usa imatrix (importance matrix) generada por el propio mradermacher, con la variante i1, que suele ofrecer mejor calidad que las cuantizaciones estaticas de tamano equivalente. El archivo imatrix.gguf de 0,1 GB permite crear cuantizaciones propias.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta conversational y la naturaleza chat del modelo base.
- Programacion y asistencia de codigo, segun la etiqueta coding.
- Salida estructurada (structured-output), util para JSON y formatos restringidos.
- Capacidades de vision: la model card indica explicitamente "This is a vision model", con archivos mmproj en el repositorio estatico mradermacher/Peregrine-30B-GGUF.
- Enfoque en Cybersoc (seguridad y operaciones de ciberseguridad) declarado por etiqueta.
- Idiomas: unico idioma declarado, ingles.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de programacion en local: con 27,9 B de parametros y cuantizacion Q4_K_M (17,0 GB), el modelo puede ejecutarse en una GPU de 24 GB como la RTX 4090 y ofrecer asistencia de codigo sin enviar datos a la nube.
- Generacion de JSON y salidas estructuradas: la etiqueta structured-output permite usarlo en pipelines que necesitan respuestas con esquema fijo, por ejemplo extraccion de entidades o construccion de llamadas a API.
- Triaje y analisis en ciberseguridad: las etiquetas cybersoc y coding lo orientan a tareas de revision de logs, analisis de alertas o generacion de scripts de remediacion, con ejecucion local para cumplir requisitos de confidencialidad.
- Analisis de imagenes en entornos privados: al ser un modelo de vision con archivos mmproj, puede procesar capturas de pantalla o diagramas en flujos de documentacion tecnica sin salida de datos.
- Despliegue en estaciones de trabajo con GPU de consumo: las cuantizaciones IQ3_S (12,6 GB) e IQ4_XS (15,3 GB) permiten ejecutar el modelo en GPUs de 16 GB o 12 GB con contexto reducido.
- Evaluacion comparativa de cuantizaciones: el archivo imatrix y la matriz completa de cuantizaciones permiten a un equipo medir la degradacion de calidad por nivel de compresion antes de elegir una variante para produccion.
- Chat conversacional en ingles: con la etiqueta conversational, sirve como base para un asistente de uso interno en ingles en despliegues offline con llama.cpp u Ollama.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion (solo pesos): IQ1_S 6,6 GB; Q2_K 10,8 GB; IQ3_M 12,9 GB; IQ4_XS 15,3 GB; Q4_K_M 17,0 GB; Q5_K_M 19,9 GB; Q6_K 23,0 GB. A estos valores hay que anadir la KV cache y los buffers de contexto, que el modelo no documenta porque la longitud de contexto es no disponible.
- GPU recomendadas: Q4_K_M y Q5_K_M encajan en una RTX 4090 (24 GB) o A100 40 GB; Q6_K requiere 24 GB o mas y margen para contexto; las cuantizaciones IQ3 e IQ2 permiten usar GPUs de 12-16 GB (RTX 4080, RTX 3080 Ti, RTX 4070 Ti).
- En consumer GPU: si, en RTX 4090 con Q4_K_M o Q5_K_M; en GPUs de 12 GB solo con cuantizaciones IQ2/IQ3 y contexto limitado; en GPUs de 8 GB solo IQ1_S/IQ1_M con calidad muy reducida.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, LM Studio y otros frontends compatibles con GGUF; la model card etiqueta el modelo como endpoints_compatible. Para vision hay que cargar el archivo mmproj del repositorio estatico.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato disponible | Notas |
|---|---|---|---|---|---|
| mradermacher/Peregrine-30B-i1-GGUF | 27,9 B | no disponible | Apache 2.0 | GGUF (imatrix) | Cuantizaciones dinamicas i1; vision via mmproj en repo estatico |
| mradermacher/Peregrine-30B-GGUF | 27,9 B | no disponible | Apache 2.0 | GGUF (estatico) | Mismo modelo base con cuantizaciones estaticas y archivos mmproj |
| Negix/Peregrine-30B | 27,9 B | no disponible | Apache 2.0 | safetensors / transformers | Modelo base sin cuantizar; pesos de referencia |
| Alternativas de tamano similar (p. ej. familias de 27-32 B) | no disponible | no disponible | no disponible | no disponible | No hay datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Idioma: solo se declara ingles; el rendimiento en castellano u otros idiomas no esta garantizado ni documentado.
- Longitud de contexto desconocida: no es posible planificar casos de uso con ventanas largas sin probar el modelo.
- Arquitectura no documentada: la etiqueta muse_glimmer y la ausencia de detalles impiden anticipar comportamiento en inferencia (p. ej. si soporta atencion lineal o decodificacion especulativa).
- Cuantizaciones de baja precision: las variantes IQ1 y IQ2 (6,6-9,9 GB) tienen calidad degradada segun la propia model card ("for the desperate", "very low quality" en Q2_K_S), por lo que no son recomendables para produccion.
- Vision dependiente de archivos externos: los mmproj no estan en este repositorio sino en el estatico; un despliegue que solo descargue este repo perdera las capacidades de vision.
- Riesgo de alucinacion: no se documentan evaluaciones de fiabilidad ni de tasas de alucinacion.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales conocidas, pero conviene verificar las condiciones del modelo base Negix/Peregrine-30B y de los datos de entrenamiento, no documentadas aqui.
- Etiquetas de seguridad: aunque se menciona cybersoc, no se especifican filtros de seguridad ni politicas de uso aceptable; en aplicaciones de ciberseguridad conviene validar las salidas.
- Sesgos: no disponibles en la informacion proporcionada.

## Enlaces

- Modelo cuantizado (este repositorio): https://huggingface.co/mradermacher/Peregrine-30B-i1-GGUF
- Repositorio de cuantizaciones estaticas (incluye mmproj): https://huggingface.co/mradermacher/Peregrine-30B-GGUF
- Modelo base: https://huggingface.co/Negix/Peregrine-30B
- Pagina de resumen del autor para este modelo: https://hf.tst.eu/model#Peregrine-30B-i1-GGUF
- Solicitudes de cuantizacion y FAQ del autor: https://huggingface.co/mradermacher/model_requests
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- README de referencia de TheBloke para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Perfil del autor: https://huggingface.co/mradermacher
- Empresa del autor: https://www.nethype.de/
