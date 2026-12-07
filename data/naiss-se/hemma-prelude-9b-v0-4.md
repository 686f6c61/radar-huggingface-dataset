# naiss-se/hemma-prelude-9b-v0.4

## Resumen

`naiss-se/hemma-prelude-9b-v0.4` es un modelo de lenguaje de 9.093 millones de parametros, ajustado en idioma sueco a partir del modelo base `openeurollm/prelude-long`. Lo desarrollan NAISS y Renaissance Labs como parte de la serie Hemma de post-entrenamiento soberano sueco, con el objetivo de ofrecer un modelo conversacional en sueco y en ingles bajo licencia Apache-2.0 y con procedencia europea verificable.

El modelo parte de una arquitectura transformer de tipo Qwen3 (heredada del base) y se somete a un pipeline de post-entrenamiento que combina SFT, DPO y aprendizaje por refuerzo con recompensa verificable (RLVR/GRPO). El resultado es un modelo capaz de seguir instrucciones en sueco, mantener conversaciones multi-turno y responder preguntas de conocimiento y comprension lectora, con un rendimiento global de 44,95 en la media de las 8 tareas del leaderboard generativo sueco de EuroEval para la clase de hasta 12B.

Su relevancia actual radica en que compite en la franja de 9B con modelos como EuroLLM-9B-Instruct (43,55) y Llama-3.1-8B-Instruct (42,97), superandolos en la media de 8 tareas, y anade capacidades de chat e instruction following en sueco (65,29% en `multi-ifeval-sv`) y una mejora de +16,22 en `skolprov` zero-shot respecto al base. Todo ello con una licencia permisiva que facilita despliegues comerciales y soberanos en el Espacio Economico Europeo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, derivada de `openeurollm/prelude-long`) |
| Parametros totales | 9.093.567.488 (9B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | sueco (sv), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 9B parametros construido sobre `openeurollm/prelude-long`, un modelo base europeo de la familia Qwen3. La model card no detalla la composicion exacta del dataset de entrenamiento ni el numero de tokens utilizados en el post-entrenamiento. El pipeline declarado combina tres etapas: ajuste supervisado (SFT), optimizacion por preferencias (DPO) y aprendizaje por refuerzo con recompensa verificable (RLVR) mediante GRPO, una tecnica que emplea verificadores programaticos para tareas con respuesta comprobable.

La innovacion principal del trabajo es el uso de RLVR directo sobre tareas verificables en sueco, lo que permite mejorar el rendimiento en tareas como `skolprov` (examenes escolares suecos) sin depender exclusivamente de datos de preferencia humana. El modelo se presenta como parte de una serie mas amplia (Hemma) con otros miembros como `hemma-gemma-4-12b-v0.5` y `hemma-qwen4-35b-a3b-v0.5`, lo que sugiere una metodologia comun de post-entrenamiento aplicada a distintas bases.

## Capacidades

- Generacion de texto y conversacion multi-turno en sueco e ingles.
- Seguimiento de instrucciones en sueco (65,29% en `multi-ifeval-sv`).
- Razonamiento y respuesta a preguntas de conocimiento y comprension lectora (WikiQA 77,07, SUC 3.0 59,29).
- Traduccion ingles-sueco (64,11 segun la model card).
- Resolucion de tareas escolares y examenes tipo `skolprov` (49,08 few-shot, 50,67 zero-shot).
- Capacidad de resumen de documentos y respuesta fundamentada en contexto (RAG), orientada a documentacion del sector publico.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Atencion al cliente automatizada en sueco: el modelo puede gestionar conversaciones multi-turno con seguimiento de instrucciones fiable (65,29% en `multi-ifeval-sv`), adecuado para sectores como banca, seguros o administracion publica sueca.
- Despliegue soberano en el sector publico: al ser Apache-2.0 y de procedencia europea, encaja en requisitos de soberania digital y contratacion publica que exigen trazabilidad de licencia y ausencia de dependencias de proveedores no comunitarios.
- Resumen de documentacion administrativa: su rendimiento en WikiQA (77,07) y su capacidad de instruction following lo hacen util para condensar expedientes, normativas y actas en sueco.
- Traduccion EN-SV en entornos editoriales: con 64,11 en la tarea de traduccion de la model card, sirve como apoyo a la localizacion de contenidos tecnicos y corporativos.
- Tutoria y refuerzo escolar: la mejora de +16,22 en `skolprov` respecto al base lo habilita para generar preguntas y explicaciones de asignaturas del curriculo sueco.
- Generacion de codigo en produccion: no disponible en la informacion proporcionada; la model card no documenta capacidades de codigo ni tool calling, por lo que no se recomienda su uso en pipelines de CI/CD sin evaluacion previa.
- Procesamiento por lotes en infraestructura propia: con 9B parametros y pesos safetensors, se puede servir en una unica GPU de 24 GB o en Apple Silicon, lo que facilita despliegues autoalojados de bajo coste.

## Benchmarks y rendimiento

Resultados en el leaderboard generativo sueco de EuroEval (8 tareas, clase hasta 12B):

| Modelo | Parametros | SweReC | ScaLA-sv | SUC 3.0 | WikiQA | SweDN | Skolprov | SvFacts | Winogrande | Media 8 tareas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| hemma-gemma-4-12b-v0.5 | 12B | 80,00 | 62,16 | 75,37 | 77,20 | 36,64 | 65,91 | 28,90 | 48,70 | 59,36 |
| Bielik-11B-v3.2-Instruct | 11B | 73,96 | 64,58 | 65,41 | 89,00 | 40,05 | 71,95 | 25,12 | 41,99 | 59,01 |
| gemma-4-12B-it | 12B | 78,96 | 59,78 | 78,58 | 76,35 | 38,73 | 45,59 | 32,94 | 47,33 | 57,28 |
| Qwen3.5-9B | 10B | 80,13 | 54,49 | 63,78 | 49,83 | 38,24 | 65,76 | 23,18 | 61,54 | 54,62 |
| gemma-3-12b-it | 12B | 79,38 | 59,51 | 61,45 | 74,43 | 36,80 | 54,10 | 29,82 | 34,65 | 53,77 |
| Ministral-3-8B-Reasoning | 9B | 76,36 | 45,57 | 63,00 | 80,40 | 38,17 | 51,30 | 18,86 | 29,75 | 50,43 |
| borealis-12b | 12B | 80,85 | 28,63 | 68,10 | 75,23 | 36,61 | 42,19 | 29,82 | 38,17 | 49,95 |
| Llama-3-8B-instruct | 8B | 80,45 | 48,75 | 79,19 | 63,88 | 38,90 | 26,41 | 33,14 | 25,30 | 49,50 |
| prelude-base | 9B | 80,29 | 30,49 | 67,25 | 80,23 | 29,92 | 45,85 | 27,40 | 27,57 | 48,62 |
| prelude-long (base) | 9B | 80,76 | 40,60 | 63,69 | 78,88 | 29,91 | 34,45 | 26,07 | 22,84 | 47,15 |
| **hemma-prelude-9b-v0.4** | **9B** | **77,64** | **19,63** | **59,29** | **77,07** | **34,28*** | **49,08*** | **18,77** | **23,87** | **44,95** |
| EuroLLM-9B-Instruct | 9B | 77,50 | 38,97 | 48,22 | 71,76 | 38,53 | 29,79 | 20,97 | 22,63 | 43,55 |
| Llama-3.1-8B-Instruct | 8B | 79,15 | 32,60 | 55,60 | 69,91 | 37,60 | 32,31 | 17,93 | 18,62 | 42,97 |

*\*Valores zero-shot: 50,67 en `skolprov` y 37,12 en `swedn`.*

Datos adicionales de la model card: 65,29% en `multi-ifeval-sv` y 64,11 en traduccion EN-SV. El modelo mejora en +16,22 en `skolprov` zero-shot respecto al base `prelude-long`.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 18-19 GB en precision FP16/BF16 (pesos de 9B parametros, repo de 18,2 GB en safetensors); en cuantizacion de 8 bits rondaria 9-10 GB y en 4 bits unos 5-6 GB.
- GPU recomendadas: una unica GPU de 24 GB (RTX 4090, L4, A10G) es suficiente en FP16; para mayor throughput, A100 40/80 GB o H100.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en FP16, y en GPUs de 12-16 GB con cuantizacion de 8 o 4 bits.
- Apple Silicon: la model card indica compatibilidad con Apple Silicon para despliegue en una unica maquina.
- Opciones de despliegue: transformers, text-generation-inference (el tag `text-generation-inference` y `endpoints_compatible` aparece en el repo); llama.cpp, Ollama y vLLM no se mencionan explicitamente en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Media EuroEval SV (8 tareas) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| hemma-prelude-9b-v0.4 | 9B | no disponible | 44,95 | Apache-2.0 | Hugging Face |
| EuroLLM-9B-Instruct | 9B | no disponible | 43,55 | no disponible en la informacion | Hugging Face |
| Llama-3.1-8B-Instruct | 8B | 128k (estandar del modelo) | 42,97 | Llama 3.1 Community License | Hugging Face |
| prelude-long (base) | 9B | no disponible | 47,15 | no disponible en la informacion | Hugging Face |

Frente a EuroLLM-9B-Instruct y Llama-3.1-8B-Instruct, el modelo de Hemma obtiene una media superior en el leaderboard sueco y anade licencia Apache-2.0, lo que simplifica el uso comercial. Sin embargo, queda por debajo de su propio modelo base `prelude-long` en la media global (44,95 frente a 47,15), principalmente por caidas en ScaLA-sv (19,63) y SvFacts (18,77), aunque mejora claramente en `skolprov` y en tareas de instrucciones.

## Limitaciones y advertencias

- Rendimiento irregular: aunque supera a EuroLLM-9B-Instruct y Llama-3.1-8B-Instruct en la media, obtiene resultados bajos en ScaLA-sv (19,63) y SvFacts (18,77), lo que indica fragilidad en tareas de conocimiento factual y comprension linguistica fina.
- Caida respecto al base en varias tareas: la media global (44,95) es inferior a la de `prelude-long` (47,15); el post-entrenamiento mejora instrucciones y `skolprov` pero degrada otras capacidades.
- Riesgo de alucinacion: no se documentan tasas de alucinacion para este modelo; la model card solo menciona una cifra de 0,64% para el modelo hermano `hemma-gemma-4-12b-v0.5`, no aplicable directamente aqui.
- Cobertura idiomatica limitada: solo sueco e ingles; no se garantiza un comportamiento adecuado en castellano ni en otras lenguas.
- Longitud de contexto no documentada: no se especifica la ventana de contexto, lo que impide planificar despliegues con documentos largos sin evaluacion previa.
- Sin datos de tool calling ni agentes: no se documenta soporte de function calling, por lo que no debe asumirse en integraciones con APIs o pipelines automatizados.
- Licencia Apache-2.0: permisiva para uso comercial, pero conviene verificar la procedencia de los datos de entrenamiento del modelo base `prelude-long` si el despliegue exige auditoria completa.
- Modelo reciente y con poca traccion: 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/naiss-se/hemma-prelude-9b-v0.4
- Modelo base: https://huggingface.co/openeurollm/prelude-long
- Paper tecnico (PDF): https://huggingface.co/naiss-se/hemma-prelude-9b-v0.4/blob/main/paper/hemma_swedish_post_training.pdf
- Fuente LaTeX del paper: https://huggingface.co/naiss-se/hemma-prelude-9b-v0.4/blob/main/paper/hemma_swedish_post_training.tex
- Tracker de entrenamiento: https://learn.renaissancelabs.eu/runs/prelude-long-9b-sv-hemma-v0.4-s3c-rl/
- Leaderboard sueco de EuroEval: https://euroeval.com/leaderboards/swedish
- Modelo hermano Hemma Gemma 4 12B: https://huggingface.co/naiss-se/hemma-gemma-4-12b-v0.5
