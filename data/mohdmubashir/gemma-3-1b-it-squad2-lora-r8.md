# MOHDMUBASHIR/gemma-3-1b-it-squad2-lora-r8

## Resumen

Este repositorio contiene un adaptador LoRA de rango 8 entrenado sobre el modelo base google/gemma-3-1b-it para una tarea muy concreta: question answering extractivo con capacidad de abstención sobre pasajes de contexto. Dado un texto y una pregunta, el adaptador devuelve el span más corto copiado literalmente del pasaje, o la cadena "NOT IN CONTEXT" si la respuesta no aparece en el contexto. Lo desarrolla Mohammed Mubashir Uddin Faraz en el marco del curso WPI CS 554 (NLP) en otoño de 2026.

El interés del adaptador no reside en su escala, sino en el comportamiento que induce: parte de un modelo de 1.000 millones de parámetros y consigue mejorar la abstención en preguntas sin respuesta del 24 % al 74 % sobre SQuAD v2.0, manteniendo un Exact Match del 74 % en preguntas respondibles. Es un ejemplo didáctico y reproducible de fine-tuning con PEFT sobre hardware de consumo (una única T4 de 16 GB durante menos de 10 minutos).

El adaptador pesa unos 25 MB y requiere acceso al modelo base, que está tras un gate en Hugging Face. No es un sistema de QA listo para producción: el propio autor lo presenta como una muestra de portafolio y advierte de su sensibilidad al prompt y de su tendencia al rechazo excesivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (Gemma 3 1B) |
| Parametros totales | 6.522.880 parámetros entrenables en el adaptador (0,65 % del modelo base de 1,0 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (modelo base Gemma 3 1B; los datos de entrenamiento se truncaron a 512 tokens) |
| Tipos de cuantizacion | no disponible (entrenado en bf16/fp16; evaluado en bf16, fp16 y fp32) |
| Idiomas soportados | inglés (en) |
| Licencia | gemma (Gemma Terms of Use y Gemma Prohibited Use Policy) |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA de rango 8, alpha 16 y dropout 0,05 sobre los módulos q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj del modelo Gemma 3 1B instruct. Se entrenó con PEFT 0.20.0 en precisión mixta fp16 sobre una NVIDIA T4 de 16 GB, con atención eager y un consumo pico de 9,76 GB durante 9,9 minutos. La pérdida se calculó únicamente sobre los tokens de respuesta y el token de fin de turno, enmascarando el prompt con -100. Se realizaron 3 épocas con learning rate 2e-4, batch de 2 y acumulación de gradientes de 16 (batch efectivo de 32); la pérdida de entrenamiento bajó de 2,915 a 0,203.

El conjunto de datos son 996 filas de entrenamiento de SQuAD v2.0 truncadas a 512 tokens: 700 respondibles con respuestas de 8 palabras o menos, 200 sin respuesta y 100 de "contexto incorrecto" (pregunta emparejada con un párrafo que no contiene su respuesta). Esta tercera categoría es la innovación técnica principal del trabajo: fuerza al modelo a aprender a abstenerse no solo ante preguntas sin respuesta, sino también ante contextos que no la contienen. No se aplicó RLHF ni DPO; el ajuste es supervisado puro sobre el formato de instrucción del curso.

## Capacidades

- Question answering extractivo: devuelve el span literal más corto del contexto que responde a la pregunta.
- Abstención explícita: responde "NOT IN CONTEXT" cuando el pasaje no contiene la respuesta, con una tasa del 74 % sobre el conjunto de evaluación de preguntas sin respuesta.
- Generación de texto instructiva heredada del modelo base Gemma 3 1B instruct.
- No soporta tool calling ni function calling de forma específica.
- No soporta razonamiento multi-paso ni modo de pensamiento.
- Capacidades multilingües: solo inglés; no evaluado en otros idiomas.
- No incorpora visión ni audio (el adaptador se limita al pipeline de texto).

## Casos de uso

- Extracción de respuestas en pipelines de lectura comprensiva: dado un documento recuperado por un sistema RAG, el adaptador localiza el span exacto que responde a la consulta, útil para tareas de extracción de campos en documentos estructurados.
- Filtro de abstención en sistemas RAG: al devolver "NOT IN CONTEXT" cuando el pasaje recuperado no contiene la respuesta, puede actuar como verificador de que el contexto recuperado es suficiente antes de invocar un modelo mayor.
- Evaluación didáctica de PEFT: sirve como referencia reproducible para comparar el efecto de LoRA sobre la abstención en SQuAD v2.0 con un presupuesto de una T4 y menos de 10 minutos de entrenamiento.
- Extracción de respuestas en corpus tipo Wikipedia: adecuado para pasajes enciclopédicos en inglés, el dominio exacto de SQuAD v2.0.
- Prototipado de asistentes documentales: para demos donde se necesita citar el fragmento exacto de un texto en lugar de parafrasear, con la ventaja de que el span es verificable.
- Benchmark interno de calibración de abstención: útil para medir la tasa de rechazo de un modelo pequeño antes de escalar a modelos mayores en una arquitectura de cascada.

## Benchmarks y rendimiento

Resultados sobre 100 filas de validación de SQuAD v2.0 (50 respondibles, 50 sin respuesta), decodificación greedy:

| Sistema | Exact Match (50 resp.) | F1 (50 resp.) | Abstención % (50 sin resp.) |
|---|---:|---:|---:|
| Gemma 3 1B-it base (T4, bf16) | 64,0 | 79,4 | 24,0 |
| Adaptador (T4, bf16) | 74,0 | 80,1 | 74,0 |
| Gemma 3 1B-it base (CPU, fp32) | 62,0 | 79,1 | 24,0 |
| Adaptador (CPU, fp32) | 74,0 | 81,1 | 72,0 |
| Adaptador (prompt parafraseado) | 70,0 | 79,4 | 68,0 |

La ejecución en T4 se repitió tres veces con métricas idénticas. Las diferencias entre CPU y GPU se atribuyen a la aritmética fp32 frente a bf16 en la decodificación greedy.

## Requisitos de hardware

- VRAM estimada: el adaptador en sí ocupa unos 25 MB; el modelo base de 1 B en bf16 requiere aproximadamente 2 GB, y en fp16 otros 2 GB. El pico de entrenamiento registrado fue de 9,76 GB en una T4.
- GPU recomendadas: NVIDIA T4 (16 GB) es suficiente tanto para entrenamiento como para inferencia; también cabe en RTX 3060, RTX 4060, RTX 4090 y cualquier GPU con 4 GB o más para inferencia.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 4 GB de VRAM para inferencia en bf16/fp16.
- Opciones de despliegue: transformers con PEFT (el método documentado), y previsiblemente vLLM, TGI o llama.cpp si se fusiona el adaptador con el modelo base y se convierte a GGUF (no documentado por el autor).
- Latencia y throughput: no disponibles; no se publican mediciones de latencia por token.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | QA extractivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Gemma 3 1B + LoRA) | 1,0 B base + 6,5 M adaptador | no disponible | EM 74,0 / F1 81,1 / abst. 72-74 % en SQuAD v2.0 | gemma | Hugging Face (adaptador) |
| Gemma 3 1B-it base | 1,0 B | no disponible | EM 62-64 / F1 79 / abst. 24 % | gemma | Hugging Face (gated) |
| Modelos encoder-only tipo BERT/RoBERTa fine-tuned en SQuAD v2.0 | 110 M - 355 M | 512 tokens | EM y F1 superiores en SQuAD v2.0 (referencia estándar de la tarea) | Apache 2.0 / MIT | Hugging Face |

La comparación con encoder-only no se ha medido en este repositorio; se indica como referencia de categoría. No se dispone de comparativas publicadas por el autor frente a otros adaptadores LoRA para SQuAD v2.0.

## Limitaciones y advertencias

- No es un sistema de QA para producción; el autor lo describe explícitamente como ejemplo didáctico y de portafolio.
- Sensibilidad al prompt: el mismo conjunto de 100 filas da EM 74,0 con el prompt de entrenamiento y EM 70,0 con una paráfrasis, con la abstención cayendo del 72 % al 68 %.
- Rechazo excesivo: rechazó 3 preguntas respondibles que el modelo base sí contestaba; con pasajes recuperados puede abstenerse aunque el pasaje no gold contenga la respuesta.
- Sesgo hacia spans cortos: puede truncar respuestas, por ejemplo devolviendo "designs" en lugar de "designs into reality".
- Evaluación muy pequeña: 100 filas, donde cada fila vale 2 puntos de Exact Match; los intervalos de confianza son amplios.
- Solo inglés y solo pasajes de estilo Wikipedia; no evaluado en otros dominios ni idiomas.
- No añade conocimiento factual: sin pasaje, mayoritariamente rechaza o adivina.
- Licencia Gemma: el adaptador es una obra derivada sujeta a los Gemma Terms of Use y a la Gemma Prohibited Use Policy; el uso comercial está condicionado por dichos términos.
- El modelo base está tras un gate en Hugging Face y requiere aceptar la licencia para descargarlo.

## Enlaces

- [Hugging Face: MOHDMUBASHIR/gemma-3-1b-it-squad2-lora-r8](https://huggingface.co/MOHDMUBASHIR/gemma-3-1b-it-squad2-lora-r8)
- [Modelo base: google/gemma-3-1b-it](https://huggingface.co/google/gemma-3-1b-it)
- [Repositorio del proyecto en GitHub](https://github.com/machackgo/llm-fine-tuning-lora-qlora)
- [Dataset: rajpurkar/squad_v2](https://huggingface.co/datasets/rajpurkar/squad_v2)
- [Gemma Terms of Use](https://ai.google.dev/gemma/terms)
- [Gemma Prohibited Use Policy](https://ai.google.dev/gemma/prohibited_use_policy)
