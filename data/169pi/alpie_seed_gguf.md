# 169Pi/Alpie_Seed_GGUF

## Resumen

Alpie Seed 9B GGUF es la distribucion cuantizada en formato GGUF de Alpie Seed 9B, un modelo multimodal (entrada de texto e imagen, salida de texto) desarrollado por 169Pi AI y construido sobre la arquitectura `qwen35` de Qwen3.5-9B. El modelo resuelve el problema de ejecutar un modelo de razonamiento y vision de 9.000 millones de parametros en hardware local sin depender de la nube, ofreciendo builds desde 1 bit hasta 4 bits con tamanos de archivo entre 3,02 GB y 5,63 GB.

La relevancia actual radica en que estas cuantizaciones permiten inferencia offline en portatiles, estaciones de trabajo e incluso telefonos moviles mediante llama.cpp y Ollama, manteniendo una fidelidad declarada del 94,1% de coincidencia en el siguiente token para el build Q4_K_M respecto al modelo BF16 (KL media de 0,029). El modelo base declara una ventana de contexto nativa de 262K tokens, aunque los builds GGUF se han probado hasta 32K. La licencia Apache 2.0 facilita el uso comercial y la integracion en productos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen35` (transformer, modelo base Qwen3.5-9B) |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262K tokens nativa; builds GGUF probados hasta 32K |
| Tipos de cuantizacion | Q4_K_M (5,63 GB), Q3_K_M (4,62 GB), IQ2_M (3,7 GB), IQ1_M (3,02 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama); proyector de vision F16 de 0,92 GB |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura `qwen35` heredada de Qwen3.5-9B, con 9.000 millones de parametros y soporte multimodal de entrada (texto e imagen) con salida de texto. Los builds GGUF se derivan del checkpoint BF16 de Alpie Seed 9B mediante cuantizacion, no de un reentrenamiento. El proyector de vision es un archivo F16 independiente de 0,92 GB, o bien se distribuye integrado bajo la etiqueta `:vision` en Ollama (6,6 GB).

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas como RLHF o DPO. La model card menciona modos de razonamiento (thinking y non-thinking), lo que sugiere un entrenamiento orientado a razonamiento explicito, pero no se detalla el procedimiento. La innovacion tecnica destacable es la propia cuantizacion: el build Q4_K_M conserva el 94,1% de coincidencia en el siguiente token frente al BF16, con una divergencia KL media de 0,029, lo que permite ejecutar el modelo en 3 a 6 GB de memoria.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento con modo thinking y modo non-thinking (los builds IQ2_M e IQ1_M solo soportan non-thinking).
- Generacion y comprension de codigo, con benchmarks de SWE-Bench Verified.
- Matematicas y razonamiento cientifico (GPQA Diamond).
- Capacidades agenticas y de razonamiento multi-paso.
- Vision: entrada de imagenes con el proyector F16 de 0,92 GB; OCR (OCRBench).
- Ejecucion offline en llama.cpp y Ollama.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia de codigo en local: con Q4_K_M (5,63 GB) y modo thinking, el modelo puede resolver tareas de edicion y generacion de codigo en un portatil con GPU consumer, sin enviar codigo propietario a servicios externos. El benchmark SWE-Bench Verified de 61,20 en el modelo de 16 bits respalda su idoneidad para tareas agenticas de reparacion de codigo.
- Analisis de documentos e imagenes en dispositivo: el proyector de vision de 0,92 GB permite extraer texto de capturas, facturas o formularios (OCRBench 90,30) en un flujo completamente offline, util en entornos con requisitos de privacidad o sin conectividad.
- Atencion al cliente en el borde: desplegado con Ollama en un servidor modesto, el modelo gestiona conversaciones multi-turno con hasta 32K tokens de contexto probados, suficiente para historiales largos de cliente y documentacion de producto.
- Razonamiento cientifico asistido: con GPQA Diamond de 84,32 en 16 bits, el modelo puede apoyar tareas de preguntas y respuestas de nivel avanzado en dominios tecnicos, ejecutandose en una estacion de trabajo con GPU.
- Inferencia en movil: los builds IQ2_M (3,7 GB) e IQ1_M (3,02 GB) permiten ejecutar el modelo en telefonos como el iPhone 17 Pro (9,6 tok/s) o el Samsung Galaxy Z Flip8 (5,9 tok/s), habilitando asistentes locales sin red.
- Prototipado rapido de agentes: con soporte de modos thinking y non-thinking y compatibilidad con endpoints, el modelo sirve para iterar sobre pipelines agenticos en local antes de escalar a modelos mayores, reduciendo coste de desarrollo.
- Educacion y tutoria offline: en un PC sin GPU (1,95 tok/s en CPU) el modelo puede servir como tutor de matematicas y programacion en entornos escolares sin conexion, usando IQ2_M o IQ1_M segun la memoria disponible.

## Benchmarks y rendimiento

Los resultados siguientes se midieron sobre el modelo de 16 bits, no sobre los builds GGUF. La model card advierte de que la cuantizacion sacrifica precision a cambio de tamano.

| Benchmark | Alpie Seed 9B (16 bits) |
|---|---|
| GPQA Diamond | 84,32 |
| SWE-Bench Verified | 61,20 |
| OCRBench | 90,30 |

Rendimiento medido en dispositivos reales con builds de 4 bits (5,2 a 5,6 GB):

| Dispositivo | Build | Procesamiento de prompt | Generacion | Memoria pico |
|---|---:|---:|---:|---:|
| NVIDIA RTX PRO 4500 | 5,24 GB | 3.057 tok/s | 110,7 tok/s | no disponible |
| MacBook M2, 16 GB | 5,23 GiB | ~130 tok/s | ~14,1 tok/s | ~5,5 GB |
| iPhone 17 Pro | 5,62 GB | 231 tok/s | 9,6 tok/s | ~7 GB |
| Samsung Galaxy Z Flip8 | 5,62 GB | 24,3 tok/s | 5,9 tok/s | ~7 GB |
| PC Windows, solo CPU | 5,24 GB | 16,7 tok/s | 1,95 tok/s | 5,96 GB |

Fidelidad de cuantizacion: Q4_K_M coincide con el modelo BF16 en el 94,1% de los siguientes tokens (KL media 0,029). No se publican cifras equivalentes para Q3_K_M, IQ2_M ni IQ1_M.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 3 y 6 GB segun el build (IQ1_M 3,02 GB, IQ2_M 3,7 GB, Q3_K_M 4,62 GB, Q4_K_M 5,63 GB), mas el espacio de la cache KV, que crece con la longitud de contexto. Con vision, anadir 0,92 GB del proyector o usar la etiqueta `:vision` de Ollama (6,6 GB).
- GPU recomendadas: NVIDIA RTX PRO 4500 (110,7 tok/s con build de 4 bits); cualquier GPU con al menos 6-8 GB de VRAM para Q4_K_M con margen para la cache KV.
- GPU consumer: cabe en GPUs consumer de 6-8 GB de VRAM con builds de 2-4 bits; el iPhone 17 Pro y el Galaxy Z Flip8 lo ejecutan con unos 7 GB de memoria pico.
- Opciones de despliegue: llama.cpp, Ollama (comando y etiqueta `:vision`), y cualquier runtime compatible con GGUF. Existe tambien una version en Kaggle.
- Latencia y throughput: 110,7 tok/s en RTX PRO 4500, ~14,1 tok/s en MacBook M2 (16 GB), 9,6 tok/s en iPhone 17 Pro, 5,9 tok/s en Galaxy Z Flip8 y 1,95 tok/s en PC solo CPU con build de 4 bits. El procesamiento de prompt oscila entre 16,7 tok/s (CPU) y 3.057 tok/s (RTX PRO 4500).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Alpie Seed 9B GGUF | ~9B | 262K nativo, 32K probado en GGUF | Apache 2.0 | Hugging Face, Ollama, Kaggle |
| Qwen3.5-9B (modelo base) | ~9B | no disponible | no disponible | Hugging Face |
| Gemma 4 | no disponible | no disponible | no disponible | no disponible |
| GPT-OSS | no disponible | no disponible | no disponible | no disponible |
| Sarvam | no disponible | no disponible | no disponible | no disponible |
| Qwen3-VL | no disponible | no disponible | no disponible | no disponible |

La model card incluye graficas comparativas de Alpie Seed 9B frente a Qwen3.5, Gemma 4, GPT-OSS, Sarvam, GPT-5-Nano, Gemini 2.5 Flash-Lite y Qwen3-VL en benchmarks de razonamiento, codigo, agentes y vision, pero los valores numericos de esos competidores no se detallan en la informacion proporcionada y las cifras de terceros no fueron reejecutadas por el autor.

## Limitaciones y advertencias

- Los benchmarks publicados corresponden al modelo de 16 bits; los builds GGUF pierden precision, y la propia model card advierte de una caida clara de calidad en IQ1_M.
- IQ2_M e IQ1_M solo soportan modo non-thinking, por lo que no ofrecen razonamiento explicito.
- La ventana de contexto nativa es de 262K tokens, pero los builds GGUF solo se han probado hasta 32K; el comportamiento mas alla de ese limite no esta verificado.
- El tamano del archivo no equivale a la memoria total: la cache KV crece con el contexto y hay que dejar margen por encima del tamano del build.
- No se dispone de informacion sobre sesgos, composicion del dataset de entrenamiento ni idiomas soportados.
- Riesgo de alucinacion no cuantificado en la informacion disponible; como todo modelo generativo, requiere validacion en produccion.
- El proyector de vision es un archivo separado de 0,92 GB; sin el, el modelo solo procesa texto.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base Qwen3.5-9B no se detallan en la informacion proporcionada y conviene verificarlas.
- Las cifras de velocidad son ejemplos medidos en dispositivos concretos y dependen del hardware, runtime, contexto y carga de trabajo.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/169Pi/Alpie_Seed_GGUF
- Modelo base Alpie Seed 9B (BF16): https://huggingface.co/169Pi/Alpie_seed
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Ollama: https://ollama.com/169pi/alpie-seed
- Kaggle: https://www.kaggle.com/models/alpie/alpie-seed-9b
- Benchmarks y detalles de evaluacion: https://huggingface.co/169Pi/Alpie_seed#benchmarks
