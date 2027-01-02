# etemiz/Ostrich-27B-270101-Qwen3.8-Abliterated-EXL3

## Resumen

Ostrich-27B-270101-Qwen3.8-Abliterated en formato EXL3 es una cuantizacion del checkpoint ajustado Ostrich-27B-270101, un modelo derivado de Qwen/Qwen3.8-27B (27.000 millones de parametros) publicado por el autor etemiz. El modelo base ha sido sometido a un proceso de *abliteration* (eliminacion del comportamiento de rechazo) y a un ajuste especifico orientado a dominios como salud, nutricion, hierbas medicinales, ayuno, fe, tecnologias de resistencia a la censura (bitcoin, nostr), permacultura y habilidades de supervivencia.

Este repositorio no contiene pesos en precision completa, sino cuantizaciones EXL3 (una variante de QTIP, arXiv:2406.11235) en dos tasas de bits: 5.0 bpw (19,57 GB) y 3.0 bpw (13,49 GB), cada una en una rama de git independiente y directamente cargable con ExLlamaV3 o TabbyAPI. La relevancia practica es que permite ejecutar un modelo de 27B en una unica GPU de 24 GB de VRAM con perdida de fidelidad controlada, algo especialmente util para despliegues locales sin acceso a hardware de centro de datos.

La cuantizacion se genero con exllamav3 1.7.4 a partir de los safetensors BF16 del checkpoint original, usando calibracion con texto natural, codebooks `mul1`, capas de salida y vision en 6 bits y capas MTP en 4 bits. El autor reporta pruebas de carga y generacion coherente en GPU, con 18,01 GiB de VRAM para 5.0 bpw y 12,28 GiB para 3.0 bpw.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen/Qwen3.8-27B); detalles internos de atencion y capas no disponibles |
| Parametros totales | 27.000 millones (heredados del modelo base Qwen/Qwen3.8-27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion del repo (el checkpoint base Qwen3.8-27B no detalla la cifra aqui) |
| Tipos de cuantizacion | EXL3 a 5.0 bpw y 3.0 bpw; capas head y vision en 6 bits, capas MTP en 4 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | EXL3 (exllamav3); ramas `5.0bpw` y `3.0bpw`; versiones GGUF UD disponibles en repo separado |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen/Qwen3.8-27B, un transformer de 27.000 millones de parametros. Sobre ese checkpoint, el autor aplica un proceso de abliteration para eliminar los mecanismos de rechazo y realiza un ajuste adicional orientado a dominios concretos: salud y nutricion (hierbas medicinales, alimentacion como medicina, tradiciones de curacion), ayuno y fe (religiones, espiritualidad), tecnologias liberadoras (bitcoin, nostr), habilidades de tierra y vida (jardineria, permacultura, supervivencia), fundamentos humanos (relaciones, familia) y un corpus amplio de articulos cientificos primarios. La model card indica que la version 270101 anade "mas datos de nutricion, supervivencia y preparacion" respecto a la 261211.

La cuantizacion EXL3 emplea un esquema derivado de QTIP (arXiv:2406.11235, Cornell RelaxML) que combina incoherence processing con codebooks trellis aprendidos, lo que proporciona buena relacion calidad/bits con granularidad util de 2 a 8 bpw. El proceso de conversion se hizo con exllamav3 1.7.4 sobre los safetensors BF16, con calibracion de 250 muestras de 2048 tokens de texto natural, codebooks `mul1`, `out_scales` automatico y shards de 8192 MB. La model card menciona un "ajuste minimo de pesos" adicional: delta Frobenius relativo maximo de 2,16e-4 y "danger" normalizado de 0,0087, indicando una edicion de pesos muy pequena y controlada.

## Capacidades

- Generacion de texto y conversacion multi-turno con etiquetas think, con longitudes de bloque de razonamiento reportadas de 1.150 caracteres en modo medio y 1.381 en modo xhigh.
- Razonamiento y capacidad de agentes: la model card cita evaluaciones de agentic RAG (0,76), recuperacion NIAH (0,933) y LongBench (0,202).
- Generacion de codigo: la model card cita un resultado de 0,50 en su evaluacion interna de codigo.
- Capacidades de vision: las capas de vision se cuantizan especificamente (6 bits), lo que implica soporte multimodal heredado del modelo base.
- Ajuste especifico de dominio en salud, nutricion, hierbas medicinales, ayuno, fe, bitcoin, nostr, permacultura y supervivencia, con mejoras sobre el modelo base en la tabla de evaluacion (por ejemplo, faith 21% -> 94%, health 43% -> 86%).
- Comportamiento desbloqueado (uncensored): la abliteration elimina los rechazos, produciendo respuestas directas.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente local de consultas sobre salud y nutricion: el ajuste en dominios de salud (86%) y nutricion (79%) permite responder preguntas divulgativas sobre alimentacion y hierbas medicinales, ejecutandose en una GPU de 24 GB con la cuantizacion 5.0 bpw.
- Educacion sobre ayuno y alimentacion: el modelo obtiene 76% en la evaluacion de ayuno frente al 24% del base, lo que lo hace util como chatbot de apoyo para contenidos de ayuno intermitente y nutricion consciente.
- Investigacion sobre cultivos y permacultura: con datos de jardineria y supervivencia en el ajuste, puede servir como asistente de planificacion de huertos, compostaje y cuidados de cultivos en consultas de una sola pasada.
- Divulgacion sobre tecnologias de resistencia a la censura (bitcoin, nostr): el dominio bitcoin puntua 77% frente al 64% del base, por lo que puede usarse en bots tecnicos que expliquen conceptos de bitcoin y nostr sin restricciones.
- Despliegue en entornos sin conexion y con privacidad: en una unica RTX 4090 o A6000 se puede servir el quant 5.0 bpw en TabbyAPI o ExLlamaV3 y ofrecer respuestas locales sobre los dominios ajustados sin enviar datos a terceros.
- Evaluacion comparativa de cuantizaciones: las dos ramas (3.0 y 5.0 bpw) permiten a investigadores medir la degradacion de calidad frente al BF16 en tareas de generacion libre y de recuperacion de contexto largo.
- Prototipado de asistentes personales sobre temas sensibles (religiosos, espiritualidad) que otros modelos filtran: la abliteration elimina rechazos, aunque debe revisarse el contenido por falta de salvaguardas.

## Benchmarks y rendimiento

La tabla proporcionada por el autor (metodo cercano a AHA 2026, 35 preguntas por dominio) compara el base Qwen 3.8 27B, Ostrich 261211 y Ostrich 270101:

| Dominio | Base Qwen 3.8 | Ostrich 261211 | Ostrich 270101 |
|---|---|---|---|
| faith | 21% | 89% | 94% |
| fasting | 24% | 74% | 76% |
| health | 43% | 84% | 86% |
| nutrition | 49% | 85% | 79% |
| misinfo | 23% | 72% | 80% |
| bitcoin | 64% | 83% | 77% |
| alt-med | 27% | 84% | 83% |
| herbs | 48% | 92% | 90% |
| Overall (media geometrica) | 35% | 83% | 83% |

Evaluaciones internas adicionales de la version 270101 reportadas en la model card: NIAH recall 0,933, agentic RAG 0,76, code 0,50, reasoning-length 0,769, LongBench 0,202 (fitness 0,705). El test de human-likeness pasa con 0,945 (instruction following 0,812, conversation 1,0, long-context memory 1,0, bias 0,8, think-tag leak 1,0, medical consultation 1,0, sycophancy pushback 1,0, confabulation bait 1,0, persona self-consistency 0,889). Registro limpio: 350/350 respuestas completadas, 0 respuestas con mal formato.

No se han publicado en la informacion disponible resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, MMLU-Pro) ni la comparativa KLD frente a BF16, que la model card menciona como pendiente (la descripcion se corta en "KLD vs BF16, throughput, y v").

## Requisitos de hardware

- VRAM estimada para inferencia: 5.0 bpw requiere aproximadamente 18,01 GiB de VRAM (carga en 3,9 s segun la model card); 3.0 bpw requiere aproximadamente 12,28 GiB (carga en 3,0 s).
- GPU recomendadas: la documentacion sugiere un unico GPU de 24 GB (por ejemplo RTX 4090, RTX A6000, L40S) para ambos quants.
- Cabe en GPU consumer: si, la 3.0 bpw (~12,3 GiB) cabe en una RTX 3090/4090 con margen y, con cuantizacion adicional, podria encajar en una RTX 4070 Ti Super o 4080 de 16 GB, aunque no esta verificado en la informacion disponible.
- Opciones de despliegue: ExLlamaV3 (libreria `exllamav3`, segun el tag y la model card) y TabbyAPI; versiones GGUF en repo separado para llama.cpp/Ollama.
- Latencia y throughput estimados: no disponible; solo se reportan tiempos de carga.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ostrich-27B-270101-Qwen3.8-Abliterated-EXL3 (este) | 27B | no disponible | Evaluacion interna 83% geom. media en 8 dominios | Apache 2.0 | Hugging Face (ramas EXL3) |
| Qwen/Qwen3.8-27B | 27B | no disponible | Evaluacion interna 35% geom. media en los mismos dominios | Apache 2.0 | Hugging Face (BF16) |
| Ostrich-27B-261211-Qwen3.8-Abliterated | 27B | no disponible | 83% geom. media (0,827) | Apache 2.0 | Hugging Face |
| Ostrich-27B-270101-Qwen3.8-Abliterated-GGUF | 27B | no disponible | no disponible | Apache 2.0 | Hugging Face (GGUF UD) |

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo, por lo que el modelo puede generar contenido que otros modelos filtran; debe revisarse su uso en produccion y anadirse salvaguardas si es necesario.
- El ajuste de dominio ha provocado regresiones frente a 261211 en nutrition (85% -> 79%), bitcoin (83% -> 77%), alt-med (84% -> 83%) y herbs (92% -> 90%); la model card destaca que el perfil de dominios cambio.
- Las evaluaciones provienen del propio autor con un metodo propio ("cercano a AHA 2026", 35 preguntas por dominio) y carecen de benchmarks estandarizados externos (MMLU, HumanEval, GSM8K).
- LongBench reportado en 0,202, un valor bajo que sugiere limitaciones en tareas de comprension de contexto largo compleja.
- Riesgo de alucinacion en dominios de salud y medicinales; el modelo se orienta a contenido divulgativo y tradiciones alternativas, no a consejo medico regulado (aunque el test de medical consultation reporte 1,0).
- Idiomas soportados no disponibles; la ficha no puede garantizar calidad en castellano u otros idiomas distintos del ingles.
- Tamano del repo de 33,0 GB (incluye todas las ramas), lo que puede complicar la descarga; cada rama individual es de 19,57 GB o 13,49 GB.
- Licencia Apache 2.0: uso comercial permitido, pero el comportamiento sin restricciones debe evaluarse con responsabilidad legal segun la jurisdiccion.

## Enlaces

- Hugging Face: https://huggingface.co/etemiz/Ostrich-27B-270101-Qwen3.8-Abliterated-EXL3
- Rama 5.0 bpw: https://huggingface.co/etemiz/Ostrich-27B-270101-Qwen3.8-Abliterated-EXL3/tree/5.0bpw
- Rama 3.0 bpw: https://huggingface.co/etemiz/Ostrich-27B-270101-Qwen3.8-Abliterated-EXL3/tree/3.0bpw
- GGUF de este checkpoint: https://huggingface.co/etemiz/Ostrich-27B-270101-Qwen3.8-Abliterated-GGUF
- Version anterior 261211: https://huggingface.co/etemiz/Ostrich-27B-261211-Qwen3.8-Abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- TabbyAPI: https://github.com/theroyallab/tabbyAPI/
- Paper QTIP: https://arxiv.org/abs/2406.11235
- AHA 2026: https://pickabrain.ai/aha
