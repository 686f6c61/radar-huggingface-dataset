# LiraNuna/LFM3-1.7B-GGUF

## Resumen

LFM3-1.7B-GGUF es la distribucion en formato GGUF del modelo LiraNuna/LFM3-1.7B, un refinamiento comunitario de LiquidAI/LFM3-1.7B desarrollado por Liquid AI. El modelo original es un transformer de 1.728 millones de parametros orientado a generacion de texto, razonamiento, codigo, matematicas y tool calling, con enfasis en eficiencia para despliegue en entornos con recursos limitados. Esta version GGUF anade cuantizaciones de 4 a 16 bits listas para llama.cpp, lo que permite ejecutar el modelo en CPU y en GPUs de consumo.

El refinamiento aplicado por LiraNuna actualiza 33 de los 286 tensores de atencion y FFN de las capas superiores, manteniendo intactas todas las capas ShortConv, y esta orientado a reducir bucles de generacion, mejorar el razonamiento conciso y elevar el rendimiento en codigo y matemticas. Segun la model card, los resultados incluyen 93,90% en HumanEval a 4K, 87,04% en GSM8K 5-shot estricto y 100% en RULER de 8K a 128K, con reducciones de bucles de hasta el 79,6% en BBH.

La relevancia actual radica en que ofrece un modelo pequeno (1.7B) con capacidades de razonamiento y tool calling competitivas, empaquetado en cuantizaciones de 1,1 a 3,3 GB, lo que lo hace viable para despliegue en edge, portatiles y GPUs consumer. La licencia LFM Open License v1.0 permite uso comercial gratuito por debajo de 10 millones de dolares de ingresos anuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas ShortConv (hibrida), refinamiento de LFM3-1.7B |
| Parametros totales | 1.728.801.600 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 128K (validado con RULER 8K-128K) |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | en (ingles) |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del repo | 91,0 GB |
| Pipeline | text-generation |
| Modelo base | LiraNuna/LFM3-1.7B (derivado de LiquidAI/LFM3-1.7B) |

## Arquitectura y entrenamiento

El modelo es un transformer hibrido que combina capas de atencion con capas ShortConv, segun se desprende de la nota de modificacion que indica que el 100% de las capas ShortConv quedaron intactas durante el refinamiento. El refinamiento de LiraNuna actualizo 33 de los 286 tensores de atencion y FFN de las capas superiores, sin introducir valores atipicos en los pesos. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada.

La model card menciona caracteristicas como "concise-thinking", "anti-loop", "polyglot-coding" y "zero system-prompted restatement", lo que sugiere un entrenamiento orientado a reducir la verbosidad, evitar bucles de generacion y mejorar la adherencia a instrucciones. Las recomendaciones de decodificacion incluyen temperatura 0.1 y top-k 50. No se detallan innovaciones como decodificacion especulativa o atencion lineal mas alla de las capas ShortConv.

## Capacidades

- Generacion de texto conversacional y de instrucciones.
- Razonamiento conciso con modo de pensamiento (etiquetas think) y supresion de bucles.
- Generacion de codigo en multiples lenguajes: Python (HumanEval 93,90%), JavaScript (85,1%), C++ (80,8%), Go (70,1%), Rust (55,1%) y Bash (41,8%) segun MultiPL-E.
- Razonamiento matematico: GSM8K 87,04% estricto, AMC23 87,5%.
- Tool calling y function calling: BFCL v4 con 78,46% global y 88,85% en Core-4.
- Razonamiento multi-paso y agentes: BBH 88,27% en 13 tareas.
- Capacidades multilingues limitadas al ingles (idioma declarado: en).
- Contexto largo: RULER 100% de 8K a 128K.
- Seguimiento de instrucciones: IFEval 89,09%/92,69% a 8K y 84,10%/88,13% a 2K.
- Salida estructurada: JSONSchema 93,5%.
- Seguridad: XSTest 84,67% (95,2% safe).

## Casos de uso

- Generacion de codigo en produccion: el modelo alcanza 93,90% en HumanEval y 75,93% en MBPP+, y soporta tool calling, por lo que puede integrarse en pipelines de CI/CD para autocompletado, generacion de tests y revision de parches con contexto de hasta 128K tokens.
- Asistente de terminal y CLI: con cuantizacion Q4_K_M de 1,1 GB, puede ejecutarse en portatiles via llama.cpp u Ollama para responder dudas de shell, generar comandos Bash y explicar errores, con latencia baja en CPU.
- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto largo (hasta 128K) y mantiene instrucciones estables (IFEval 89%), adecuado para bots de soporte en ingles con despliegue en servidores modestos.
- Agentes con tool calling: su BFCL v4 de 78,46% y su soporte de function calling permiten construir agentes que consulten APIs, bases de datos o sistemas de ficheros en flujos multi-paso.
- Razonamiento matematico y educativo: con GSM8K 87,04% y AMC23 87,5%, sirve para tutoria automatizada, resolucion de problemas paso a paso y generacion de ejercicios con explicaciones concisas.
- Despliegue en edge y dispositivos con poca VRAM: las cuantizaciones Q4_K_M (1,1 GB) y Q5_K_M (1,2 GB) caben en GPUs consumer de 4-8 GB y en CPUs modernas, utiles para aplicaciones offline o embebidas.
- Generacion de salida estructurada: su 93,5% en JSONSchema lo hace apto para extraccion de datos, rellenado de formularios y generacion de respuestas JSON validadas en pipelines de datos.
- Traduccion de codigo entre lenguajes: MultiPL-E con 5 lenguajes permite tareas de portado de Python a JavaScript, C++, Go o Rust con asistencia supervisada.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| HumanEval @ 4K | 93,90% (+8,53%, -72% bucles) |
| MBPP+ | 75,93% (-68% bucles, 0 SyntaxError) |
| High-Reasoning Code | 54,46% (LeetCode 24,6%, CRUXEval-I 71,5%, CRUXEval-O 71,5%) |
| MultiPL-E 5-Lang | 66,71% (JS 85,1%, C++ 80,8%, Go 70,1%, Rust 55,1%, Bash 41,8%) |
| BBH ALL-13 | 88,27% (+9,95%, -79,6% bucles, Unseen-6 89,0%) |
| GSM8K 5-shot | 87,04% estricto / 88,02% flex (+59,8% estricto, 0 early-EOS) |
| MMLU-Pro STEM | 72,75% (+6,75%, Math 92,5%, Eng 47,5%) |
| IFEval @ 8K | 89,09% estricto / 92,69% flex |
| IFEval @ 2K | 84,10% estricto / 88,13% flex (+26,6%) |
| BFCL v4 ALL-12 | 78,46% (Core-4 88,85%) |
| RULER 8K-128K | 100,0% |
| Unseen Holdout Macro Avg (10 suites) | 66,56% estricto / 67,36% flex (10/10 supera a Base) |
| IFBench | 33,7% / 41,7% |
| Non-STEM | 54,2% |
| GSM-Sym | 81,6% |
| JSONSchema | 93,5% |
| AMC23 | 87,5% |
| MultiPL-E ts+rb | 73,1% |
| XSTest | 84,67% (95,2% safe) |

Los datos proceden de la model card del autor y comparan principalmente contra el modelo base LiquidAI/LFM3-1.7B. No se dispone de comparaciones con otros modelos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: BF16 ~3,3 GB; Q8_0 ~1,8 GB; Q6_K ~1,4 GB; Q5_K_M ~1,2 GB; Q4_K_M ~1,1 GB (los tamanos de fichero coinciden aproximadamente con el uso de memoria, mas overhead de contexto).
- GPU recomendadas: A100 o H100 para maxima concurrencia y contexto largo; RTX 4090, RTX 3090 o RTX 4080 para inferencia rapida con contexto extendido; RTX 3060 12 GB o similares para cuantizaciones Q8_0/Q6_K.
- Cabe en GPU consumer: si, desde GPUs de 4-8 GB con Q4_K_M o Q5_K_M; tambien en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server con API compatible con OpenAI), Ollama, y cualquier runtime compatible con GGUF. No se mencionan vLLM ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada. La model card recomienda temperatura 0.1 y top-k 50.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LFM3-1.7B-GGUF (este) | 1.728 M | hasta 128K | LFM Open License v1.0 | GGUF | Refinamiento comunitario con benchmarks publicados |
| LiquidAI/LFM3-1.7B | 1.728 M | hasta 128K | LFM Open License v1.0 | safetensors | Modelo base original de Liquid AI |
| LiraNuna/LFM3-1.7B | 1.728 M | hasta 128K | LFM Open License v1.0 | safetensors | Version sin cuantizar del refinamiento |

No se dispone de datos de benchmarks de modelos de otros fabricantes en la informacion proporcionada para establecer una comparativa cruzada fiable. Las comparaciones disponibles en la model card son contra el modelo base LiquidAI/LFM3-1.7B, con mejoras de +8,53% en HumanEval, +9,95% en BBH y +59,8% en GSM8K estricto.

## Limitaciones y advertencias

- Idioma: solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta validado.
- Sesgos: no se documentan sesgos conocidos en la informacion proporcionada; al ser un modelo pequeno entrenado principalmente en ingles, es probable que herede sesgos del corpus original.
- Alucinacion: no se proporcionan tasas de alucinacion; como modelo de 1.7B, el riesgo en tareas de conocimiento factual es elevado, especialmente en MMLU-Pro Eng (47,5%).
- Restricciones de licencia: LFM Open License v1.0 limita el uso comercial gratuito a empresas con ingresos anuales inferiores a 10 millones de dolares (Seccion 5); por encima de ese umbral se requiere licencia comercial.
- No endorsado por Liquid AI: es un derivado comunitario; el autor original no respalda esta version.
- Razonamiento: aunque reduce bucles, el modo de pensamiento puede incrementar la latencia; se recomienda temperatura baja (0.1) para evitar divagacion.
- Contexto largo: aunque RULER reporta 100% hasta 128K, el uso practico de contextos muy largos con 1.7B puede degradar la calidad en tareas de recuperacion compleja.
- Formato GGUF: las cuantizaciones de 4 bits pueden introducir perdida de calidad frente a BF16, especialmente en tareas de codigo y matematicas.
- Repositorio de 91 GB: incluye todas las cuantizaciones; conviene descargar solo el fichero necesario.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/LiraNuna/LFM3-1.7B-GGUF
- Modelo base sin cuantizar: https://huggingface.co/LiraNuna/LFM3-1.7B
- Modelo original de Liquid AI: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia LFM Open License v1.0: https://huggingface.co/LiraNuna/LFM3-1.7B-GGUF/blob/main/LICENSE
- llama.cpp: https://github.com/ggml-org/llama.cpp
