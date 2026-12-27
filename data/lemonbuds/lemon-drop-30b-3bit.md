# Lemonbuds/Lemon-Drop-30B-3bit

## Resumen

Lemon Drop 30B 3-bit es una cuantización a 3 bits del modelo Muse Glimmer 1.5 30B de Meta, desarrollada por Lemonbuds. No se trata de un modelo nuevo ni de un ajuste fino: es una recolocación de los pesos originales con valores distintos y un formato propietario que solo lee el motor CPU-LLMs del mismo autor. Su objetivo es ejecutar un modelo de 30.000 millones de parámetros en procesadores x86 sin tarjeta gráfica, con un tamaño de descarga de 14,5 GB (12,95 GB de matrices, más tablas de vocabulario y un drafter para decodificación especulativa) y unos 13,6 GB en memoria.

El modelo conserva una ventana de contexto de hasta 131.072 tokens y está pensado para CPUs con AMX (Xeon Sapphire Rapids o posteriores), aunque funciona con AVX-512 y AVX2 a menor velocidad. Según la model card, alcanza 18,3 tokens/s en preguntas cortas de código y 12,0 tokens/s tras 127.377 tokens de contexto con cuatro núcleos virtuales. La licencia es Apache 2.0 sobre los pesos cuantizados, pero la model card aclara que Meta no ha aprobado ni participado en esta versión, lo que introduce una advertencia relevante para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Muse Glimmer (no se detalla la variante interna en la información disponible) |
| Parámetros totales | 30B (modelo base Muse Glimmer 1.5 30B); pesos cuantizados a 3 bits |
| Parámetros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | Hasta 131.072 tokens; 65.536 en un equipo con 16 GB de RAM libre |
| Tipos de cuantización | 3 bits, formato propietario del motor CPU-LLMs |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato propietario de CPU-LLMs; no compatible con llama.cpp ni transformers |

## Arquitectura y entrenamiento

El modelo es una cuantización de Muse Glimmer 1.5 30B de Meta a 3 bits, sin entrenamiento adicional. La model card no describe la arquitectura interna del modelo base ni los datos de entrenamiento, número de tokens o técnicas de alineación (RLHF/DPO) empleadas; toda esa información pertenece al modelo original de Meta y no está incluida en la ficha. El formato de pesos es propietario: incluye un drafter que habilita decodificación especulativa para acelerar la generación en CPU, lo que explica la mejora de velocidad frente a otras cuantizaciones de 3 bits en llama.cpp (18,3 tokens/s frente a 2,06 tokens/s en prompts de código según la comparativa publicada por el autor).

La innovación técnica principal es la combinación de cuantización a 3 bits con decodificación especulativa específica para CPU. La model card reporta una distancia KL × 1000 respecto al original de 16 bits de 57,3 en texto y 43,4 en respuestas del modelo, frente a 67,8 y 40,5 de los pesos INT4 de Meta; en 60 conversaciones públicas la distancia es de 94,8 frente a 71,0 de INT4. La parte de visión del modelo original no está incluida: es un modelo exclusivamente de texto.

## Capacidades

- Generación de texto y razonamiento de nivel alto (la model card cita configuraciones de "reasoning high" en varios benchmarks).
- Generación y resolución de código: HumanEval+, MBPP+, LiveCodeBench v6.
- Razonamiento matemático: AIME 2026.
- Razonamiento científico y de múltiples pasos: GPQA Diamond.
- Seguimiento de instrucciones: IFBench.
- Capacidad de contexto largo: la model card reporta haber respondido 26 de 26 preguntas sobre un documento de 127.377 tokens y superado 7 de 8 tareas de código con tests ocultos.
- Decodificación especulativa integrada mediante drafter propio.
- Solo texto: no incluye la componente de imagen del modelo base.
- Idioma: inglés únicamente según los metadatos.
- No se menciona soporte explícito de tool calling ni de agentes en la información disponible.

## Casos de uso

- Generación de código en equipos sin GPU: el modelo funciona en Xeon con AMX y consigue 18,3 tokens/s en preguntas cortas de código, lo que permite usarlo en estaciones de desarrollo o servidores sin acelerador gráfico.
- Procesamiento de documentos largos en local: con 131.072 tokens de contexto (65.536 en máquinas de 16 GB), se pueden pasar libros técnicos, informes o bases de código completas para preguntas y resúmenes.
- Asistentes de programación en entornos aislados: al ser un modelo de 30B cuantizado a 3 bits ejecutable en CPU, encaja en entornos con restricciones de red o de hardware donde no se puede usar un modelo en la nube ni una GPU.
- Tareas de razonamiento matemático y científico en batch: los resultados en AIME 2026 (93,3 %) y GPQA Diamond (88,0 %) con razonamiento alto permiten usarlo para problemas de cálculo y ciencias en modo offline.
- Evaluación de cumplimiento de instrucciones en pipelines internos: con un IFBench del 74,2 %, puede servir para tareas estructuradas de extracción y transformación de texto en inglés.
- Servidores de inferencia CPU multiinquilino con baja concurrencia: el rendimiento es de un usuario; con cuatro núcleos virtuales mantiene 12,0 tokens/s tras más de 127.000 tokens, adecuado para uso interactivo individual más que para alta concurrencia.
- Sustitución de pesos INT4 en máquinas con menos de 24 GB de RAM: el autor recomienda INT4 por encima de 24 GB o en Mac, pero esta versión a 3 bits permite mantener el modelo en memoria en equipos de 16 GB.

## Benchmarks y rendimiento

| Test | Lemon Drop 30B 3-bit | Pesos INT4 de Meta | Otros modelos publicados |
|---|---:|---|---|
| HumanEval+, 164 problemas, razonamiento bajo | 93,9 % (rango 89-97) | 92,7 % | o1-preview 89,0; Qwen2.5-Coder-32B 87,2; GPT-4o 87,2 |
| MBPP+, 378 problemas, razonamiento bajo | 78,6 % (74-82) | no encontrado | o1-preview 80,2; Qwen2.5-Coder-32B 77,0 |
| AIME 2026, 30 problemas, razonamiento alto | 93,3 % (79-98) | 80,0 % con razonamiento bajo | Qwen3.6-27B 94,1; Gemma 4 31B 89,2 |
| GPQA Diamond, 50 preguntas, razonamiento alto | 88,0 % (76-94) | no encontrado | Qwen3.8-27B 89,2; Gemma 4 31B 85,7 |
| LiveCodeBench v6, 40 problemas, razonamiento alto | 82,5 % (68-91) | 66,9 % con razonamiento bajo | Qwen3.8-27B 90,3; Gemma 4 31B 80,0 |
| MMLU-Pro, 70 preguntas, razonamiento alto | 84,3 % (74-91) | no encontrado | Qwen3.6-27B 86,2; Gemma 4 31B 85,2 |
| IFBench, muestra equilibrada de 131, razonamiento alto | 74,2 % (66-82) | no encontrado | Qwen3.8-27B 79,5; Gemma 4 31B 76,0 |

Notas de rendimiento publicadas en la model card:

- Contexto largo: tras un documento de 127.377 tokens, respondió 26 de 26 preguntas y pasó 7 de 8 tareas de código con tests ocultos.
- Velocidad en CPU (cuatro núcleos virtuales de Xeon con AMX, un usuario): 18,3 tokens/s en preguntas cortas de código; 12,0 tokens/s tras 127.377 tokens de contexto.
- Comparativa de velocidad: INT4 de Meta con el mismo motor da 13,2 tokens/s en 40 tareas variadas y 10,2 tras 127.377 tokens; llama.cpp con pesos UD-IQ3_XXS y drafter da 2,06 tokens/s en diez prompts de código, frente a 15,5 en turnos con este motor (7,5 veces más rápido).
- Distancia al original de 16 bits (KL × 1000): 57,3 en texto y 43,4 en respuestas, frente a 142,7 y 77,1 de IQ3_XXS de Magnitude (10,5 GB frente a 11,9 GB de este modelo).
- En 60 conversaciones públicas con 44.281 lugares, los pesos INT4 de Meta quedan más cerca del original (71,0 frente a 94,8).

## Requisitos de hardware

- Tamaño: 14,5 GB de descarga (12,95 GB de matrices más drafter y tablas); unos 13,6 GB en memoria.
- Contexto máximo: 131.072 tokens; con 16 GB de memoria y nada más en ejecución, `chat.py` permite 65.536 tokens y recorta automáticamente la ventana si no hay memoria.
- CPU: Linux x86 con g++ 13 o posterior. El objetivo es Xeon con AMX (Sapphire Rapids o posterior); con AVX-512 o AVX2 funciona pero más lento.
- GPU: no es necesaria; el modelo está pensado para procesadores sin tarjeta gráfica. La model card no recomienda GPU para esta versión.
- Memoria RAM: con 24 GB o más, o en Mac, el autor recomienda los pesos INT4 de Meta en lugar de esta cuantización.
- Motor de despliegue: exclusivamente CPU-LLMs (repositorio github.com/Lemonbuds/CPU-llms, directorio engines/glimmer). No funciona con llama.cpp ni con transformers.
- Instalación: script `setup.py` del motor que compila los kernels, descarga los pesos, los verifica y abre una conversación; también se puede hacer manualmente con `g++ -O3 -march=native -std=c++17 -shared -fPIC engine.cpp -o libglimmer.so -lpthread` y `chat.py`.
- Rendimiento: 18,3 tokens/s en preguntas cortas de código y 12,0 tokens/s tras 127.377 tokens con cuatro núcleos virtuales de Xeon con AMX y un usuario.
- Alternativa posterior: Lemon Zest 30B 3-bit es más pequeño y más cercano al original, para procesadores x86 con AVX-512 VBMI (Intel Ice Lake o posterior, AMD Zen 4 o posterior).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / motor | Rendimiento destacado |
|---|---|---|---|---|---|
| Lemon Drop 30B 3-bit | 30B (3 bits) | 131.072 | Apache 2.0 | Propietario CPU-LLMs | HumanEval+ 93,9 %; AIME 2026 93,3 %; 18,3 tok/s en CPU |
| Muse Glimmer 1.5 30B INT4 (Meta) | 30B (4 bits) | No indicado en la información disponible | No indicado en la información disponible | Pesos INT4 de Meta | HumanEval+ 92,7 %; AIME 2026 80,0 %; 13,2 tok/s en el mismo motor |
| Magnitude IQ3_XXS (GGUF) | 30B (3 bits) | No indicado en la información disponible | No indicado en la información disponible | GGUF / llama.cpp | Distancia KL × 1000 de 142,7 en texto y 77,1 en respuestas; 10,5 GB |
| Qwen3.8-27B | 27B | No indicado en la información disponible | No indicado en la información disponible | No indicado en la información disponible | LiveCodeBench v6 90,3 %; IFBench 79,5 % |
| Gemma 4 31B | 31B | No indicado en la información disponible | No indicado en la información disponible | No indicado en la información disponible | MMLU-Pro 85,2 %; AIME 2026 89,2 % |

La comparativa con Qwen3.8-27B y Gemma 4 31B aparece en la model card como referencia de otros modelos publicados, no como resultados obtenidos con este motor.

## Limitaciones y advertencias

- Formato propietario: no es compatible con llama.cpp ni con transformers; requiere el motor CPU-LLMs del autor.
- No es un modelo oficial de Meta: la model card indica que Meta no ha aprobado ni participado en esta versión, lo que puede afectar a su viabilidad como dependencia en producción.
- La licencia Apache 2.0 se aplica sobre los pesos cuantizados, pero no se aclara en la información disponible la relación con la licencia del modelo base.
- Solo inglés: los metadatos indican `language: en`; no hay soporte multilingüe declarado.
- Solo texto: la componente de imagen del modelo base no está incluida.
- Rendimiento medido para un usuario: las cifras de velocidad corresponden a una sola sesión; no hay datos de concurrencia ni de throughput agregado.
- Requiere Linux x86 y g++ 13 o posterior; no hay soporte declarado para Windows ni macOS (en Mac el autor recomienda los pesos INT4 de Meta).
- Distancia al original mayor que INT4 en conversaciones: en 60 conversaciones públicas, la distancia KL × 1000 es 94,8 frente a 71,0 de INT4.
- Riesgo de alucinación: no se publican evaluaciones específicas de factualidad en la información disponible; como cuantización a 3 bits, la degradación frente al original de 16 bits debe tenerse en cuenta.
- Sesgos: la model card no documenta sesgos conocidos; deben heredarse del modelo base de Meta, no descritos en la información disponible.
- El autor recomienda usar los pesos INT4 de Meta si se dispone de 24 GB de memoria o más, o en Mac; esta versión es una alternativa para equipos limitados a 16 GB.
- Existe una versión posterior, Lemon Zest 30B 3-bit, más pequeña y más cercana al original y a velocidad similar, para x86 con AVX-512 VBMI; Lemon Drop queda congelado y los resultados de benchmarks publicados corresponden a esta versión.
- Repositorio con 0 descargas y 0 likes en el momento de la ficha: modelo recién publicado, sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lemonbuds/Lemon-Drop-30B-3bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Versión posterior Lemon Zest: https://huggingface.co/Lemonbuds/Lemon-Zest-30B-3bit
- Motor CPU-LLMs: https://github.com/Lemonbuds/CPU-llms/tree/main/engines/glimmer
- Resultados de velocidad y ajustes: https://github.com/Lemonbuds/CPU-llms/tree/main/results/runs
- Referencia de pesos INT4 (MLX): https://huggingface.co/seudonym/Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit
- Referencia de pesos IQ3_XXS (GGUF): https://huggingface.co/magnitudedev/Muse-Glimmer-1.5-30B-GGUF
- Evaluaciones HumanEval/MBPP (EvalPlus): https://evalplus.github.io/leaderboard.html
- Qwen3.6-27B: https://huggingface.co/Qwen/Qwen3.6-27B
- Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Gemma 4 31B: https://huggingface.co/google/gemma-4-31B-it
- Artículo arXiv referenciado en las etiquetas: arxiv:2610.24628 (sin URL directa en la información disponible)
