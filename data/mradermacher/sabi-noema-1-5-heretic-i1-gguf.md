# mradermacher/sabi-noema-1.5-Heretic-i1-GGUF

## Resumen

`sabi-noema-1.5-Heretic-i1-GGUF` es la version cuantizada en formato GGUF del modelo `cleyesode/sabi-noema-1.5-Heretic`, una variante "heretic" (abliterated/decensored) de un modelo de lenguaje de aproximadamente 26.900 millones de parametros. La cuantizacion la publica `mradermacher`, un autor conocido en el ecosistema de Hugging Face por distribuir versiones GGUF con metodos de cuantizacion ponderada por imatrix (prefijo `i1`), pensadas para ejecucion local con llama.cpp y derivados.

El modelo base combina atencion hibrida (`hybrid-attention`) y una arquitectura denominada `loopres` en sus etiquetas, y esta orientado a tareas de codigo, uso de herramientas y flujos agenticos. Al tratarse de una variante "heretic" o abliterated, el modelo ha sido modificado para reducir los mecanismos de rechazo del modelo original, lo que afecta directamente a su comportamiento en produccion y a las politicas de seguridad que se le apliquen.

La relevancia practica de esta ficha radica en que ofrece un abanico muy amplio de cuantizaciones (desde IQ1_S de 7,8 GB hasta Q6_K de 22,2 GB), lo que permite desplegar un modelo de casi 27.000 millones de parametros en hardware muy diverso, desde GPUs de consumo con 12-16 GB de VRAM hasta servidores con A100/H100. El repositorio ocupa 306,6 GB en total por incluir todas las variantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion hibrida (`hybrid-attention`) y componente `loopres` segun etiquetas del autor |
| Parametros totales | 26.895.998.464 (~26,9B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-Q3_K_S, i1-IQ3_XS, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (mas fichero imatrix) |
| Idiomas soportados | ingles (`en` en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); el modelo base esta en formato transformers/safetensors |
| Tamano del repo | 306,6 GB (todas las cuantizaciones) |
| Modelo base | `cleyesode/sabi-noema-1.5-Heretic` |
| Vision | Si (la model card indica que es un modelo de vision; los ficheros mmproj estan en el repositorio estatico `mradermacher/sabi-noema-1.5-Heretic-GGUF`) |

## Arquitectura y entrenamiento

La informacion disponible procede principalmente de las etiquetas y metadatos del repositorio. El modelo base emplea una arquitectura de transformer con `hybrid-attention`, lo que sugiere una combinacion de mecanismos de atencion completa y atencion lineal o de ventana deslizante, y una componente denominada `loopres` (probablemente una variante de conexiones residuales recurrentes o en bucle). No se dispone de detalles sobre el numero de capas, dimension de cabezas, funcion de activacion ni composicion del dataset de entrenamiento.

Las etiquetas indican que el modelo base ha sido sometido a un proceso de tipo "heretic"/"abliterated"/"decensored", es decir, una intervencion sobre los pesos (habitualmente ortogonalizacion de direcciones de rechazo) para eliminar o reducir los comportamientos de negativa. No se dispone de informacion sobre el numero de tokens de entrenamiento, si hubo RLHF, DPO o SFT, ni sobre el procedimiento exacto de abliteracion aplicado. La cuantizacion `i1` de mradermacher utiliza ficheros `imatrix` (matrices de importancia) generados a partir de un corpus de calibracion, lo que mejora la fidelidad de las cuantizaciones de baja precision respecto a las cuantizaciones estaticas tradicionales.

## Capacidades

- Generacion de texto conversacional multi-turno, segun la etiqueta `conversational`.
- Generacion y asistencia en codigo, segun la etiqueta `coding`.
- Uso de herramientas y function calling, segun la etiqueta `tool-use`.
- Flujos agenticos y razonamiento multi-paso, segun la etiqueta `agentic`.
- Capacidades de vision: la model card indica que es un modelo de vision y remite a los ficheros `mmproj` del repositorio estatico.
- Modelo abliterated/decensored: no aplica filtros de rechazo en el comportamiento estandar, lo que amplia el rango de respuestas generadas.
- Idioma: ingles como idioma declarado; no hay evidencia de soporte multilingue amplio.
- No se dispone de informacion sobre modo "thinking", soporte de audio, ni capacidades de razonamiento matematico especificas.

## Casos de uso

- Asistente de codigo en local: con cuantizaciones Q4_K_M (16,9 GB) o Q5_K_M (19,5 GB) el modelo puede ejecutarse en una RTX 4090 o en un servidor con A100, integrarse en un IDE o en un pipeline de CI/CD para revision de codigo, generacion de tests y explicacion de errores, con soporte de tool-use para invocar comandos o consultar repositorios.
- Agentes autonomos con uso de herramientas: la combinacion de las etiquetas `agentic` y `tool-use` permite construir agentes que planifiquen y ejecuten llamadas a APIs, shell o bases de datos en varios pasos. Es adecuado cuando se necesita un modelo con comportamiento menos restrictivo en la generacion de planes.
- Procesamiento de documentos con imagen: al ser un modelo de vision, puede usarse con los ficheros `mmproj` para extraer texto, describir capturas o analizar diagramas en pipelines locales donde no se quiere enviar datos a servicios en la nube.
- Investigacion en seguridad y alineamiento: las variantes abliterated se usan como objeto de estudio para medir el efecto de la eliminacion de direcciones de rechazo sobre la utilidad, la toxicidad y la fidelidad, comparando con el modelo original.
- Generacion de contenido sin filtros editoriales: para casos de escritura creativa, guiones o material que requiera un tono directo sin rechazos, siempre que el despliegue cumpla con las politicas legales aplicables.
- Despliegue en estaciones de trabajo con GPU de consumo: gracias a las cuantizaciones IQ3/IQ4 (12-17 GB) es posible ejecutar el modelo en GPUs de 16 GB (RTX 4080/4090, A4000) mediante llama.cpp u Ollama, con throughput moderado y calidad aceptable para tareas de asistencia.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 23 variantes i1 mas el fichero imatrix, lo que permite medir el impacto de la precision de cuantizacion en perplejidad y calidad de codigo sobre un mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar KV cache ni overhead):
  - i1-IQ1_S: ~7,8 GB
  - i1-IQ2_M: ~10,5 GB
  - i1-IQ3_S: ~12,8 GB
  - i1-IQ4_XS: ~15,5 GB
  - i1-Q4_K_M: ~16,9 GB
  - i1-Q5_K_M: ~19,5 GB
  - i1-Q6_K: ~22,2 GB
- GPU recomendadas:
  - Consumer: RTX 4070 Ti Super / RTX 4080 / RTX 4090 (16-24 GB) para cuantizaciones IQ3 a Q5.
  - Profesional: A4000 (16 GB), A5000 (24 GB), A6000 (48 GB), L40S (48 GB) para Q4 a Q6 con mayor margen de contexto.
  - Servidor: A100 40/80 GB, H100 80 GB para Q6_K o para el modelo base en precision completa con contexto largo.
- Cabe en consumer GPU: si, en GPUs de 12 GB con IQ2/IQ3, en GPUs de 16 GB con IQ4/Q4_K_S, y en GPUs de 24 GB con Q5_K_M/Q6_K.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, KoboldCpp, y servidores compatibles con GGUF (por ejemplo, llama-cpp-python o vLLM con soporte GGUF experimental). El modelo base en safetensors puede servirse con vLLM o TGI.
- Latencia y throughput estimados: no disponible (no se han publicado mediciones).

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de informacion suficiente sobre el modelo base para realizar una comparativa cuantitativa fiable con alternativas de la misma categoria. Como referencia estructural, se puede comparar con otros modelos de ~27B en formato GGUF:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| sabi-noema-1.5-Heretic-i1-GGUF | ~26,9B | no disponible | Apache 2.0 | GGUF (23 cuantizaciones i1) | Modelo de vision, abliterated, etiquetas agentic/coding/tool-use |
| Gemma 2 27B (referencia) | ~27B | 8K | Gemma Terms | safetensors, GGUF | Modelo generalista con contexto corto |
| Qwen2.5 32B (referencia) | ~32B | 128K | Apache 2.0 | safetensors, GGUF | Modelo generalista multilingue |
| Mistral Small 24B (referencia) | ~24B | 32K | Apache 2.0 | safetensors, GGUF | Modelo generalista |

Los datos de los modelos de referencia son orientativos y no se han contrastado con la informacion proporcionada; la comparativa de rendimiento no esta disponible.

## Limitaciones y advertencias

- Al ser una variante abliterated/decensored, el modelo puede generar contenido que el modelo original rechazaria, incluido contenido sensible, sesgado o potencialmente danino. Es responsabilidad del operador aplicar filtros y politicas de uso.
- Riesgo de alucinacion no cuantificado: no hay benchmarks publicados que permitan estimar la tasa de alucinacion ni la degradacion introducida por la abliteracion.
- Idioma: la model card declara unicamente ingles; el rendimiento en castellano u otros idiomas no esta verificado y probablemente sea inferior.
- Longitud de contexto no disponible: no se puede garantizar el comportamiento en conversaciones largas ni el coste de atencion.
- La cuantizacion introduce perdida de calidad, especialmente en las variantes IQ1/IQ2 (7,8-10,5 GB). La propia model card advierte de que IQ1_S es "for the desperate" y Q2_K_S es de "very low quality".
- La licencia Apache 2.0 del repositorio de cuantizacion no necesariamente cubre los derechos del modelo base; conviene revisar la licencia de `cleyesode/sabi-noema-1.5-Heretic` antes de uso comercial.
- El repositorio ocupa 306,6 GB; descargar todas las variantes es inviable en la mayoria de entornos, por lo que conviene seleccionar una o dos cuantizaciones concretas.
- No hay informacion sobre el procedimiento de abliteracion ni sobre posibles artefactos en la generacion (repeticiones, degeneracion en contextos largos) introducidos por la intervencion en los pesos.
- El pipeline no esta declarado en los metadatos del Hub, lo que puede complicar la carga automatica con `transformers`.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/sabi-noema-1.5-Heretic-i1-GGUF
- Repositorio de cuantizaciones estaticas (incluye mmproj): https://huggingface.co/mradermacher/sabi-noema-1.5-Heretic-GGUF
- Modelo base: https://huggingface.co/cleyesode/sabi-noema-1.5-Heretic
- Pagina de resumen y descargas: https://hf.tst.eu/model#sabi-noema-1.5-Heretic-i1-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
