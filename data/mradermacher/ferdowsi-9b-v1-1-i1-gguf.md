# mradermacher/ferdowsi-9b-v1.1-i1-GGUF

## Resumen

Ferdowsi-9b-v1.1-i1-GGUF es la version cuantizada en formato GGUF del modelo Ferdowsi-9b-v1.1, desarrollado por ClueyLabs y convertida por mradermacher. Se trata de un modelo bilingue persa (farsi) e ingles de aproximadamente 9.200 millones de parametros, orientado a generacion de texto conversacional, razonamiento con modo de pensamiento, y llamadas a herramientas (tool calling). La arquitectura subyacente es de tipo transformer, derivada de la familia Qwen 3.5 segun las etiquetas del repositorio, con pesos en safetensors en su version original y GGUF en esta cuantizacion.

El modelo resulta relevante para desarrolladores que necesitan un asistente bilingue persa-ingles de tamano medio (clase 9B) que pueda ejecutarse en hardware de consumo o en entornos de servidor modestos gracias a la amplia variedad de cuantizaciones disponibles (desde IQ1_S de 3,1 GB hasta Q6_K de 7,7 GB). La licencia Apache 2.0 facilita su uso comercial sin restricciones significativas.

Esta ficha se centra en la version cuantizada i1-GGUF publicada por mradermacher, que emplea cuantizaciones ponderadas con imatrix para preservar mejor la calidad en rangos de bits bajos. El repositorio incluye 26 variantes de cuantizacion mas el fichero imatrix, con un tamano total del repositorio de 114,7 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen 3.5 segun etiquetas del repositorio) |
| Parametros totales | 9.197.093.888 (aprox. 9,2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, Q3_K_S, IQ3_XS, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, IQ4_NL, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K; mas fichero imatrix |
| Idiomas soportados | fa (persa/farsi), en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizacion i1 con imatrix); el modelo base en safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base ClueyLabs/ferdowsi-9b-v1.1 en la documentacion proporcionada. Las etiquetas del repositorio indican que la arquitectura deriva de Qwen 3.5 y que el modelo es de tipo transformer. Los parametros totales ascienden a 9.197.093.888. El modelo esta disenado para tareas conversacionales, tool calling y razonamiento con modo de pensamiento (etiquetas think), segun los tags publicados.

La informacion sobre el proceso de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO u otras tecnicas de alineacion) no esta disponible en la documentacion proporcionada. La cuantizacion i1-GGUF emplea ponderacion mediante matriz de importancia (imatrix), generada a partir de un fichero imatrix de 0,1 GB, para reducir la perdida de calidad en cuantizaciones de baja precision. Esta tecnica es especialmente util en los rangos IQ2 e IQ3, donde las cuantizaciones estaticas convencionales degradan significativamente el rendimiento.

## Capacidades

- Generacion de texto conversacional en persa (farsi) e ingles, con soporte bilingue.
- Razonamiento de multiples pasos y modo de pensamiento (etiquetas think segun los tags del repositorio).
- Llamada a herramientas y funciones (tool calling), lo que permite integrar el modelo en pipelines con acceso externo a API y herramientas.
- Uso en modo agente con agentes que requieren tavol calling y razonamiento multi-paso.
- Compatible con despliegue mediante vLLM (segun tags) y con el ecosistema GGUF (llama.cpp, Ollama y derivados).
- Orientado a casos de uso conversacionales (etiqueta conversational).
- El modelo esta etiquetado como vision model en la model card del cuantizador, si bien los ficheros mmproj, en caso de existir, se encuentra en el repositorio estatico de cuantizaciones (mradermacher/ferdowsi-9b-v1.1-GGUF). No se dispone de informacion detallada sobre las capacidades de vision.

## Casos de uso

- Atencion al cliente en persa e ingles: el modelo puede mantener conversaciones multi-turno en ambos idiomas, lo que lo hace adecuado para chats de soporte de usuarios iranies o bilingues, siempre que se verifique el limite de contexto (no disponible) contra la longitud de las conversaciones.
- Asistentes conversacionales en produccion en entornos con recursos limitados: gracias a cuantizaciones como Q4_K_M (5,9 GB) o IQ4_XS (5,5 GB), puede desplegarse en GPU de gama media o incluso en CPU con llama.cpp.
- Generacion y revision de codigo mediante tool calling: el soporte de function calling permite integrar el modelo en pipelines de CI/CD para tareas como generacion de fragmentos de codigo, revision de PR o ejecucion de herramientas.
- Agentes de automatizacion multi-paso: el modo de pensamiento (etiquetas think) y el soporte de agentes permiten construir flujos donde el modelo planifica pasos, llama a herramientas externas y sintetiza resultados.
- Traduccion y asistencia de redaccion persa-ingles: el modelo bilingue puede usarse para traducir textos tecnicos o comerciales entre farsi y ingles, y para asistir en la redaccion de correos y documentos.
- Analisis de documentos y extraccion de informacion: con tool calling y razonamiento, puede integrarse en pipelines de extraccion donde se llama a herramientas de parseo y se sintetizan resultados en el idioma del usuario.
- Prototipado rapido y evaluacion local: gracias a la disponibilidad de cuantizaciones desde 3,1 GB (IQ1_S) hasta 7,7 GB (Q6_K), investigadores pueden evaluar el modelo en laptops y estaciones de trabajo sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantizacion. Orientativamente, IQ1_S (3,1 GB) requiere ~3-4 GB de VRAM; IQ2_M (3,9 GB) ~4-5 GB; IQ3_M (4,7 GB) ~5-6 GB; Q4_K_M (5,9 GB) ~7-8 GB; Q5_K_M (6,8 GB) ~8-9 GB; Q6_K (7,7 GB) ~9-10 GB. Los calculos incluyen el fichero de pesos mas overhead de contexto, que no es cuantizable y depende de la ventana de contexto real (no disponible).
- GPU recomendadas: para cuantizaciones Q4_K_M o Q5_K_M, una RTX 4070 Ti o RTX 4080 (12-16 GB) es suficiente; para IQ4_XS o Q4_K_S, una RTX 4060 Ti 16 GB o RTX 4070 funciona con holgura. Para Q6_K, se recomienda RTX 4090 (24 GB) o GPUs tipo A100/H100 si se busca servir con vLLM en produccion. En GPU profesionales, A100 40 GB, H100 80 GB o L40S 48 GB son opciones sobredimensionadas para un modelo de 9B en cuantizacion Q4-Q6.
- Cabe en GPU de consumo: si. En RTX 3060 12 GB caben IQ3_M, IQ4_XS, Q4_K_S y Q4_K_M; en RTX 4060 Ti 16 GB caben hasta Q5_K_M e IQ6; en RTX 4090 24 GB cabe Q6_K sin problemas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, el propio vLLM (segun tags, aunque el formato GGUF puede limitar su uso en vLLM frente al safetensors original), y derivados como KoboldCpp. El modelo base ClueyLabs/ferdowsi-9b-v1.1, en safetensors, es el formato recomendado para vLLM y transformers.
- Latencia y throughput estimados: no disponibles. Dependen de la cuantizacion, la GPU y la ventana de contexto real; en GGUF con GPU consumer se espera un throughput razonable para un modelo de 9B Q4_K_M, pero no hay datos publicados en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ferdowsi-9b-v1.1-i1-GGUF (este) | 9,2B | no disponible | no disponible (sin benchmarks) | Apache 2.0 | GGUF en HF; modelo base en safetensors |
| ClueyLabs/ferdowsi-9b-v1.1 (base) | 9,2B | no disponible | no disponible (sin benchmarks) | Apache 2.0 | HF, safetensors |
| Ferdowsi-9b-v1.1-GGUF (estatico, mradermacher) | 9,2B | no disponible | no disponible (sin benchmarks) | Apache 2.0 | GGUF estatico en HF |
| Qwen 3.5 (base, segun tags) | no disponible | no disponible | no disponible | no disponible | HF / servidores de Qwen |

No se dispone de datos suficientes para comparar el rendimiento real de Ferdowsi frente a alternativas concretas, ya que no hay benchmarks publicados en la informacion proporcionada.

## Limitaciones y advertencias

- No se han publicado benchmarks del modelo, por lo que no es posible verificar su rendimiento en tareas estandar (MMLU, HumanEval, GSM8K, etc.). Cualquier comparacion con otros modelos 9B es especulativa.
- Riesgo de alucinacion: como modelo de 9B sin datos de evaluacion publicados, la probabilidad de alucinacion en tareas de conocimiento abierto es relevante; se recomienda validacion en dominio.
- El modelo solo soporta persa (farsi) e ingles. No hay informacion sobre soporte de otros idiomas, por lo que no debe asumirse.
- Las cuantizaciones de muy baja precision (IQ1_S, IQ1_M, IQ2_*) pueden degradar notablemente la calidad; el propio cuantizador las etiqueta como "for the desperate" o "mostly desperate". Para produccion se recomienda IQ4_XS o superior.
- La model card del cuantizador menciona que se trata de un modelo de vision, pero no se han encontrado ficheros mmproj en el repositorio i1 y las capacidades de vision no estan documentadas en detalle.
- No se dispone de informacion sobre sesgos conocidos ni sobre el procedimiento de alineacion del modelo.
- El contexto real no esta publicado y los ficheros GGUF no capturan el limite por si mismos en la informacion disponible.
- El tamano total del repositorio (114,7 GB) puede ser inmanejable en entornos con cuota de disco limitada; se aconseja descargar solo la cuantizacion objetivo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/ferdowsi-9b-v1.1-i1-GGUF
- Modelo base: https://huggingface.co/ClueyLabs/ferdowsi-9b-v1.1
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/ferdowsi-9b-v1.1-GGUF
- Vista general y lista de descargas: https://hf.tst.eu/model#ferdowsi-9b-v1.1-i1-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de comparacion de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Web del cuantizador (nethype GmbH): https://www.nethype.de/
