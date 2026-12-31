# mradermacher/Qwen4-35B-A3B-Faithful-i1-GGUF

## Resumen

`mradermacher/Qwen4-35B-A3B-Faithful-i1-GGUF` es un conjunto de cuantizaciones GGUF del modelo `abacusai/Smaug-Qwen4-35B-A3B-Faithful`, una variante afinada para resumen fiel y mitigacion de alucinaciones sobre la arquitectura Qwen4 en configuracion MoE (Mixture of Experts). El autor de las cuantizaciones es mradermacher y el modelo base pertenece a abacusai. La ficha corresponde a la variante "i1", que emplea cuantizacion guiada por imatrix (importance matrix) para preservar mejor la calidad frente a las cuantizaciones estaticas del mismo tamano.

El modelo resuelve el problema de generar resumenes verificables sobre documentos largos reduciendo la tendencia a inventar contenido no presente en la fuente, un requisito habitual en tareas de cumplimiento normativo, periodismo asistido y analisis documental. Los metadatos del Hub indican 56.376.690.560 parametros de pesos completos, lo que concuerda con una arquitectura MoE de aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token, tal como sugiere el sufijo "A3B" del nombre.

El paquete es relevante ahora porque ofrece el modelo en un formato portable y compatible con llama.cpp, Ollama y servidores GGUF, con opciones desde 20,1 GB (IQ1_S) hasta 51,8 GB (Q6_K), lo que permite desplegarlo desde GPUs de consumo con cuantizaciones agresivas hasta estaciones de trabajo con cuantizaciones Q5/Q6. El repositorio agrupa 25 variantes de cuantizacion mas el fichero imatrix original y suma 687,6 GB, con mas de 8.000 descargas en la fecha de consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) sobre base Qwen4; detalles internos no disponibles |
| Parametros totales | 56.376.690.560 (metadatos del Hub); ~35B segun nomenclatura "35B" |
| Parametros activos | ~3B por token segun sufijo "A3B" (valor no confirmado en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_1, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K; versiones estaticas en repositorio separado |
| Idiomas soportados | en (ingles) segun model card |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones individuales de fichero unico) |

## Arquitectura y entrenamiento

El modelo base es `abacusai/Smaug-Qwen4-35B-A3B-Faithful`, una arquitectura Mixture-of-Experts de la familia Qwen4 con nomenclatura "35B-A3B" (35 mil millones de parametros totales y aproximadamente 3 mil millones activos por token). La model card no detalla numero de capas, dimensiones de atencion ni configuracion exacta de expertos; esta informacion no esta disponible en el material proporcionado. La especializacion "Faithful" apunta a un afinado orientado a fidelidad en tareas de resumen y reduccion de alucinaciones, aunque los datos especificos de entrenamiento (tokens, composicion del dataset, uso de RLHF/DPO) no se documentan en la informacion disponible.

La contribucion del paquete `i1-GGUF` es el proceso de cuantizacion. mradermacher genera cuantizaciones "i1" guiadas por una importance matrix (imatrix) que asigna peso a los tensores segun su relevancia, lo que tiende a producir mejor perplejidad que las cuantizaciones K-quant estaticas del mismo tamano. El repositorio incluye el propio fichero imatrix (`Qwen4-35B-A3B-Faithful.imatrix.gguf`, 0,5 GB) por si el usuario quiere generar cuantizaciones personalizadas. La model card indica que existe un repositorio estatico paralelo (`Qwen4-35B-A3B-Faithful-GGUF`) para cuantizaciones sin imatrix y que los ficheros `mmproj`, si existen, residen alli, lo que indica que el modelo base podria ser multimodal de vision.

## Capacidades

- Generacion de texto conversacional en ingles (etiqueta `conversational` en los metadatos).
- Resumen de documentos con enfasis en fidelidad a la fuente (etiqueta `summarization`).
- Mitigacion de alucinaciones en tareas de resumen (etiquetas `faithfulness` y `hallucination`).
- Inferencia eficiente por token gracias a la activacion de aproximadamente 3B de parametros en un modelo de ~35B (MoE).
- Compatibilidad con endpoints y servidores GGUF (`endpoints_compatible` en metadatos).
- Capacidades adicionales como tool calling, agentes, codigo o matematicas no estan documentadas en la informacion disponible.

## Casos de uso

- Resumen verificado de contratos y documentacion legal en procesos de revision interna: el modelo esta afinado para mantener fidelidad al texto fuente y evitar afirmaciones no presentes, lo que reduce el riesgo de errores en documentos con consecuencias legales; la ventana de contexto exacta debe confirmarse.
- Generacion de actas y resumenes de reuniones extensas transcritas: la orientacion a fidelidad previene introducir decisiones o nombres que no aparecen en la transcripcion, un fallo frecuente en modelos generalistas.
- Analisis de informes financieros o tecnicos con citas de respaldo: el modelo puede resumir secciones largas manteniendo trazabilidad hacia la fuente, util en equipos de auditoria y compliance.
- Pipeline de investigacion periodistica asistida: permite condensar articulos, comunicados o expedientes manteniendo la integridad de los datos citados, con revision humana posterior.
- Despliegue local en estaciones sin acceso a nube: las cuantizaciones Q4_K_M (36,7 GB) o IQ3_M (28,2 GB) caben en GPUs de consumo de 48 GB o 24 GB respectivamente con offload parcial, permitiendo procesar documentos sensibles sin salir de la organizacion.
- Servicio interno de resumen sobre documentos con requisitos de privacidad: al ser Apache 2.0 y ejecutarse en llama.cpp u Ollama, se puede integrar en redes internas sin dependencia de APIs externas.
- Evaluacion de fidelidad en departamentos de calidad documental: el modelo y sus cuantizaciones permiten construir bancos de pruebas de resumen sobre corpus propios midiendo tasa de alucinaciones por cuantizacion.
- Subtarea dentro de flujos RAG (Retrieval-Augmented Generation) como generador final: la orientacion a faithfulness es adecuada para redactar respuestas condicionadas a fragmentos recuperados sin extrapolar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni evaluaciones especificas de fidelidad, y el autor de las cuantizaciones no publica comparativas numericas de calidad por tipo de cuantizacion mas alla de una grafica externa de perplejidad referenciada a ikawrakow.

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~20,5 GB con IQ1_S (calidad muy degradada) hasta ~52 GB con Q6_K, pasando por ~25-31 GB con cuantizaciones IQ2/IQ3 y ~36-42 GB con Q4_K_M y Q5_K_M.
- La arquitectura MoE reduce el coste computacional por token (~3B activos frente a ~35B totales) pero la VRAM necesaria depende del tamano total de los pesos cargados; no reduce el requisito de memoria.
- GPUs recomendadas: A100 80 GB o H100 80 GB para cuantizaciones Q5/Q6 y contexto largo; A100 40 GB para Q4_K_M; RTX 4090 (24 GB) o RTX 3090 (24 GB) para IQ2/IQ3 con offload parcial a CPU de algunos tensores; RTX 6000 Ada / RTX 5090 (32-48 GB) para Q4_K_S o Q4_K_M.
- En GPU de consumo: cabe completo en 24 GB solo con cuantizaciones IQ2 o IQ1, con perdida notable de calidad; en 48 GB caben Q4_K_M y Q5_K_M sin offload.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python, servidores GGUF compatibles; la etiqueta `endpoints_compatible` sugiere libres desplegues via endpoints tipo OpenAI. vLLM y TGI no estan documentados para GGUF en esta ficha.
- Latencia y throughput estimados: no disponibles; el autor no publica mediciones. Se espera un throughput claramente superior al de un modelo denso de 35B por la activacion dispersa de expertos, pero no hay cifras contrastadas.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato principal | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Faithful-i1-GGUF (esta ficha) | 56,4 mil millones (Hub), ~35B nomenclatura | ~3B | no disponible | Apache 2.0 | GGUF | Cuantizaciones i1 con imatrix; enfasis en fidelidad |
| Qwen4-35B-A3B-Faithful (abacusai, base) | 56,4 mil millones segun metadatos | ~3B | no disponible | Apache 2.0 | safetensors (presumible) | Modelo original sin cuantizar |
| Qwen4-35B-A3B-Faithful-GGUF (estatico, mradermacher) | 56,4 mil millones | ~3B | no disponible | Apache 2.0 | GGUF | Cuantizaciones estaticas sin imatrix; incluye mmproj para vision |
| Alternativas de otras familias | no disponible | no disponible | no disponible | no disponible | no disponible | No se han documentado modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Idioma: la model card solo lista ingles (`en`); no hay evidencia de soporte multilingue, por lo que el rendimiento en castellano no esta garantizado.
- Tamano real: los metadatos del Hub indican 56,4 mil millones de parametros, mayor que los ~35B sugeridos por la nomenclatura; el usuario debe verificar el tamano efectivo antes de planificar VRAM.
- Cuantizaciones IQ1 e IQ2 marcadas por el propio autor como "for the desperate" o "mostly desperate"; esperables perdidas notables de calidad y mayor tasa de alucinacion, especialmente nocivo en un modelo afinado precisamente contra alucinaciones.
- Alucinacion: aunque el modelo base esta afinado en fidelidad, las cuantizaciones agresivas pueden degradar esa propiedad; no existe evaluacion numerica publica que lo cuantifique.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificacion con atribucion y conservacion de avisos; debe verificarse tambien la licencia del modelo base `abacusai/Smaug-Qwen4-35B-A3B-Faithful` por si impusiera terminos adicionales.
- Contexto: la longitud de contexto no esta publicada; para documentos largos conviene validar experimentalmente.
- Ficheros de vision: la model card sugiere que el modelo base puede ser multimodal, pero los ficheros `mmproj` no estan en este repositorio i1 sino en el estatico; el despliegue multimodal requiere descargar de ambos.
- Repositorio muy grande (687,6 GB en total): descargar solo el fichero de cuantizacion deseado, no el repositorio completo.
- Produce resumenes; no esta documentado como modelo generalista para codigo, matematicas o tool calling, por lo que no debe asumirse esas capacidades sin verificacion.

## Enlaces

- Hugging Face (esta ficha): https://huggingface.co/mradermacher/Qwen4-35B-A3B-Faithful-i1-GGUF
- Repositorio estatico de cuantizaciones: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Faithful-GGUF
- Modelo base: https://huggingface.co/abacusai/Smaug-Qwen4-35B-A3B-Faithful
- Pagina de vision general de cuantizaciones del autor: https://hf.tst.eu/model#Qwen4-35B-A3B-Faithful-i1-GGUF
- FAQ y solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafica de perplejidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Ejemplo de README de TheBloke con instrucciones de uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
