# JCob0577/CAI-legacy

## Resumen

CAI-legacy es un archivo histórico (marcado como "legacy" y "superseded") de las primeras versiones del proyecto CAI, un ajuste fino por instrucciones mediante LoRA sobre el modelo base Qwen/Qwen2.5-3B. Lo desarrolla el usuario JCob0577 y corresponde a dos ejecuciones (v1 y v2) de marzo de 2026, entrenadas sobre un corpus de teología en latín (Corpus Corporum, Perseus, Latin Library y Summa Theologiae) para responder preguntas teológicas en esa lengua. El propio autor indica explícitamente que no debe usarse para trabajo nuevo y remite al modelo vigente JCob0577/CAI (v0.0.1, diciembre de 2026, sobre Qwen/Qwen3-8B-Base).

El repositorio contiene los pesos fusionados en fp16 (dos shards safetensors con arquitectura Qwen2ForCausalLM), conversiones GGUF en fp16 y q4_K_M, ficheros Modelfile para Ollama y los adaptadores LoRA originales de las cuatro ejecuciones de entrenamiento. Su relevancia actual es exclusivamente de trazabilidad: documenta la evolución del proyecto antes de migrar a un modelo base de 8B, y sirve como referencia de reprodubilidad para los adaptadores LoRA y el corpus empleados.

Al estar construido sobre Qwen2.5-3B, hereda la arquitectura transformer densa de Qwen2.5 y la licencia Qwen Research, no Apache-2.0. El autor declara un descargo de fe explícito: el modelo no es autoridad doctrinal y sus respuestas no sustituyen asesoramiento pastoral ni magisterial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer denso, base Qwen/Qwen2.5-3B) |
| Parámetros totales | 3B (heredados de Qwen/Qwen2.5-3B; no se detallan en la model card) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la model card (heredada de Qwen2.5-3B) |
| Tipos de cuantización | fp16 y q4_K_M (ficheros GGUF); adaptadores LoRA en precisión de entrenamiento |
| Idiomas soportados | No disponibles en la model card; entrenado para Q&A teológico en latín |
| Licencia | Qwen Research License Agreement (hereda de Qwen/Qwen2.5-3B; no Apache-2.0) |
| Formato de pesos | safetensors (2 shards, fp16 fusionado), GGUF (fp16 y q4_K_M), LoRA (PEFT) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino por instrucciones con LoRA (PEFT) sobre Qwen/Qwen2.5-3B, un transformer causal denso. Se entrenó en marzo de 2026 con el stack PEFT / TRL / PyTorch y se fusionó a fp16, porque la tarjeta Turing utilizada no soportaba bf16 de forma nativa. Existen dos ejecuciones (v1 y v2) con la misma forma, asi como cuatro adaptadores LoRA (`run1`, `run2`, `run3`, `cai-lora-20260330-220755`).

Los datos de entrenamiento provienen del dataset JCob0577/CAI-corpus, compuesto por fuentes de latín eclesial y clásico (Corpus Corporum, Perseus, Latin Library y Summa Theologiae), enfocado en preguntas y respuestas de teología en latín. No se documenta el número de tokens, la composición exacta del dataset, ni si hubo RLHF o DPO; únicamente se indica instruction tuning con LoRA. La model card no describe innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en latín, orientada a preguntas y respuestas teológicas.
- Ajuste por instrucciones mediante LoRA, con prompts de sistema específicos (prompt en latín para v1; prompt de juicio ORTHODOX/HETERODOX para v2).
- No se documentan capacidades de visión, audio, tool calling ni razonamiento agente.
- Capacidades multilingües: no disponibles; el entrenamiento se centra en latín.
- Compatible con endpoints y con la librería transformers (pipeline_tag: text-generation).

## Casos de uso

- Investigación archivística y trazabilidad: revisar la evolución del proyecto CAI entre marzo y diciembre de 2026 comparando las ejecuciones v1/v2 con el modelo vigente.
- Reproducción de experimentos LoRA: emplear los adaptadores incluidos (`run1`, `run2`, `run3`) para replicar el ajuste fino sobre Qwen2.5-3B con el corpus CAI.
- Evaluación de Q&A teológico en latín: usar los GGUF q4_K_M en entornos de laboratorio para probar el comportamiento del modelo sobre preguntas como "quid est gratia?".
- Docencia e investigación en humanidades digitales: disponer de un modelo pequeño (3B) desplegable localmente para experimentos sobre fuentes latinas.
- Despliegue ligero con Ollama: los ficheros Modelfile permiten levantar una instancia local con prompt de sistema preconfigurado.
- Referencia negativa: documentar los límites de un ajuste fino LoRA de bajo presupuesto sobre un modelo de 3B para justificar la migración a un base de 8B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según base Qwen2.5-3B): aproximadamente 7-8 GB en fp16; alrededor de 2-3 GB en q4_K_M (cifras orientativas; la model card no las proporciona).
- GPU recomendadas: cualquier GPU con >=8 GB de VRAM para fp16; GPUs Turing como la citada por el autor (entrenamiento en fp16 por falta de bf16 nativo).
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o más (RTX 3060/4060 en q4_K_M; RTX 4070/4080 en fp16).
- Opciones de despliegue: llama.cpp y Ollama (mediante los Modelfile incluidos), transformers con safetensors fusionados.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CAI-legacy | 3B (base Qwen2.5-3B) | No disponible | Sin benchmarks | Qwen Research | Repo HF (legacy) |
| Qwen/Qwen2.5-3B | 3B | No indicado en la info | Benchmarks públicos de Qwen | Qwen Research | HF |
| JCob0577/CAI (vigente) | 8B (base Qwen3-8B-Base) | No indicado en la info | Sin benchmarks en la info | No indicada | HF (+ CAI-lora, CAI-gguf) |
| JCob0577/CAI-lora | Adaptador sobre Qwen3-8B | No indicado en la info | Sin benchmarks en la info | No indicada | HF |

## Limitaciones y advertencias

- Estado legacy/superseded: el autor desaconseja su uso para trabajo nuevo.
- Licencia Qwen Research: no es Apache-2.0; restringe el uso comercial y exige revisar los términos de la licencia heredada.
- Sesgos: al entrenarse sobre fuentes teológicas católicas y clásicas, las respuestas reflejan esa perspectiva; no es neutral.
- Alucinación: el autor advierte explícitamente de que el modelo puede producir contenido inexacto o engañoso, especialmente en materia doctrinal.
- Descargo de fe: no es autoridad doctrinal ni sustituto del magisterio ni de asesoramiento pastoral.
- Idiomas y contexto: no se documentan idiomas soportados ni longitud de contexto específica.
- Archivo grande (31,3 GB en el repo) por contener pesos fusionados, GGUF y adaptadores duplicados en v1 y v2.
- No apto para producción; pensado únicamente como archivo de procedencia.

## Enlaces

- Hugging Face: https://huggingface.co/JCob0577/CAI-legacy
- Modelo vigente: https://huggingface.co/JCob0577/CAI
- Adaptador LoRA del vigente: https://huggingface.co/JCob0577/CAI-lora
- GGUF del vigente: https://huggingface.co/JCob0577/CAI-gguf
- Dataset: https://huggingface.co/datasets/JCob0577/CAI-corpus
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B
- Licencia del base: https://huggingface.co/Qwen/Qwen2.5-3B/blob/main/LICENSE
