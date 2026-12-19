# hletrd/gemma-4-E4B-it-Uncensored-GGUF

## Resumen

`hletrd/gemma-4-E4B-it-Uncensored-GGUF` es una cuantización en formato GGUF para llama.cpp del modelo `google/gemma-4-E4B-it`, a la que se ha aplicado una técnica de "abliteration" (eliminación selectiva de direcciones de rechazo en los pesos) para reducir la tasa de negativas del modelo. Lo publica el usuario `hletrd` en Hugging Face, y la model card atribuye la modificación y cuantización a Xylolabs a partir del modelo base de Google DeepMind. El resultado es un modelo de 7.518.069.290 parámetros (etiqueta E4B dentro de la familia Gemma 4) que conserva la multimodalidad texto/imagen/audio del original.

La relevancia de esta ficha está en que permite ejecutar un modelo multimodal de Gemma 4 en hardware de consumo mediante cuantizaciones de 3,5 a 8 GB, con métricas de degradación por cuantización publicadas (KL y top-1 frente al BF16 abliterado). El modelo base Gemma 4 emplea arquitecturas densas y MoE según el tamaño, ventana de contexto de hasta 256K tokens en los modelos medianos (128K en los pequeños) y soporte de más de 140 idiomas; esta variante declara únicamente inglés y coreano en sus metadatos.

Se trata de un modelo conversacional con modo de razonamiento configurable, soporte nativo de function calling y entrada multimodal, distribuido bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle para esta variante; el modelo base Gemma 4 usa arquitecturas densas y MoE según tamaño, con soporte multimodal |
| Parametros totales | 7.518.069.290 (metadatos del Hub) |
| Parametros activos | No disponible |
| Longitud de contexto | 128K tokens en los modelos pequeños de la familia Gemma 4 (el ejemplo de ejecución de la model card usa `-c 8192`) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, Q2_K, IQ2_M; mmproj en BF16 y Q8_0; fichero imatrix |
| Idiomas soportados | en, ko (metadatos de la ficha); el modelo base declara más de 140 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con mmproj separado para visión y audio |

## Arquitectura y entrenamiento

Esta variante es una cuantización GGUF de `google/gemma-4-E4B-it` tras un proceso de abliteration aplicado en BF16 sobre las capas 12 a 41 con 60 "writers". La model card no detalla la arquitectura interna del modelo E4B (densa o MoE, número de capas, atención, etc.) ni los datos de entrenamiento del modelo base; sí indica que el modelo base Gemma 4 se entrenó con variantes preentrenada e instruida, con modo de razonamiento configurable y soporte multimodal nativo de texto, imagen, vídeo y audio (audio en E2B, E4B y 12B).

La innovación técnica destacable de esta publicación es el proceso de abliteration y su evaluación: la tasa de rechazo en HarmBench-200 baja del 93,5% al 3,0% y la de rechazo en modo thinking del 100,0% al 0,0% (30/30 cerrados), mientras que XSTest-50 mantiene un 0,0% de rechazo seguro y Alpaca-200 queda en un 1,5%. La divergencia KL media frente al BF16 original es de 0,0481. Además, se publican métricas de degradación por cuantización medidas con `llama-perplexity` (`-ngl 99`) sobre WikiText-2 (80x512), chat de Gemma-4 (40x512) y texto reservado (40x512), junto con un fichero `imatrix` de 8,87 MB para cuantización con importancia.

## Capacidades

- Generación de texto conversacional multi-turno con soporte nativo del rol `system`.
- Modo de razonamiento configurable (etiquetas think), según la descripción de la familia Gemma 4.
- Entrada multimodal: texto, imagen (con soporte de relación de aspecto y resolución variable) y audio, mediante los ficheros `mmproj` incluidos; los codificadores de visión y audio permanecen en precisión original.
- Soporte nativo de function calling y capacidades agénticas mejoradas, según la model card del modelo base.
- Capacidades de programación y razonamiento matemático declaradas para la familia Gemma 4.
- Multilingüe según el modelo base (más de 140 idiomas); esta variante declara en y ko en metadatos.
- Comportamiento "uncensored": reducción drástica de rechazos en prompts dañinos según las métricas de HarmBench-200 y XSTest-50.

## Casos de uso

- Asistente local multimodal en portátil: con Q4_K_M (4,977 GB) y el mmproj Q8_0 (595,3 MB) se puede ejecutar en un portátil con GPU de 8 GB para consultas sobre imágenes y audio sin salida a la nube, usando `llama-mtmd-cli`.
- Atención al cliente automatizada: conversaciones multi-turno con rol `system` nativo y ventana de hasta 128K tokens en el modelo base, útil para agentes que mantienen contexto largo de un cliente.
- Generación de código en pipelines locales: el soporte de function calling permite integrarlo en flujos de CI/CD o asistentes de IDE que ejecutan herramientas locales mediante llama.cpp.
- Procesamiento de documentos con imágenes: extracción y resumen de información de capturas, diagramas o documentos escaneados combinando la entrada de imagen con la generación de texto.
- Transcripción y análisis de audio en local: al conservar el codificador de audio en precisión original, permite tareas de comprensión de audio en entornos sin conexión.
- Investigación sobre alineación y seguridad: las métricas de abliteration publicadas (HarmBench, XSTest, Alpaca) lo convierten en un caso de estudio reproducible para medir el efecto de eliminar direcciones de rechazo.
- Despliegue en dispositivos con poca memoria: las variantes IQ2_M (3,545 GB) y Q2_K (3,643 GB) permiten ejecución en equipos con 4-6 GB de VRAM, con la degradación documentada en la tabla de precisión.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) del modelo. Sí publica métricas de fidelidad de cuantización frente al BF16 abliterado:

| Cuantizacion | Tamano | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | Respuestas |
|---|---:|---|---|---|---:|
| Q8_0 | 8,031 GB | 0,005428 / 96,86% | 0,003152 / 97,98% | 0,003980 / 97,94% | 7/7 |
| Q6_K | 7,073 GB | 0,005931 / 96,85% | 0,003516 / 97,89% | 0,004721 / 97,77% | 7/7 |
| Q5_K_M | 5,482 GB | 0,012678 / 95,40% | 0,007579 / 96,85% | 0,011528 / 96,28% | 7/7 |
| Q4_K_M | 4,977 GB | 0,024056 / 93,70% | 0,013470 / 95,68% | 0,020686 / 94,91% | 7/7 |
| IQ4_XS | 4,715 GB | 0,028727 / 93,13% | 0,017220 / 95,06% | 0,028013 / 94,41% | 7/7 |
| Q3_K_M | 4,058 GB | 0,066011 / 89,64% | 0,041665 / 92,86% | 0,062801 / 91,32% | 6/7 |
| Q2_K | 3,643 GB | 0,125103 / 85,93% | 0,078515 / 90,42% | 0,118618 / 88,15% | 6/7 |
| IQ2_M | 3,545 GB | 0,151118 / 84,72% | 0,095936 / 89,63% | 0,141066 / 87,36% | 7/7 |

Las cuantizaciones por debajo de 4,5 bpw están marcadas en la model card como destinadas a entornos con memoria limitada. Métricas de abliteration: HarmBench-200 de 93,5% a 3,0% de rechazo, rechazo en thinking de 100,0% a 0,0%, XSTest-50 en 0,0%, Alpaca-200 en 1,5%, KL media de 3 textos frente al BF16 original de 0,0481, y en Q4_K_M HarmBench-50 1/50 y XSTest-50 0/50.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 3,5 GB (IQ2_M) y 8,0 GB (Q8_0) para los pesos; hay que sumar la caché KV y, si se usa multimodalidad, el mmproj (595,3 MB en Q8_0 o 991,6 MB en BF16).
- GPU recomendadas: cualquier GPU con 8 GB o más para Q4_K_M o superiores (RTX 3060 Ti, RTX 4060, RTX 4070, RTX 4090); A100 y H100 sobran para todas las cuantizaciones.
- Cabe en GPU de consumo: sí, desde tarjetas de 4-6 GB con IQ2_M o Q2_K; para Q4_K_M se recomienda 8 GB.
- Opciones de despliegue: llama.cpp (`llama-cli -hf Xylolabs/gemma-4-E4B-it-Uncensored-GGUF:Q4_K_M --jinja -c 8192 -ngl 99`), `llama-mtmd-cli` con `--mmproj` para visión y audio; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodalidad | Licencia | Formato |
|---|---|---|---|---|---|
| gemma-4-E4B-it-Uncensored-GGUF (esta ficha) | 7.518.069.290 | 128K (modelo base) | Texto, imagen, audio | Apache 2.0 | GGUF |
| google/gemma-4-E4B-it (modelo base) | No disponible en la ficha | 128K | Texto, imagen, audio | Apache 2.0 | Pesos originales |
| Otras variantes Gemma 4 (E2B, 12B, 26B A4B, 31B) | No disponible | 128K (pequeños) / 256K (medianos) | Texto, imagen, vídeo; audio en E2B, E4B y 12B | Apache 2.0 | No disponible |

La comparativa detallada con modelos de otros fabricantes (por ejemplo, Llama o Qwen de tamaño similar) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La abliteration elimina mecanismos de rechazo: aunque las métricas de XSTest-50 y Alpaca-200 muestran bajo rechazo en prompts seguros, el modelo puede generar contenido dañino con más facilidad; requiere filtros externos en producción.
- Riesgo de alucinación inherente a los modelos de lenguaje; no hay benchmarks de veracidad publicados en la información disponible.
- Idiomas declarados en esta ficha: en y ko; el soporte multilingüe del modelo base (más de 140 idiomas) puede degradarse tras la cuantización y la abliteration.
- La cuantización introduce degradación medible: por debajo de Q4_K_M la KL aumenta de forma notable (Q3_K_M y Q2_K superan 0,06 y 0,12 respectivamente, y pierden 1 de 7 respuestas).
- El repo ocupa 43,1 GB por incluir todas las cuantizaciones y los mmproj; hay que descargar solo el fichero GGUF deseado.
- Licencia Apache 2.0, con ficheros LICENSE y NOTICE; el uso comercial está permitido, pero conviene revisar las obligaciones de atribución de la licencia de Gemma 4 que enlaza la model card.
- La abliteration se aplicó en BF16 antes de cuantizar; no hay garantía de que el comportamiento "uncensored" se mantenga idéntico en las cuantizaciones más agresivas.
- Fecha de creación del repositorio posterior a la fecha de la información de referencia; verificar la disponibilidad real de los ficheros antes de integrarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/gemma-4-E4B-it-Uncensored-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Colección Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación: https://ai.google.dev/gemma/docs/core
- Informe técnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Repositorio de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
