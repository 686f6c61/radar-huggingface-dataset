# 169Pi/Alpie_Seed_GGUF

## Resumen

Alpie Seed 9B GGUF es la distribucion cuantizada en formato GGUF del modelo Alpie Seed 9B, desarrollado por 169Pi AI y construido sobre Qwen3.5-9B del equipo Qwen. El modelo es multimodal de tipo image-text-to-text: acepta texto e imagen como entrada y genera texto, con soporte declarado para razonamiento, programacion y uso agente. Su proposito es habilitar inferencia local de un modelo de 9B en equipos de consumo, desde portatiles hasta telefonos, sin depender de la nube.

La relevancia de esta publicacion reside en la combinacion de tamano, licencia permisiva (Apache 2.0) y cuatro niveles de cuantizacion que cubren un rango de 3,02 GB a 5,63 GB, con una perdida de fidelidad medida para el nivel Q4_K_M del 94,1 % de coincidencia en el siguiente token respecto al modelo BF16 (KL media de 0,029). El contexto nativo del modelo base es de 262.144 tokens, aunque los builds GGUF solo se han probado hasta 32K.

El repositorio acumula 10.805 descargas y 41 likes, con un tamano total de 59,8 GB y 8.953.803.264 parametros de pesos completos segun los metadatos del Hub. La documentacion del autor indica que los builds se actualizan periodicamente en el mismo repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen35` (transformer, segun la model card); multimodal texto+imagen |
| Parametros totales | 8.953.803.264 (aprox. 9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens nativos (256K); builds GGUF probados hasta 32K |
| Tipos de cuantizacion | Q4_K_M, Q3_K_M, IQ2_M, IQ1_M (GGUF); proyector de vision en F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama y otros runtimes GGUF) |

Tamano de cada build segun la model card:

| Build | Tamano | Modos recomendados | Uso sugerido |
|---|---:|---|---|
| Q4_K_M | 5,63 GB | Thinking y non-thinking | Programacion y tareas exigentes; mayor fidelidad de texto medida |
| Q3_K_M | 4,62 GB | Thinking y non-thinking | Uso general, matematicas y codigo |
| IQ2_M | 3,7 GB | Non-thinking | Preguntas y respuestas cortas cuando Q3 no cabe; precision no establecida |
| IQ1_M | 3,02 GB | Non-thinking | Experimental, prompts cortos con memoria muy limitada |

## Arquitectura y entrenamiento

El modelo base es Alpie Seed 9B de 169Pi AI, derivado de Qwen3.5-9B del equipo Qwen. La arquitectura declarada en la model card es `qwen35`, con 9B parametros, entrada de texto e imagen y salida de texto. Para la parte de vision necesita un proyector independiente en F16 de 0,92 GB (o la etiqueta `:vision` en Ollama, 6,6 GB). La longitud de contexto nativa es de 262.144 tokens, pero los builds GGUF solo se han validado hasta 32K, con recomendacion de empezar en 8K.

Los datos de entrenamiento no se detallan en la informacion disponible: no se indica numero de tokens, composicion del dataset ni si se emplearon RLHF o DPO. Tampoco se describe ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, etc.). En cuanto a la cuantizacion, la model card indica que la fuente prevista es el checkpoint BF16 de Alpie Seed 9B, aunque la procedencia de un Q2_K heredado figura como no verificada.

## Capacidades

- Generacion de texto conversacional y multimodal: acepta texto e imagen y produce texto.
- Razonamiento: la model card reporta resultados en GPQA Diamond (84,32) sobre el modelo de 16 bits.
- Programacion: soporte declarado de tareas de codigo, con resultado SWE-Bench Verified de 61,20 en el modelo de 16 bits.
- Vision por computador / OCR: entrada de imagen mediante proyector F16; OCRBench de 90,30 en el modelo de 16 bits.
- Modo de razonamiento ("thinking") y modo directo ("non-thinking"), disponibles en Q4_K_M y Q3_K_M.
- Tareas agente: la model card incluye benchmarks de tipo agentic, aunque sin detallar cifras en la informacion proporcionada.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Soporte de tool calling / function calling: no disponible explicitamente en la model card.

## Casos de uso

- Inferencia local en portatil sin GPU dedicada: con Q4_K_M (5,63 GB) o Q3_K_M (4,62 GB) se puede ejecutar en un MacBook M2 de 16 GB a aproximadamente 14,1 tokens/s, lo que permite asistentes personales y resumen de documentos sin conexion.
- Asistencia de programacion en estacion de trabajo: el nivel Q4_K_M esta orientado por el autor a tareas de codigo y tareas exigentes; su fidelidad de 94,1 % respecto a BF16 reduce el riesgo de degradar la calidad del autocompletado o la generacion de funciones.
- Analisis de documentos e imagenes en movil: con el proyector F16 (0,92 GB) y un build Q4 se puede procesar OCR y preguntas sobre imagenes en un iPhone 17 Pro (9,6 tokens/s de generacion, 231 tokens/s de procesamiento de prompt).
- Automatizacion de respuestas cortas en entornos con memoria muy restringida: IQ2_M (3,7 GB) e IQ1_M (3,02 GB) permiten Q&A breve en dispositivos con menos de 6 GB disponibles, asumiendo menor precision.
- Prototipado de pipelines multimodales con llama.cpp u Ollama: al ser GGUF y usar la etiqueta `:vision` en Ollama, se puede integrar rapidamente en pruebas de concepto de clasificacion y descripcion de imagenes.
- Despliegue de servidores en CPU: en un PC Windows solo-CPU se midieron 16,7 tokens/s de procesamiento de prompt y 1,95 tokens/s de generacion con un build de 5,24 GB, suficiente para tareas por lotes no interactivas.
- Evaluacion de agentes y razonamiento de varios pasos: los modos thinking y non-thinking permiten alternar entre respuestas rapidas y cadenas de razonamiento dentro de la misma aplicacion.

## Benchmarks y rendimiento

Los resultados siguientes corresponden al modelo de 16 bits, no a los archivos GGUF; la model card advierte explicitamente de que no deben interpretarse como metricas de tarea de ninguna cuantizacion.

| Benchmark | Alpie Seed 9B (16 bits) | Notas |
|---|---:|---|
| GPQA Diamond | 84,32 | Modelo de 16 bits |
| SWE-Bench Verified | 61,20 | Modelo de 16 bits |
| OCRBench | 90,30 | Modelo de 16 bits |

La model card incluye graficas comparativas de reasoning, coding y agentic frente a Qwen3.5, Gemma 4, GPT-OSS y Sarvam, y de vision frente a GPT-5-Nano, Gemini 2.5 Flash-Lite, Qwen3-VL, Qwen3.5 y Gemma 4, pero no se proporcionan en la informacion disponible los valores numericos de esas comparativas.

Rendimiento medido en dispositivos (builds de 4 bits, 5,2-5,6 GB):

| Dispositivo | Tamano del build | Procesamiento de prompt | Generacion | Memoria maxima |
|---|---:|---:|---:|---:|
| NVIDIA RTX PRO 4500 | 5,24 GB | 3.057 tok/s | 110,7 tok/s | no disponible |
| MacBook M2, 16 GB | 5,23 GiB | aprox. 130 tok/s | aprox. 14,1 tok/s | aprox. 5,5 GB |
| iPhone 17 Pro | 5,62 GB | 231 tok/s | 9,6 tok/s | aprox. 7 GB |
| Samsung Galaxy Z Flip8 | 5,62 GB | 24,3 tok/s | 5,9 tok/s | aprox. 7 GB |
| PC Windows, solo CPU | 5,24 GB | 16,7 tok/s | 1,95 tok/s | 5,96 GB |

## Requisitos de hardware

- VRAM o memoria estimada para inferencia: 3,02 GB (IQ1_M), 3,7 GB (IQ2_M), 4,62 GB (Q3_K_M) y 5,63 GB (Q4_K_M); añadir 0,92 GB para el proyector de vision en F16.
- GPU recomendadas: NVIDIA RTX PRO 4500 como referencia medida (110,7 tokens/s con un build de 4 bits); el modelo cabe en gama consumer y en aceleradores integrados de Apple (M2 con 16 GB).
- Cabe en GPU de consumo: si, con los cuatro build de 4 bits o menos; en memoria unificada de Apple M2 de 16 GB el build de 4 bits consume aprox. 5,5 GB.
- Moviles: medido en iPhone 17 Pro (aprox. 7 GB de pico) y Samsung Galaxy Z Flip8 (aprox. 7 GB de pico).
- Opciones de despliegue: llama.cpp, Ollama (etiqueta `:vision` para multimodal, 6,6 GB), y cualquier runtime compatible con GGUF. Los tags del Hub incluyen endpoints_compatible.
- Latencia y throughput: los valores de la tabla de rendimiento anterior; la model card indica que la velocidad depende del hardware, el runtime, la longitud de contexto y la carga de trabajo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmark destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Alpie Seed 9B GGUF (este) | 9B | 256K nativo (32K probado en GGUF) | GPQA 84,32; SWE-Bench 61,20; OCRBench 90,30 (16 bits) | Apache 2.0 | Hugging Face, Ollama, Kaggle |
| Qwen3.5-9B (modelo base) | 9B | no disponible | no disponible en la informacion | no disponible | Hugging Face |
| Qwen3.5 | no disponible | no disponible | comparado en graficas de la model card | no disponible | no disponible |
| Gemma 4 | no disponible | no disponible | comparado en graficas de la model card | no disponible | no disponible |
| GPT-OSS | no disponible | no disponible | comparado en graficas de la model card | no disponible | no disponible |

La informacion proporcionada no incluye parametros, contexto ni condiciones de licencia de los modelos de comparacion; solo se cita que la model card los usa como referencia en sus graficas.

## Limitaciones y advertencias

- Los benchmarks publicados (GPQA, SWE-Bench, OCRBench) se midieron en el modelo de 16 bits: no reflejan la precision de los builds GGUF, y en IQ2_M o IQ1_M la precision de tareas formales no esta establecida.
- El nivel IQ1_M es experimental: la model card advierte de respuestas inconsistentes y repeticiones; solo adecuado para prompts cortos bajo restricciones severas de memoria.
- El contexto de 256K nativo no se ha validado en GGUF: el autor recomienda empezar en 8K y ampliar solo segun la memoria disponible; los builds se probaron hasta 32K, por lo que el rendimiento en ventanas largas no esta contrastado.
- Procedencia no verificada: la model card indica que la fuente por defecto de un Q2_K heredado no esta confirmada.
- Riesgo de alucinacion: no se han publicado tasas de alucinacion en la informacion disponible.
- Idiomas soportados: no disponibles; el rendimiento multilengue no se puede evaluar con los datos ofrecidos.
- Licencia Apache 2.0: permisiva para uso comercial, pero el repositorio no detalla obligaciones adicionales especificas de uso (por ejemplo, terminos de uso responsable) en la informacion disponible.
- Sesgos conocidos: no se han documentado en la model card proporcionada.
- El tag `endpoints_compatible` figura en los metadatos del Hub, pero la model card no describe el formato de chat plantilla ni el soporte de tool calling, lo que supone un riesgo para integraciones con frameworks de agentes.

## Enlaces

- Repositorio GGUF: https://huggingface.co/169Pi/Alpie_Seed_GGUF
- Modelo BF16 base: https://huggingface.co/169Pi/Alpie_seed
- Modelo Qwen3.5-9B (base upstream): https://huggingface.co/Qwen/Qwen3.5-9B
- Ollama: https://ollama.com/169pi/alpie-seed
- Kaggle: https://www.kaggle.com/models/alpie/alpie-seed-9b
- Detalles de evaluacion y benchmarks del modelo principal: https://huggingface.co/169Pi/Alpie_seed#benchmarks
