# ggufvault/Nanbeige4.3-3B-Chiseled-GGUF

## Resumen
Nanbeige4.3-3B-Chiseled-GGUF es la distribucion cuantizada en formato GGUF del modelo Nanbeige4.3-3B-Chiseled, una variante afinada del Nanbeige4.3-3B orientada a razonamiento eficiente, agentes, codigo y matematicas. La publica el usuario ggufvault, que actua como cuantizador sobre el modelo base de WarCollarIndustries, a su vez derivado del Nanbeige4.3-3B original de Nanbeige. La arquitectura declarada es NanbeigeForCausalLM, con 4.169.800.704 parametros (4,17B) y una ventana de contexto maxima de 524.288 tokens.

El valor practico del paquete esta en que traduce el modelo a cuantizaciones K-Quants estaticas (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp, de modo que puede ejecutarse en Ollama, llama.cpp, LM Studio, Jan o Open WebUI sin GPU de datacenter. La variante "Chiseled" del modelo base esta enfocada a reducir el gasto de tokens por respuesta correcta manteniendo o mejorando la precision en suites de razonamiento, matematicas y codigo.

Es relevante ahora porque el repositorio se publico el 21 de diciembre de 2026 y se actualizo el 28 de diciembre de 2026, con 643 descargas y licencia apache-2.0, lo que permite uso comercial. Ademas, la model card cifra mejoras del modelo base Chiseled frente al Nanbeige4.3-3B original en tokens por respuesta correcta (-33,4%) y fallos por limite de longitud (-51,5%), datos utiles para quien despliega inferencia local con presupuesto de computo ajustado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NanbeigeForCausalLM (transformer causal, segun el tag de arquitectura del repositorio) |
| Parametros totales | 4.169.800.704 (4,17B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 524.288 tokens (512K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticas); variantes IQ4_NL, IQ4_XS, IQ3_M en el repositorio hermano i1-GGUF |
| Idiomas soportados | ingles (en) y chino (zh) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (generado con llama.cpp); el pipeline declarado en el Hub es text-generation con libreria transformers |
| Plantilla de chat | ChatML (estilo Qwen, compatible con modo thinking), copiada del modelo base; requiere --jinja en llama.cpp |
| Tamano del repositorio | 14,4 GB |
| Configuracion de muestreo de origen | temperature=0.6, top_p=0.95, top_k=20 |

## Arquitectura y entrenamiento
La model card identifica el modelo como NanbeigeForCausalLM con 4,17B de parametros y una ventana maxima de 524.288 tokens. No se detalla en la informacion disponible el numero de capas, dimensiones ocultas, mecanismo de atencion (por ejemplo, si emplea atencion lineal o sliding window), ni la composicion exacta del corpus de preentrenamiento del Nanbeige4.3-3B original. Tampoco se documenta si el afinamiento del modelo base Chiseled empleo RLHF, DPO u otro metodo de alineamiento.

Lo que si esta documentado es el proceso de cuantizacion del paquete GGUF: conversion con K-Quants estaticas mediante llama.cpp y calibracion con el corpus "bartowski_v6" en su variante GGUFVault v6 Hybrid, que combina Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. Esa mezcla estratificada busca cubrir chat multiturno, function/tool calling, razonamiento matematico encadenado y fragmentos de codigo, de forma que las cuantizaciones preserven el comportamiento en esas cuatro areas. El modelo base Chiseled, segun la propia model card, optimiza la eficiencia de razonamiento: reduce tokens por respuesta correcta y fallos por limite de longitud respecto al Nanbeige4.3-3B original.

## Capacidades
- Generacion de texto conversacional multiturno con plantilla ChatML (estilo Qwen).
- Razonamiento encadenado y modo thinking, con etiquetas think en la plantilla de chat heredada del modelo base.
- Codigo: los tags y los benchmarks del modelo base incluyen HumanEval, MBPP+ y tareas de repositorios de desarrollo.
- Matematicas: entrenamiento y evaluacion con GSM8K, MATH-500, AIME y problemas de olimpiada de fisica en el conjunto externo no visto.
- Soporte de tool calling y function calling, segun la composicion del corpus de calibracion (chat + tool + code + CoT).
- Capacidades agenticas y de razonamiento multi-paso, reflejadas en evaluaciones de repositorios ML multiturno y Terminal-Bench ML.
- Multilingue limitado a ingles y chino.
- Instrucciones y formato: evaluacion con IFEval en la suite del modelo base.
- No se declaran capacidades de vision, audio ni multimodalidad.

## Casos de uso
- Asistente de codigo local en el portatil: con Q4_K_M o Q5_K_M el modelo cabe en GPU de consumo y puede usarse con Ollama o LM Studio para autocompletado, explicacion y refactorizacion de fragmentos, aprovechando el rendimiento documentado en HumanEval (92,7% en el modelo base Chiseled).
- Agente de terminal y tareas de desarrollo: la evaluacion Terminal-Bench ML del modelo base (94,4% en 18 tareas) sugiere uso en agentes que ejecutan comandos y corrigen errores de forma iterativa dentro de entornos controlados.
- Razonamiento matematico en cuadernos y tutoria automatizada: el modelo resuelve problemas tipo AIME y MATH-500 con un numero reducido de tokens por respuesta, lo que abarata conversaciones largas de resolucion paso a paso.
- Atencion al cliente bilingue en ingles y chino: la ventana de 524.288 tokens permite mantener historiales largos de conversacion y documentacion de producto en contexto sin trocear.
- Analisis de repositorios completos: el contexto de 512K permite cargar varios ficheros de codigo o documentacion tecnica y hacer preguntas sobre dependencias, errores o cambios, algo coherente con las pruebas de "Multi-Turn Hard ML Repos" del modelo base.
- Pipelines de generacion aumentada por recuperacion (RAG) en local: al ejecutarse con llama.cpp/Ollama, se puede integrar en servicios internos sin enviar datos a terceros, con licencia apache-2.0 para uso comercial.
- Prototipado de agentes con tool calling: la plantilla ChatML con soporte de function calling permite conectar el modelo a APIs internas mediante frameworks compatibles con OpenAI o con el servidor de llama.cpp.
- Evaluacion de eficiencia de razonamiento: investigadores pueden reproducir las metricas de tokens por respuesta correcta del modelo base usando las cuantizaciones Q8_0 como referencia casi sin perdida y comparar con Q4_K_M.

## Benchmarks y rendimiento

Los datos disponibles corresponden al modelo base WarCollarIndustries/Nanbeige4.3-3B-Chiseled en FP16 (antes de la cuantizacion), copiados en la model card del paquete GGUF. No hay resultados medidos especificamente sobre los ficheros Q8_0, Q6_K, Q5_K_M o Q4_K_M.

| Suite | Nanbeige4.3-3B (base) | Nanbeige4.3-3B-Chiseled (FP16) | Delta |
|---|---:|---:|---:|
| 5-Suite combinada (2.691 items) | 2.224 (82,65%) | 2.295 (85,28%) | +71 (+2,63 pp) |
| Fallos por limite de tokens (2.691) | 270 | 131 | -51,5% |
| Tokens medios de respuesta (2.691) | 2.675,7 | 1.838,5 | -31,3% |
| Tokens por respuesta correcta | 3.237,6 | 2.155,7 | -33,4% |
| Core 8-Bench (1.583) | 1.314 (83,01%) | 1.355 (85,60%) | +41 |
| AIME (60) | 51 (85,00%) | 54 (90,00%) | +3 |
| Conjunto practico de desarrollo (112) | 81 (72,32%) | 85 (75,89%) | +4 |
| Evidencia ML (144) | 111 (77,08%) | 115 (79,86%) | +4 |
| Suite de 10 dominios no vistos (792) | 667 (84,22%) | 686 (86,62%) | +19 |
| ML dificil + repos agenticos multiturno (142) | 69 (48,59%) | 85 (59,86%) | +16 |
| GPQA Diamond 16K (198) | 142 (71,72%) | 145 (73,23%) | +3 |
| Externo no visto (1.028: MBPP+, MATH-500, Olympiad Phys) | 672 (65,37%) | 686 (66,73%) | +14 |

| Benchmark | Base (precision / fallos / tokens medios) | Chiseled (precision / fallos / tokens medios) | Ahorro de tokens |
|---|---|---|---|
| HumanEval (164) | 91,5% (150/164, 10 fallos, 2.341 t) | 92,7% (152/164, 8 fallos, 1.670 t) | -28,6% |
| ARC-Challenge (319) | 94,4% (301/319, 6 fallos, 502 t) | 95,9% (306/319, 4 fallos, 300 t) | -40,2% |
| MMLU-Pro (200) | 67,0% (134/200, 42 fallos, 2.621 t) | 70,0% (140/200, 22 fallos, 1.661 t) | -36,6% |
| BBH (200) | 84,5% (169/200, 15 fallos, 2.236 t) | 87,5% (175/200, 2 fallos, 1.134 t) | -49,3% |
| IFEval (200) | 75,0% (150/200, 37 fallos, 2.396 t) | 84,0% (168/200, 14 fallos, 1.723 t) | -28,1% |
| TruthfulQA (200) | 77,0% (154/200, 34 fallos, 1.675 t) | 76,5% (153/200, 23 fallos, 1.037 t) | -38,1% |
| AIME (60) | 85,0% (51/60, 13 fallos, 9.906 t) | 90,0% (54/60, 6 fallos, 8.830 t) | -10,9% |
| ML Single-Turn Hard (102) | 45,1% (46/102, 45 fallos, 5.468 t) | 53,9% (55/102, 22 fallos, 4.278 t) | -21,8% |
| Multi-Turn Hard ML Repos (22) | 31,8% (7/22) | 59,1% (13/22) | tasa de acierto x1,86 |
| Terminal-Bench ML (18) | 88,9% (16/18, 5.214 t) | 94,4% (17/18, 4.354 t) | -16,5% |

## Requisitos de hardware
- VRAM estimada: no disponible en la informacion proporcionada de forma explicita. Como referencia por tamano, 4,17B de parametros en FP16 ocupan aproximadamente 8,3 GB solo de pesos, en Q8_0 en torno a 4,4-4,6 GB, en Q6_K unos 3,5-3,7 GB, en Q5_K_M aproximadamente 3,1-3,3 GB y en Q4_K_M alrededor de 2,7-2,9 GB; a ello hay que sumar el coste de la cache KV, que crece de forma lineal con el contexto y puede ser muy elevada si se usan los 524.288 tokens completos.
- GPU recomendadas: no se indican modelos concretos en la informacion disponible. Por tamano, las cuantizaciones Q4_K_M a Q8_0 caben en GPU de consumo con 8-12 GB de VRAM, y el modelo completo en Q8_0 o superior resulta holgado en GPU de 16-24 GB.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas de 8 GB o mas con Q4_K_M y de 12 GB o mas con Q8_0, aunque la model card no publica mediciones de VRAM ni de longitud de contexto efectiva alcanzada.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, segun la propia model card. La libreria declarada en el Hub es transformers, aunque los pesos del repositorio son GGUF.
- Latencia y throughput estimados: no disponible.
- Nota de contexto: la ventana de 524.288 tokens es la del modelo base; no se documenta en el repositorio cuanta de esa ventana es operativa con cada cuantizacion ni con que configuracion de cache KV.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-Chiseled-GGUF (este) | 4,17B | 524.288 tokens | apache-2.0 | Hugging Face (ggufvault) | GGUF Q8_0/Q6_K/Q5_K_M/Q4_K_M; ingles y chino; calibracion bartowski_v6 |
| WarCollarIndustries/Nanbeige4.3-3B-Chiseled | 4,17B (no verificado) | no disponible | no disponible | Hugging Face | Modelo base en FP16 del que se deriva la cuantizacion; incluye benchmarks detallados |
| Nanbeige/Nanbeige4.3-3B | no disponible | no disponible | no disponible | Hugging Face | Modelo original de Nanbeige; la model card ofrece comparativas conjuntas frente a Chiseled |
| Otros modelos GGUF de ~3-4B en llama.cpp | no disponible | no disponible | no disponible | no disponible | No se han identificado alternativas concretas en la informacion proporcionada |

Los datos de la comparativa proceden unicamente de los enlaces y referencias de la model card; no hay informacion independiente disponible sobre otros modelos de la misma categoria.

## Limitaciones y advertencias
- Idiomas: solo se declara soporte de ingles y chino; el comportamiento en castellano no esta verificado ni documentado.
- Cuantizacion: los benchmarks publicados corresponden al modelo base Chiseled en FP16; no hay mediciones de degradacion para Q4_K_M, Q5_K_M, Q6_K ni Q8_0. El uso de Q4_K_M en tareas sensibles a precision (matematicas, agentes) deberia validarse.
- Contexto: aunque la ventana es de 524.288 tokens, no se documenta cuantos de ellos son efectivos tras la cuantizacion ni el requisito de cache KV para contextos superiores a decenas de miles de tokens; en GPUs de consumo el contexto practico sera mucho menor.
- Modo thinking: la plantilla ChatML heredada incorpora etiquetas think; si el cliente o runtime no las gestiona correctamente, pueden aparecer razonamientos incompletos o respuestas truncadas.
- Riesgo de alucinacion: como en cualquier modelo de 4B, TruthfulQA se situa en el 76,5% en el modelo base Chiseled (ligeramente por debajo del 77,0% del base), por lo que conviene verificar hechos y no confiar en la salida para datos criticos sin comprobacion.
- Sesgos: no se ha publicado informacion sobre sesgos del modelo base ni del proceso de cuantizacion.
- Licencia: apache-2.0 permite uso comercial, pero conviene revisar los terminos del modelo base y del modelo upstream de Nanbeige, cuya licencia no figura en la informacion disponible.
- Trazabilidad: la cuantizacion la realiza un tercero (ggufvault) sobre un modelo afinado por WarCollarIndustries sobre el Nanbeige4.3-3B; el repositorio no especifica la receta exacta de cuantizacion (por ejemplo, flags de llama.cpp) ni hashes verificables.
- Tamano del repositorio: 14,4 GB, lo que implica la descarga de varios ficheros GGUF; debe seleccionarse la cuantizacion concreta segun la VRAM disponible.
- Fecha de creacion: repositorio publicado el 21 de diciembre de 2026, sin historial de versiones documentado ni comunidades de usuarios que lo respalden (0 likes en el momento de la consulta).

## Enlaces
- Repositorio GGUF: https://huggingface.co/ggufvault/Nanbeige4.3-3B-Chiseled-GGUF
- Modelo base (Chiseled): https://huggingface.co/WarCollarIndustries/Nanbeige4.3-3B-Chiseled
- Modelo upstream Nanbeige4.3-3B: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Repositorio de cuantizaciones alternativas (i1-GGUF): https://huggingface.co/ggufvault/Nanbeige4.3-3B-Chiseled-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Grafica de eficiencia del modelo base: https://huggingface.co/WarCollarIndustries/Nanbeige4.3-3B-Chiseled/resolve/main/assets/efficiency.png
- Grafica de benchmarks del modelo base: https://huggingface.co/WarCollarIndustries/Nanbeige4.3-3B-Chiseled/resolve/main/assets/benchmark_overview.svg
