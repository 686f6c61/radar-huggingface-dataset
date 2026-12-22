# ggufvault/SmolLM3-3B-Base-i1-GGUF

## Resumen

SmolLM3-3B-Base-i1-GGUF es la version cuantizada en formato GGUF del modelo base SmolLM3-3B-Base de HuggingFaceTB, preparada por el usuario ggufvault mediante llama.cpp con cuantizaciones no lineales de tipo IQ (IQ4_NL, IQ4_XS, IQ3_M) y proteccion de tensores de salida y embeddings en Q8_0. El modelo original es un transformer causal de 3.075 millones de parametros (3,08B) con una ventana de contexto de 65.536 tokens, disenado para generacion de texto y entrenado sobre un corpus multilingue que cubre ocho idiomas: ingles, frances, espanol, italiano, portugues, chino, arabe y ruso.

La relevancia de esta publicacion radica en que permite ejecutar un modelo de 3B con contexto de 64K en hardware de consumo mediante llama.cpp, Ollama, LM Studio o Jan, sin necesidad de GPU de datacenter. Las cuantizaciones IQ reducen el peso del modelo manteniendo una calidad cercana a la del original, y la calibracion con el corpus bartowski_v6 (mezcla de chat, tool calling, codigo y chain-of-thought) busca preservar el rendimiento en tareas de razonamiento y generacion de codigo tras la cuantizacion.

El modelo se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial y su integracion en productos derivados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolLM3ForCausalLM (transformer causal decoder-only) |
| Parametros totales | 3.075.098.624 (3,08B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 65.536 tokens (64K) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (con proteccion Q8_0 en output/embeddings); K-quants estandar disponibles en repo separado |
| Idiomas soportados | en, fr, es, it, pt, zh, ar, ru |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); tambien etiquetado para transformers.js y ONNX |
| Tamano del repo | 5,3 GB |
| Metodo de calibracion | iMatrix con corpus bartowski_v6 (chat + tool + code + CoT) |

## Arquitectura y entrenamiento

El modelo subyacente es SmolLM3-3B-Base, un transformer causal decoder-only de 3,08B parametros con ventana de contexto de 65.536 tokens. La ficha del repositorio cuantizado no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base; esa informacion corresponde a la model card del modelo original HuggingFaceTB/SmolLM3-3B-Base, que no se incluye en la informacion proporcionada.

La innovacion tecnica de esta publicacion es el proceso de cuantizacion: se emplean cuantizaciones no lineales IQ (IQ4_NL, IQ4_XS, IQ3_M) generadas con llama.cpp y calibradas mediante iMatrix sobre un corpus estratificado multi-dominio (bartowski_v6), que combina el dataset de calibracion de Bartowski con OpenHermes-2.5, GSM8K y Python code instructions. Ademas, se protegen los tensores de salida y de embeddings en Q8_0 para reducir la degradacion de calidad. El perfil de proteccion se denomina sota_protect con corpus de referencia bartowski_v6.

## Capacidades

- Generacion de texto autoregresiva en ocho idiomas (en, fr, es, it, pt, zh, ar, ru).
- Razonamiento y sentido comun, con resultados de referencia en HellaSwag, ARC-CF, Winogrande y CommonsenseQA.
- Conocimiento general y comprension lectora (MMLU-CF, MMLU Pro, PIQA, OpenBookQA, BoolQ).
- Generacion de codigo y matematicas (HumanEval+, MBPP+, MATH 4-shot, GSM8K 5-shot).
- Manejo de contexto largo: la ventana de 65.536 tokens permite tareas de recuperacion y razonamiento sobre documentos extensos (Ruler 32k/64k/128k en la referencia).
- Capacidad multilingue evaluada en frances, espanol, aleman, italiano y portugues mediante MLMM Hellaswag, Belebele, Global MMLU y Flores-200.
- El modelo es la variante Base (no instruct), por lo que no incorpora por defecto un modo de chat ni etiquetas think; para conversacion o tool calling se requiere ajuste o prompt engineering adecuado.
- Compatible con los runtimes llama.cpp, Ollama, LM Studio, Jan, Open WebUI y transformers.js/ONNX segun las etiquetas del repositorio.

## Casos de uso

- Generacion de texto en local en equipos de consumo: al ser un GGUF de 3B con cuantizacion IQ4/IQ3, puede ejecutarse en portatiles con GPU integrada o CPU moderna mediante llama.cpp u Ollama, sin depender de la nube.
- Procesamiento de documentos largos: la ventana de 64K tokens permite resumir, extraer informacion o responder preguntas sobre contratos, informes o articulos extensos en una sola pasada.
- Asistente multilingue para usuarios europeos: el soporte de espanol, frances, italiano y portugues con evaluaciones especificas (MLMM Hellaswag, Belebele, Flores-200) lo hace adecuado para aplicaciones de atencion al cliente o traduccion asistida en esos idiomas.
- Generacion de codigo en pipelines de desarrollo: con resultados de referencia en HumanEval+ (30,48) y MBPP+ (52,91), puede usarse como autocompletado o generador de fragmentos en entornos con recursos limitados.
- Prototipado de agentes y tool calling: la calibracion del corpus incluye datos de function/tool calling, lo que ayuda a preservar esa capacidad tras la cuantizacion, aunque al ser modelo Base requiere un prompt o ajuste especifico.
- Educacion y tutoria matematica: los resultados en GSM8K (67,63) y MATH (46,10) permiten usarlo como apoyo en resolucion de problemas paso a paso en entornos sin conexion.
- Despliegue en navegador o edge: las etiquetas transformers.js y ONNX indican compatibilidad con ejecucion en cliente, util para demos o aplicaciones web sin backend GPU.
- Investigacion sobre cuantizacion: el repositorio sirve como referencia para comparar el impacto de IQ4_NL, IQ4_XS e IQ3_M frente a K-quants estandar en un modelo de 3B.

## Benchmarks y rendimiento

Los datos de la tabla siguiente corresponden al modelo base SmolLM3-3B-Base antes de la cuantizacion, copiados de la model card del autor original y reproducidos en la ficha del repositorio cuantizado. No se han publicado resultados de benchmarks especificos para los ficheros GGUF cuantizados en la informacion disponible.

| Categoria | Metrica | SmolLM3-3B | Qwen2.5-3B | Llama3.2-3B | Qwen3-1.7B-Base | Qwen3-4B-Base |
|---|---|---|---|---|---|---|
| Razonamiento y sentido comun | HellaSwag | 76,15 | 74,19 | 75,52 | 60,52 | 74,37 |
| | ARC-CF (media) | 65,61 | 59,81 | 58,58 | 55,88 | 62,11 |
| | Winogrande | 58,88 | 61,41 | 58,72 | 57,06 | 59,59 |
| | CommonsenseQA | 55,28 | 49,14 | 60,60 | 48,98 | 52,99 |
| Conocimiento | MMLU-CF (media) | 44,13 | 42,93 | 41,32 | 39,11 | 47,65 |
| | MMLU Pro CF | 19,61 | 16,66 | 16,42 | 18,04 | 24,92 |
| | MMLU Pro MCF | 32,70 | 31,32 | 25,07 | 30,39 | 41,07 |
| | PIQA | 78,89 | 78,35 | 78,51 | 75,35 | 77,58 |
| | OpenBookQA | 40,60 | 40,20 | 42,00 | 36,40 | 42,40 |
| | BoolQ | 78,99 | 73,61 | 75,33 | 74,46 | 74,28 |
| Codigo y matematicas | HumanEval+ | 30,48 | 34,14 | 25,00 | 43,29 | 54,87 |
| | MBPP+ | 52,91 | 52,11 | 38,88 | 59,25 | 63,75 |
| | MATH (4-shot) | 46,10 | 40,10 | 7,44 | 41,64 | 51,20 |
| | GSM8K (5-shot) | 67,63 | 70,13 | 25,92 | 65,88 | 74,14 |
| Contexto largo | Ruler 32k | 76,35 | 75,93 | 77,58 | 70,63 | 83,98 |
| | Ruler 64k | 67,85 | 64,90 | 72,93 | 57,18 | 60,29 |
| | Ruler 128k | 61,03 | 62,23 | 71,30 | 43,03 | 47,23 |

Resultados multilingues de referencia (modelo base, pre-cuantizacion):

| Idioma | Metrica | SmolLM3-3B | Qwen2.5-3B | Llama3.2-3B | Qwen3-1.7B-Base | Qwen3-4B-Base |
|---|---|---|---|---|---|---|
| Frances | MLMM Hellaswag | 63,94 | 57,47 | 57,66 | 51,26 | 61,00 |
| | Belebele | 51,00 | 51,55 | 49,22 | 49,44 | 55,00 |
| | Global MMLU (CF) | 38,37 | 34,22 | 33,71 | 34,94 | 41,80 |
| | Flores-200 (5-shot) | 62,85 | 61,38 | 62,89 | 58,68 | 65,76 |
| Espanol | MLMM Hellaswag | 65,85 | 58,25 | 59,39 | 52,40 | 61,85 |
| | Belebele | 47,00 | 48,88 | 47,00 | 47,56 | 50,33 |
| | Global MMLU (CF) | 38,51 | 35,84 | 35,60 | 34,79 | 41,22 |
| | Flores-200 (5-shot) | 48,25 | 50,00 | 44,45 | 46,93 | 50,16 |
| Aleman | MLMM Hellaswag | 59,56 | 49,99 | 53,19 | 46,10 | 56,43 |
| | Belebele | 48,44 | 47,88 | 46,22 | 48,00 | 53,44 |
| | Global MMLU (CF) | 35,10 | 33,19 | 32,60 | 32,73 | 38,70 |
| | Flores-200 (5-shot) | 56,60 | 50,63 | 54,95 | 52,58 | 50,48 |
| Italiano | MLMM Hellaswag | 62,49 | 53,21 | 54,96 | 48,72 | 58,76 |
| | Belebele | 46,44 | 44,77 | 43,88 | 44,00 | 48,78 |
| | Global MMLU (CF) | 36,99 | 33,91 | 32,79 | 35,37 | 39,26 |
| | Flores-200 (5-shot) | 52,65 | 54,87 | 48,83 | 48,37 | 49,11 |
| Portugues | MLMM Hellaswag | 63,22 | 57,38 | 56,84 | 50,73 | 59,89 |

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 5,3 GB en total, pero cada fichero GGUF individual es menor. Con IQ4_NL/IQ4_XS se estima un peso de aproximadamente 1,8-2,2 GB; con IQ3_M, en torno a 1,5-1,8 GB. A eso hay que sumar la cache KV, que con 64K de contexto puede anadir varios GB segun la configuracion.
- GPU recomendadas: cualquier GPU con 4-8 GB de VRAM puede ejecutar las cuantizaciones IQ4/IQ3; para contexto largo completo (64K) se recomienda al menos 8-12 GB o reducir la ventana.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 8 GB, RTX 4070, RTX 4090 y GPUs integradas con al menos 4 GB dedicados o memoria unificada.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI, transformers.js y ONNX segun las etiquetas del repositorio.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SmolLM3-3B-Base-i1-GGUF (este) | 3,08B | 64K | Apache 2.0 | GGUF (IQ4_NL, IQ4_XS, IQ3_M) | Cuantizacion iMatrix con proteccion Q8_0; 8 idiomas |
| SmolLM3-3B-Base (original) | 3,08B | 64K | Apache 2.0 | safetensors | Modelo base sin cuantizar; referencia de los benchmarks |
| Qwen2.5-3B | 3B | no disponible | no disponible | safetensors | Comparable en tamano; mejor en GSM8K (70,13 vs 67,63) y HumanEval+ (34,14 vs 30,48) |
| Llama3.2-3B | 3B | no disponible | no disponible | safetensors | Mejor en Ruler 64k/128k y CommonsenseQA; peor en MATH y GSM8K |
| Qwen3-4B-Base | 4B | no disponible | no disponible | safetensors | Superior en la mayoria de benchmarks, pero con mas parametros |

## Limitaciones y advertencias

- Es un modelo Base, no instruct: no esta ajustado para seguir instrucciones ni para mantener conversaciones multi-turno sin un prompt o ajuste adicional.
- La cuantizacion IQ3_M puede degradar de forma apreciable el rendimiento en tareas de razonamiento y codigo frente al modelo original; se recomienda IQ4_XS o IQ4_NL para uso en produccion.
- El contexto de 64K consume memoria significativa en la cache KV; en GPUs de 8 GB puede requerir reducir la ventana o usar cuantizacion de cache.
- Riesgo de alucinacion inherente a modelos de 3B, especialmente en conocimiento factual (MMLU-CF 44,13) y matematicas complejas.
- Sesgos conocidos: no se documentan en la informacion proporcionada; al ser un modelo base entrenado con datos web, es esperable heredar sesgos del corpus.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base original y de los datasets de calibracion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de validacion de las cuantizaciones.
- No se han publicado benchmarks especificos de los ficheros GGUF cuantizados; los datos de rendimiento corresponden al modelo base pre-cuantizacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/SmolLM3-3B-Base-i1-GGUF
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B-Base
- Repo de K-quants estandar del mismo autor: https://huggingface.co/ggufvault/SmolLM3-3B-Base-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
