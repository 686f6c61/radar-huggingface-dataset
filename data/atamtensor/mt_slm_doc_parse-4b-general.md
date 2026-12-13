# atamtensor/mt_slm_doc_parse-4b-general

## Resumen

mt_slm_doc_parse-4b-general es un modelo especializado en conversion de imagenes de paginas de documento a Markdown, desarrollado por atamtensor para el arena `doc_parse-4b-general` de la plataforma Microtensor. Parte del modelo base Qwen/Qwen3.5-4B (Apache 2.0) y se ha afinado mediante LoRA para realizar una tarea concreta: recibir una imagen de pagina y devolver su contenido estructurado en Markdown, con tablas convertidas a HTML, ecuaciones en LaTeX y datos de graficos representados como tablas Markdown.

El modelo tiene 4.659.865.088 parametros (aproximadamente 4,66 mil millones) y se distribuye en formato safetensors bf16 con los nombres y formas de tensor del modelo base. El repositorio ocupa 18,7 GB. Es un modelo multimodal de tipo image-text-to-text, orientado a pipelines de digitalizacion y extraccion documental, no a conversacion general.

Su relevancia actual radica en la demanda creciente de herramientas de parsing documental de alta fidelidad para RAG, digitalizacion de archivos y extraccion estructurada de datos. Al estar construido sobre una base de 4B y publicarse bajo Apache 2.0, resulta desplegable en infraestructura moderada sin restricciones de licencia comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de Qwen3.5-4B; vision tower del modelo base sin modificar |
| Parametros totales | 4.659.865.088 (aprox. 4,66 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16 safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16; los 48 tensores que el base almacena en F32 se guardan en BF16) |

## Arquitectura y entrenamiento

El modelo es un fine-tune del Qwen/Qwen3.5-4B en su commit `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`. La adaptacion se realizo mediante LoRA de rango 64 y alpha 128 aplicado a las proyecciones de atencion y MLP del modelo de lenguaje, entrenando unicamente sobre los tokens de respuesta. Posteriormente el adaptador se fusiono en los pesos base, de modo que el repositorio resultante mantiene los nombres y formas de tensor del modelo original. El vision tower y todos los tensores no tocados por el adaptador son los del base.

El entrenamiento utilizo el dataset publico `microtensor-io/doc-parse-4b-general` (commit `5c4c37b1a34606287069c27cb83139f8c8e20634`), compuesto por imagenes de paginas, recortes de tablas y graficos, y paginas de documento con su Markdown esperado. La ejecucion `training/runs/v4` consistio en 400 pasos de 8 paginas (3200 paginas en total) con una tasa de aprendizaje maxima de 0,0001. La decodificacion es greedy y `generation_config.json` fija `repetition_penalty` en 1.05, que el motor de servicio aplica por defecto para reducir repeticiones desbocadas en tablas largas. En las 200 paginas publicas de validacion (estudio `v4frp-study`), 144 pasan el umbral de 0.85, con una puntuacion media de pagina de 0.891.

## Capacidades

- Conversion de imagenes de pagina a Markdown: entrada de una imagen, salida del contenido de la pagina en Markdown.
- Conversion de tablas a HTML dentro del Markdown de salida.
- Renderizado de ecuaciones en LaTeX.
- Extraccion de datos de graficos y su representacion como tabla Markdown.
- Procesamiento de recortes de tablas y graficos como entradas independientes.
- Capacidad multimodal image-text-to-text heredada del modelo base Qwen3.5-4B.
- Soporte de conversacion (tag conversational en el Hub), aunque el modelo esta especializado en parsing documental.

## Casos de uso

- Digitalizacion de archivos documentales: procesar lotes de imagenes de paginas escaneadas y obtener Markdown estructurado listo para indexar o almacenar, gracias a su tarea especifica de page-in/Markdown-out.
- Construccion de pipelines RAG sobre documentos: convertir PDFs escaneados e imagenes de paginas a Markdown con tablas en HTML y ecuaciones en LaTeX, preservando la estructura semantica para la recuperacion.
- Extraccion de tablas financieras o tecnicas: el modelo convierte tablas de imagenes a HTML, lo que permite posteriores parsers de tablas y carga en bases de datos.
- Procesamiento de documentacion cientifica y tecnica: las ecuaciones se emiten en LaTeX, lo que facilita su reutilizacion en publicaciones, wikis o sistemas de documentacion.
- Conversion de graficos a datos tabulares: los datos de graficos se representan como tabla Markdown, util para informes y analisis posterior.
- Normalizacion de documentos heterogeneos en un formato unico: al producir siempre Markdown, se simplifica la integracion con herramientas de edicion, control de versiones o sistemas de gestion documental.
- Preprocesado para modelos de lenguaje de mayor tamano: usar este modelo de 4B como extractor economico de contenido estructurado antes de pasar el texto a un modelo mayor.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los de la evaluacion interna del autor sobre paginas publicas retenidas:

| Evaluacion | Metrica | Resultado |
|---|---|---|
| `v4frp-study` (200 paginas publicas retenidas) | Paginas que pasan el umbral 0.85 | 144 de 200 |
| `v4frp-study` | Puntuacion media de pagina | 0.891 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 4,66 mil millones de parametros, en bf16 los pesos ocupan aproximadamente 9,3 GB; en cuantizaciones de 8 bits o 4 bits el requisito seria considerablemente menor, aunque el autor no publica variantes cuantizadas.
- GPU recomendadas: no especificadas por el autor. Por tamano, una GPU con 16 GB o mas de VRAM deberia poder cargar los pesos en bf16; para mayor holgura, GPU de 24 GB o superiores (RTX 3090/4090, A100, H100).
- Cabe en GPU de consumo: previsiblemente si en tarjetas con 16 GB o mas en bf16, y en tarjetas de 8-12 GB con cuantizacion, si bien no se han publicado pesos GGUF ni cuantizados.
- Opciones de despliegue: el autor indica que el repositorio carga con `AutoModelForImageTextToText`; el resto de opciones (vLLM, llama.cpp, Ollama, TGI) no estan documentadas en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mt_slm_doc_parse-4b-general | 4,66B | no disponible | Image-to-Markdown documental | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | aprox. 4B | no disponible | Multimodal general | Apache 2.0 | Hugging Face |
| Alternativas especializadas en document parsing | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos de parsing documental en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo altamente especializado: su rendimiento fuera de la tarea de conversion de imagenes de documento a Markdown no esta documentado y probablemente sea limitado.
- Tasa de exito del 72 % (144 de 200) en el umbral 0.85 sobre paginas publicas retenidas: una parte significativa de las paginas no alcanza el umbral de calidad, por lo que en produccion conviene prever verificacion o reintentos.
- Sesgos conocidos: no documentados en la informacion disponible; al heredar el modelo base, puede arrastrar los sesgos de este.
- Riesgo de alucinacion: no evaluado explicitamente; en tareas de extraccion documental existe riesgo de generar contenido no presente en la imagen, especialmente en tablas largas (de ahi el `repetition_penalty` de 1.05).
- Idiomas soportados: no disponibles; no se especifica que lenguas cubre el entrenamiento.
- Longitud de contexto: no disponible, lo que dificulta planificar el procesamiento de paginas muy densas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del dataset de entrenamiento (`microtensor-io/doc-parse-4b-general`) para usos derivados.
- El modelo no publica variantes cuantizadas ni artefactos GGUF, lo que limita el despliegue en hardware de gama baja.
- Repositorio de 18,7 GB: incluye el registro de entrenamiento completo bajo `training/`, lo que incrementa el espacio en disco necesario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/atamtensor/mt_slm_doc_parse-4b-general
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/microtensor-io/doc-parse-4b-general
