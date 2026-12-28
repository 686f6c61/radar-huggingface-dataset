# mradermacher/Qwen4-35B-A3B-Faithful-i1-GGUF

## Resumen

Qwen4-35B-A3B-Faithful-i1-GGUF es la version cuantizada en formato GGUF del modelo Qwen4-35B-A3B-Faithful, un modelo de lenguaje de arquitectura MoE (Mixture of Experts) desarrollado por abacusai como fine-tuning del Qwen4-35B-A3B. Esta version ha sido generada por mradermacher mediante cuantizacion i1 con fichero imatrix, orientada a reducir el peso del modelo para su ejecucion en hardware con VRAM limitada.

El modelo base esta especializado en tareas de resumen (summarization) con enfasis en fidelidad (faithfulness) y mitigacion de alucinaciones, segun los tags de la model card. Los metadatos del Hub indican 56.376.690.560 parametros totales en los pesos, aunque la denominacion "35B-A3B" sugiere 35.000 millones de parametros totales y 3.000 millones activos por token, propio de una arquitectura MoE.

Su relevancia actual radica en que ofrece una via practica para desplegar un modelo grande de la familia Qwen4 en entornos locales o con GPUs de gama alta para consumidor, con opciones de cuantizacion que van desde ~20 GB (IQ1_S) hasta ~52 GB (Q6_K), manteniendo la licencia Apache 2.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), segun tags del modelo |
| Parametros totales | 56.376.690.560 (metadatos del Hub); denominacion comercial "35B" |
| Parametros activos | 3B (segun denominacion "A3B") |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_1, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K (todas i1/imatrix) |
| Idiomas soportados | Ingles (en); no se detallan otros |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizacion i1 con imatrix); modelo base en transformers |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura MoE, indicada tanto en el nombre ("35B-A3B") como en los tags de la model card. La denominacion "A3B" apunta a aproximadamente 3.000 millones de parametros activos por token sobre un total nominal de 35.000 millones, lo que permite un coste computacional por token cercano al de un modelo denso de 3B. Los metadatos del Hub reportan 56.376.690.560 parametros en los pesos completos, cifra superior al nominal y que puede deberse a la inclusion de embeddings, capas auxiliares u otros componentes no activos por token.

Los datos de entrenamiento (numero de tokens, composicion del corpus, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. El modelo base (abacusai/Qwen4-35B-A3B-Faithful) esta etiquetado con los dominios "summarization", "faithfulness", "hallucination" y "dial", lo que indica un ajuste orientado a generar resumenes fieles al texto fuente y a reducir la generacion de contenido no fundamentado.

La cuantizacion i1 con imatrix de mradermacher aplica tecnicas de cuantizacion sensible a la importancia de los pesos (importance matrix), que mejoran la calidad respecto a cuantizaciones estaticas de tamano equivalente, especialmente en rangos bajos (IQ2, IQ3, IQ4).

## Capacidades

- Generacion de texto conversacional (tag "conversational").
- Resumen de documentos con enfasis en fidelidad y control de alucinaciones.
- Razonamiento multi-turno en conversaciones.
- Capacidad multimodal: la model card indica explicitamente "This is a vision model", aunque los ficheros mmproj, de existir, se alojan en el repositorio estatico (mradermacher/Qwen4-35B-A3B-Faithful-GGUF).
- Soporte de function calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles documentado.
- Modo de razonamiento ("thinking"): no disponible.
- Uso en pipeline de summarization (segun el campo pipeline del Hub).

## Casos de uso

- Resumen de documentos legales o contractuales: el modelo esta ajustado especificamente para summarization con fidelidad, lo que reduce el riesgo de introducir clausulas o hechos inexistentes en el resumen.
- Resumen de articulos cientificos y noticias: el enfasis en faithfulness minimiza la distorsion de datos numericos o atribuciones al citar resultados.
- Resumen de hilos conversacionales o transcripciones: el tag "dial" y "conversational" sugieren capacidad para procesar dialogos y condensarlos sin perder el sentido original.
- Asistentes locales en equipos de gama alta: las cuantizaciones Q4_K_M (~37 GB) permiten ejecutar el modelo en una GPU con 48 GB de VRAM o en configuraciones multi-GPU para consumidor.
- Generacion de resumenes en pipelines de RAG: al estar en formato GGUF, puede integrarse en aplicaciones que usan llama.cpp u Ollama para resumir contexto recuperado antes de responder.
- Evaluacion de fidelidad de otros modelos: el modelo puede actuar como referencia en tareas de dialogo y verificacion de fidelidad de resumenes dentro de pipelines de evaluacion automatica.
- Procesamiento de imagen si se dispone del fichero mmproj: al tratarse de un modelo de vision, puede emplearse junto con el proyector correspondiente para tareas de resumen de imagenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Cuantizaciones disponibles entre 20,1 GB (i1-IQ1_S) y 51,8 GB (i1-Q6_K), segun la tabla del repositorio.
- Para calidad alta se recomienda Q4_K_M (~36,7 GB), Q5_K_M (~41,6 GB) o Q6_K (~51,8 GB).
- Para hardware con menos VRAM se puede optar por i1-Q3_K_M (~29,6 GB) o i1-IQ3_M (~28,2 GB), con perdida de calidad asumible.
- Cabe en una unica GPU de 48 GB (A6000, L40S) o en dos RTX 4090 (24 GB cada una) usando cuantizaciones Q4_K_M o Q5_K_M con offload si es necesario.
- En una RTX 4090 unica de 24 GB solo caben las cuantizaciones IQ2_XXS (~22,2 GB) o IQ2_XS (~23,2 GB), con degradacion notable.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF. La libreria del repo es transformers, pero el formato de pesos es GGUF.
- El repositorio completo ocupa 687,6 GB, por lo que conviene descargar solo el fichero de la cuantizacion deseada.
- Latencia y throughput estimados: no disponible.
- Para el modelo base sin cuantizar en transformers se requiere hardware de clase A100/H100 en 80 GB o superior, aunque no se documenta en la informacion proporcionada.

## Comparativa con modelos similares

No hay datos suficientes en la informacion proporcionada sobre modelos comparables. Existen dos repositorios del mismo modelo con cuantizacion diferente:

| Repositorio | Cuantizacion | Uso |
|---|---|---|
| mradermacher/Qwen4-35B-A3B-Faithful-i1-GGUF | i1 con imatrix (dynamic) | Recomendado para calidad/tamano equilibrado |
| mradermacher/Qwen4-35B-A3B-Faithful-GGUF | Estatica | Alternativa y contiene ficheros mmproj para vision |

## Limitaciones y advertencias

- El modelo esta documentado solo en ingles; el rendimiento en castellano u otros idiomas no esta verificado.
- Al ser una cuantizacion agresiva en los rangos bajos (IQ1, IQ2, Q2_K), la calidad cae notablemente; las etiquetas de la model card indican "for the desperate" en IQ1_S y "mostly desperate" en IQ1_M.
- La longitud de contexto no esta documentada, lo que impide planificar tareas de resumen de documentos largos sin pruebas previas.
- Al estar especializado en summarization y faithfulness, su rendimiento en otras tareas (codigo, matematicas, razonamiento complejo) no esta garantizado.
- Existe riesgo residual de alucinacion, aunque el ajuste del modelo base busca minimizarlo.
- Licencia Apache 2.0: permite uso comercial y modificacion, con atribucion y sin restricciones de copyleft.
- El tamano del repositorio (687,6 GB) es elevado; la descarga del GGUF completo requiere gestion selectiva de ficheros.
- La cuantizacion i1 con imatrix puede no estar soportada por todas las versiones de runtimes; conviene verificar compatibilidad con la version de llama.cpp u Ollama usada.
- Si se requiere vision, hay que descargar los ficheros mmproj del repositorio estatico, no de este.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Faithful-i1-GGUF
- Modelo base: https://huggingface.co/abacusai/Qwen4-35B-A3B-Faithful
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Faithful-GGUF
- Pagina de resumen de mradermacher: https://hf.tst.eu/model#Qwen4-35B-A3B-Faithful-i1-GGUF
- Guia de uso de GGUF (referencia): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos: https://huggingface.co/mradermacher/model_requests
