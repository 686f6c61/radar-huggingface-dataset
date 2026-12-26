# HadrianLabs/Qwen4-35B-A3B-Hadrian-Compact-IQ4-GGUF

## Resumen

HadrianLabs/Qwen4-35B-A3B-Hadrian-Compact-IQ4-GGUF es una cuantización GGUF en 4 bits del modelo Qwen4-35B-A3B, publicada por Hadrian Labs el 14 de diciembre de 2026. El modelo base es un transformer de mezcla de expertos (MoE) de Qwen con 35B de parámetros activos por token y una tabla de embeddings N-gram/Engram de 20B, lo que suma aproximadamente 55.518 millones de parámetros totales según los metadatos del Hub.

La propuesta de esta variante es ofrecer una reconstrucción compacta de 29,91 GiB (32,11 GB) en un único fichero GGUF, 2,12 GiB más pequeña que las referencias estándar de 4 bits, manteniendo una alta fidelidad frente al modelo BF16 original (94,59 % de concordancia Top-1 en decodificación greedy y divergencia KL media de 0,04387 nats). Preserva la ventana de contexto nativa de 1.048.576 tokens y la plantilla de chat del modelo base, aunque omite el proyector de visión.

Es relevante porque permite desplegar un MoE de esta escala en una GPU consumer de 16 GB con offload selectivo a CPU, dentro de ecosistemas estándar (llama.cpp, Ollama, LM Studio) y bajo licencia Apache 2.0, sin dependencias de runtimes propietarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE); el modelo base incluye tabla de embeddings N-gram/Engram de 20B |
| Parametros totales | 55.518.065.792 (metadatos del Hub, ~55,5B) |
| Parametros activos | No disponible (el identificador indica 35B-A3B, pero la model card no desglosa los activos) |
| Longitud de contexto | 1.048.576 tokens (ventana nativa preservada) |
| Tipos de cuantizacion | GGUF en 4 bits (variante Compact-IQ4, 29,91 GiB / 32,11 GB) |
| Idiomas soportados | Ingles, chino, frances, aleman y japones |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero unico) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B emplea una arquitectura transformer con capas de mezcla de expertos. Hadrian Labs ha cuantizado ese modelo a 4 bits mediante un esquema propio denominado Compact-IQ4, que reduce el peso a 29,91 GiB y conserva la tabla de embeddings N-gram/Engram de 20B parámetros, responsable de buena parte del total de 55,5B. La cuantización es solo de texto: el proyector de visión se ha omitido para minimizar el tamaño del fichero.

Los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada. Sí consta que la cuantización se ha validado frente al modelo BF16 con 1.571 tokens repartidos en ocho dominios fuera de distribución (prosa, ciencia, Rust, Python, francés/alemán, chino/japonés, matemáticas y arquitectura de sistemas), obteniendo 0,04387 nats de divergencia KL media y una relación PPL cuantizada/BF16 de 0,9840x (frente a 1,0151x de la línea base NVFP4). La preservación de la plantilla de chat y del contexto de 1.048.576 tokens es explícita en la model card.

## Capacidades

- Generación de texto en modalidad conversacional, con plantilla de chat preservada.
- Razonamiento científico: 69,70 % en GPQA Diamond con modo de pensamiento desactivado.
- Generación de código: 91,46 % de pass@1 estricto en HumanEval, también con modo de pensamiento desactivado.
- Razonamiento matemático: 89,40 % en MATH-500 con equivalencia simbólica mediante SymPy.
- Capacidad multilingüe declarada en inglés, chino, francés, alemán y japonés.
- Compatibilidad como modelo de texto con las herramientas estándar que consumen GGUF: llama.cpp (con soporte qwen4exp), Ollama y LM Studio.
- El modo de pensamiento existe en el modelo base (las evaluaciones se han hecho con thinking=off), pero la model card no documenta cómo se activa.
- No hay soporte de visión: el proyector visual se omite deliberadamente en esta cuantización.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Asistentes conversacionales de contexto masivo: con una ventana de 1.048.576 tokens, el modelo puede sostener sesiones muy largas o ingerir documentos extensos completos sin truncar, manteniendo la plantilla de chat del modelo base.
- Generación de código asistida en local: un 91,46 % en HumanEval y compatibilidad con llama.cpp permiten integrarlo en entornos de desarrollo sobre hardware consumer para autocompletado y generación de funciones.
- Resolución de problemas matemáticos paso a paso: el 89,40 % en MATH-500 lo hace adecuado para herramientas educativas o de verificación de ejercicios con evaluación simbólica, aunque las preguntas de dificultad L5 son su punto débil (74,6 %).
- Soporte a investigación científica en estaciones de trabajo: los resultados en GPQA Diamond (69,70 %) permiten usarlo como asistente de preguntas de nivel posgrado de biología, física y química en entornos con restricciones de conectividad, ejecutándolo en una GPU de 16 GB con offload a CPU.
- Evaluación y pruebas de cuantizaciones: al publicar métricas de fidelidad frente a BF16 (KL, acuerdo Top-1, PPL), sirve como referencia para validar otras cuantizaciones del mismo modelo base con los scripts del repositorio hadrian-labs/evals v2.2.
- Despliegue en aplicaciones multilingües europeas: el soporte declarado de francés y alemán, junto con la licencia Apache 2.0, facilita integrarlo en productos comerciales orientados a mercados de la UE sin coste de licencia.
- Prototipado en CPU con offload parcial: la model card documenta configuraciones con la tabla de embeddings en RAM del sistema y el resto en VRAM, lo que permite servir el modelo en equipos con GPU modesta.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados por el Hub). Todos evaluados con temperature=0, seed=42 y modo de pensamiento desactivado, en una NVIDIA RTX 5060 Ti de 16 GB.

| Benchmark | Hadrian Compact-IQ4 (29,91 GiB) | Línea base NVFP4 (32,02 GiB) | Diferencia |
|---|---|---|---|
| WikiText-2 PPL (ctx=512, 32.768 tok) | 7,5149 ± 0,1125 | 7,4991 ± 0,1118 | +0,0158 |
| GPQA Diamond (n=198, 4 opciones) | 69,70 % (138/198) | 67,17 % (133/198) | +2,53 pp |
| HumanEval (n=164, pass@1 estricto) | 91,46 % (150/164) | 90,85 % (149/164) | +0,61 pp |
| MATH-500 (n=500, SymPy) | 89,40 % (447/500) | 88,60 % (443/500) | +0,80 pp |
| Total combinado (n=862) | 85,27 % (735/862) | 84,11 % (725/862) | +1,16 pp |

Intervalos de confianza al 95 % (Wilson) declarados: GPQA Diamond [63,0 %, 75,7 %]; HumanEval [86,2 %, 94,9 %]; MATH-500 [86,4 %, 91,8 %]; total combinado [82,7 %, 87,5 %]. Valores p de McNemar emparejado: 0,522 / 1,000 / 0,678 / 0,373.

Desglose de MATH-500 por dificultad: L1 95,3 % (41/43); L2 96,7 % (87/90); L3 97,1 % (102/105); L4 91,4 % (117/128); L5 74,6 % (100/134).

Fidelidad frente a BF16 en ocho dominios fuera de distribución (1.571 tokens):

| Métrica | Hadrian Compact-IQ4 | Línea base NVFP4 |
|---|---|---|
| Divergencia KL media vs. BF16 | 0,04387 nats | 0,04608 nats |
| Acuerdo Top-1 greedy vs. BF16 | 94,59 % | 92,87 % |
| PPL cuantizada / PPL BF16 (3,3769) | 3,3229 (0,9840x) | 3,4280 (1,0151x) |

Corrección declarada en diciembre de 2026: la puntuación de MATH-500 era 80,80 % antes de corregir un fallo del marcador de respuestas en hadrian-labs/evals v2.2. No se modificó ninguna otra prueba.

## Requisitos de hardware

- VRAM estimada: 14,6 GiB en la configuración de referencia de una sola GPU de 16 GB, manteniendo la tabla de embeddings N-gram/Engram de 10,73 GiB en RAM del sistema mediante `-ot "per_layer_token_embd.*=CPU"`. Sin offload de la tabla, el fichero completo ocupa 29,91 GiB y no cabe en 16 GB.
- GPU recomendadas: RTX 5060 Ti 16 GB validada por el autor; GPU con 24 GB o más (RTX 4090, A5000) permiten offload reducido; A100/H100 quedan sobredimensionadas para esta cuantización.
- Cabe en GPU consumer de 16 GB solo con offload parcial a CPU; en GPUs de 32 GB o más (RTX 5090, A6000) podría residir completa en VRAM.
- Opciones de despliegue: llama.cpp (build reciente con soporte qwen4exp), Ollama y LM Studio. Se recomienda `-lm none` para evitar la sobrecarga de mmap con tensores en CPU.
- Rendimiento medido: 88,7–89,9 tok/s de decodificación sin decodificación especulativa en RTX 5060 Ti 16 GB con `-moe-cache-mib 11776`; 67,6–71,3 tok/s en ejecuciones conservadoras con 6 GiB de caché. `-lm none` aporta unas 13 tok/s adicionales frente a mmap.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Hadrian Compact-IQ4 (este) | ~55,5B totales, 35B-A3B | 1.048.576 | Apache 2.0 | GGUF único, 29,91 GiB | Hub de Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | ~55,5B totales, 35B-A3B | 1.048.576 | Apache 2.0 | pesos completos (BF16 y otros) | Hub de Hugging Face |
| Línea base NVFP4 del mismo modelo | ~55,5B totales | 1.048.576 | Apache 2.0 | NVFP4, 32,02 GiB | citada en la model card como referencia comparativa |
| Otras alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

El diferencial clave frente a la base es el tamaño (29,91 GiB frente a pesos BF16) y frente a la línea base NVFP4 la reducción de 2,12 GiB con mejores métricas en los tres benchmarks de razonamiento y código, a costa de un PPL de WikiText-2 ligeramente superior (+0,0158). Las diferencias en GPQA, HumanEval, MATH-500 y el total combinado no son estadísticamente significativas según los valores p de McNemar declarados.

## Limitaciones y advertencias

- Todos los benchmarks están marcados como no verificados en el Hub y proceden del autor; se han ejecutado en una única GPU con decodificación greedy y modo de pensamiento desactivado, por lo que no reflejan el rendimiento con muestreo ni con modo de pensamiento.
- No hay proyector de visión en esta cuantización; cualquier tarea multimodal queda fuera de alcance.
- El rendimiento en problemas matemáticos de dificultad L5 cae al 74,6 %, muy por debajo de L1-L4 (91–97 %).
- Riesgo de alucinación no cuantificado en la información disponible; como todo modelo generativo, requiere validación en aplicaciones sensibles.
- Sesgos conocidos no documentados en la información proporcionada.
- La ventana de 1.048.576 tokens es nativa del modelo base, pero no se aportan mediciones de degradación a contextos muy largos ni de consumo de KV cache a esa longitud.
- Requiere un build de llama.cpp con soporte qwen4exp; versiones antiguas no cargarán el fichero.
- Sin offload de la tabla de embeddings a CPU, no cabe en GPUs de 16 GB.
- Licencia Apache 2.0: permite uso comercial con atribución y conservación del aviso de licencia; no impone restricciones de campo de uso.
- Corregido un fallo de evaluación en MATH-500 en diciembre de 2026 (hadrian-labs/evals v2.2); comparaciones con resultados anteriores de este modelo pueden usar métricas inconsistentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HadrianLabs/Qwen4-35B-A3B-Hadrian-Compact-IQ4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de evaluación: https://github.com/hadrian-labs/evals
- Repositorio de Hadrian Labs: https://github.com/hadrian-labs
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
- Dataset GPQA Diamond: https://huggingface.co/datasets/fingertap/GPQA-Diamond
- Dataset HumanEval: https://huggingface.co/datasets/openai/openai_humaneval
- Dataset MATH-500: https://huggingface.co/datasets/HuggingFaceH4/MATH-500
