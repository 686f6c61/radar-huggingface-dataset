# AliNadhir/SINA-Medical-Reasoning-LLM-V2

## Resumen

SINA-2.0 es un modelo de lenguaje especializado en razonamiento médico, desarrollado por Ali Nadhir y publicado en Hugging Face bajo el identificador AliNadhir/SINA-Medical-Reasoning-LLM-V2. Se construye mediante ajuste fino supervisado (SFT) con LoRA sobre el modelo base Nanbeige/Nanbeige4.2-3B, al que se le aplica un entrenamiento específico de razonamiento médico con trazas de cadena de pensamiento (chain-of-thought). El resultado es un modelo compacto de 4.169.800.704 parámetros totales que combina una arquitectura de transformer con bucles (looped transformer) con datos destilados de razonamiento médico.

La característica técnica más destacable es su arquitectura de transformer con bucles: el backbone ejecuta sus 22 capas físicas dos veces por token, de modo que la profundidad efectiva se duplica sin duplicar el número de parámetros. Esto permite obtener un comportamiento de mayor profundidad computacional con un coste de memoria de pesos contenido. El modelo está liberado en BF16 fusionado, ocupa 8,34 GB en tres shards de safetensors y soporta una longitud de contexto de 262.144 tokens.

El modelo es relevante para desarrolladores e investigadores que necesitan un modelo médico de razonamiento ligero, desplegable en hardware asequible y con licencia Apache-2.0 permisiva. No obstante, sus propios autores advierten de que se trata de un modelo de dominio adaptado, no de un nuevo nivel de capacidad, y que carece de validación clínica, por lo que debe emplearse con cautela en entornos reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped Transformer: 22 capas físicas, 2 bucles por token, hidden 3072, 48 cabezas de atención, 8 cabezas KV, vocabulario 166.144 |
| Parametros totales | 4.169.800.704 (3B no-embedding; 4,17B total) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16, tres shards, 8,34 GB) |

## Arquitectura y entrenamiento

SINA-2.0 emplea una arquitectura de transformer con bucles (looped transformer) heredada del modelo base Nanbeige4.2-3B. El backbone consta de 22 capas físicas que se ejecutan dos veces por token, duplicando la profundidad efectiva sin incrementar el número de parámetros. La dimensión oculta es de 3072, con 48 cabezas de atención y 8 cabezas KV (atención con grupos de consultas), y un vocabulario de 166.144 tokens. El modelo se publica en precisión BF16 con pesos fusionados.

El entrenamiento consistió en un ajuste fino supervisado (SFT) con LoRA sobre el modelo base. El adaptador LoRA tiene rango 64, alpha 128 y dropout 0,05, y se aplica a las siete proyecciones (q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj) en todas las capas. Los datos provienen del dataset FreedomIntelligence/Medical-R1-Distill-Data (Apache-2.0), con 22.000 ejemplos de razonamiento médico destilado, sin truncamiento ni descarte, con una secuencia máxima de 24.310 tokens y 43,7 millones de tokens de asistente. La optimización usó AdamW fusionado, tasa de aprendizaje 5e-5, programación coseno con 4% de warmup, BF16 y checkpointing de gradientes. Se realizaron 165 pasos de optimizador, 1,09 épocas y 24.025 ejemplos, con una pérdida final de 0,635. Todo el entrenamiento se ejecutó en una única NVIDIA H100 de 80 GB en aproximadamente 2,56 horas de GPU. El adaptador se fusionó en el modelo base BF16 y se guardó en tres shards de safetensors. No se aplicó ninguna etapa de aprendizaje por refuerzo (RL).

## Capacidades

- Generación de texto y razonamiento médico con trazas de cadena de pensamiento (chain-of-thought) mediante etiquetas think.
- Modo de pensamiento explícito: el chat template permite activar una fase de razonamiento (enable_thinking=True) en la que el modelo escribe una traza y después una respuesta final.
- Respuesta a preguntas de opción múltiple de tipo médico (MedQA, MedMCQA, PubMedQA).
- Razonamiento multi-paso sobre casos clínicos y diagnósticos diferenciales.
- Capacidad de contexto largo: hasta 262.144 tokens, útil para historiales clínicos extensos o documentación médica.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso autónomo: no documentado explícitamente; el modo thinking permite cadenas de razonamiento, pero no se describe integración con agentes.
- Capacidades multilingües: limitadas al inglés (idioma declarado: en).
- Capacidades especiales: arquitectura de transformer con bucles; decodificación determinista en el ejemplo de uso (do_sample=False); no se documentan visión ni audio.

## Casos de uso

- Asistencia en diagnóstico diferencial educativo: el modelo puede recibir un enunciado clínico con opciones y generar una traza de razonamiento seguida de una respuesta, lo que lo hace útil en plataformas de formación médica y simulacros de examen tipo MedQA.
- Generación de explicaciones razonadas para preguntas de opción múltiple: gracias a su modo thinking, permite mostrar al usuario no solo la respuesta correcta, sino el razonamiento que lleva a ella, adecuado para herramientas de estudio y tutoría.
- Procesamiento de documentación clínica extensa: con 262.144 tokens de contexto, puede ingerir historiales, guías o artículos largos y responder preguntas sobre ellos en un solo paso, sin fragmentación.
- Investigación en razonamiento médico: al ser un modelo compacto con arquitectura de transformer con bucles y licencia Apache-2.0, sirve como base para experimentos académicos sobre razonamiento en dominios especializados y para comparar el efecto del ajuste fino de dominio.
- Prototipado rápido de asistentes médicos de bajo coste: su tamaño de 4,17B parámetros y 8,34 GB en BF16 permite desplegarlo en una GPU de 24 GB con contexto corto, lo que facilita entornos de desarrollo y pruebas sin infraestructura de gran escala.
- Generación de resúmenes de literatura biomédica: puede resumir y razonar sobre abstracts y artículos (PubMedQA), útil en pipelines de revisión bibliográfica asistida.
- Evaluación comparativa de modelos médicos compactos: sirve como referencia en bancos de pruebas internos frente a modelos como BioMistral-7B u OpenBioLLM-8B, dado que publica resultados en MedQA, MedMCQA, PubMedQA y MMLU.

## Benchmarks y rendimiento

| Benchmark | SINA-2.0 (3B) | BioMistral-7B | OpenBioLLM-8B | UltraMedical-8B | HuatuoGPT-o1-8B |
|---|---:|---:|---:|---:|---:|
| MedQA (4 opciones) | 58,4 | 45,0 | 57,7 | 71,1 | 72,6 |
| MedMCQA (validación) | 50,4 | 40,2 | 54,1 | 58,3 | 60,4 |
| PubMedQA (etiquetado) | 76,7 | 66,9 | 74,1 | 77,4 | 79,2 |
| MMLU (test) | 73,0 | — | — | — | — |
| MedXpertQA (texto) | 15,1 | — | — | — | — |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: los pesos ocupan 8,34 GB; con contexto corto cabe en una GPU de 24 GB. Contextos largos requieren más memoria para la caché KV.
- GPU recomendadas: NVIDIA H100 80GB (usada en entrenamiento), A100 40/80GB para contextos largos; una RTX 4090 (24 GB) puede alojar el modelo con contexto corto.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB como la RTX 4090, siempre que se limite la longitud de contexto.
- Opciones de despliegue: transformers (versión 4.45.1, la 5.x no está soportada) con trust_remote_code=True y el modeling_nanbeige.py incluido en el repositorio; requiere torch>=2.4, accelerate, sentencepiece y safetensors. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MedQA | MedMCQA | PubMedQA | Licencia |
|---|---:|---:|---:|---:|---:|---|
| SINA-2.0 | 4,17B | 262.144 | 58,4 | 50,4 | 76,7 | Apache-2.0 |
| BioMistral-7B | 7B | no disponible | 45,0 | 40,2 | 66,9 | no disponible |
| OpenBioLLM-8B | 8B | no disponible | 57,7 | 54,1 | 74,1 | no disponible |
| UltraMedical-8B | 8B | no disponible | 71,1 | 58,3 | 77,4 | no disponible |
| HuatuoGPT-o1-8B | 8B | no disponible | 72,6 | 60,4 | 79,2 | no disponible |

SINA-2.0 es el más pequeño de la comparativa (4,17B frente a 7-8B) y, pese a ello, supera a BioMistral-7B y se sitúa cerca de OpenBioLLM-8B en MedQA y PubMedQA. Queda por debajo de UltraMedical-8B y HuatuoGPT-o1-8B, que son modelos de mayor tamaño con etapas adicionales de entrenamiento. Su ventaja principal es el contexto de 262.144 tokens y la licencia Apache-2.0.

## Limitaciones y advertencias

- Efecto modesto del ajuste fino de dominio: es un modelo de dominio adaptado, no un nuevo nivel de capacidad; modelos médicos más grandes obtienen puntuaciones superiores en los mismos benchmarks.
- Sin entrenamiento por refuerzo (RL): solo se aplicó SFT, sin etapa de RL posterior.
- Sin validación clínica: no hay revisión por clínicos, ni datos de pacientes, ni análisis de calibración.
- Riesgo de alucinación: al ser un modelo generativo de razonamiento médico sin validación clínica, puede producir afirmaciones incorrectas con apariencia de rigor.
- Limitación de idioma: solo soporta inglés, lo que restringe su uso en entornos en castellano.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se heredan los términos del modelo base y del dataset; conviene revisar las licencias originales.
- Dependencia técnica: requiere transformers 4.45.1 exactamente (la 5.x no está soportada) y trust_remote_code=True con código personalizado, lo que añade riesgo de mantenimiento y de seguridad en producción.
- Contexto largo y memoria: aunque el contexto es de 262.144 tokens, la caché KV para contextos largos exige mucha memoria, por lo que en GPUs de 24 GB el contexto práctico es limitado.
- Sin soporte documentado de tool calling ni de agentes, lo que limita su integración en pipelines automatizados complejos.

## Enlaces

- Hugging Face: https://huggingface.co/AliNadhir/SINA-Medical-Reasoning-LLM-V2
- Repositorio GitHub: https://github.com/Ali-Nadhir/SINA-Medical-Reasoning-LLM
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.2-3B
- Licencia del modelo base: https://huggingface.co/Nanbeige/Nanbeige4.2-3B/blob/main/LICENSE
- Dataset de entrenamiento: https://huggingface.co/datasets/FreedomIntelligence/Medical-R1-Distill-Data
