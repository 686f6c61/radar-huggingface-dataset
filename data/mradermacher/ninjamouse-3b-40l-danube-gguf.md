# mradermacher/NinjaMouse-3B-40L-danube-GGUF

## Resumen

NinjaMouse-3B-40L-danube-GGUF es la version cuantizada en formato GGUF del modelo trollek/NinjaMouse-3B-40L-danube, un modelo de lenguaje de aproximadamente 2.942 millones de parametros (etiquetado como 3B) afinado para instrucciones y generacion de codigo. La cuantizacion la realiza mradermacher, un conocido publicador de versiones GGUF de modelos open source, y ofrece un abanico de cuantizaciones que va desde Q2_K (1,2 GB) hasta f16 (6,0 GB), lo que permite ejecutar el modelo en hardware muy modesto.

El modelo base fue entrenado sobre una mezcla extensa de datasets de instrucciones, codigo, matematicas y ciencia (entre ellos Capybara, Alpaca-GPT4, Glaive Code Assistant, Open-Platypus, airoboros-3.2, MathInstruct, Synthia-v1.3 y varios conjuntos de camel-ai y WhiteRabbitNeo). Su licencia Apache 2.0 y su reducido tamano lo convierten en una opcion atractiva para despliegues locales, prototipado rapido y entornos con recursos limitados donde no es viable un modelo de mayor escala.

La ficha se centra en la version GGUF publicada por mradermacher, si bien las capacidades descritas derivan del modelo base. No se dispone de informacion publicada sobre benchmarks, longitud de contexto exacta ni detalles de la arquitectura interna mas alla de lo que indican los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles internos no disponibles; 40 capas segun el nombre del modelo) |
| Parametros totales | 2.942.773.760 (~2,94B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); modelo base en safetensors/transformers |
| Tamano del repo | 26,1 GB (todas las cuantizaciones) |
| Modelo base | trollek/NinjaMouse-3B-40L-danube |
| Libreria | transformers |
| Etiquetas | code, art, conversational, endpoints_compatible |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura transformer de aproximadamente 2,94 mil millones de parametros, con 40 capas segun la nomenclatura "40L" del identificador. No se dispone de informacion detallada sobre el tipo de atencion (estandar o lineal), la dimension de embeddings, el numero de cabezas de atencion ni la funcion de activacion empleada. El modelo esta orientado a conversacion e instrucciones ("conversational" en los tags) y se distribuye bajo licencia Apache 2.0.

El afinamiento se realizo sobre una mezcla muy amplia de datasets publicos de instrucciones, codigo, matematicas y ciencia. Entre los conjuntos citados en la model card figuran: Weyaxi/sci-datasets, LDJnr/Capybara, vicgalle/alpaca-gpt4, glaiveai/glaive-code-assistant, garage-bAInd/Open-Platypus, abacusai/SystemChat, TIGER-Lab/MathInstruct, jondurbin/airoboros-3.2, teknium/GPTeacher-General-Instruct, m-a-p/Code-Feedback, m-a-p/CodeFeedback-Filtered-Instruction, ajibawa-2023/Python-Code-23k-ShareGPT, TinyPixel/claude_multiround_chat_1k, derek-thomas/ScienceQA, WhiteRabbitNeo/WRN-Chapter-1 y WRN-Chapter-2, migtissera/Synthia-v1.3, camel-ai/physics, chemistry, math y biology, ajibawa-2023/Code-74k-ShareGPT y causal-lm/auto_cot. No se detalla el numero total de tokens de entrenamiento, la composicion porcentual ni si se aplico RLHF, DPO o alguna otra tecnica de alineacion. La cuantizacion GGUF la realiza mradermacher mediante conversion desde el modelo base en transformers, con version de cuantizacion 2 y tensor de salida cuantizado.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte para dialogos multi-turno (el dataset TinyPixel/claude_multiround_chat_1k sugiere entrenamiento en conversaciones de varios turnos).
- Generacion y asistencia de codigo, respaldada por datasets como Glaive Code Assistant, Code-Feedback, Python-Code-23k y Code-74k.
- Razonamiento matematico y cientifico, con datasets como MathInstruct, ScienceQA y los conjuntos de camel-ai (fisica, quimica, matematicas, biologia).
- Razonamiento paso a paso (cadena de pensamiento) gracias a la inclusion de auto_cot.
- Instrucciones generales y seguimiento de system prompts (SystemChat, Open-Platypus, airoboros).
- Capacidad conversacional y de asistencia general en dominios variados (Synthia, Capybara, GPTeacher).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no documentado explicitamente, aunque el entrenamiento en auto_cot y Code-Feedback sugiere cierta capacidad de razonamiento encadenado.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Asistente de programacion local: el modelo puede generar fragmentos de codigo y explicar soluciones en entornos de desarrollo integrados (IDE) o editores ligeros, ejecutandose en cuantizaciones Q4_K_M (1,9 GB) sobre portatiles con GPU integrada o CPU.
- Prototipado rapido de chatbots: gracias a su entrenamiento conversacional (Capybara, Synthia, SystemChat), sirve para construir asistentes de chat de dominio general en ingles con un coste de hardware minimo.
- Tutoria educativa en ciencias y matematicas: los datasets de ScienceQA, MathInstruct y camel-ai permiten usar el modelo como apoyo en explicaciones de fisica, quimica, biologia y matematicas a nivel escolar o universitario basico.
- Generacion de scripts y automatizacion: con cuantizaciones Q5_K_M o Q6_K (2,2-2,5 GB) se puede desplegar en un servidor modesto para generar scripts de shell, Python o utilidades de automatizacion.
- Razonamiento encadenado en tareas de analisis: el entrenamiento con auto_cot permite usarlo en tareas que requieren descomponer un problema en pasos, como analisis de requisitos o resolucion de problemas logicos sencillos.
- Evaluacion y experimentacion academica: por su licencia Apache 2.0 y su reducido tamano, es adecuado como modelo de referencia en investigacion sobre cuantizacion, ajuste fino o comparativas de rendimiento en hardware consumer.
- Despliegue en edge computing: las cuantizaciones Q2_K y Q3_K_S (1,2-1,4 GB) permiten ejecutar el modelo en dispositivos con 2-4 GB de RAM, como Raspberry Pi de gama alta o mini-PCs, para tareas de generacion de texto offline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,2 GB (Q2_K) y 6,0 GB (f16) solo para los pesos; anadir aproximadamente 0,5-1 GB adicionales para el contexto KV cache segun la longitud de contexto.
- GPU recomendadas: cualquier GPU consumer moderna con 4-8 GB de VRAM es suficiente. Una RTX 3060 (12 GB), RTX 4060 (8 GB), RTX 4090 (24 GB) o incluso GPUs integradas con 4 GB pueden ejecutar las cuantizaciones Q4_K_M o Q5_K_M con holgura. En entornos de servidor, A100 o H100 no son necesarias; el modelo es demasiado pequeno para aprovecharlas.
- Cabe en consumer GPU: si, en practicamente cualquier GPU consumer con 4 GB o mas de VRAM usando Q4_K_M (1,9 GB) o Q5_K_M (2,2 GB). Tambien es ejecutable en CPU pura con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, KoboldCpp, y cualquier runtime compatible con GGUF. Tambien puede cargarse con transformers si se usa el modelo base en safetensors.
- Latencia y throughput estimados: no disponible en la informacion proporcionada. En la practica, un modelo de ~3B en Q4_K_M sobre una GPU consumer moderna suele generar decenas de tokens por segundo, pero no hay cifras oficiales publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| NinjaMouse-3B-40L-danube-GGUF | ~2,94B | No disponible | Apache 2.0 | GGUF | Afinado en instrucciones, codigo y ciencia; solo ingles |
| Llama 3.2 3B Instruct | 3,2B | 128K (segun documentacion oficial de Meta) | Llama 3.2 Community License | GGUF, safetensors | Multilingue, ampliamente soportado, licencia restrictiva para >700M usuarios |
| Qwen 2.5 3B Instruct | 3,1B | 32K (segun documentacion oficial de Alibaba) | Apache 2.0 | GGUF, safetensors | Multilingue, buen rendimiento en codigo y matematicas |
| Phi-3 Mini (3,8B) | 3,8B | 128K (segun documentacion de Microsoft) | MIT | GGUF, safetensors | Enfoque en razonamiento y codigo, contexto largo |

La comparativa se basa en datos publicos de los modelos alternativos; NinjaMouse no publica cifras de contexto ni benchmarks, por lo que la comparacion de rendimiento no puede establecerse con rigor. La principal ventaja de NinjaMouse frente a alternativas es su licencia Apache 2.0 sin restricciones de usuarios y su amplia disponibilidad de cuantizaciones GGUF.

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado sesgos especificos, pero al entrenarse sobre datasets publicos de instrucciones en ingles es probable que herede sesgos de dichos conjuntos.
- Riesgo de alucinacion: como cualquier modelo de ~3B, la probabilidad de alucinacion es significativa, especialmente en tareas de conocimiento factual o razonamiento complejo.
- Limitaciones de contexto o idioma: el modelo solo soporta ingles segun los metadatos; no se recomienda su uso en castellano u otros idiomas. La longitud de contexto no esta documentada, lo que dificulta planificar aplicaciones con ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial sin restricciones significativas, pero conviene verificar las licencias de los datasets de entrenamiento (algunos, como los de WhiteRabbitNeo o Synthia, pueden tener condiciones propias que afecten a la distribucion derivada).
- Caveats para produccion: el modelo no documenta soporte de tool calling, agentes ni contextos largos; su tamano reducido limita la calidad en tareas complejas. La ausencia de benchmarks publicados impide garantizar su rendimiento frente a alternativas. El repo GGUF ocupa 26,1 GB en total por incluir todas las cuantizaciones, pero cada archivo individual es pequeno.
- El modelo esta etiquetado con "art" y "code", lo que sugiere un enfoque mixto creativo-tecnico; sin embargo, no hay documentacion sobre calidad en generacion creativa.
- La fecha de actualizacion del repo (2026-12-22) es posterior a la fecha de creacion (2024-12-31); no se detalla que cambios se introdujeron.

## Enlaces

- Hugging Face (version GGUF): https://huggingface.co/mradermacher/NinjaMouse-3B-40L-danube-GGUF
- Modelo base: https://huggingface.co/trollek/NinjaMouse-3B-40L-danube
- Cuantizaciones imatrix (i1-GGUF): https://huggingface.co/mradermacher/NinjaMouse-3B-40L-danube-i1-GGUF
- Pagina de resumen de cuantizaciones: https://hf.tst.eu/model#NinjaMouse-3B-40L-danube-GGUF
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
