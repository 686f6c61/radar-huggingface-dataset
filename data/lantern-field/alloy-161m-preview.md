# Lantern-Field/Alloy-161M-Preview

## Resumen
Alloy-161M-Preview es un checkpoint de instrucciones (SFTv5) de Alloy, una familia de modelos de lenguaje de pequeño tamaño desarrollada por Lantern-Field. El modelo combina memoria recurrente, convoluciones cortas y atención completa en una arquitectura híbrida, con el objetivo de estudiar cuánta capacidad de modelización del lenguaje puede aprender un modelo pequeño con un presupuesto de entrenamiento limitado.

Cuenta con 160.652.000 parámetros y fue entrenado sobre 11.914 millones de objetivos activos de entrenamiento, con un gasto directo de entrenamiento inferior a 100 dólares estadounidenses usando dos GPUs RTX PRO 6000 alquiladas y una estación de trabajo local con una RTX 4090 y una RTX 3090. Se publica como checkpoint intermedio de investigación, con pesos, tokenizador y código de inferencia bajo licencia Apache 2.0, y soporta una ventana de contexto de 8.192 tokens totales.

Su relevancia radica en que explora una arquitectura no estándar (recurrente más convolucional más atención) en el régimen de 160 millones de parámetros, un tamaño que cabe en GPUs de consumo, y lo hace con requisitos de entrenamiento mínimos, lo que lo convierte en un objeto de estudio para investigación en computación recurrente, recuperación contextual y post-entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: memoria recurrente, convoluciones cortas y atención completa (causal LM) |
| Parámetros totales | 160.652.000 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens totales (prompt + respuesta) |
| Tipos de cuantización | No disponible en la información proporcionada (los pesos se distribuyen en safetensors; el autor solo reporta pruebas en FP32) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con código PyTorch personalizado) |

## Arquitectura y entrenamiento
Alloy-161M-Preview emplea una arquitectura híbrida que integra memoria recurrente, convoluciones cortas y atención completa. Durante la inferencia, el modelo almacena en caché el estado recurrente, el historial de convolución y las claves y valores de atención. Es el checkpoint SFTv5 del modelo base Alloy-161M-Base-Preview y aprende sobre 11.914 millones de objetivos activos de entrenamiento. El repositorio de entrenamiento independiente incluye presets configurables de 67M y 161M, preparación de datos, entrenamiento y exportación a Transformers.

El modelo se entrenó con un presupuesto directo inferior a 100 dólares estadounidenses (dos RTX PRO 6000 alquiladas más una estación local con RTX 4090 y RTX 3090), excluyendo experimentos previos de investigación, desarrollo de datasets, adquisición de hardware y trabajo de investigación. Se testeó en FP32 sobre CPU y una RTX 4090 con PyTorch 2.12.1 y Transformers 4.57.6. El ajuste fino soporta entrenamiento por fragmentos de hasta 1.024 objetivos con recálculo en backward para ahorrar memoria, mediante el parámetro `ce_chunk_rows`.

## Capacidades
- Generación de texto y completado de instrucciones en inglés (checkpoint con plantilla de chat y mensaje de sistema por defecto).
- Modelado causal del lenguaje con caché de estado recurrente, historial de convolución y claves/valores de atención.
- Evaluado en nueve tareas de razonamiento zero-shot: ARC-Easy, ARC-Challenge, WinoGrande, LAMBADA OpenAI, PIQA, HellaSwag, SciQ, BoolQ y MMLU-cloze.
- Soporte de ajuste fino con etiquetas no desplazadas y máscara `-100`.
- No se reporta soporte de tool calling, function calling, uso de agentes, visión, audio ni modo de razonamiento explícito con etiquetas think.

## Casos de uso
- Investigación en computación recurrente: el modelo permite estudiar cómo evoluciona la memoria recurrente y el historial convolucional frente a la atención completa en un presupuesto pequeño; es adecuado porque expone el código de configuración y modelado (`configuration_alloy.py`, `modeling_alloy.py`).
- Investigación en recuperación contextual y "binding": la evaluación incluye un "Binding v2" y un barrido de distancia; permite medir cuánta información recupera el modelo a distintas distancias dentro de los 8.192 tokens.
- Experimentos de post-entrenamiento: al ser un checkpoint SFTv5 con receta reproducible, permite repetir y variar el ajuste instruccional con fines de estudio.
- Evaluación independiente de arquitecturas híbridas: su API de inferencia en Transformers (con `trust_remote_code`) facilita integrarlo en pipelines de evaluación comparativa en CPU o GPU de consumo.
- Clasificación y respuesta a preguntas zero-shot en inglés: sus resultados en SciQ (85,00%), PIQA (66,43%) y BoolQ (61,53%) lo sitúan como modelo de estudio para tareas de conocimiento y sentido común con recursos mínimos.
- Prototipos educativos y de docencia: al caber en GPUs de consumo y requerir configuración mínima, sirve para explicar modelos de lenguaje y arquitecturas recurrentes en entornos docentes.
- Completado de texto en pipelines de investigación: para generar continuaciones y analizar desvíos, con la advertencia de no usarlo en producción sin verificación.

## Benchmarks y rendimiento
Resultados zero-shot del checkpoint SFTv5 frente al base, sobre 40.160 preguntas (media de nueve tareas con pesos iguales):

| Tarea | Métrica | Ítems | Base correcto (%) | SFTv5 correcto (%) |
|---|---:|---:|---:|---:|
| ARC-Easy | Precisión normalizada | 2.376 | 50,17 | 51,64 |
| ARC-Challenge | Precisión normalizada | 1.172 | 29,18 | 29,86 |
| WinoGrande | Precisión | 1.267 | 50,75 | 50,75 |
| LAMBADA OpenAI | Última palabra exacta | 5.153 | 38,13 | 36,70 |
| PIQA | Precisión normalizada | 1.838 | 66,00 | 66,43 |
| HellaSwag | Precisión normalizada | 10.042 | 39,29 | 39,42 |
| SciQ | Precisión con soporte | 1.000 | 84,40 | 85,00 |
| BoolQ | Precisión sí/no | 3.270 | 61,83 | 61,53 |
| MMLU-cloze | Precisión agrupada, 57 materias | 14.042 | 27,30 | 27,39 |
| **Media nueve tareas** | Pesos iguales | **40.160** | **49,67** | **49,86** |

Comparativa con modelos pequeños (checkpoints base, prompts zero-shot; cifras de configuraciones distintas):

| Modelo | Params | Exposición reportada | HellaSwag | PIQA | ARC-Easy | ARC-Challenge |
|---|---:|---:|---:|---:|---:|---:|
| Alloy-161M-Base-Preview | 160,7M | 11,85B objetivos | 39,29 | 66,00 | 50,17 | 29,18 |
| SupraLabs Supra2-100M-Base | 100,7M | 30B | 35,98 | 65,40 | 47,81 | 24,83 |
| Meta (dato no disponible en la información) | — | — | — | — | — | — |

No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K y similares) en la información disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita; con 160,65M parámetros en FP32 los pesos ocupan aproximadamente 0,64 GB (el repositorio pesa 0,6 GB), por lo que cabe holgadamente en GPUs de consumo.
- GPUs de referencia usadas por el autor: RTX 4090 (inferencia probada en FP32) y RTX 3090; el entrenamiento usó dos RTX PRO 6000 alquiladas.
- Cabe en GPU de consumo: sí, el autor prueba la inferencia en una NVIDIA GeForce RTX 4090; con un tamaño de 0,6 GB es compatible con GPUs de menor VRAM.
- Opciones de despliegue: Transformers 4.57.6 con PyTorch ≥ 2.6, safetensors y `trust_remote_code=True` (código PyTorch personalizado); el autor no reporta soporte de llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponibles; el autor advierte que los prompts largos pueden ser lentos en la implementación portable.

## Comparativa con modelos similares

| Modelo | Params | Contexto | Exposición | Resultados destacados | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|---|
| Alloy-161M-Preview | 160,7M | 8.192 | 11,9B objetivos | Media 9 tareas 49,86% | Apache 2.0 | Hugging Face |
| SupraLabs Supra2-100M-Base | 100,7M | No disponible | 30B | HellaSwag 35,98 / PIQA 65,40 | No disponible | Hugging Face |
| Meta (modelo de referencia de la tabla del autor) | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- Es un checkpoint intermedio de investigación: el autor advierte que puede inventar hechos, perder de vista detalles anteriores y dar respuestas inconsistentes ante preguntas reformuladas.
- Riesgo de alucinación explícitamente reconocido; se recomienda verificar las salidas antes de confiar en ellas.
- Solo soporta inglés (en).
- La ventana de contexto está limitada a 8.192 tokens totales (prompt y respuesta).
- Requiere `trust_remote_code` por usar código PyTorch personalizado; el autor recomienda revisar `configuration_alloy.py` y `modeling_alloy.py` antes de habilitarlo y fijar la revisión (`revision=`) en cargas remotas.
- La licencia Apache 2.0 permite uso comercial, pero la condición de checkpoint de investigación y el aviso de fiabilidad desaconsejan producción sin validación.
- No se reportan datos de sesgos, cuantizaciones validadas ni rendimiento en otros idiomas.
- Los resultados comparativos provienen de configuraciones de evaluación distintas, por lo que no son estrictamente equiparables.

## Enlaces
- Hugging Face: https://huggingface.co/Lantern-Field/Alloy-161M-Preview
- Modelo base: https://huggingface.co/Lantern-Field/Alloy-161M-Base-Preview
- Repositorio de entrenamiento: https://github.com/Lanerra/alloy
- Evaluaciones del modelo: ./EVALUATIONS.md (en el repositorio del modelo; no se proporciona URL absoluta)
- Modelo comparable citado: https://huggingface.co/SupraLabs/Supra2-100M-Base
- Referencia arXiv indicada en tags: arxiv:2205.01068 (no se proporciona enlace completo ni título)
