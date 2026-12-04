# brevitech/sarvam-30b-gguf

## Resumen

Sarvam-30B es un modelo de lenguaje de arquitectura Mixture of Experts (MoE) desarrollado originalmente por Sarvam AI, orientado a la generacion de texto multilingue con especial enfasis en ingles y 22 lenguas indias. Esta ficha cubre la distribucion `brevitech/sarvam-30b-gguf`, un empaquetado independiente realizado por Brevitech que ofrece el modelo en formato GGUF con cuantizacion Q4_K_M en un unico archivo, disenado para inferencia local mediante llama.cpp, Ollama, LM Studio y Jan.

El modelo cuenta con aproximadamente 32.150 millones de parametros totales, 19 capas de decoder, atencion con Grouped-Query Attention (64 cabezas de query y 4 de key/value), 128 expertos por capa con 6 expertos enrutados activos por token mas un experto compartido, y una ventana de contexto maxima de 131.072 tokens. El vocabulario es de 262.144 entradas.

La relevancia de esta release radica en la compresion: el artefacto Q4_K_M ocupa 19,58 GB frente a los 128,61 GB del original en FP32, una reduccion del 84,78%, lo que permite ejecutar un modelo MoE de 32B en GPUs de consumo como la RTX 5090 o la RTX 4090. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), `SarvamMoEForCausalLM` (identificador `sarvam_moe`) |
| Parametros totales | 32.152.650.368 (~32B) |
| Parametros activos | 6 expertos enrutados + 1 compartido por token (numero exacto de parametros activos no disponible) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | Q4_K_M (4-bit K-Quant Medium); pesos primarios Q4_K, tensores sensibles Q6_K, normalizacion y seleccionados F32 |
| Idiomas soportados | Ingles y 22 lenguas indias: hindi, bengali, tamil, telugu, marathi, gujarati, kannada, malayo, punyabi, odia, assames, urdu, sanscrito, nepali, sindhi, konkani, maithili, dogri, manipuri, santali, cachemir y bodo |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF en archivo unico (Q4_K_M); original en safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer decoder-only con capas MoE. Cada una de las 19 capas de decoder contiene 128 expertos, de los cuales se activan 6 enrutados por token mas un experto compartido, lo que reduce el coste computacional de inferencia manteniendo la capacidad de una red con parametros mucho mayores. La dimension oculta es de 4.096; la dimension intermedia es de 8.192 en las capas densas y de 1.024 en las capas MoE. La atencion usa GQA con 64 cabezas de query y 4 de key/value, lo que reduce el tamano de la cache KV. El vocabulario de 262.144 entradas esta claramente orientado a la cobertura de lenguas indias.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. La release de Brevitech es exclusivamente un empaquetado y cuantizacion del modelo original de Sarvam AI: la conversion se realizo localmente con llama.cpp (commit `8bf88ba93`, build 12558) sobre Ubuntu 22.04, CUDA 13.5, arquitectura `sm_120a`, con soporte de CUDA y FlashAttention. La cuantizacion Q4_K_M aplica cuantizacion por bloques de 4 bits a la mayoria de pesos, manteniendo tensores sensibles en Q6_K y normalizacion en F32 para preservar precision numerica.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y 22 lenguas indias.
- Razonamiento y respuesta a instrucciones en contextos de hasta 131.072 tokens.
- Cobertura multilingue amplia del subcontinente indio, incluyendo lenguas de bajos recursos como santali, bodo, manipuri o cachemir.
- Inferencia local sin dependencia de APIs alojadas, gracias al formato GGUF de archivo unico.
- Compatibilidad con runtimes de inferencia local: llama.cpp, Ollama, LM Studio y Jan.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente en lenguas indias: el modelo puede gestionar conversaciones multi-turno en hindi, bengali, tamil o telugu con hasta 131.072 tokens de contexto, lo que permite mantener historiales largos y documentacion de referencia en la misma ventana sin truncar.
- Despliegue soberano en infraestructura propia: organizaciones que no pueden enviar datos a APIs externas pueden ejecutar el GGUF Q4_K_M de 19,58 GB en una RTX 4090 o RTX 5090 local, cumpliendo requisitos de residencia de datos.
- Procesamiento de documentos largos multilingues: resumen, extraccion y respuesta sobre contratos, informes o normativa en ingles y lenguas indias aprovechando la ventana de 131k tokens.
- Traduccion y localizacion: traduccion entre ingles y las 22 lenguas indias soportadas, util para productos digitales dirigidos al mercado indio.
- Asistentes en el borde (edge): con Ollama o llama.cpp sobre una estacion de trabajo con GPU de 24-32 GB, se puede ofrecer un asistente conversacional local sin latencia de red ni coste por token.
- Investigacion en NLP de lenguas indias: evaluacion y experimentacion con un MoE de 32B en tareas de generacion para lenguas de bajos recursos, con licencia Apache 2.0 que permite modificacion y redistribucion.
- Generacion de contenido y prototipado rapido: iteracion local sobre prompts y plantillas conversacionales con 385,8 tokens/s de generacion medidos en RTX 5090, lo que acelera ciclos de prueba.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos de rendimiento son mediciones de inferencia en hardware concreto:

| Metrica | RTX 5090 (32 GB GDDR7) |
|---|---:|
| Generacion de tokens | 385,8 tokens/s |
| Evaluacion de prompt | 226,5 tokens/s |

Entorno de medida: Intel Core i9-14900KS (24 nucleos / 32 hilos), 64 GB RAM, NVMe PCIe de 1,8 TB, Ubuntu 22.04, CUDA 13.5, llama.cpp build 12558 con CUDA y FlashAttention.

## Requisitos de hardware

- VRAM estimada para inferencia: el artefacto Q4_K_M ocupa 19,58 GB; se recomienda un minimo de 24 GB de VRAM para offload completo con margen para buffers de computo y cache KV.
- GPU recomendadas para offload completo (`-ngl 99`): RTX 5090 (32 GB), RTX 4090 (24 GB), RTX 3090 (24 GB), RTX 6000 Ada (48 GB). Con 32 GB o mas se dispone de mayor margen operativo.
- Cabe en GPU de consumo: si, en RTX 4090 y RTX 3090 con 24 GB, aunque el margen es ajustado y depende de la longitud de contexto y del tamano de la cache KV.
- Opciones de despliegue: llama.cpp (runtime principal), Ollama, LM Studio y Jan.
- Latencia y throughput medidos: 385,8 tokens/s de generacion y 226,5 tokens/s de evaluacion de prompt en RTX 5090 con el entorno descrito. No hay datos de latencia para otras GPU.
- Nota: el rendimiento real depende de la VRAM disponible, el ancho de banda de memoria, la longitud de contexto, el tamano de batch, la configuracion del runtime y el grado de offload a GPU.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo que permitan una comparacion de rendimiento fiable con alternativas. La siguiente tabla compara unicamente caracteristicas estructurales verificables:

| Modelo | Parametros | Contexto | Licencia | Formato local |
|---|---|---|---|---|
| Sarvam-30B (esta release, Q4_K_M) | ~32B MoE, 6+1 expertos activos | 131.072 | Apache 2.0 | GGUF archivo unico, 19,58 GB |
| Sarvam-30B original (sarvamai) | ~32B MoE | 131.072 | Apache 2.0 | Safetensors FP32, 128,61 GB |
| Alternativas de misma categoria | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la informacion proporcionada modelos comparables de la misma categoria con datos verificables de parametros, contexto y rendimiento.

## Limitaciones y advertencias

- La cuantizacion Q4_K_M introduce perdida de precision respecto al modelo original en FP32; el impacto exacto en calidad no esta cuantificado en la informacion disponible.
- No se han publicado evaluaciones de sesgo, toxicidad o alucinacion para esta release ni para el modelo original en la informacion proporcionada.
- La cobertura multilingue esta fuertemente sesgada hacia lenguas indias e ingles; el rendimiento en otras lenguas no esta documentado.
- El contexto maximo de 131.072 tokens incrementa el consumo de cache KV y puede reducir el margen de VRAM en GPU de 24 GB.
- La licencia Apache 2.0 permite uso comercial, pero el empaquetado GGUF es una distribucion independiente de Brevitech, no oficial de Sarvam AI; conviene verificar la procedencia y el modelo base antes de uso en produccion.
- Los datos de throughput solo estan medidos en RTX 5090; no hay garantias de rendimiento equivalente en otras GPU.
- No hay informacion sobre soporte de tool calling ni de modo thinking, por lo que no debe asumirse su disponibilidad en pipelines de agentes.
- El repositorio tiene un volumen de descargas bajo (1.613) y un solo like, lo que sugiere poca validacion comunitaria hasta la fecha.

## Enlaces

- Repositorio Hugging Face de esta release: https://huggingface.co/brevitech/sarvam-30b-gguf
- Modelo original de Sarvam AI: https://huggingface.co/sarvamai/sarvam-30b
- llama.cpp (runtime principal): https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
- LM Studio: https://lmstudio.ai
- Jan: https://jan.ai
