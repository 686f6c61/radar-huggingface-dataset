# ggufvault/Olmo-3-1025-7B-GGUF

## Resumen

Olmo-3-1025-7B es un modelo de lenguaje causal de 7.300 millones de parámetros desarrollado por AI2 (Allen Institute for AI) como parte de la familia Olmo 3, diseñada para ser totalmente abierta en datos, código y pesos. Esta ficha corresponde a la cuantización GGUF publicada por ggufvault, un tercero que convierte los pesos originales de `allenai/Olmo-3-1025-7B` a formato compatible con llama.cpp, Ollama, LM Studio y Open WebUI mediante cuantización estática K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M).

El modelo resuelve el problema de desplegar un LLM de ~7 B con ventana de contexto de 65.536 tokens en hardware de consumo, manteniendo la licencia Apache 2.0 del original y una trazabilidad completa del dataset de entrenamiento (`allenai/dolma3_mix-6T-1025`). Su relevancia actual radica en que combina apertura total (datos, receta y pesos) con un tamaño manejable para inferencia local, algo poco frecuente entre los modelos de 7-9 B líderes, que en su mayoría son de pesos abiertos pero no de datos abiertos.

La arquitectura declarada es `Olmo3ForCausalLM`, un transformer causal denso con 7,30 B de parámetros, ventana máxima de 65.536 tokens y soporte anunciado únicamente para inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (`Olmo3ForCausalLM`) |
| Parametros totales | 7.298.011.136 (~7,30 B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 65.536 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estatico via llama.cpp); iQuants IMatrix disponibles en repo separado (IQ4_NL, IQ4_XS, IQ3_M) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio de cuantizacion); pesos originales en formato transformers safetensors en `allenai/Olmo-3-1025-7B` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `Olmo3ForCausalLM`, un transformer causal denso de decoder-only con 7,30 B de parámetros. La model card de la cuantizacion no detalla el número de capas, dimensiones de atención, tipo de normalización ni si emplea atención lineal o decodificación especulativa; la información disponible confirma únicamente el identificador de arquitectura, el tamaño y la ventana de 65.536 tokens.

El entrenamiento del modelo base se realizó sobre `allenai/dolma3_mix-6T-1025`, un dataset propio de AI2 con 6 billones de tokens de la familia Dolma 3. La model card de la cuantizacion no especifica composición del dataset, número exacto de tokens de entrenamiento, ni si hubo fases de RLHF, DPO o instruction tuning más allá de las referencias a datos de CoT y chat en la corpus de calibración. Para esta cuantización GGUF, ggufvault emplea una calibración denominada `bartowski_v6` (GGUFVault v6 Hybrid, compuesta por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`), diseñada para combinar chat multi-turno, tool calling, razonamiento matemático en cadena de pensamiento y fragmentos de código. Este dataset de calibración solo afecta al proceso de cuantización, no al entrenamiento del modelo base.

## Capacidades

- Generación de texto en inglés con ventana de hasta 65.536 tokens.
- Razonamiento matemático y evaluación STEM: los datos de evaluación incluyen Olmo 3-Eval Math, MMLU STEM, MedMCQA, MedQA y SciQ.
- Generación y resolución de código: métricas publicadas sobre HumanEval, MBPP, BigCodeBench, MultiPL HumanEval, DeepSeek LeetCode y Olmo 3-Eval Code.
- Recepción de instrucciones y chat multi-turno: la calibración de la cuantización incluye OpenHermes-2.5 y chain-of-thought, lo que indica uso previsto en diálogo instructivo.
- Tool calling / function calling: la corpus de calibración incluye tool calling; el soporte nativo de function calling en el modelo base no se detalla en la información disponible.
- Razonamiento en cadena de pensamiento: la calibración incluye ejemplos de CoT y el conjunto de evaluación incluye BBH y Deepmind Math.
- Capacidades non-STEM en inglés: los benchmarks reportados cubren MMLU Humanities, MMLU Social Sciences, HellaSwag, Winogrande, Lambada, CSQA, PIQA, SocialIQA, DROP, Jeopardy, NaturalQuestions, SQuAD y CoQA.
- Multilingüismo: limitado a inglés; no se declara soporte de español u otros idiomas.
- No se declara modalidad de visión, audio ni modo thinking explícito en la información proporcionada.

## Casos de uso

- Despliegue local en portátil o estación de trabajo con GPU de consumo: la cuantización Q4_K_M de un modelo de 7,3 B ocupa aproximadamente 4-5 GB, lo que permite ejecutarlo en tarjetas de 8 GB (RTX 3060, RTX 4060) y en Apple Silicon con memoria unificada.
- Asistente de programación offline en IDE: la cuantización Q6_K o Q8_0 permite integrar el modelo mediante llama.cpp o LM Studio en flujos tipo Continue / plugin local, aprovechando su rendimiento declarado en HumanEval y MBPP frente a OLMo 2-7B y Llama-3.1-8B.
- Prototipado de RAG sobre documentación técnica: con 65.536 tokens de contexto se pueden insertar pasajes largos sin truncado agresivo, usando Ollama para levantar el endpoint de inferencia y un orquestador externo para la recuperación.
- Evaluación e investigación de modelos totalmente abiertos: al estar los datos (`dolma3_mix-6T-1025`), la receta y los pesos bajo licencia Apache 2.0, sirve como referencia reproducible para estudios de escalado, análisis de sesgos y replicación experimental.
- Clasificación y extracción sobre texto en inglés: el modelo reporta resultados en DROP, SQuAD, CoQA y NaturalQuestions, por lo que es utilizable en pipelines de QA extractivo o generación condicionada a contexto largo.
- Educacion y tutoria sobre problemas STEM: los resultados en MMLU STEM, ARC MC y SciQ permiten construir un generador de explicaciones paso a paso con CoT, con verificación humana en producción.
- Inferencia en entornos sin GPU (CPU con AVX2 o ARM): la cuantización Q4_K_M permite ejecución en CPU a velocidades interactivas bajas (varios tokens por segundo en CPUs modernas de escritorio), útil para prototipos y entornos aislados.

## Benchmarks y rendimiento

Los datos disponibles corresponden a cifras del modelo base `allenai/Olmo-3-1025-7B` antes de la cuantización, copiadas por ggufvault desde la model card original. No hay métricas medidas específicamente sobre los archivos GGUF.

| Modelo | Olmo 3-Eval Math | HumanEval | BigCodeBench | MBPP | MMLU STEM | MMLU Humanities | HellaSwag | ARC MC |
|---|---|---|---|---|---|---|---|---|
| Qwen3-8B | 67,2 | 71,7 | 42,5 | 66,2 | 76,7 | 78,6 | 80,5 | 95,4 |
| Qwen-2.5-7B | 60,7 | 66,1 | 39,7 | 55,4 | 67,6 | 76,2 | 81,0 | 93,4 |
| Nemotron MiniD 8B | 49,8 | 71,7 | 43,2 | 62,3 | 71,1 | 78,0 | 80,2 | 94,1 |
| Gemma-2-9B | 48,8 | 40,0 | 30,9 | 49,1 | 62,8 | 74,5 | 81,8 | 92,7 |
| OLMo 2-7B | 41,7 | 16,3 | 8,8 | 21,2 | 53,2 | 67,9 | 82,2 | 85,7 |
| Marin-8B | 39,6 | 31,6 | 21,5 | 36,5 | 58,1 | 71,4 | 84,0 | 89,2 |
| Llama-3.1-8B | 36,9 | 40,4 | 30,7 | 12,1 | 55,7 | 70,1 | 81,5 | 86,4 |
| Apertus-8B | 29,2 | 21,6 | 20,9 | 33,5 | 52,4 | 67,8 | 81,0 | 87,9 |

Notas sobre la tabla: las cifras corresponden a modelos open-weight de referencia, tal como aparecen en la model card de la cuantización. La model card no publica la fila correspondiente al propio Olmo-3-1025-7B en la tabla copiada, por lo que sus resultados concretos no están disponibles en la información proporcionada. Tampoco disponibles los valores de MMLU Pro MC, BBH, Lambada, Winogrande, DROP, Jeopardy, NaturalQs, SQuAD, CoQA ni LBPP para Olmo-3-1025-7B en este material.

## Requisitos de hardware

- VRAM estimada para inferencia con ventana corta (4K-8K): alrededor de 8 GB en Q8_0, 6,5-7 GB en Q6_K, 5,5-6 GB en Q5_K_M y 4,5-5 GB en Q4_K_M. Los picos aumentan con la ventana de contexto por el KV cache; a 65.536 tokens el KV cache suma varios GB adicionales y no cabe en GPUs de consumo de 8 GB.
- GPUs recomendadas: NVIDIA A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para contexto completo; RTX 3090 (24 GB) y RTX 4080/5080 (16 GB) para contexto medio; RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4070 12 GB para contexto corto en Q4_K_M-Q6_K.
- Cabe en GPU de consumo: sí, en configuraciones de 8 GB o más en Q4_K_M con contexto reducido; 12-16 GB permiten ventanas mayores y Q5_K_M/Q6_K; 24 GB permiten Q8_0 con contexto alto.
- Opciones de despliegue: llama.cpp (CLI y servidor), Ollama, LM Studio, Jan, Open WebUI, y servidores compatibles OpenAI mediante llama.cpp. vLLM y TGI no aceptan GGUF nativamente; para ellos se debe usar `allenai/Olmo-3-1025-7B` en safetensors.
- Latencia y throughput: no disponibles en la información proporcionada. No hay mediciones publicadas de tokens por segundo para estos archivos GGUF específicos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Olmo-3-1025-7B GGUF (ggufvault) | 7,30 B | 65.536 | Apache 2.0 | Hugging Face, Ollama, llama.cpp, LM Studio | Pesos GGUF del base `allenai/Olmo-3-1025-7B`, datos abiertos (Dolma 3) |
| OLMo 2-7B | ~7 B | no disponible en esta ficha | Apache 2.0 | Hugging Face y terceros | Generacion anterior de la familia; resultados de benchmark mas bajos en codigo y matematicas |
| Qwen3-8B | ~8 B | no disponible en esta ficha | no disponible en esta ficha | Hugging Face y terceros | Mejor puntuacion en HumanEval (71,7) y MMLU STEM (76,7) que el resto de la tabla; datos no abiertos |
| Llama-3.1-8B | ~8 B | no disponible en esta ficha | Llama 3.1 Community License | Amplia en Hugging Face | Referencia industrial; rendimiento declarado inferior en codigo y math segun la tabla de la model card |
| Nemotron MiniD 8B | ~8 B | no disponible en esta ficha | no disponible en esta ficha | Hugging Face | Comparable a Qwen3-8B en HumanEval (71,7) |
| Gemma-2-9B | ~9 B | no disponible en esta ficha | Gemma Terms of Use | Amplia en Hugging Face | Buen rendimiento non-STEM; restricciones de licencia para uso comercial |

No esta disponible la fila de Olmo-3-1025-7B en la tabla de benchmarks copiada en la model card, por lo que no se puede comparar directamente su rendimiento con los modelos de la tabla anterior.

## Limitaciones y advertencias

- Inglés exclusivamente: el modelo declara `language: en`; no se garantiza comportamiento adecuado en castellano, catalán, gallego, euskera u otros idiomas, y los benchmarks publicados están en inglés.
- Riesgo de alucinación: como todo LLM denso de ~7 B, puede fabricar hechos, citas y código incorrecto; no hay datos de evaluación de fidelidad en contexto largo en la información proporcionada.
- Resultados de benchmark del propio Olmo-3-1025-7B no disponibles en la tabla copiada: las cifras de la model card de la cuantización corresponden a modelos competidores; conviene consultar la model card del base `allenai/Olmo-3-1025-7B` antes de decantarse.
- La cuantización introduce pérdida de calidad: Q4_K_M y Q5_K_M degradan ligeramente tareas sensibles (math, código); para evaluaciones formales, usar Q8_0 o los pesos originales en safetensors.
- Dataset de calibración sesgado hacia chat, tool calling, código y CoT en inglés; las cuantizaciones pueden degradar tareas con distribución distinta (documentos legales, textos científico-técnicos no ingleses).
- Contexto de 65.536 tokens: la ventana real puede degradarse a longitudes muy altas; no se reportan resultados tipo RULER, Needle-in-a-Haystack ni LongBench.
- Licencia Apache 2.0: permite uso comercial y modificación con obligaciones de atribución y aviso de cambios; los archivos GGUF añaden la capa de atribución a ggufvault por la calibración aplicada.
- Modelo cuantizado por un tercero: no es una publicación oficial de AI2; la reproducibilidad de la cuantización depende del commit de llama.cpp y de los scripts de ggufvault no publicados en la información disponible.
- Soporte de tool calling declarado indirectamente (por la calibración) y no confirmado oficialmente en la model card del base.
- Tamaño del repositorio: 24,7 GB con cuatro cuantizaciones; descargar solo el archivo necesitado para evitar consumo de disco y ancho de banda.

## Enlaces

- Repositorio de la cuantizacion: https://huggingface.co/ggufvault/Olmo-3-1025-7B-GGUF
- Repositorio de iQuants IMatrix: https://huggingface.co/ggufvault/Olmo-3-1025-7B-i1-GGUF
- Modelo base original: https://huggingface.co/allenai/Olmo-3-1025-7B
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/dolma3_mix-6T-1025
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil del cuantizador: https://huggingface.co/ggufvault
