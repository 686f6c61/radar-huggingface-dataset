# AliNadhir/SINA-Medical-Reasoning-LLM-V2

## Resumen

SINA-2.0 es un modelo de lenguaje especializado en razonamiento médico, desarrollado por Ali Nadhir y publicado en Hugging Face bajo licencia Apache-2.0. Se construye mediante un ajuste fino supervisado (LoRA SFT) sobre el modelo base Nanbeige4.2-3B, aplicando entrenamiento de razonamiento médico sobre 22.000 ejemplos destilados del dataset FreedomIntelligence/Medical-R1-Distill-Data. El resultado se distribuye como pesos BF16 fusionados con 4.169.800.704 parámetros totales.

La particularidad arquitectónica del modelo es que hereda del backbone Nanbeige un esquema de Looped Transformer: 22 capas físicas que se ejecutan dos veces por token, duplicando la profundidad efectiva sin duplicar parámetros. El modelo incorpora una fase explícita de razonamiento (etiquetas think) que permite al modelo generar una traza de razonamiento antes de emitir la respuesta final, algo relevante para tareas de razonamiento clínico y preguntas de opción múltiple.

Su relevancia actual radica en que demuestra que un modelo compacto de 3B parámetros no embeddings (4,17B totales) puede alcanzar resultados competitivos en benchmarks médicos como MedQA (58,4), superando a modelos del doble de tamaño como BioMistral-7B (45,0) o OpenBioLLM-8B (57,7), aunque por debajo de especialistas de 8B como UltraMedical-8B (71,1) o HuatuoGPT-o1-8B (72,6). El modelo soporta una longitud de contexto de 262.144 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped Transformer (22 capas fisicas, 2 loops por token, hidden 3072, 48 cabezas de atencion, 8 cabezas KV, vocab 166.144) |
| Parametros totales | 4.169.800.704 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (tres shards, 8,34 GB) |

## Arquitectura y entrenamiento

El modelo parte de Nanbeige4.2-3B, un transformer con esquema Looped: el backbone ejecuta sus 22 capas físicas dos veces por token, de modo que la profundidad efectiva se duplica sin incrementar el número de parámetros. La dimensión oculta es 3072, con 48 cabezas de atención y 8 cabezas KV (GQA), y un vocabulario de 166.144 tokens. El repositorio incluye el archivo personalizado `modeling_nanbeige.py`, por lo que requiere `trust_remote_code=True` y `transformers==4.45.1` (la versión 5.x no está soportada).

El entrenamiento consiste en un ajuste fino supervisado con LoRA de rango 64, alpha 128 y dropout 0,05, aplicado a las siete proyecciones (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`) en todas las capas. Se usaron 22.000 ejemplos del dataset FreedomIntelligence/Medical-R1-Distill-Data (Apache-2.0), con plantilla de chat nativa y thinking habilitado, sin truncamiento ni descarte de ejemplos; la secuencia máxima fue de 24.310 tokens y se procesaron 43,7M de tokens de asistente. La optimización empleó AdamW (fused), learning rate 5e-5, schedule coseno con 4% de warmup, BF16 y gradient checkpointing, durante 165 pasos de optimizador (1,09 épocas, 24.025 ejemplos, loss final 0,635). El cómputo total fue de aproximadamente 2,56 GPU-horas en una única NVIDIA H100 80GB. El adaptador se fusionó en el modelo base BF16 y se guardó en tres shards safetensors. No se aplicó ninguna etapa de RL (RLHF/DPO).

## Capacidades

- Generacion de texto y razonamiento clinico con fase explicita de pensamiento (etiquetas think) antes de la respuesta final.
- Resolucion de preguntas medicas de opcion multiple (MedQA, MedMCQA, PubMedQA).
- Razonamiento multi-paso orientado a diagnostico y explicacion fisiopatologica.
- Conversacion multi-turno mediante plantilla de chat nativa.
- Contexto largo de hasta 262.144 tokens, adecuado para historiales clinicos extensos o documentacion medica.
- Generacion determinista con `do_sample=False` en el ejemplo de la model card, util para evaluacion reproducible.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes: no disponible (no documentado).
- Capacidades multilingues: solo ingles declarado.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Preguntas de opcion multiple en examenes medicos: el modelo genera una traza de razonamiento y luego selecciona la opcion, lo que permite auditar el proceso y no solo la respuesta; encaja en plataformas de formacion tipo USMLE.
- Asistencia a la documentacion clinica: con 262.144 tokens de contexto puede procesar historiales largos y resumir o estructurar informacion, aunque requiere revision humana por la ausencia de validacion clinica.
- Triaje y orientacion diagnostica preliminar: dado un cuadro sintomatico descrito en texto, el modelo propone diagnosticos diferenciales con justificacion; util como herramienta de apoyo formativo, nunca como sustituto del criterio medico.
- Investigacion en NLP medico: sirve como baseline compacto (3B no embeddings) para experimentar con destilacion de razonamiento y arquitecturas Looped en dominios especializados.
- Generacion de material educativo: explicaciones paso a paso de fisiopatologia y farmacologia a partir de preguntas, aprovechando la traza de razonamiento separada de la respuesta.
- Evaluacion comparativa de modelos medicos: su tamano reducido y su licencia Apache-2.0 permiten desplegarlo en pipelines de evaluacion reproducibles con bajo coste de computo (2,56 GPU-horas de entrenamiento documentadas).
- Prototipado en entornos con GPU de 24 GB: los pesos BF16 (8,34 GB) caben en una RTX 4090 con contexto corto, lo que facilita pruebas locales antes de escalar.

## Benchmarks y rendimiento

| Benchmark | SINA-2.0 (3B) | BioMistral-7B | OpenBioLLM-8B | UltraMedical-8B | HuatuoGPT-o1-8B |
|---|---:|---:|---:|---:|---:|
| MedQA (4 opciones) | 58,4 | 45,0 | 57,7 | 71,1 | 72,6 |
| MedMCQA (validacion) | 50,4 | 40,2 | 54,1 | 58,3 | 60,4 |
| PubMedQA (labeled) | 76,7 | 66,9 | 74,1 | 77,4 | 79,2 |
| MMLU (test) | 73,0 | — | — | — | — |
| MedXpertQA (texto) | 15,1 | — | — | — | — |

Los datos proceden de la model card del autor. No se han publicado resultados adicionales de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8,34 GB solo para pesos; con contexto corto cabe en una GPU de 24 GB segun la model card.
- Contexto largo: la KV cache crece con la longitud; con 262.144 tokens se requiere mucha mas memoria y no se documenta una cifra concreta.
- GPU recomendadas: NVIDIA H100 80GB (usada en entrenamiento) para contexto largo; A100 40/80GB como alternativa; RTX 4090 (24 GB) para contexto corto.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con contexto corto; en GPUs de 16 GB no esta documentado y probablemente requiera cuantizacion no publicada.
- Opciones de despliegue: transformers (version 4.45.1, `trust_remote_code=True`); vLLM, llama.cpp, Ollama y TGI no estan documentados para este modelo y la disponibilidad de GGUF no esta confirmada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MedQA | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| SINA-2.0 | 4,17B totales (3B no embeddings) | 262.144 | 58,4 | Apache-2.0 | Hugging Face |
| BioMistral-7B | 7B | no disponible | 45,0 | no disponible | Hugging Face |
| OpenBioLLM-8B | 8B | no disponible | 57,7 | no disponible | Hugging Face |
| UltraMedical-8B | 8B | no disponible | 71,1 | no disponible | Hugging Face |
| HuatuoGPT-o1-8B | 8B | no disponible | 72,6 | no disponible | Hugging Face |

SINA-2.0 ofrece el mejor equilibrio tamano/rendimiento del grupo en MedQA relativo a su numero de parametros, pero queda por detras de los especialistas de 8B en todos los benchmarks medicos reportados. La licencia Apache-2.0 es mas permisiva que la de varios de los comparadores, aunque los terminos exactos de estos no se detallan en la informacion disponible.

## Limitaciones y advertencias

- Efecto modesto del ajuste fino de dominio: es un modelo compacto adaptado, no un nuevo nivel de capacidad; los modelos medicos mas grandes puntuan mas alto en los mismos benchmarks.
- Sin post-entrenamiento con refuerzo: solo SFT, sin etapa RL, lo que limita la robustez del razonamiento en casos complejos.
- Sin validacion clinica: no hay revision por clinicos, ni datos de pacientes, ni analisis de calibracion; no debe usarse para decision clinica real.
- Riesgo de alucinacion en contenido medico, especialmente en preguntas abiertas o fuera de la distribucion del dataset de entrenamiento.
- Idioma limitado al ingles; no se declara soporte de castellano ni de otros idiomas.
- El contexto de 262.144 tokens es teorico en cuanto a memoria: la KV cache puede exceder la VRAM disponible en GPUs de consumo.
- Requiere `transformers==4.45.1` y `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del repositorio y complica el despliegue en stacks estandar.
- No se documentan cuantizaciones (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware modesto.
- Licencia Apache-2.0 heredada del modelo base y del dataset; conviene revisar los terminos originales del base y del dataset para uso comercial.
- MedXpertQA (texto) de 15,1 indica un rendimiento bajo en preguntas de expertos, muy por debajo de lo deseable para aplicaciones de alta exigencia.

## Enlaces

- Hugging Face: https://huggingface.co/AliNadhir/SINA-Medical-Reasoning-LLM-V2
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.2-3B
- Licencia del modelo base: https://huggingface.co/Nanbeige/Nanbeige4.2-3B/blob/main/LICENSE
- Dataset de entrenamiento: https://huggingface.co/datasets/FreedomIntelligence/Medical-R1-Distill-Data
- Repositorio GitHub: https://github.com/Ali-Nadhir/SINA-Medical-Reasoning-LLM
