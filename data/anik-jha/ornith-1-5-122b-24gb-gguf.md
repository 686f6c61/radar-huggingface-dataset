# anik-jha/Ornith-1.5-122B-24GB-GGUF

## Resumen

Ornith-1.5-122B-24GB-GGUF es una cuantización GGUF podada por expertos del modelo MoE Ornith-1.5-122B (desarrollado por ornith-ai), publicada por el usuario anik-jha. El objetivo es permitir la ejecución completa del modelo en una GPU de 24 GB de VRAM, algo imposible con las cuantizaciones estándar del modelo original (la más pequeña de unsloth, UD-IQ1_M, ocupa 37,6 GB). Para lograrlo se elimina el 50 % de los expertos enrutados en cada capa mediante la técnica REAP, partiendo de la cuantización UD-IQ2_XXS de unsloth sin recuantizar ningún tensor.

El modelo base es un transformer MoE de tipo Qwen3.5-MoE con 48 capas MoE, 256 expertos enrutados por capa (8 activos por token) más un experto compartido, atención completa combinada con Gated DeltaNet y un bloque de predicción multi-token (MTP). El archivo resultante ocupa 19,9 GB (21,42 GB en unidades decimales) y permite un contexto de 32K tokens en 24 GB de VRAM, con una retención del 99,4 % en HumanEval+ y del 99,3 % en MBPP+ respecto a la referencia de 4 bits.

Es relevante porque demuestra que la poda de expertos guiada por calibración permite desplegar modelos MoE de gran tamaño en hardware de consumo, manteniendo prácticamente intacto el rendimiento en tareas de código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen3.5-MoE) con atención completa y Gated DeltaNet, 48 capas MoE |
| Parametros totales | 64.110.594.048 (metadatos del Hub); el modelo base se denomina 122B |
| Parametros activos | 8 de 256 expertos enrutados por capa más 1 experto compartido (modelo base); tras la poda, 8 de 128 expertos enrutados por capa |
| Longitud de contexto | 32.768 tokens evaluados en 24 GB; hasta 128K con 22,0 GB de VRAM (caché KV de 8 bits) |
| Tipos de cuantizacion | GGUF UD-IQ2_XXS (heredada de unsloth, sin recuantizar); caché KV en 8 o 16 bits |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Ornith-1.5-122B es un transformer de mezcla de expertos (MoE) con 48 capas MoE. Cada token se enruta a 8 de 256 expertos por capa, además de un experto compartido; los expertos enrutados representan el 93 % de los parámetros. Combina dos tipos de atención: atención completa y Gated DeltaNet. Incluye un bloque de predicción multi-token (MTP) para decodificación especulativa, que ha sido eliminado en esta cuantización. El modelo razona antes de responder por defecto (etiquetas think) y su plantilla de chat permite desactivar el razonamiento mediante `enable_thinking: false`.

La poda se realizó con la técnica REAP (router weight times expert output size, promediada sobre los tokens enrutados al experto). Se midió la contribución de cada experto sobre 3,54 millones de tokens: una mezcla de calibración de 2.047 conversaciones (35 % instrucciones de código, 30 % chat general, 17,5 % trayectorias de agentes de ingeniería de software, 17,5 % llamadas a funciones; 3,08M tokens) y 128 respuestas de razonamiento del propio Ornith a prompts de código (0,46M tokens), todo ejecutado con la cuantización UD-Q4_K_XL de unsloth. Se conservaron los 128 mejores expertos de 256 en cada capa (REAP50). La poda es una copia byte a byte: los expertos conservados, sus filas de router y el resto de tensores son idénticos a los del archivo de unsloth, verificado tensor por tensor (879 tensores). El experto compartido, ambos tipos de atención, los embeddings y la cabeza de salida no se modifican. La estabilidad de las puntuaciones de los expertos se comprobó: las clasificaciones de las dos mitades del conjunto de calibración correlacionan con una mediana de 0,988 entre capas (0,967 en la capa menos estable).

## Capacidades

- Generación de texto y razonamiento previo a la respuesta (modo thinking activado por defecto, desactivable en la plantilla de chat).
- Generación de código y resolución de problemas de programación, con evaluación específica en HumanEval+ y MBPP+.
- Soporte de llamadas a funciones (function calling) y trayectorias de agentes de ingeniería de software, presentes en el conjunto de calibración.
- Razonamiento multi-paso y modo agente.
- Capacidades multilingües: no disponible.
- Visión: el proyector de visión no está incluido y no se ha probado.
- Decodificación especulativa MTP: no disponible en este archivo (bloque MTP eliminado).

## Casos de uso

- Asistente de programación local en estación de trabajo: el modelo cabe completo en una GPU de 24 GB con 32K de contexto, lo que permite autocompletado, generación de funciones y revisión de código sin depender de servicios en la nube.
- Agentes de ingeniería de software: la mezcla de calibración incluyó trayectorias de agentes y llamadas a funciones, por lo que el modelo está orientado a flujos de edición de código con herramientas.
- Integración en pipelines de CI/CD: con soporte de function calling y un servidor llama-server, puede invocarse para generar parches, tests o explicaciones de fallos de forma reproducible.
- Evaluación de modelos MoE en hardware limitado: sirve como referencia para investigar el impacto de la poda de expertos en modelos de gran tamaño.
- Prototipado de aplicaciones conversacionales con requisitos de privacidad: al ejecutarse en local con licencia MIT, permite desplegar chat con razonamiento sin enviar datos a terceros.
- Generación de código en entornos con presupuesto de VRAM ajustado: con 19,9 GB de archivo y 20,5 GB de VRAM a 32K con caché KV de 8 bits, es viable en tarjetas de 24 GB de gama profesional o de consumo.

## Benchmarks y rendimiento

| Benchmark | Ornith UD-Q4_K_XL (referencia) | Este repo (REAP50 UD-IQ2_XXS) | Retención |
|---|---|---|---|
| HumanEval+ (pass@1, reasoning on) | 0,945 | 0,939 | 99,4 % (IC 95 %: 96,1-102,6 %) |
| MBPP+ (pass@1, reasoning on) | 0,810 | 0,804 | 99,3 % (IC 95 %: 95,7-103,0 %) |
| Respuestas que alcanzan el límite de 32K tokens (HumanEval+ / MBPP+) | 0 / 0 | 2 / 5 | — |

Detalles de la evaluación: EvalPlus HumanEval+ (164 problemas) y MBPP+ (378), servidos con llama-server, razonamiento activado, temperatura 0,6, top-p 0,95, top-k 20, min-p 0, una semilla fija por problema, una muestra por problema y hasta 32.768 tokens generados. Una respuesta que alcanza el límite de tokens cuenta como fallo. La referencia es la cuantización de 4 bits UD-Q4_K_XL de unsloth (la Q8_0 era demasiado grande para la máquina de evaluación), por lo que las cifras combinan el coste de la poda con el paso de 4 a 2 bits; el modelo de 2 bits sin podar no se evaluó. En HumanEval+, la respuesta mediana fue de 999 tokens frente a 1.010 de la referencia, y la media de 1.832 frente a 1.306.

## Requisitos de hardware

- VRAM estimada: 20,5 GB a 32K de contexto con caché KV de 8 bits; 20,8 GB con caché KV de 16 bits; 22,0 GB a 128K con caché KV de 8 bits (medido al arrancar el servidor, un slot, todas las capas en GPU, flash attention activado).
- GPU recomendadas: tarjetas de 24 GB de VRAM (por ejemplo, RTX 4090 o RTX 3090); el modelo está diseñado específicamente para caber en 24 GB.
- Cabe en GPU de consumo: sí, en GPUs de 24 GB como la RTX 4090.
- Opciones de despliegue: llama.cpp con soporte Qwen3.5-MoE (`qwen35moe`), evaluado en el commit `36cbf415` con un parche local menor. LM Studio y Ollama no han sido probados.
- Comando de ejemplo: `llama-server -m Ornith-1.5-122B-24GB-REAP50-UD-IQ2_XXS.gguf -ngl 99 -c 32768 -ctk q8_0 -ctv q8_0 -fa on --temp 0.6 --top-p 0.95 --top-k 20 --min-p 0`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en código | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-122B-24GB-GGUF (este repo) | 64,1B en metadatos del Hub (122B nominales), 50 % de expertos podados | 32K en 24 GB; hasta 128K con 22 GB | HumanEval+ 0,939; MBPP+ 0,804 | MIT | Hugging Face, GGUF para llama.cpp |
| Ornith-1.5-122B UD-Q4_K_XL (unsloth) | 122B nominales, sin poda | 32K requiere 71,9 GB de VRAM | HumanEval+ 0,945; MBPP+ 0,810 | MIT (modelo base) | Hugging Face, GGUF |
| Ornith-1.5-122B UD-IQ1_M (unsloth) | 122B nominales, sin poda | no disponible | no disponible | MIT (modelo base) | Hugging Face, GGUF de 37,6 GB |

## Limitaciones y advertencias

- La poda se calibró con una mezcla mayoritariamente de código (70 % de instrucciones de código, trayectorias de agentes y llamadas a funciones), y solo se evaluó en tareas de código; el rendimiento en otros dominios no está medido.
- El modelo podado a veces sigue razonando sin terminar: 2 respuestas alcanzaron el límite de 32K tokens en HumanEval+ y 5 en MBPP+. Se recomienda fijar un límite de tokens por respuesta.
- La media de tokens por respuesta en HumanEval+ aumentó de 1.306 a 1.832 respecto a la referencia.
- La comparación con la referencia combina el efecto de la poda y el paso de 4 a 2 bits; el modelo de 2 bits sin podar no se evaluó.
- El bloque MTP está eliminado: no se puede usar decodificación especulativa MTP con este archivo.
- No incluye proyector de visión y la visión no se ha probado.
- LM Studio y Ollama no han sido probados; requiere una build de llama.cpp con soporte `qwen35moe`.
- El modo sin razonamiento (`enable_thinking: false`) no fue evaluado.
- Idiomas soportados: no disponible; no hay datos sobre sesgos conocidos ni sobre tasas de alucinación.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base ornith-ai/Ornith-1.5-122B.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/anik-jha/Ornith-1.5-122B-24GB-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-122B
- Paper del método REAP: https://arxiv.org/abs/2607.16721
- Workshop COLM 2026 on Efficient Reasoning: https://wdlctc.github.io/efficient-reasoning-2026/
