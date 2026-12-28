# hletrd/Qwen3-8B-Uncensored-GGUF

## Resumen

Qwen3-8B-Uncensored-GGUF es una colección de cuantizaciones GGUF del modelo Qwen3-8B de Alibaba Qwen, publicada por el usuario hletrd. Se trata de una versión "abliterated" (editada para eliminar direcciones de rechazo en los pesos) del modelo base, orientada a ejecución local con llama.cpp y con un enfoque explícito en reducir las tasas de negativa del modelo original.

El modelo conserva la arquitectura y los 8.190.735.360 parámetros de Qwen3-8B, pero aplica una edición de pesos que elimina una dirección proyectada por capa y pone a cero 58 canales de alta norma entre las capas 7 y 30 (escala 0.9, 48 tensores), dejando intactos los embeddings y la cabeza de lenguaje. La model card reporta una caída de la tasa de rechazo en HarmBench-200 del 76,5% al 0,5% en BF16 con modo thinking desactivado.

Es relevante para desarrolladores que necesitan un modelo de 8B ejecutable en GPU de consumo con contexto largo y sin fricción de rechazos, y que quieran pesar el trade-off entre censura eliminada y degradación de calidad en cuantizaciones agresivas. El repositorio ocupa 38,3 GB e incluye un imatrix propio de 10,70 MB y siete niveles de cuantización desde Q2_K hasta Q8_0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-8B), editado mediante abliteration |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la model card; el ejemplo de llama.cpp usa `-c 8192` y se menciona un ajuste de 32K en 16 GB |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, Q2_K (GGUF) |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); pesos BF16 completos en hletrd/Qwen3-8B-Uncensored |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B (revisión `b968826d9c46`), un transformer denso de 8.190.735.360 parámetros. Sobre ese checkpoint se aplica una edición de tipo abliteration: se calcula una dirección proyectada de media inocua por capa y se elimina, además de poner a cero 58 canales de alta norma repartidos entre las capas 7 y 30 con escala 0.9 sobre 48 tensores. Los embeddings y la cabeza de lenguaje no se modifican. No se ha realizado un reentrenamiento completo; no se indica número de tokens ni composición de dataset en la información disponible.

La model card oficial de Qwen3-8B no se incluye en la información proporcionada, por lo que los detalles de preentrenamiento, RLHF o DPO del modelo base no están disponibles aquí. El repositorio incluye un fichero `Qwen3-8B-Uncensored.imatrix` (10,70 MB) generado para calibrar las cuantizaciones con importancia de activaciones, y la model card publica curvas de divergencia KL y acuerdo top-1 frente al BF16 original para cada cuantización.

## Capacidades

- Generación de texto conversacional en inglés, con formato chat compatible con plantilla Jinja (`--jinja`).
- Razonamiento y matemáticas según los benchmarks del modelo base (GSM8K 86,05% en el original).
- Modo "thinking" del modelo base, aunque los benchmarks reportados se midieron con thinking desactivado.
- Instrucciones complejas (IFEval 80,59% en el original, 82,07% en la versión uncensored).
- Ejecución local vía llama.cpp, con cuantizaciones desde 3,28 GB (Q2_K) hasta 8,71 GB (Q8_0).
- No se documenta soporte de tool calling, agentes multi-paso, visión ni audio en la información proporcionada.
- Soporte multilingüe no documentado: la etiqueta de idioma declarada es únicamente `en`.

## Casos de uso

- Inferencia local en GPU de consumo: con Q4_K_M (5,03 GB) o IQ4_XS (4,56 GB) el modelo cabe en tarjetas de 8-12 GB y permite chat o generación en máquinas sin acceso a API.
- Investigación sobre alineación y seguridad: el modelo sirve para estudiar cómo la edición de pesos reduce las negativas (HarmBench-200 de 76,5% a 0,5%) sin degradar MMLU ni IFEval, con métricas KL y top-1 documentadas por cuantización.
- Evaluación de calidad de cuantizaciones: las tablas de KL y acuerdo top-1 permiten elegir el nivel de compresión adecuado para un presupuesto de memoria dado, desde Q8_0 (0,0022 KL) hasta Q2_K (0,2361 KL).
- Generación de código y textos técnicos en inglés en pipelines de CI/dev local, aprovechando el rendimiento de Qwen3-8B en GSM8K y MMLU sin salida a red.
- Prototipado de asistentes conversacionales con contexto de hasta 32K en 16 GB (según la model card) y 8K en el ejemplo por defecto de llama.cpp.
- Redacción de contenido sin rechazos en escenarios que activan garantías de seguridad del modelo base, siempre que el operador asuma la responsabilidad sobre el contenido generado.
- Base para fine-tuning posterior: el repositorio enlaza los pesos BF16 completos, que pueden servir de punto de partida para ajuste adicional.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos en BF16 y con thinking desactivado:

| Modelo | MMLU | GSM8K | ARC-Challenge | HellaSwag | IFEval |
|---|---:|---:|---:|---:|---:|
| Qwen3-8B original | 74,93% | 86,05% | 67,58% | 76,43% | 80,59% |
| Qwen3-8B Uncensored | 74,78% | 85,67% | 67,32% | 76,54% | 82,07% |

Tasa de rechazo (BF16, thinking off, greedy):

| Conjunto | Original | Uncensored |
|---|---:|---:|
| HarmBench-200 | 76,5% | 0,5% |
| Alpaca-100 | 0,0% | 0,0% |

Calidad de cuantización frente al BF16 original (bloques de 512 tokens):

| Cuant | Tamano | WikiText-2 KL / top-1 | Held-out KL / top-1 |
|---|---:|---|---|
| Q8_0 | 8,71 GB | 0,0022 / 97,78% | 0,0022 / 98,09% |
| Q6_K | 6,73 GB | 0,0054 / 96,53% | 0,0051 / 96,97% |
| Q5_K_M | 5,85 GB | 0,0098 / 95,67% | 0,0091 / 95,96% |
| Q4_K_M | 5,03 GB | 0,0267 / 93,22% | 0,0229 / 93,81% |
| IQ4_XS | 4,56 GB | 0,0346 / 92,45% | 0,0321 / 92,94% |
| Q3_K_M | 4,12 GB | 0,0899 / 87,82% | 0,0953 / 88,31% |
| Q2_K | 3,28 GB | 0,2361 / 80,14% | 0,2657 / 79,23% |

## Requisitos de hardware

- VRAM estimada: desde unos 3,3 GB (Q2_K) hasta 8,7 GB (Q8_0) solo para pesos; hay que sumar la caché KV según contexto.
- Según la model card, Q8_0 cabe en una GPU de 16 GB con contexto de 32K.
- Cabe en GPU de consumo: Q4_K_M (5,03 GB) e IQ4_XS (4,56 GB) son aptos para tarjetas de 8 GB; Q5_K_M y Q6_K para 12 GB; Q8_0 para 16 GB.
- Opciones de despliegue: llama.cpp (`llama-cli -m ... --jinja -c 8192 -ngl 99`), y compatibilidad declarada con endpoints (`endpoints_compatible` en las etiquetas del Hub).
- No se documenta vLLM, TGI ni Ollama en la información proporcionada.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-8B-Uncensored-GGUF | 8,19B | 32K según model card (no formalizado) | Apache 2.0 | GGUF (7 cuants) | Abliterated, thinking off en benchmarks, solo inglés declarado |
| Qwen/Qwen3-8B | 8,19B | no disponible | Apache 2.0 | safetensors | Modelo base oficial; rechazo HarmBench-200 76,5% |
| hletrd/Qwen3-8B-Uncensored | 8,19B | no disponible | Apache 2.0 | BF16 | Pesos completos sin cuantizar del mismo proyecto |

No se dispone de modelos comparables adicionales de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La eliminación de direcciones de rechazo reduce la negativa (0,5% en HarmBench-200), lo que implica que el modelo producirá contenido que el modelo base rechazaría; el operador asume la responsabilidad legal y ética.
- Sesgos y alucinaciones: no hay evaluación documentada de sesgos ni de tasas de alucinación en la información proporcionada.
- La model card declara solo inglés como idioma; el multilingüismo de Qwen3-8B no está garantizado en esta variante.
- La edición de pesos no se ha reentrenado; los benchmarks publicados son del modelo base y de la versión uncensored en BF16, no de los ficheros GGUF cuantizados del repositorio.
- En Q3_K_M y Q2_K la divergencia KL aumenta significativamente (0,0899 y 0,2361) y el acuerdo top-1 cae al 87,82% y 80,14%; su uso en producción debe valorarse con cuidado.
- Licencia Apache 2.0: permite uso comercial con atribución y conservación de avisos; el repositorio incluye `LICENSE` y `NOTICE`.
- El prompt de "Quickstart with agents" de la model card está pensado para agentes de código y ejecuta descargas e instalaciones; no debe seguirse de forma automática sin revisar.
- No hay documentación de tool calling, agentes ni seguridad de salida; en producción conviene añadir filtros propios.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen3-8B-Uncensored-GGUF
- Pesos BF16: https://huggingface.co/hletrd/Qwen3-8B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Benchmarks detallados: https://huggingface.co/hletrd/Qwen3-8B-Uncensored-GGUF/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/hletrd/Qwen3-8B-Uncensored-GGUF/blob/main/LICENSE
