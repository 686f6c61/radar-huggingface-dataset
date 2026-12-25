# ggufvault/Nanbeige4.3-3B-Chiseled-GGUF

## Resumen

Nanbeige4.3-3B-Chiseled-GGUF es un repositorio de pesos cuantizados en formato GGUF (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generados con llama.cpp a partir de WarCollarIndustries/Nanbeige4.3-3B-Chiseled, que a su vez deriva de Nanbeige/Nanbeige4.3-3B. El modelo base es un transformer causal de 4,17 mil millones de parametros con una ventana de contexto maxima de 524.288 tokens y plantilla de chat ChatML (Qwen / thinking-ready). Lo publica el usuario ggufvault, especializado en conversiones cuantizadas para ejecucion local.

El problema que resuelve es doble. Por un lado, permite desplegar un modelo de 4,17B de parametros en hardware de consumo mediante cuantizacion estatica K-Quant. Por otro, la variante "Chiseled" del modelo base esta optimizada para razonamiento eficiente: segun las cifras del autor, reduce un 51,5% los fallos por limite de tokens, acorta las respuestas un 31,3% y mejora la precision un 2,63 puntos porcentuales en un conjunto combinado de 5 suites (2.691 items), lo que se traduce en aproximadamente un 50% mas de respuestas correctas por token generado.

Es relevante ahora porque combina un contexto de 512K tokens con un tamano de 4,17B que cabe en GPUs consumer de 8-24 GB tras cuantizacion, y porque esta etiquetado para casos de uso agenticos, codigo y matematicas, un nicho donde el coste por token generado importa tanto como la precision bruta. La licencia Apache 2.0 elimina las fricciones habituales para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NanbeigeForCausalLM (transformer causal decoder-only) |
| Parametros totales | 4.169.800.704 (4,17B) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | 524.288 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quant); variantes iQuant IQ4_NL, IQ4_XS, IQ3_M en repositorio separado |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (pesos originales del modelo base en safetensors, segun el campo base_model del Hub) |

Datos adicionales de la ficha del Hub: tamano del repositorio 14,4 GB, pipeline text-generation, biblioteca transformers, etiquetas de runtime llama.cpp, Ollama, LM Studio, Jan y Open WebUI. Defaults de muestreo del `generation_config.json`: temperature 0,6, top_p 0,95, top_k 20.

## Arquitectura y entrenamiento

El modelo sigue la arquitectura NanbeigeForCausalLM, un transformer causal decoder-only de 4,17B de parametros. La model card del repositorio GGUF no documenta el numero de cabezas de atencion, dimensiones de capa, mecanismo de atencion (estandar o lineal), ni si emplea decodificacion especulativa. Tampoco detalla el numero de tokens de entrenamiento ni la composicion del dataset original de Nanbeige. Lo que si se indica es la plantilla de chat ChatML con soporte para etiquetas think, heredada de WarCollarIndustries/Nanbeige4.3-3B-Chiseled y compatible con `--jinja` en llama.cpp.

La informacion disponible sobre entrenamiento se refiere al proceso de la variante "Chiseled", no al modelo base. El autor reporta una comparativa FP16 entre Nanbeige4.3-3B y Nanbeige4.3-3B-Chiseled sobre 2.691 items: los fallos por limite de tokens bajan de 270 a 131, la longitud media de respuesta cae de 2.675,7 a 1.838,5 tokens y los tokens por respuesta correcta pasan de 3.237,6 a 2.155,7. No se especifica si el ajuste fue via RLHF, DPO, SFT o una combinacion. Para la cuantizacion, ggufvault empleo el corpus de calibracion `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` y `iamtarun/python_code_instructions_18k_alpaca`, es decir, una mezcla estratificada de chat multi-turno, tool calling, cadena de pensamiento matematica y codigo.

## Capacidades

- Generacion de texto conversacional multi-turno con ventana de contexto de hasta 524.288 tokens.
- Razonamiento y math: el modelo base reporta 90,0% en AIME (60 items) y 66,73% en un conjunto externo que incluye MATH-500, MBPP+ y Olympiad Phys.
- Generacion de codigo: 92,7% en HumanEval (164 problemas) con el modelo FP16.
- Soporte de agentes y razonamiento multi-paso: el repositorio esta etiquetado como "agentic" y el autor reporta mejora en conjuntos de repositorios ML multi-turno (59,86% frente a 48,59% del base en 142 items).
- Tool calling / function calling: presente en la composicion del corpus de calibracion y en la plantilla ChatML; la model card no detalla el formato exacto de llamada a herramientas.
- Modo de razonamiento: plantilla ChatML descrita como "Thinking-Ready", con soporte de etiquetas think.
- Capacidades multilingues: ingles y chino.
- Instrucciones y adherencia: 84,0% en IFEval (200 items) con la variante Chiseled FP16.
- No se documentan capacidades de vision, audio ni multimodalidad.

## Casos de uso

- Asistente de codigo en local: el modelo alcanza 92,7% en HumanEval con pesos FP16 y las versiones Q5_K_M o Q6_K conservan la mayor parte de la calidad. Se puede integrar en un IDE mediante llama.cpp como servidor OpenAI-compatible y usarlo como autocompletado o generador de funciones.
- Agente de analisis de repositorios: la ventana de 524.288 tokens permite cargar ficheros completos o varios modulos en el prompt, y la etiqueta agentic junto con la plantilla ChatML facilicita ciclos de razonamiento multi-paso. El dato de 59,1% en conjuntos de repositorios ML hard multi-turno (22 items) lo situa como opcion para tareas de navegacion de codigo en local.
- Atencion al cliente en ingles o chino: con contexto largo y licencia Apache 2.0, se puede desplegar en entornos con requisitos de soberania o privacidad de datos usando Ollama en un servidor con una RTX 4090 o una A100.
- Generacion asistida de documentacion tecnica y resumen de documentos extensos: 512K tokens permiten procesar manuales, contratos o informes sin chunking agresivo; la reduccion del 31,3% en longitud media de respuesta ayuda a controlar el coste por consulta.
- Prototipado de pipelines agenticos con tool calling: al estar soportado en llama.cpp y Ollama, sirve como modelo de bajo coste para validar flujos de function calling antes de migrar a modelos mayores, gracias a los defaults de muestreo (temperature 0,6, top_p 0,95, top_k 20).
- Razonamiento matematico y cientifico offline: el 90% en AIME y el 73,23% en GPQA Diamond (198 items) lo hacen util para herramientas de resolucion de problemas en entornos sin conexion, usando la cuantizacion Q8_0 si hay VRAM suficiente.
- Educacion y tutoria bilingue ingles-chino: la plantilla ChatML y el soporte de etiquetas think permiten mostrar el razonamiento paso a paso en aplicaciones de estudio.

## Benchmarks y rendimiento

Las cifras siguientes corresponden al modelo base WarCollarIndustries/Nanbeige4.3-3B-Chiseled en FP16, antes de la cuantizacion, segun la propia model card del repositorio GGUF. No se han publicado resultados especificos para los ficheros Q8_0, Q6_K, Q5_K_M y Q4_K_M.

| Benchmark | Base (precision / fallos de cap / tokens medios) | Chiseled FP16 (precision / fallos de cap / tokens medios) | Variacion |
|---|---:|---:|---:|
| 5-Suite Combined (2.691 items) | 82,65% | 85,28% | +2,63 pp |
| Core 8-Bench (1.583) | 83,01% | 85,60% | +41 items |
| AIME (60) | 85,0% (13 c, 9.906 t) | 90,0% (6 c, 8.830 t) | -10,9% tokens |
| HumanEval (164) | 91,5% (10 c, 2.341 t) | 92,7% (8 c, 1.670 t) | -28,6% tokens |
| ARC-Challenge (319) | 94,4% (6 c, 502 t) | 95,9% (4 c, 300 t) | -40,2% tokens |
| MMLU-Pro (200) | 67,0% (42 c, 2.621 t) | 70,0% (22 c, 1.661 t) | -36,6% tokens |
| BBH (200) | 84,5% (15 c, 2.236 t) | 87,5% (2 c, 1.134 t) | -49,3% tokens |
| IFEval (200) | 75,0% (37 c, 2.396 t) | 84,0% (14 c, 1.723 t) | -28,1% tokens |
| TruthfulQA (200) | 77,0% (34 c, 1.675 t) | 76,5% (23 c, 1.037 t) | -38,1% tokens |
| GPQA Diamond 16K (198) | 71,72% (11.314 TPC) | 73,23% (9.033 TPC) | -20,2% TPC |
| ML Single-Turn Hard (102) | 45,1% (45 c) | 53,9% (22 c) | -21,8% tokens |
| Multi-Turn Hard ML Repos (22) | 31,8% | 59,1% | 1,86x tasa de acierto |
| Terminal-Bench ML (18) | 88,9% (5.214 t) | 94,4% (4.354 t) | -16,5% tokens |

Metricas agregadas del autor: 2.295 respuestas correctas sobre 2.691 (85,28%) frente a 2.224 (82,65%); fallos por limite de tokens reducidos de 270 a 131 (-51,5%); tokens por respuesta correcta de 3.237,6 a 2.155,7 (-33,4%, +50,2% respuestas por token); conjunto externo no visto de 1.028 items (MBPP+, MATH-500, Olympiad Phys): 65,37% frente a 66,73%.

## Requisitos de hardware

- VRAM estimada para inferencia, calculada a partir de los 4,17B de parametros del modelo base: aproximadamente 8,5-9 GB en Q8_0, 6,5-7 GB en Q6_K, 5,5-6 GB en Q5_K_M y 4,5-5 GB en Q4_K_M, mas la memoria de la cache KV, que crece de forma lineal con el contexto y puede dominar el consumo si se usa la ventana completa de 524.288 tokens.
- GPU recomendadas: A100 40/80 GB o H100 para contextos largos con cuantizaciones altas; RTX 4090 (24 GB) o RTX 3090 (24 GB) para Q8_0 con contexto medio-alto; RTX 4070 Ti / 4080 (16 GB) para Q6_K o Q5_K_M; RTX 3060 12 GB o RTX 4060 Ti 16 GB para Q4_K_M.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 8 GB o mas con Q4_K_M, y en 12 GB con Q5_K_M o Q6_K, siempre que el contexto se mantenga acotado o se use cuantizacion de cache KV.
- Opciones de despliegue: llama.cpp (runtime de referencia), Ollama, LM Studio, Jan, Open WebUI, y variantes iQuant disponibles en el repositorio ggufvault/Nanbeige4.3-3B-Chiseled-i1-GGUF. La compatibilidad con vLLM y TGI no esta documentada para estos ficheros GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada. La reduccion del 31,3% en longitud media de respuesta reportada por el autor sugiere un aumento proporcional de tokens de salida por segundo efectivos a igualdad de hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-Chiseled GGUF (Q4_K_M, este repo) | 4,17B | 524.288 tokens | 85,28% en 5-Suite Combined (cifra del modelo base FP16) | Apache 2.0 | Hugging Face, Ollama, llama.cpp, LM Studio |
| Nanbeige4.3-3B (base, sin Chiseled) | 4,17B (misma arquitectura) | 524.288 tokens (segun la variante Chiseled) | 82,65% en 5-Suite Combined | Apache 2.0 | Hugging Face |
| Nanbeige4.3-3B-Chiseled-i1-GGUF (ggufvault, iQuant) | 4,17B | 524.288 tokens | no disponible | Apache 2.0 | Hugging Face |
| Modelos alternativos de ~4B con GGUF | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada no incluye datos comparativos con modelos de terceros de tamano similar (por ejemplo, familias Qwen o Llama de 3-4B), por lo que no se puede construir una comparativa cuantitativa frente a ellos sin inventar cifras. La unica comparacion documentada es la del propio autor entre el modelo base y la variante Chiseled, recogida en la tabla de benchmarks.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card. Al estar entrenado principalmente en ingles y chino, es esperable un rendimiento inferior en castellano y en otros idiomas, aunque no se aportan datos.
- Riesgo de alucinacion: no se publican evaluaciones especificas de alucinacion. TruthfulQA se queda en 76,5% en la variante Chiseled, practicamente igual que el 77,0% del modelo base, y MMLU-Pro en 70,0%, lo que indica precision moderada en conocimiento factual.
- Contexto: la ventana anunciada de 524.288 tokens es la del formato, pero no se documenta la degradacion de calidad a longitudes extremas ni el coste de memoria de la cache KV a esa longitud.
- Cuantizacion: no se han publicado benchmarks de los ficheros Q8_0, Q6_K, Q5_K_M y Q4_K_M. Las cifras de rendimiento proceden del modelo FP16; hay que asumir perdida de calidad, creciente en las cuantizaciones mas bajas.
- Licencia: Apache 2.0 en este repositorio, permisiva para uso comercial. Conviene verificar que la cadena de dependencias (WarCollarIndustries/Nanbeige4.3-3B-Chiseled y Nanbeige/Nanbeige4.3-3B) mantiene la misma licencia.
- Caveats de produccion: el campo `library_name` del Hub es `transformers` pese a tratarse de ficheros GGUF, lo que puede confundir las herramientas de descarga automatica. La ficha del Hub no contiene el detalle completo de la plantilla de chat en el texto disponible; el autor indica que se copio del modelo base y que requiere `--jinja`, por lo que es necesario revisar el template real antes de integrar tool calling.
- El repositorio tiene 551 descargas y 0 likes en el momento de la consulta, lo que implica una validacion comunitaria muy limitada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Nanbeige4.3-3B-Chiseled-GGUF
- Modelo base cuantizado y ajustado: https://huggingface.co/WarCollarIndustries/Nanbeige4.3-3B-Chiseled
- Modelo upstream original: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Variantes iQuant: https://huggingface.co/ggufvault/Nanbeige4.3-3B-Chiseled-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Corpus de calibracion OpenHermes-2.5: https://huggingface.co/datasets/teknium/OpenHermes-2.5
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset python_code_instructions_18k_alpaca: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
- Imagenes de benchmark del modelo base: https://huggingface.co/WarCollarIndustries/Nanbeige4.3-3B-Chiseled/resolve/main/assets/efficiency.png y https://huggingface.co/WarCollarIndustries/Nanbeige4.3-3B-Chiseled/resolve/main/assets/benchmark_overview.svg
