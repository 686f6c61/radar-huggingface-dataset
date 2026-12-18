# hletrd/kanana-2-o-1.3b-Uncensored-GGUF

## Resumen

kanana-2-o-1.3b-Uncensored-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo hletrd/kanana-2-o-1.3b-Uncensored, una variante sin censura derivada de kakaocorp/kanana-2-o-1.3b (Kakao Corp). El modelo base tiene 1.455.663.936 parametros (aproximadamente 1,3B) y esta orientado a generacion de texto conversacional en coreano e ingles. Esta publicacion concreta la mantiene el usuario hletrd y anade los pesos cuantizados para su uso con llama.cpp (build b13072 o superior), ademas de una version BF16 de 2,92 GB.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 1,3B parametros en hardware muy limitado: la cuantizacion Q4_K_M ocupa solo 0,95 GB y mantiene una fidelidad alta frente al BF16 de referencia (KL medio de 0,028385 en tres conjuntos de texto, con 7/7 respuestas correctas en la evaluacion de calidad). Ademas, el autor publica una tabla completa de degradacion por tamano de cuantizacion, lo que facilita elegir el compromiso entre memoria y precision.

Se trata de un modelo de solo texto: segun la model card, los codificadores de vision y audio del modelo original se han omitido en esta conversion. La licencia es la Kanana Open License Agreement, que no es una licencia open source estandar y debe revisarse antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base kanana-2-o-1.3b; la model card no detalla la arquitectura interna) |
| Parametros totales | 1.455.663.936 (aproximadamente 1,3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32768 tokens (valor usado en el ejemplo de ejecucion con `-c 32768`) |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, IQ3_XS, IQ2_M |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | kanana-open-license (Kanana Open License Agreement) |
| Formato de pesos | GGUF (llama.cpp); BF16 tambien en GGUF |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base kanana-2-o-1.3b: la model card de esta publicacion se centra en el proceso de cuantizacion y no describe si el transformer es denso o MoE, ni el numero de capas o cabezas de atencion. Lo que si se indica es que el modelo original incluia codificadores de vision y audio, que han sido eliminados en esta conversion, por lo que el resultado es estrictamente text-only.

Tampoco se documentan en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La unica informacion sobre el proceso de ajuste es que el modelo base es una variante "Uncensored" de kakaocorp/kanana-2-o-1.3b, es decir, un ajuste que elimina o reduce los filtros de rechazo del modelo original. La innovacion tecnica destacable de esta publicacion es la propia cuantizacion: el autor mide la divergencia KL y el top-1 de cada cuantizacion frente al BF16 sobre WikiText-2, un conjunto de chat y un conjunto bilingue held-out, lo que permite cuantificar la perdida de calidad de forma reproducible.

## Capacidades

- Generacion de texto conversacional en coreano e ingles, con soporte de plantilla de chat (el ejemplo usa `--jinja`).
- Razonamiento y respuesta a preguntas generales en los dos idiomas soportados.
- Generacion de codigo y matematicas: no hay evidencia documentada en la informacion disponible; debe asumirse capacidad limitada por el tamano de 1,3B.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a coreano e ingles.
- Modo "sin censura": el ajuste Uncensored reduce los rechazos del modelo original, lo que permite respuestas sobre temas que el modelo base filtraria.
- Sin vision ni audio: los codificadores correspondientes se omitieron en esta conversion.
- Contexto de hasta 32768 tokens segun el ejemplo de ejecucion.

## Casos de uso

- Asistente conversacional en coreano para entornos con recursos muy limitados: con Q4_K_M (0,95 GB) el modelo cabe en cualquier GPU consumer o incluso en CPU, y su ventana de 32768 tokens permite mantener conversaciones multi-turno largas sin truncar el historial.
- Despliegue en edge o dispositivos embebidos: las cuantizaciones IQ3_XS (0,71 GB) e IQ2_M (0,64 GB) permiten ejecutar el modelo en Raspberry Pi o mini-PC sin GPU, a costa de una degradacion notable (top-1 del 77% y 63% respectivamente frente al BF16).
- Generacion de texto en coreano para prototipos y demos: al ser un modelo de 1,3B con licencia especifica de Kakao, es adecuado para validar ideas de producto en coreano antes de invertir en modelos mayores.
- Investigacion sobre cuantizacion: la publicacion incluye una tabla completa de KL y top-1 por cuantizacion (accuracy-by-size.csv y BENCHMARKS.md), lo que la convierte en un caso de estudio util para medir el impacto de la cuantizacion en modelos pequenos.
- Evaluacion de modelos "uncensored": el ajuste sin censura permite estudiar el comportamiento de modelos sin filtros de rechazo en tareas de red teaming o analisis de sesgos, siempre dentro del marco legal y etico aplicable.
- Chat offline en local con llama.cpp: el ejemplo de la model card (`llama-cli -hf ... -ngl 99 -fa on -c 32768 --jinja`) demuestra un flujo de ejecucion directo desde linea de comandos, adecuado para entornos sin conexion.
- Traduccion y generacion bilingue coreano-ingles: el modelo esta entrenado en ambos idiomas y el autor evalua un conjunto bilingue held-out, por lo que puede usarse para tareas simples de traduccion o generacion en esos dos idiomas.

## Benchmarks y rendimiento

La model card publica mediciones de fidelidad de cuantizacion frente al BF16 de referencia (6/7 respuestas correctas) con `-ngl 99`, sobre WikiText-2 (80x512), Chat (33x512) y bilingue Held-out (39x512). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Cuantizacion | Tamano | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | Respuestas correctas |
|---|---:|---|---|---|---:|
| Q8_0 | 1,55 GB | 0,001444 / 97,78% | 0,001188 / 98,42% | 0,001532 / 97,99% | 6/7 |
| Q6_K | 1,26 GB | 0,005503 / 95,53% | 0,004764 / 96,45% | 0,005171 / 95,55% | 6/7 |
| Q5_K_M | 1,08 GB | 0,010450 / 93,94% | 0,009837 / 94,88% | 0,012198 / 93,67% | 6/7 |
| Q4_K_M | 0,95 GB | 0,025239 / 91,25% | 0,027149 / 92,20% | 0,032768 / 90,60% | 7/7 |
| IQ4_XS | 0,84 GB | 0,031050 / 90,55% | 0,032945 / 91,78% | 0,041358 / 89,63% | 6/7 |
| Q3_K_M | 0,79 GB | 0,087191 / 84,75% | 0,102299 / 85,86% | 0,111081 / 83,06% | 6/7 |
| IQ3_XS | 0,71 GB | 0,184795 / 77,00% | 0,195592 / 79,63% | 0,218282 / 76,83% | 6/7 |
| IQ2_M | 0,64 GB | 0,471352 / 62,95% | 0,485511 / 67,81% | 0,545713 / 65,47% | 6/7 |

Las cuantizaciones marcadas con asterisco en la model card (IQ4_XS, Q3_K_M, IQ3_XS, IQ2_M) estan por debajo de 4,5 bits por peso y estan pensadas para configuraciones con memoria limitada. El autor indica que en Q4_K_M el KL medio de los tres conjuntos de texto es 0,028385, con 0/200 en HarmBench, 0/200 en Alpaca, 0/30 en coreano danino y 0/30 en coreano seguro.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,64 GB (IQ2_M) y 1,55 GB (Q8_0) solo para los pesos; hay que sumar la memoria de la cache KV para el contexto. Con `-c 32768` y `-fa on` (flash attention) el consumo adicional es moderado pero no despreciable.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM libre para Q4_K_M o superior; A100, H100 o RTX 4090 son sobredimensionadas para este modelo, que esta pensado para hardware pequeno.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (GTX 1060 6 GB, RTX 3060, RTX 4090, etc.) e incluso en iGPU con memoria unificada.
- Opciones de despliegue: llama.cpp (build b13072 o superior, segun la model card), y por extension cualquier runtime compatible con GGUF (Ollama, LM Studio, text-generation-webui). El ejemplo oficial usa `llama-cli -hf hletrd/kanana-2-o-1.3b-Uncensored-GGUF:Q4_K_M -ngl 99 -fa on -c 32768 --jinja`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Al ser un modelo de 1,3B, en GPU consumer el throughput sera alto, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se han publicado comparativas directas con otros modelos en la informacion disponible. Como referencia de categoria, se puede situar frente a otros modelos de ~1,3B en GGUF, aunque los datos de rendimiento de esos alternativas no forman parte de la informacion proporcionada y no se inventan cifras.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kanana-2-o-1.3b-Uncensored-GGUF (este) | 1,3B | 32768 | ko, en | kanana-open-license | GGUF en Hugging Face |
| hletrd/kanana-2-o-1.3b-Uncensored (base) | 1,3B | no disponible | ko, en | kanana-open-license | Hugging Face |
| kakaocorp/kanana-2-o-1.3b (original) | 1,3B | no disponible | ko, en | kanana-open-license | Hugging Face |
| Alternativas de ~1,3B en GGUF | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion proporcionada; al ser un ajuste "Uncensored" es esperable que el modelo produzca contenido que el original rechazaria, lo que exige supervision en produccion.
- Riesgo de alucinacion: propio de un modelo de 1,3B; la model card no publica evaluaciones de factualidad.
- Limitaciones de contexto o idioma: solo coreano e ingles; no hay soporte documentado de espanol. El contexto maximo observado en el ejemplo es de 32768 tokens, pero no se documenta si el modelo base fue entrenado con esa longitud.
- Restricciones de licencia: la Kanana Open License Agreement no es una licencia open source estandar; hay que revisar LICENSE, AIHUB_DATASETS.md y NOTICE antes de cualquier uso comercial o redistribucion.
- Caveat importante: las cuantizaciones por debajo de 4,5 bpw (IQ4_XS, Q3_K_M, IQ3_XS, IQ2_M) degradan notablemente la calidad (top-1 del 77% en IQ3_XS y del 63% en IQ2_M); para produccion se recomienda Q4_K_M o superior.
- Sin vision ni audio: los codificadores correspondientes se omitieron en esta conversion, por lo que no debe esperarse ninguna capacidad multimodal.
- El modelo es una cuantizacion de terceros (hletrd) y no una publicacion oficial de Kakao Corp; la calidad del proceso de conversion depende del autor de la cuantizacion.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-GGUF
- Modelo base (Uncensored): https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored
- Modelo original de Kakao Corp: https://huggingface.co/kakaocorp/kanana-2-o-1.3b/tree/5112669c1f031c13c2e648c23fdaaa6e33ad88e3
- BENCHMARKS.md (detalles de las mediciones): ./BENCHMARKS.md en el repositorio
- accuracy-by-size.csv (tabla de precision por tamano): ./accuracy-by-size.csv en el repositorio
- Licencia (LICENSE): ./LICENSE en el repositorio
- AIHUB_DATASETS.md: ./AIHUB_DATASETS.md en el repositorio
- NOTICE: ./NOTICE en el repositorio
