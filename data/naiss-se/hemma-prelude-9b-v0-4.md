# naiss-se/hemma-prelude-9b-v0.4

## Resumen

`naiss-se/hemma-prelude-9b-v0.4` es un modelo de lenguaje de 9.093 millones de parámetros derivado de `openeurollm/prelude-long` mediante un pipeline de post-entrenamiento en sueco desarrollado por NAISS y Renaissance Labs dentro de la serie Hemma. El objetivo es ofrecer un modelo conversacional de soberanía europea, con licencia Apache-2.0 y capacidades específicas para sueco e inglés, que pueda desplegarse en infraestructura propia sin dependencias de proveedores externos.

El modelo parte de la arquitectura Qwen3 del modelo base y añade un proceso de ajuste supervisado (SFT), optimización directa de preferencias (DPO) y aprendizaje por refuerzo con recompensas verificables (RLVR/GRPO). Cubre las ocho tareas canónicas del leaderboard generativo sueco de EuroEval, donde obtiene una media de 44,95, situándose por delante de `EuroLLM-9B-Instruct` (43,55) y `Llama-3.1-8B-Instruct` (42,97) en la clase de hasta 12B.

Su relevancia actual radica en que combina un rendimiento competitivo en sueco con una licencia permisiva y un tamaño que cabe en una única GPU de 24 GB, lo que lo hace atractivo para administraciones públicas, empresas nórdicas y proyectos que necesiten procesamiento de lenguaje natural en sueco sin ceder datos a terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen3 (modelo base `openeurollm/prelude-long`) |
| Parametros totales | 9.093.567.488 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Sueco (sv), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 9B parámetros construido sobre `openeurollm/prelude-long`, un modelo base europeo de la familia Prelude con arquitectura tipo Qwen3. El post-entrenamiento se estructura en tres fases: ajuste supervisado (SFT) sobre datos conversacionales en sueco, optimización directa de preferencias (DPO) para alinear las respuestas con preferencias humanas, y aprendizaje por refuerzo con recompensas verificables (RLVR) mediante GRPO. Este último paso, denominado "Direct Verifiable Reinforcement Learning" en el paper técnico, busca mejorar la corrección factual y el razonamiento en tareas con respuesta comprobable.

El pipeline está documentado en un paper técnico propio y en un tracker público de entrenamiento. La model card no detalla el número exacto de tokens de entrenamiento ni la composición del dataset, por lo que estos datos deben considerarse no disponibles. La innovación principal es el uso combinado de DPO y RLVR sobre un modelo base europeo para producir un modelo conversacional en sueco con licencia Apache-2.0, algo poco habitual en la categoría de 9B.

## Capacidades

- Generación de texto conversacional en sueco e inglés, con soporte de chat multi-turno e instrucciones.
- Razonamiento y respuesta a preguntas en sueco: 77,07 en WikiQA y 49,08 en Skolprov (0-shot).
- Traducción inglés-sueco: 64,11 en la tarea correspondiente según la model card.
- Seguimiento de instrucciones: 65,29% en `multi-ifeval-sv`.
- Comprensión lectora y razonamiento lingüístico en sueco (SweReC, SUC 3.0, Winogrande).
- Conocimiento factual en sueco (SvFacts, SweDN).
- Capacidad de resumen de documentos en sueco, orientada a documentación del sector público.
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible.
- Capacidades de agente multi-paso: no confirmadas explícitamente.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Atención al ciudadano en administraciones suecas: el modelo puede gestionar conversaciones multi-turno en sueco con seguimiento de instrucciones razonable (65,29% en multi-ifeval-sv), lo que permite desplegar asistentes virtuales sobre infraestructura propia sin enviar datos a terceros.
- Resumen de documentación pública: adecuado para condensar informes, actas y normativa en sueco, con la ventaja de la licencia Apache-2.0 y el despliegue en una sola GPU de 24 GB.
- Traducción inglés-sueco en entornos corporativos: con 64,11 en la tarea de traducción, puede integrarse en pipelines de localización de contenido para empresas nórdicas que necesiten procesar textos internos sin salir de su infraestructura.
- Respuesta a preguntas sobre base documental (RAG): su rendimiento de 77,07 en WikiQA lo hace utilizable como generador en sistemas de recuperación aumentada sobre corpus en sueco.
- Tutoría y apoyo educativo: la puntuación de 49,08 en Skolprov (0-shot) permite emplearlo en herramientas de práctica para estudiantes suecos, con revisión humana.
- Procesamiento de encuestas y feedback abierto: clasificación y resumen de respuestas de texto libre en sueco para equipos de investigación social o de producto.
- Despliegue soberano en sector público: al ser Apache-2.0 y ejecutable en hardware de consumo profesional, encaja en requisitos de soberanía de datos y proveniencia europea.

## Benchmarks y rendimiento

Resultados en las ocho tareas del leaderboard generativo sueco de EuroEval (media de 8 tareas):

| Modelo | Parametros | SweReC | ScaLA-sv | SUC 3.0 | WikiQA | SweDN | Skolprov | SvFacts | Winogrande | Media 8 tareas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| hemma-gemma-4-12b-v0.5 | 12B | 80,00 | 62,16 | 75,37 | 77,20 | 36,64 | 65,91 | 28,90 | 48,70 | 59,36 |
| Bielik-11B-v3.2-Instruct | 11B | 73,96 | 64,58 | 65,41 | 89,00 | 40,05 | 71,95 | 25,12 | 41,99 | 59,01 |
| gemma-4-12B-it | 12B | 78,96 | 59,78 | 78,58 | 76,35 | 38,73 | 45,59 | 32,94 | 47,33 | 57,28 |
| Qwen3.5-9B | 10B | 80,13 | 54,49 | 63,78 | 49,83 | 38,24 | 65,76 | 23,18 | 61,54 | 54,62 |
| Ministral-3-8B-Reasoning | 9B | 76,36 | 45,57 | 63,00 | 80,40 | 38,17 | 51,30 | 18,86 | 29,75 | 50,43 |
| prelude-long (base) | 9B | 80,76 | 40,60 | 63,69 | 78,88 | 29,91 | 34,45 | 26,07 | 22,84 | 47,15 |
| **hemma-prelude-9b-v0.4** | **9B** | **77,64** | **19,63** | **59,29** | **77,07** | **34,28** | **49,08** | **18,77** | **23,87** | **44,95** |
| EuroLLM-9B-Instruct | 9B | 77,50 | 38,97 | 48,22 | 71,76 | 38,53 | 29,79 | 20,97 | 22,63 | 43,55 |
| Llama-3.1-8B-Instruct | 8B | 79,15 | 32,60 | 55,60 | 69,91 | 37,60 | 32,31 | 17,93 | 18,62 | 42,97 |

Datos adicionales de la model card: 65,29% en `multi-ifeval-sv` y 64,11 en traducción EN-SV. La puntuación de Skolprov se reporta como 49,08 en modo few-shot y 50,67 en 0-shot; la de SweDN como 34,28 en few-shot y 37,12 en 0-shot.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16/bf16, aproximadamente 18-19 GB de pesos, lo que requiere al menos 24 GB de VRAM con margen para el contexto. En cuantización de 8 bits, en torno a 10-12 GB; en 4 bits, en torno a 6-8 GB (estimaciones orientativas, no confirmadas en la model card).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 para fp16. Para cuantización de 8 o 4 bits, RTX 3090/4090 y Apple Silicon con memoria unificada suficiente.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en fp16 y con más holgura en cuantizaciones de 8 o 4 bits; también en Apple Silicon de 32 GB o más.
- Opciones de despliegue: transformers, text-generation-inference (el tag `text-generation-inference` y `endpoints_compatible` está presente), y presumiblemente llama.cpp/Ollama/vLLM mediante conversión a GGUF, aunque la disponibilidad de pesos GGUF no se confirma en la información proporcionada.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Media EuroEval SV (8 tareas) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| hemma-prelude-9b-v0.4 | 9B | No disponible | 44,95 | Apache-2.0 | Hugging Face |
| EuroLLM-9B-Instruct | 9B | No disponible | 43,55 | No disponible en la informacion | Hugging Face |
| Llama-3.1-8B-Instruct | 8B | 128k (según modelo original) | 42,97 | Llama 3.1 Community License | Hugging Face |
| Qwen3.5-9B | 10B | No disponible | 54,62 | No disponible en la informacion | Hugging Face |
| Bielik-11B-v3.2-Instruct | 11B | No disponible | 59,01 | No disponible en la informacion | Hugging Face |

El modelo se posiciona por delante de EuroLLM-9B-Instruct y Llama-3.1-8B-Instruct en la media sueca, pero por detrás de modelos más grandes o específicamente optimizados como Bielik-11B o Qwen3.5-9B en esta misma evaluación. Su ventaja principal es la combinación de licencia Apache-2.0, tamaño contenido y enfoque explícito en sueco.

## Limitaciones y advertencias

- Rendimiento bajo en ScaLA-sv (19,63) y SvFacts (18,77), muy por debajo de otros modelos de su clase; puede fallar en tareas de conocimiento factual y comprensión lectora fina en sueco.
- Riesgo de alucinación en preguntas factuales, coherente con la puntuación baja en SvFacts; conviene validar respuestas en dominios sensibles.
- Cobertura lingüística limitada a sueco e inglés; no se garantiza un comportamiento correcto en otros idiomas.
- Longitud de contexto no documentada en la información disponible; no se debe asumir una ventana larga sin verificación.
- El modelo está entrenado para sueco, por lo que su uso en inglés puede degradarse respecto a modelos nativos en inglés.
- Aunque la licencia es Apache-2.0, conviene revisar las condiciones del modelo base `openeurollm/prelude-long` por si impusieran restricciones adicionales.
- No se confirma soporte explícito de tool calling ni de agentes multi-paso; verificar antes de usarlo en pipelines de agentes.
- Datos de benchmarks proceden de la propia model card del autor, no de una evaluación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/naiss-se/hemma-prelude-9b-v0.4
- Modelo base: https://huggingface.co/openeurollm/prelude-long
- Paper técnico (PDF): ./paper/hemma_swedish_post_training.pdf
- Fuente LaTeX del paper: ./paper/hemma_swedish_post_training.tex
- Tracker de entrenamiento: https://learn.renaissancelabs.eu/runs/prelude-long-9b-sv-hemma-v0.4-s3c-rl/
- Leaderboard sueco de EuroEval: https://euroeval.com/leaderboards/swedish
- Modelo hermano Hemma Gemma 4 12B: https://huggingface.co/naiss-se/hemma-gemma-4-12b-v0.5
