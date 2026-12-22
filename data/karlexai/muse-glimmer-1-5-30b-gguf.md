# KarLexAI/Muse-Glimmer-1.5-30B-GGUF

## Resumen

Muse-Glimmer-1.5-30B-GGUF es la publicacion de KarLexAI de una familia de cuantizaciones GGUF de baja precision (2 bits con mezcla de tipos) del modelo base meta-models/Muse-Glimmer-1.5-30B, un transformer denso de 30B parametros con capacidad de vision (pipeline image-text-to-text). El autor denomina a esta familia "KLX2" y su propuesta es ofrecer archivos del mismo tamano y consumo de memoria que los archivos dinamicos de Unsloth, pero con menor divergencia KL respecto al modelo BF16 original.

El modelo resuelve el problema de desplegar un modelo de 30B con vision y razonamiento en hardware de consumo: los archivos IQ2 ocupan entre 10,74 GB y 12,25 GB, lo que permite ejecutarlo con llama.cpp en GPUs de 12-16 GB. La relevancia actual radica en la metodologia de evaluacion publicada: divergencia KL por conjuntos de datos, intervalos de confianza por bootstrap emparejado y tareas de accuracy, tool calling, contexto largo y vision, con comparacion directa frente a las cuantizaciones de Unsloth.

Los pesos completos del modelo base suman 27.854.794.240 parametros segun los metadatos del Hub, y el repositorio ocupa 38,4 GB en total. La licencia declarada es Apache 2.0, aunque la model card menciona tambien una "Usage Policy" adicional en la insignia de licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con vision (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 27.854.794.240 (metadatos del Hub); el nombre del modelo indica 30B |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 128K tokens evaluados en la model card; ejemplo de ejecucion con `-c 32768` |
| Tipos de cuantizacion | IQ2_XXS, IQ2_XS, IQ2_M (mezcla de tipos de 2, 3 y 4 bits por tensor, con imatrix) |
| Idiomas soportados | No disponibles (la evaluacion KL cubre ingles, chino, japones y frances) |
| Licencia | Apache 2.0 (la insignia de la model card menciona "Apache-2.0 + Usage Policy") |
| Formato de pesos | GGUF (llama.cpp); proyector de vision mmproj en BF16 |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de aproximadamente 30B parametros con capacidad multimodal de entrada (imagen y texto), segun el pipeline image-text-to-text y la existencia de un proyector de vision separado (mmproj). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona un "reasoning effort" configurable mediante `chat_template_kwargs`, lo que indica que el modelo base fue entrenado con modo de razonamiento y etiquetas think.

La innovacion tecnica de esta publicacion no esta en el modelo base, sino en el proceso de cuantizacion: cada archivo KLX2 replica exactamente los tipos por tensor de los archivos dinamicos de Unsloth del mismo nombre, de modo que el tamano y el uso de memoria son identicos, pero se reduce la divergencia KL respecto al BF16. La cuantizacion emplea imatrix y se evalua con `llama-perplexity --kl-divergence` sobre 11 conjuntos de datos (Wikipedia, chat, codigo Python, matematicas, tool use, Wikipedia en chino, japones y frances, texto web, chat multilingue y libros de 32K tokens).

## Capacidades

- Generacion de texto conversacional y razonamiento con esfuerzo configurable (reasoning effort).
- Razonamiento matematico y de sentido comun evaluado con GSM8K, MATH-500, CRUXEval-O y MMLU-Pro.
- Generacion y comprension de codigo (evaluado en el conjunto de codigo Python y CRUXEval-O).
- Tool calling / function calling, evaluado con BFCL v3 AST.
- Contexto largo: recuperacion tipo needle y seguimiento de variables a 32K, 64K y 128K tokens.
- Vision: comprension de graficos, documentos y texto en imagenes (ChartQA, DocVQA, TextVQA) mediante el proyector mmproj.
- Capacidades multilingues parciales: la evaluacion KL incluye chino, japones y frances, aunque no se declara una lista oficial de idiomas.
- Soporte de agentes y razonamiento multi-paso implícito en el modo de razonamiento y el tool calling.
- Compatible con endpoints (`endpoints_compatible`) y con llama-server/llama.cpp con plantilla Jinja (`--jinja`).

## Casos de uso

- Despliegue local de un modelo de 30B con vision en GPU de consumo: los archivos IQ2 (10,74-12,25 GB) permiten ejecutar el modelo con llama.cpp en GPUs de 12-16 GB, algo inviable con el BF16 original.
- Asistente multimodal de documentacion: con el proyector mmproj se pueden procesar capturas de documentos y graficos (DocVQA, ChartQA) para extraer y resumir informacion en flujos de trabajo locales.
- Agentes con tool calling: el modelo mantiene 90,50-92,25 puntos en BFCL v3 AST en las cuantizaciones IQ2, por lo que es adecuado para pipelines de agentes que invocan funciones y APIs.
- Analisis de contexto largo: la evaluacion muestra 100,00 de acierto en recuperacion needle y seguimiento de variables a 32K, 64K y 128K tokens, util para resumir libros o expedientes extensos.
- Generacion de codigo asistida en entornos sin GPU de datacenter: la precision en tareas de codigo y matematicas se mantiene cercana al BF16 (94,00-95,25 de accuracy global), apta para autocompletado y revision de codigo en local.
- Razonamiento matematico y resolucion de problemas: GSM8K y MATH-500 forman parte de la evaluacion de accuracy, lo que respalda su uso en tutoria o verificacion de calculos.
- Chat multilingue local: la evaluacion KL cubre chino, japones y frances, por lo que puede usarse en atencion al cliente o traduccion asistida en esos idiomas, con cautela por la falta de lista oficial de idiomas.

## Benchmarks y rendimiento

Datos de la model card (mayor es mejor; mismas condiciones para todos los archivos):

| Archivo | Accuracy | Tool calling | Long context | Vision |
|---|---|---|---|---|
| BF16 | 95,50 | 91,25 | 100,00 | 79,07 |
| KLX2-IQ2_XXS / UD-IQ2_XXS | 94,00 / 94,33 | 90,50 / 91,00 | 100,00 / 100,00 | 79,65 / 79,28 |
| KLX2-IQ2_XS / UD-IQ2_XS | 94,58 / 94,33 | 92,25 / 91,25 | 100,00 / 100,00 | 79,72 / 79,64 |
| KLX2-IQ2_M / UD-IQ2_M | 95,25 / 95,00 | 90,75 / 90,75 | 100,00 / 100,00 | 77,94 / 79,62 |

Divergencia KL frente a BF16 (menor es mejor):

| Archivo | Tamano | KL KLX2 | KL Unsloth | Diferencia |
|---|---|---|---|---|
| IQ2_XXS | 10,74 GB | 0,0650 | 0,0747 | -12,9% [-13,7, -12,2] |
| IQ2_XS | 11,51 GB | 0,0487 | 0,0545 | -10,6% [-11,5, -9,6] |
| IQ2_M | 12,25 GB | 0,0417 | 0,0477 | -12,6% [-13,5, -11,7] |

Notas de la evaluacion: accuracy sobre GSM8K, MATH-500, CRUXEval-O y MMLU-Pro (75 preguntas cada uno, 4 muestras); tool calling con BFCL v3 AST (200 items, 2 muestras); contexto largo con needle retrieval y variable tracking a 32K/64K/128K (50 items cada uno); vision con 100 ChartQA, 100 DocVQA (ANLS) y 100 TextVQA. Ninguna diferencia de tarea entre KLX2 y Unsloth del mismo tamano es estadisticamente significativa (bootstrap emparejado al 95%). La mayor brecha frente a Unsloth es vision en IQ2_M (-1,68 [-4,09, +0,63]), principalmente por DocVQA (94,15 frente a 97,53). En codigo, IQ2_XXS e IQ2_XS son ligeramente peores que Unsloth (0,0432 frente a 0,0425 y 0,0311 frente a 0,0308).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 11-13 GB para los archivos IQ2 (10,74-12,25 GB de pesos) mas overhead de contexto KV; con contexto de 32K el consumo crece de forma apreciable.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 4080/4070 Ti (16 GB) para IQ2_XS/IQ2_M con contexto moderado; GPUs de 12 GB (RTX 3060 12 GB, RTX 4070) para IQ2_XXS con contexto reducido. Para contexto de 128K se recomienda A100/H100 o GPUs de 24 GB o mas.
- Cabe en GPU de consumo: si, en las gamas de 12-16 GB con las cuantizaciones IQ2 y contexto limitado.
- Opciones de despliegue: llama.cpp y llama-server (comando de ejemplo en la model card con `-ngl 99 -c 32768 --jinja`), descarga via `hf download`; compatible con endpoints. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles. Se requiere una build de llama.cpp de diciembre de 2026 para el proyector de vision (commit `18e1bd7e5` en las pruebas de tareas; `59b716523` para KL).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B KLX2 (esta ficha) | ~27,9B (30B nominal) | Hasta 128K evaluados | KL 0,0417-0,0650; accuracy 94,00-95,25 en IQ2 | Apache 2.0 + Usage Policy | GGUF en Hugging Face |
| Muse-Glimmer-1.5-30B Unsloth Dynamic (UD-IQ2) | ~27,9B | Hasta 128K evaluados | KL 0,0477-0,0747; accuracy 94,33-95,00 | Apache 2.0 | GGUF en Hugging Face |
| Muse-Glimmer-1.5-30B BF16 (modelo base) | ~27,9B | Hasta 128K evaluados | KL 0 (referencia); accuracy 95,50 | Apache 2.0 | Pesos en Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 2 bits introduce degradacion frente al BF16: la accuracy cae hasta 1,50 puntos en IQ2_XXS (94,00 frente a 95,50) y la vision en IQ2_M baja a 77,94 frente a 79,07 del BF16.
- En codigo, IQ2_XXS e IQ2_XS tienen divergencia KL ligeramente superior a los archivos equivalentes de Unsloth, aunque la diferencia no es significativa.
- La model card no declara lista oficial de idiomas ni sesgos conocidos; la evaluacion multilingue se limita a chino, japones y frances en divergencia KL.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el modo de razonamiento puede aumentar la longitud de las respuestas y el consumo de tokens.
- La licencia es Apache 2.0 pero la insignia menciona una "Usage Policy" adicional cuyo contenido no se detalla; conviene revisarla antes de uso comercial.
- El proyector de vision requiere una build reciente de llama.cpp (diciembre de 2026) y un archivo mmproj separado; sin el, el modelo solo procesa texto.
- El contexto de 128K solo se ha evaluado con tareas de recuperacion; el uso real con contextos muy largos exige VRAM adicional para la cache KV.
- El repositorio tiene pocas descargas (65) y 0 likes en el momento de la consulta, por lo que la validacion por la comunidad es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/KarLexAI/Muse-Glimmer-1.5-30B-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Archivo KLX2-IQ2_XXS: https://huggingface.co/KarLexAI/Muse-Glimmer-1.5-30B-GGUF/blob/main/Muse-Glimmer-1.5-30B-KLX2-IQ2_XXS.gguf
- Archivo KLX2-IQ2_XS: https://huggingface.co/KarLexAI/Muse-Glimmer-1.5-30B-GGUF/blob/main/Muse-Glimmer-1.5-30B-KLX2-IQ2_XS.gguf
- Archivo KLX2-IQ2_M: https://huggingface.co/KarLexAI/Muse-Glimmer-1.5-30B-GGUF/blob/main/Muse-Glimmer-1.5-30B-KLX2-IQ2_M.gguf
