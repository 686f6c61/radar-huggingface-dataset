# devneko/Inkling-2-Mini-JA

## Resumen

Inkling-2-Mini-JA es un ajuste fino del modelo thinkingmachines/Inkling-2-Mini, desarrollado por el usuario devneko, orientado a mejorar el rendimiento en japones manteniendo las capacidades originales en ingles. El modelo base es un transformer con arquitectura MoE y mecanismo de bucles (looped-transformer) de 26.386 millones de parametros totales, con 3.400 millones de parametros activos por token y un equivalente efectivo de 5.400 millones tras aplicar tres iteraciones de bucle. El ajuste se realizo mediante destilacion de contexto 100% on-policy combinada con rejection sampling RFT, un enfoque que preserva la distribucion nativa de las etiquetas think del modelo base.

La relevancia de este modelo radica en su enfoque metodologico: en lugar de un SFT convencional, se emplea destilacion on-policy sobre las propias salidas del modelo base, lo que segun el autor evita la degradacion de la capacidad de razonamiento nativa. Los resultados publicados muestran mejoras marginales sobre el modelo base en la media de benchmarks japoneses publicos (+0.13 puntos en 7 tareas) y mejoras notables en tareas de instruccion estricta (J-IFEval propio, +0.83 puntos en modo Prompt Strict). El modelo se distribuye bajo licencia Apache 2.0 con pesos en BF16, GGUF Q8_0 y adaptadores LoRA.

El modelo esta pensado para aplicaciones de generacion de texto y conversacion en japones e ingles, con soporte de razonamiento explicito mediante etiquetas think y un parametro de esfuerzo de razonamiento configurable. Su tamano compacto en parametros activos lo hace viable en hardware de gama alta de consumo cuando se cuantiza adecuadamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con looped-transformer (3 iteraciones de bucle) |
| Parametros totales | 26.386.412.544 (26,4B) |
| Parametros activos | 3,4B por token; 5,4B efectivos con 3 bucles |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos completos), Q8_0 GGUF, LoRA 16-bit |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), GGUF (Q8_0), adaptadores LoRA |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini emplea una arquitectura MoE con mecanismo de bucles: el mismo bloque transformer se aplica tres veces sobre la representacion, lo que incrementa la profundidad efectiva sin aumentar proporcionalmente el numero de parametros. Con 26,4B parametros totales y solo 3,4B activos por token, el coste computacional por inferencia se mantiene bajo, mientras que las tres iteraciones de bucle elevan el equivalente efectivo a 5,4B. Esta combinacion busca un equilibrio entre capacidad y eficiencia, similar en espiritu a otras arquitecturas MoE con parametros activos reducidos.

El ajuste fino se realizo con Unsloth (FastModel, LoRA de rango 16 en 16 bits, `train_on_responses_only`) sobre 1.991 muestras durante 250 pasos globales, con una perdida de entrenamiento final de 0,302 y un pico de VRAM de 58,95 GB. La innovacion principal es el uso de destilacion de contexto 100% on-policy: el modelo genera sus propias trayectorias de razonamiento y estas se filtran mediante rejection sampling antes de usarse como objetivo de entrenamiento. El dataset cubre ocho dominios de Wikipedia japonesa en formato de opcion multiple, JAQKET, AIO, JCommonsenseQA y un conjunto de replay de MMLU en ingles para mitigar el olvido catastrofico. Se aplico descontaminacion por n-gramas de 18 tokens contra todos los benchmarks de evaluacion. El entrenamiento uso 2 epocas, learning rate de 1,5e-5, warmup del 8% y max_seq_length de 2048.

## Capacidades

- Generacion de texto y conversacion multi-turno en japones e ingles.
- Razonamiento explicito mediante etiquetas think nativas, con nivel de esfuerzo configurable (`reasoning_effort`).
- Comprension lectora y respuesta a preguntas de opcion multiple en dominios como cultura, geografia, historia, derecho y salud.
- Razonamiento matematico basico (evaluado en MGSM-JA).
- Seguimiento estricto de instrucciones (evaluado en J-IFEval propio con modos Prompt Strict e Inst Strict).
- Similitud semantica y tareas de inferencia de lenguaje natural (JSTS, JNLI).
- Capacidades en ingles preservadas mediante replay de MMLU (87,50% en MMLU-EN Anchor).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision: el tag de pipeline es image-text-to-text, pero la model card no detalla funcionalidad multimodal; no disponible.

## Casos de uso

- Atencion al cliente en japones: el modelo puede gestionar conversaciones multi-turno con respuestas coherentes en japones, aprovechando su entrenamiento en dominios como cultura, salud y derecho para resolver consultas frecuentes. Su tamano activo de 3,4B permite desplegarlo en servidores modestos.
- Generacion de contenido editorial en japones: redaccion de articulos, resumenes y respuestas con seguimiento estricto de formato (J-IFEval de 98,26% en Inst Strict), adecuado para pipelines que requieren salidas estructuradas.
- Evaluacion educativa automatizada: el modelo responde preguntas de opcion multiple en dominios academicos (MMLU-ProX-JA 76,00%, MGSM-JA 90,50%), lo que lo hace util para sistemas de tutoria o generacion de examenes de practica.
- Procesamiento de documentacion tecnica bilingue: con soporte de japones e ingles y capacidades de comprension lectora, puede emplearse para traduccion asistida, resumen de manuales o extraccion de informacion de documentos mixtos.
- Chatbot especializado en cultura japonesa: el ajuste incluye datos de Wikipedia japonesa en ocho dominios y JCommonsenseQA (98,67%), lo que lo hace adecuado para asistentes turisticos o divulgativos.
- Clasificacion y similitud semantica: con resultados en JSTS (88,98% Pearson) y JNLI, puede integrarse en sistemas de busqueda semantica o deduplicacion de textos en japones.
- Razonamiento con esfuerzo configurable: el parametro `reasoning_effort` permite ajustar el coste computacional segun la tarea, util en entornos con latencia estricta donde se requiere modo de bajo razonamiento.

## Benchmarks y rendimiento

Los resultados publicados por el autor comparan el modelo con Qwen3.8-27B (medido con el mismo harness) y con el modelo base Inkling-2-Mini. Todas las evaluaciones usan `reasoning_effort="low"` y `temperature=0.0`.

| Benchmark | Muestras | Qwen3.8-27B | Inkling-2-Mini (base) | Inkling-2-Mini-JA |
|---|---:|---:|---:|---:|
| JamC-QA | 600 | 61,33% | 54,17% | 53,83% |
| MMMLU-JA | 200 | 86,00% | 87,00% | 88,00% |
| MMLU-ProX-JA | 200 | 74,50% | 74,50% | 76,00% |
| MGSM-JA | 200 | 89,50% | 89,50% | 90,50% |
| JSTS (Pearson) | 300 | 90,27% | 89,22% | 88,98% |
| JSTS (Spearman) | 300 | 88,43% | 87,42% | 86,53% |
| JNLI | 300 | 78,33% | 74,67% | 71,67% |
| JCommonsenseQA | 300 | 97,33% | 97,67% | 98,67% |
| Media 7 publicos | 2100 | 82,47% | 80,96% | 81,09% |
| J-IFEval propio (Prompt Strict) | 120 | 68,33% | 94,17% | 95,00% |
| J-IFEval propio (Inst Strict) | 120 | 75,43% | 97,61% | 98,26% |
| MMLU-EN Anchor | 200 | 89,00% | 86,50% | 87,50% |

Desglose de JamC-QA por categoria (modelo ajustado frente a base): cultura 49,4% (+5,1), custom 62,0% (+2,5), geografia 36,7% (+1,3), gobierno 59,5% (-12,7), salud 77,1% (-2,1), historia 55,7% (-3,8), derecho 62,0% (+2,5), identidad regional 37,2% (+3,9).

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 52,8 GB solo para pesos (26,4B parametros x 2 bytes), mas overhead de activaciones y cache KV; se recomienda un minimo de 64 GB.
- VRAM estimada en Q8_0 GGUF: aproximadamente 26,4 GB para pesos, viable en GPUs de 32 GB o superiores.
- GPU recomendadas: A100 80GB o H100 para BF16; RTX 4090 (24 GB) no es suficiente para Q8_0 completo, pero si para cuantizaciones de 4 bits no incluidas en el repositorio.
- Cabe en GPU de consumo: solo con cuantizaciones inferiores a Q8_0 (no incluidas en el repo); en RTX 4090 seria necesario Q4_K_M o similar, no disponible en la informacion proporcionada.
- Opciones de despliegue: llama.cpp / llama-server (soportado con GGUF Q8_0 y `--jinja`), transformers (pesos BF16), vLLM (usado por el autor para Qwen3.8-27B en la comparativa, aunque no se confirma soporte para este modelo).
- Latencia y throughput: no disponible en la informacion proporcionada. El entrenamiento consumio 5.368 segundos para 250 pasos con pico de 58,95 GB de VRAM.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Media JP 7 benchmarks |
|---|---:|---:|---|---|---:|
| Inkling-2-Mini-JA | 26,4B | 3,4B (5,4B efectivos) | no disponible | Apache 2.0 | 81,09% |
| Inkling-2-Mini (base) | 26,4B | 3,4B (5,4B efectivos) | no disponible | Apache 2.0 | 80,96% |
| Qwen3.8-27B | 27B (aprox.) | no disponible | no disponible | no disponible | 82,47% |

La comparativa se limita a los modelos incluidos en la model card. No se dispone de informacion sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El ajuste mejora marginalmente la media de benchmarks publicos (+0,13 puntos sobre el base), pero degrada tareas especificas: JNLI cae 3,00 puntos, JSTS Pearson 0,24 puntos y JamC-QA 0,34 puntos respecto al base.
- En el desglose de JamC-QA, la categoria de gobierno sufre una caida de 12,7 puntos respecto al modelo base, lo que indica un riesgo de regresion en dominios especificos.
- JCommonsenseQA incluye 281 muestras del split de entrenamiento en los datos de ajuste, por lo que su resultado es una evaluacion in-distribution y no refleja generalizacion real.
- El modelo esta especializado en japones e ingles; no se garantiza rendimiento en otros idiomas.
- La longitud de contexto no esta documentada, lo que limita la planificacion de despliegues con ventanas largas.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de factualidad ni de calibracion.
- No se han publicado datos sobre sesgos demograficos, politicos o culturales.
- El tag de pipeline es image-text-to-text, pero no se documentan capacidades multimodales reales; tratar con cautela.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base es de thinkingmachines y se recomienda verificar los terminos del modelo original.
- El modelo se entreno con solo 1.991 muestras y 250 pasos, lo que puede limitar la robustez en dominios no cubiertos por el dataset.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/devneko/Inkling-2-Mini-JA
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Version Unsloth del base: https://huggingface.co/unsloth/Inkling-2-Mini
- Dataset de entrenamiento: https://huggingface.co/datasets/devneko/inkling-2-mini-ja-rft-v5
- Benchmark JamC-QA: https://huggingface.co/datasets/sbintuitions/JamC-QA
- Benchmark MMMLU: https://huggingface.co/datasets/openai/MMMLU
- Benchmark MMLU-ProX: https://huggingface.co/datasets/li-lab/MMLU-ProX
- Benchmark MGSM: https://huggingface.co/datasets/jbross-ibm-research/mgsm
- Benchmark JGLUE: https://huggingface.co/datasets/yahoojapan/JGLUE
- Benchmark JCommonsenseQA: https://huggingface.co/datasets/sbintuitions/JCommonsenseQA
- Benchmark MMLU: https://huggingface.co/datasets/cais/mmlu
