# Jbed/pdf-markdown-restorer-1.5b

## Resumen

`Jbed/pdf-markdown-restorer-1.5b` es un modelo de lenguaje de 1.500 millones de parametros derivado de `Qwen/Qwen2.5-1.5B-Instruct` mediante ajuste fino supervisado (SFT) sobre documentos Markdown reales y extracciones genuinas de PDF en una y dos columnas generadas con ReportLab y pypdf. Lo desarrolla el usuario Jbed y resuelve un problema muy concreto de los pipelines de RAG: el texto que sale de un extractor de PDF o de un motor OCR llega roto (palabras partidas por guiones, cabeceras y pies de pagina intercalados, tablas desmontadas, ausencia de encabezados) y contamina la fase de recuperacion.

El modelo se presenta como un "motor determinista de restauracion PDF a Markdown": recibe ese texto corrupto y devuelve Markdown limpio, preservando literalmente cifras, identificadores y bloques de codigo, sin comentarios ni envoltorios de codigo alrededor de la respuesta. Con 1.543.714.304 parametros, licencia Apache 2.0 y pesos en `safetensors` (bf16) y GGUF (Q8_0 y Q4_K_M), puede ejecutarse en CPU en un portatil, lo que lo hace atractivo para procesar corpus documentales a bajo coste.

Su relevancia actual es practica: frente a heuristicas de regex o al modelo base en zero-shot, el checkpoint publicado alcanza un 96,6 % de puntuacion compuesta en un benchmark out-of-distribution de PDFs reales y un 98,3 % in-distribution, con una fidelidad numerica del 95,5 % y 99,3 % respectivamente. El checkpoint publicado es el de SFT, seleccionado automaticamente mediante validacion frente a una variante con DPO adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2, base Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 (1,5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; los ejemplos de despliegue usan `n_ctx=4096` |
| Tipos de cuantizacion | bf16 (safetensors), Q8_0 (GGUF), Q4_K_M (GGUF) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16 fusionado) y GGUF |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-1.5B-Instruct`, un transformer decoder-only de 1,5B parametros, y se somete a ajuste fino supervisado sobre un dataset propio de la tarea: documentos Markdown reales de multiples dominios junto con extracciones de ida y vuelta `ReportLab -> pypdf` en configuracion de una columna, dos columnas y tablas. El entrenamiento se realizo con un pipeline de validacion con "gating" automatico, que comparo checkpoints y selecciono el de SFT puro como publicado; existe tambien una variante SFT + RPO-DPO que no mejoro la puntuacion compuesta y no se publico.

La innovacion tecnica no reside en la arquitectura, sino en la formulacion de la tarea: el modelo se instruye como motor determinista de restauracion, con un prompt de sistema que exige reconstruir Markdown fiel, preservar verbatim cada hecho, numero, identificador y bloque de codigo, y devolver exclusivamente el Markdown restaurado sin comentarios ni vallas de codigo. Los ejemplos de generacion usan decodificacion greedy (`do_sample=False`), coherente con el caracter determinista de la tarea. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni el uso de RLHF.

## Capacidades

- Restauracion de texto corrupto procedente de extraccion de PDF o de OCR a Markdown bien estructurado.
- Reconstruccion de jerarquia de encabezados (`## 3.1 Overview`), parrafos y listas.
- Reparacion de palabras partidas por guiones y de saltos de linea espurios.
- Eliminacion de "furniture" de pagina: cabeceras, pies, numeracion de pagina y marcas de confidencialidad.
- Preservacion verbatim de cifras, identificadores, importes y bloques de codigo (fidelidad numerica del 95,5 % OOD y 99,3 % in-distribution).
- Reconstruccion de tablas y de contenido en maquetacion a dos columnas.
- Salida sin envoltorios: no anade vallas de codigo ni texto explicativo alrededor del resultado (100 % wrapper-free en los benchmarks).
- Soporte de plantilla de chat (`apply_chat_template`) con roles system y user.
- Generacion de texto conversacional heredada del modelo base, aunque no es el proposito declarado.
- No dispone de vision, audio, tool calling ni modo de razonamiento extendido.

## Casos de uso

- Ingesta para pipelines RAG: el modelo se coloca entre el extractor (pypdf, pdfplumber, OCR) y el troceador, de modo que los chunks que llegan al indice vectorial tienen encabezados correctos y carecen de cabeceras de pagina repetidas, lo que mejora la precision de recuperacion.
- Limpieza de corpus cientificos y tecnicos: documentos de ar5iv o informes con formulas, cifras y referencias se normalizan a Markdown fiel, manteniendo identificadores y valores numericos sin alteraciones.
- Procesamiento masivo en CPU: al ser un modelo de 1,5B con versiones GGUF Q4_K_M y Q8_0, puede ejecutarse con Ollama o `llama-cpp-python` sobre portatiles o servidores sin GPU para reprocesar lotes de PDFs.
- Digitalizacion de informes financieros y facturas: la fidelidad numerica del 95,5 % en datos OOD permite reconstruir importes, codigos y tablas con un riesgo controlado de alteracion de cifras.
- Normalizacion de documentacion tecnica con bloques de codigo: el modelo preserva bloques de codigo y referencias de version, util para bases de conocimiento de producto.
- Extraccion de articulos a dos columnas: la evaluacion incluye round-trips reales de pypdf en dos columnas, por lo que es adecuado para revistas y actas de congreso.
- Preprocesado de contratos y expedientes: la eliminacion de marcas de confidencialidad y numeracion de pagina (99,2 % en ambos benchmarks) deja el texto listo para revision y busqueda.

## Benchmarks y rendimiento

Hard out-of-distribution real-PDF benchmark (`test_ood`), sobre documentos ar5iv no vistos, cabeceras y pies no vistos y round-trips reales de pypdf a dos columnas:

| Sistema | Edit Sim (1-CER) | Fidelidad numerica e IDs | Markdown Struct F1 | Eliminacion de furniture | Wrapper-free | Compuesta |
|---|---:|---:|---:|---:|---:|---:|
| Entrada corrupta bruta | 94,5 % | 81,9 % | 7,0 % | 36,2 % | 100,0 % | 68,6 % |
| Baseline heuristico con regex | 96,2 % | 88,0 % | 5,8 % | 65,0 % | 100,0 % | 73,3 % |
| Qwen2.5-1.5B-Instruct base (zero-shot) | 84,2 % | 53,1 % | 40,5 % | 83,8 % | 20,0 % | 61,2 % |
| Restorer bf16 SFT (publicado) | 97,8 % | 95,5 % | 92,9 % | 99,2 % | 100,0 % | 96,6 % |
| Restorer bf16 SFT + RPO-DPO | 98,5 % | 95,9 % | 91,0 % | 99,2 % | 100,0 % | 96,6 % |

In-distribution held-out benchmark (`test`):

| Sistema | Edit Sim (1-CER) | Fidelidad numerica e IDs | Markdown Struct F1 | Eliminacion de furniture | Wrapper-free | Compuesta |
|---|---:|---:|---:|---:|---:|---:|
| Entrada corrupta bruta | 93,4 % | 87,4 % | 30,4 % | 45,4 % | 100,0 % | 75,2 % |
| Baseline heuristico con regex | 95,2 % | 90,5 % | 23,5 % | 73,8 % | 100,0 % | 78,0 % |
| Qwen2.5-1.5B-Instruct base (zero-shot) | 78,8 % | 79,2 % | 28,8 % | 84,8 % | 18,4 % | 63,5 % |
| Restorer bf16 SFT (publicado) | 98,9 % | 99,3 % | 94,9 % | 99,2 % | 100,0 % | 98,3 % |
| Restorer bf16 SFT + RPO-DPO | 98,9 % | 99,3 % | 94,3 % | 98,0 % | 100,0 % | 98,1 % |

La mayor ganancia frente al baseline de regex se concentra en la estructura Markdown (de 5,8 % a 92,9 % en OOD) y en la eliminacion de cabeceras y pies (de 65,0 % a 99,2 %). No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: alrededor de 3,1 GB solo para pesos, mas cache KV y activaciones; en la practica, unos 4-6 GB con contexto de 4K.
- GGUF Q8_0: aproximadamente 1,6-1,7 GB de pesos; GGUF Q4_K_M: aproximadamente 1,0-1,1 GB.
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas (RTX 3060, RTX 4060, RTX 4090) para bf16; las versiones GGUF caben en GPUs de 2-4 GB o incluso en CPU.
- Cabe en GPU consumer sin problema, y en CPU con Ollama o `llama-cpp-python` en un portatil.
- Opciones de despliegue documentadas: Ollama (`ollama run hf.co/Jbed/pdf-markdown-restorer-1.5b:Q4_K_M`), Transformers con `device_map="auto"` y `torch_dtype="auto"`, y `llama-cpp-python` con `n_ctx=4096`. El tag `endpoints_compatible` sugiere compatibilidad con Inference Endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. La decodificacion greedy recomendada (`do_sample=False`) y el tamano reducido del modelo apuntan a una generacion rapida, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jbed/pdf-markdown-restorer-1.5b | 1,5B | no disponible (ejemplos con 4096) | Restauracion PDF/OCR a Markdown | Apache 2.0 | HF Hub, GGUF, Ollama |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5B | no disponible en la informacion | Instrucciones generales | Apache 2.0 | HF Hub |
| Baseline heuristico con regex | no aplica | no aplica | Reglas de texto | no aplica | Codigo propio |
| Modelos OCR/VLM de proposito general | no disponible | no disponible | Vision-lenguaje | variable | variable |

Frente al modelo base, el restorer mejora la puntuacion compuesta OOD de 61,2 % a 96,6 % y la estructura Markdown de 40,5 % a 92,9 %, a igualdad de parametros y licencia. Frente a un baseline de regex, gana 23,3 puntos compuestos en OOD gracias a la reconstruccion estructural, aunque el regex mantiene una similitud de edicion ligeramente superior en algunos casos (96,2 % frente a 97,8 % en OOD, donde el restorer tambien gana). No se dispone de comparativas con otros modelos especializados en restauracion de Markdown.

## Limitaciones y advertencias

- Solo soporta ingles; el texto en otros idiomas no esta cubierto por el entrenamiento declarado.
- La fidelidad numerica es del 95,5 % en OOD, lo que implica que aproximadamente 1 de cada 20 cifras o identificadores puede alterarse en documentos fuera de distribucion; en dominios sensibles (finanzas, salud, legal) conviene validar la salida.
- Riesgo de alucinacion inherente a un modelo generativo: aunque la tarea es determinista y se recomienda decodificacion greedy, no hay garantia formal de que el contenido reconstruido sea identico al original.
- La longitud de contexto no esta documentada en la model card; los ejemplos usan 4096 tokens, por lo que documentos largos deben trocearse antes de la restauracion.
- El modelo esta especializado en una unica tarea; su uso como asistente general o para generacion de codigo sera inferior al del Qwen2.5-1.5B-Instruct original.
- La licencia Apache 2.0 permite uso comercial, pero al derivar de Qwen2.5 conviene revisar tambien las condiciones del modelo base.
- El repositorio ocupa 11,5 GB, muy por encima del tamano de los pesos, por lo que la descarga completa incluye artefactos adicionales (figuras, checkpoints); para produccion conviene descargar solo el fichero necesario.
- El checkpoint publicado es el de SFT, no el de SFT + RPO-DPO; la variante DPO no mejoro la puntuacion compuesta y no esta disponible como peso.
- No hay datos publicados de latencia, throughput ni consumo de VRAM medido, por lo que las estimaciones de hardware son calculos a partir del tamano de los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jbed/pdf-markdown-restorer-1.5b
- Demo interactiva (Space en CPU): https://huggingface.co/spaces/Jbed/pdf-markdown-restorer
- Dataset de benchmark y entrenamiento: https://huggingface.co/datasets/Jbed/pdf-ocr-markdown-bench
- Codigo de entrenamiento y notebook de Colab: https://github.com/JBed/pdf-markdown-restorer
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
