# mradermacher/Sumeru-GGUF

## Resumen

Sumeru-GGUF es la coleccion de cuantizaciones en formato GGUF del modelo base AI4SGI/Sumeru, publicada por el usuario mradermacher. El modelo original esta orientado a razonamiento cientifico, razonamiento matematico y programacion cientifica, segun las etiquetas de la model card, y cuenta con 4.326.350.848 parametros en pesos completos (aproximadamente 4,3 mil millones). La arquitectura declarada en las etiquetas es qwen3_5, lo que sugiere una familia derivada de Qwen, aunque la ficha no detalla la arquitectura interna.

La relevancia de esta publicacion es practica: ofrece versiones cuantizadas (desde Q2_K de 2,1 GB hasta f16 de 8,8 GB) que permiten ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles. Incluye ademas ficheros mmproj (multi-modal supplement), lo que indica soporte de entrada multimodal en el modelo base. La licencia es Apache 2.0 y el idioma declarado es unicamente ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (segun etiquetas de la model card; detalle interno no disponible) |
| Parametros totales | 4.326.350.848 (aproximadamente 4,3 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; ademas mmproj-Q8_0 y mmproj-f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base AI4SGI/Sumeru se distribuye en formato transformers |

## Arquitectura y entrenamiento

La model card de esta publicacion no describe la arquitectura interna ni el proceso de entrenamiento; unicamente etiqueta el modelo como qwen3_5 y lo asocia a las areas de razonamiento cientifico, razonamiento matematico y programacion cientifica. El identificador arxiv:2612.22238 aparece en las etiquetas, lo que apunta a un articulo tecnico asociado al modelo base, aunque su contenido no esta disponible en la informacion proporcionada.

Esta publicacion concreta es una conversion de cuantizacion: mradermacher genera cuantizaciones estaticas del modelo AI4SGI/Sumeru con convert_type hf y quantize_version 2. Existe tambien una variante con cuantizaciones ponderadas/imatrix en mradermacher/Sumeru-i1-GGUF. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF o DPO, ni innovaciones tecnicas especificas.

## Capacidades

- Generacion de texto conversacional (la etiqueta conversational esta presente en los metadatos del Hub).
- Razonamiento cientifico, segun las etiquetas scientific-reasoning.
- Razonamiento matematico, segun la etiqueta mathematical-reasoning.
- Programacion cientifica, segun la etiqueta scientific-coding.
- Soporte multimodal: la presencia de ficheros mmproj-Q8_0 y mmproj-f16 indica capacidad de procesar entradas multimodales (tipicamente vision) en el modelo base.
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo language.
- Modo de razonamiento extendido (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de resolucion de problemas matematicos en local: con cuantizaciones Q4_K_M (2,9 GB) el modelo cabe en GPUs de consumo y permite resolver ejercicios y demostraciones paso a paso sin enviar datos a la nube, aprovechando su especializacion en razonamiento matematico.
- Apoyo a programacion cientifica en notebooks: el modelo puede generar y explicar fragmentos de codigo para analisis numerico o simulaciones, integrándose en entornos locales de investigacion donde la privacidad de los datos experimentales es critica.
- Tutor de conceptos cientificos en ingles: para estudiantes e investigadores que necesitan explicaciones tecnicas en ingles, el modelo puede desplegarse con Ollama o llama.cpp en un portatil con 8-16 GB de VRAM usando Q5_K_M o Q6_K.
- Procesamiento de documentos cientificos con imagenes: gracias a los ficheros mmproj, el modelo puede recibir figuras o graficos junto con texto, util para extraer y razonar sobre informacion de articulos o informes tecnicos.
- Prototipado rapido de pipelines de IA en CPU: las cuantizaciones Q2_K (2,1 GB) y Q3_K_S (2,2 GB) permiten ejecutar el modelo en equipos sin GPU para pruebas de concepto y evaluacion de calidad antes de escalar a hardware mayor.
- Integracion en aplicaciones conversacionales compatibles con endpoints: la etiqueta endpoints_compatible facilita servirlo detras de una API compatible con OpenAI mediante servidores GGUF, para chatbots tecnicos internos de un equipo de I+D.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 12 niveles de cuantizacion del mismo modelo, lo que permite medir el compromiso calidad/tamano en un caso real de razonamiento cientifico antes de fijar una configuracion de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun tamano de fichero GGUF, con margen para contexto y overhead):
  - Q2_K (2,1 GB): aproximadamente 3 GB de VRAM o RAM.
  - Q4_K_M (2,9 GB): aproximadamente 4 GB.
  - Q6_K (3,7 GB): aproximadamente 5 GB.
  - Q8_0 (4,7 GB): aproximadamente 6 GB.
  - f16 (8,8 GB): aproximadamente 10 GB.
  - Los ficheros mmproj anaden 0,5-0,8 GB si se usa la entrada multimodal.
- GPU recomendadas: cualquier GPU consumer con 6-8 GB o mas (RTX 3060, RTX 4060, RTX 4070, RTX 4090) puede ejecutar las cuantizaciones Q4_K_M a Q8_0 con comodidad; para f16 se recomienda una GPU de 12 GB o superior (RTX 3060 12 GB, RTX 4070 Ti, RTX 4090). En entornos de servidor, A100 o H100 son sobredimensionadas para un modelo de 4,3 mil millones de parametros, aunque permiten alto throughput con batching.
- Cabe en GPU consumer: si, en practicamente todas las GPU con 6 GB o mas usando cuantizaciones Q4 o superiores; las cuantizaciones Q2/Q3 permiten incluso GPUs de 4 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; la etiqueta endpoints_compatible sugiere servidores tipo llama-server con API compatible con OpenAI. vLLM y TGI no consumen GGUF de forma nativa, por lo que para esos motores habria que usar el modelo base AI4SGI/Sumeru en formato transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato GGUF disponible |
|---|---|---|---|---|---|
| Sumeru-GGUF (este) | 4,3 mil millones | no disponible | Razonamiento cientifico, matematico y codigo cientifico | Apache 2.0 | Si (12 cuantizaciones) |
| Qwen2.5-3B-Instruct | 3,1 mil millones | 32.768 tokens (segun documentacion publica de Qwen2.5) | Proposito general, multilingue | Apache 2.0 | Si |
| Qwen2.5-7B-Instruct | 7,6 mil millones | 131.072 tokens (segun documentacion publica de Qwen2.5) | Proposito general, multilingue | Apache 2.0 | Si |
| Llama-3.2-3B-Instruct | 3,2 mil millones | 128.000 tokens (segun documentacion publica de Meta) | Proposito general, multilingue | Llama 3.2 Community License | Si |

Nota: los datos de contexto y parametros de los modelos comparables provienen de documentacion publica general y no de la informacion proporcionada en esta ficha; los de Sumeru-GGUF se limitan a lo indicado en los metadatos del Hub. No hay datos de rendimiento comparativo disponibles para Sumeru.

## Limitaciones y advertencias

- Idioma: el modelo declara unicamente ingles; el rendimiento en castellano no esta garantizado y probablemente sea inferior.
- Contexto: la longitud de contexto no esta documentada en la informacion disponible, lo que impide planificar tareas de contexto largo sin verificacion previa.
- Alucinacion: no hay datos publicados de evaluacion de fiabilidad; como modelo de 4,3 mil millones de parametros especializado en dominios tecnicos, debe validarse su salida en aplicaciones criticas.
- Cuantizaciones agresivas: Q2_K y Q3_K_S reducen notablemente la calidad; la propia model card marca Q3_K_M como "lower quality" y recomienda Q4_K_S/Q4_K_M como rapidas y recomendadas. Para razonamiento matematico y cientifico, donde la precision importa, se aconseja Q5_K_M o superior.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base AI4SGI/Sumeru y del articulo asociado (arxiv:2612.22238) por si existen terminos adicionales no reflejados en esta publicacion.
- Soporte multimodal: los ficheros mmproj indican capacidad multimodal en el modelo base, pero la model card no detalla que modalidades ni su calidad; debe verificarse antes de usarla en produccion.
- Ausencia de benchmarks: no hay resultados publicados en la informacion disponible, por lo que cualquier afirmacion de rendimiento frente a otros modelos requiere evaluacion propia.
- Esta publicacion es una cuantizacion de terceros (mradermacher); para incidencias de calidad del modelo conviene consultar el repositorio original AI4SGI/Sumeru.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Sumeru-GGUF
- Modelo base: https://huggingface.co/AI4SGI/Sumeru
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/Sumeru-i1-GGUF
- Pagina de resumen y lista de descargas del autor: https://hf.tst.eu/model#Sumeru-GGUF
- Guia de uso de GGUF (README de referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Articulo asociado (referencia en etiquetas): arxiv:2612.22238 (URL no proporcionada en la informacion disponible)
