# lutfuaslan/LBA-Bilge-9B-Chat

## Resumen

LBA-Bilge-9B-Chat es un ajuste fino conversacional en turco derivado de Bilge-9B-base, un modelo base desarrollado por TÜBİTAK BİLGEM. El autor, lutfuaslan, lo publica como un modelo independiente no revisado ni respaldado por TÜBİTAK BİLGEM, con el objetivo de cubrir la ausencia de una versión oficial de chat para Bilge-9B. El modelo tiene 9.031.693.312 parámetros y se distribuye en formato BF16 para Transformers y en cinco cuantizaciones GGUF para llama.cpp.

La relevancia del modelo radica en que ofrece una alternativa conversacional en turco sobre una base entrenada específicamente para ese idioma, con atención a detalles lingüísticos como el uso correcto del apóstrofo en sufijos turcos y la identidad propia del modelo. La versión actual es la v2, con la v3 en fase de medición, y el autor publica benchmarks comparativos frente al modelo base y frente a la v1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Bilge-9B-base; detalles internos no disponibles) |
| Parametros totales | 9.031.693.312 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (el ejemplo de despliegue usa `-c 8192`) |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M, Q4_K_S, IQ4_XS |
| Idiomas soportados | turco (tr) |
| Licencia | bilge-community-1.0 (license: other) |
| Formato de pesos | safetensors (BF16) y GGUF |

## Arquitectura y entrenamiento

El modelo es un ajuste fino (finetune) de Bilge-9B-base, un modelo base de 9.031.693.312 parámetros desarrollado por TÜBİTAK BİLGEM. La model card no detalla la arquitectura interna del transformer ni el número de tokens de entrenamiento, la composición del dataset o si se emplearon técnicas de RLHF o DPO. Se indica que el formato de prompt es ChatML, con la plantilla almacenada en el propio modelo.

El autor señala que la v2 corrige problemas de la v1, como la tendencia a responder "I am DeepSeek" ante preguntas de identidad y la longitud excesiva de las respuestas. La v3, en medición, incorpora el formato de prompt estándar de BİLGEM, una prueba de chat evaluada en 13 categorías y una prueba de contexto largo. No se dispone de más detalles sobre la innovación técnica o el proceso de entrenamiento.

## Capacidades

- Generación de texto conversacional en turco.
- Razonamiento y resolución de problemas matemáticos (evaluado con GSM8K-TR en modo 5-shot).
- Comprensión lectora y respuesta a preguntas de opción múltiple (ARC-TR, HellaSwag-TR, PIQA-TR, TurkishMMLU).
- Identidad propia: responde con su nombre y origen, sin reclamar ser ChatGPT, DeepSeek ni un modelo oficial de TÜBİTAK.
- Corrección lingüística en turco: uso adecuado del apóstrofo en sufijos de nombres propios (99,4% en Q8_0 sobre 200 prompts).
- No soporta tool calling ni function calling (según la sección de problemas conocidos de la model card, que queda truncada).
- Capacidades de agente y razonamiento multi-paso: no disponibles.
- Capacidades multilingües: solo turco.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Atención al cliente en turco: el modelo puede gestionar conversaciones multi-turno con respuestas concisas (media de 343 caracteres en v2) y finaliza el 100% de sus respuestas, lo que lo hace adecuado para chatbots de soporte en turco.
- Asistente conversacional en turco para entornos con recursos limitados: con la cuantización Q4_K_M (5,53 GB) puede ejecutarse en GPU de 8 GB, permitiendo desplegar un chat en turco en hardware de consumo.
- Generación de respuestas matemáticas en turco: con GSM8K-TR del 61,3% (5-shot), es útil para tutores o asistentes educativos que resuelvan problemas aritméticos paso a paso, siempre que se configure explícitamente el repetition penalty.
- Procesamiento de documentos con rechazo de preguntas sin respuesta: el modelo declina en el 68,0% de los casos cuando la respuesta no está en el documento, lo que reduce alucinaciones en sistemas de consulta documental, aunque su capacidad de citar pasajes es muy baja (1,5%).
- Evaluación de modelos base en turco: sirve como referencia conversacional para comparar con Bilge-9B-base en tareas de chat, identidad y corrección ortográfica.
- Despliegue local con llama.cpp: los scripts del repositorio y el servidor `llama-server` con endpoint compatible con OpenAI permiten integrarlo en aplicaciones internas sin depender de la nube.

## Benchmarks y rendimiento

Resultados publicados en la model card (GGUF Q8_0, mismo harness de llama.cpp y misma máquina; opción múltiple puntuada sobre texto bruto; GSM8K-TR en 5-shot):

| Test | Bilge-9B-base | LBA v2 | LBA v3 |
|---|---:|---:|---:|
| ARC-TR (1.172) | 46,1 | 48,0 | en progreso |
| HellaSwag-TR (1.554) | 73,0 | 64,3 | en progreso |
| PIQA-TR (1.838) | 74,3 | 73,4 | en progreso |
| TurkishMMLU (900) | 40,9 | 39,0 | en progreso |
| GSM8K-TR (1.319) | 59,7% | 61,3% | en progreso |
| Documentos: encuentra la respuesta | 48,0% | 33,5% | en progreso |
| Documentos: cita el pasaje | 39,2% | 1,5% | en progreso |
| Documentos: declina si falta la respuesta | 15,0% | 68,0% | en progreso |

Comportamiento conversacional (30 prompts escritos a mano, preguntas de identidad y 200 prompts con apóstrofo; Transformers, 4-bit, una semilla):

| Métrica | Bilge-9B-base | LBA v1 | LBA v2 |
|---|---:|---:|---:|
| Finaliza su respuesta | 7 de 30 | 30 de 30 | 30 de 30 |
| Longitud media de respuesta | 3.249 caracteres | 488 | 343 |
| Da su propio nombre | 0 de 5 | 0 de 5 | 9 de 10 |
| Apóstrofo de sufijo correcto | 97,5% | 98,3% | 100% |

Pérdida por cuantización (KLD frente a BF16) y velocidad:

| Archivo | Tamaño (GB) | KLD vs BF16 | Velocidad (tok/s) |
|---|---:|---:|---:|
| BF16 | 18,07 | 0 | no disponible |
| Q8_0 | 9,60 | 0,0015 | 58 |
| Q4_K_M | 5,53 | 0,0156 | 90 |
| Q4_K_S | 5,27 | 0,0172 | 93 |
| IQ4_XS | 5,00 | 0,0184 | 102 |

Nota: no existe archivo F16; según el autor, la conversión F16 es lossy (KLD 0,097, peor que un archivo de 3 bits), por lo que BF16 es la referencia.

## Requisitos de hardware

- VRAM estimada: BF16 requiere 24 GB o más (18,07 GB de pesos); Q8_0 requiere 12–16 GB (9,60 GB); Q4_K_M y Q4_K_S caben en 8 GB (5,53 y 5,27 GB); IQ4_XS cabe en 6 GB (5,00 GB).
- GPU recomendadas: el autor probó en un portátil con RTX 4090 de 16 GB. No se especifican otras GPU.
- Cabe en GPU de consumo: sí, desde 6 GB con IQ4_XS hasta 24 GB con BF16.
- Opciones de despliegue: llama.cpp (build b13267 o superior), `llama-server` con endpoint `/v1/chat/completions` compatible con OpenAI, Transformers 5 y text-generation-inference (según los tags del Hub).
- Latencia y throughput: 58 tok/s con Q8_0, 90 tok/s con Q4_K_M, 93 tok/s con Q4_K_S y 102 tok/s con IQ4_XS (medidos en el equipo del autor).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---:|---|---|---|---|
| LBA-Bilge-9B-Chat v2 | 9.031.693.312 | no disponible | bilge-community-1.0 | Hugging Face (BF16 + GGUF) | Chat en turco; GSM8K-TR 61,3%; documentos débiles |
| Bilge-9B-base | 9.031.693.312 | no disponible | bilge-community-1.0 | Hugging Face | Base sin chat; mejor en HellaSwag-TR, TurkishMMLU y documentos; no finaliza respuestas |
| LBA-Bilge-9B-Chat v1 | no disponible | no disponible | bilge-community-1.0 | no publicada como GGUF | Primera versión de chat; identidad incorrecta y respuestas más largas |
| LBA-Bilge-9B-Chat v3 | no disponible | no disponible | bilge-community-1.0 | en medición | Añade formato de prompt BİLGEM, prueba de chat en 13 categorías y contexto largo |

No se dispone de comparativas con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Respuesta a partir de documentos débil: a menudo declara que falta la respuesta cuando está presente y rara vez cita el pasaje (1,5% en v2).
- Al explicar reglas gramaticales, a veces inventa una razón.
- La aritmética distribuida en varios turnos es débil.
- No soporta tool calling ni function calling (según la model card, que queda truncada en ese punto).
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: presente en tareas de documentos y explicaciones gramaticales; el modelo declina con más frecuencia que el base, pero su capacidad de citar es muy baja.
- Limitación de idioma: solo turco; no se garantiza rendimiento en otros idiomas.
- Restricciones de licencia: bilge-community-1.0 (license: other); deben revisarse los términos de uso comercial en el enlace de licencia antes de producción.
- El modelo es un trabajo independiente no revisado, probado ni respaldado por TÜBİTAK BİLGEM.
- En GSM8K-TR, el modelo base almacena un repetition penalty por defecto de 1,1 que penaliza los números repetidos; debe configurarse explícitamente (1,0) para obtener resultados comparables.
- No existe archivo F16; la conversión F16 es lossy y BF16 es la referencia.

## Enlaces

- Hugging Face: https://huggingface.co/lutfuaslan/LBA-Bilge-9B-Chat
- Repositorio GitHub (código, informe y ejemplos): https://github.com/lutfuuaslan/LBA-Bilge-9B-Chat
- Licencia Bilge: https://bilge.gov.tr/license
- README en turco: https://huggingface.co/lutfuaslan/LBA-Bilge-9B-Chat/blob/main/README_tr.md
- Changelog: https://github.com/lutfuuaslan/LBA-Bilge-9B-Chat/blob/main/CHANGELOG.md
- Documentación de uso: https://github.com/lutfuuaslan/LBA-Bilge-9B-Chat/blob/main/docs/usage.md
- Scripts de ejecución: https://github.com/lutfuuaslan/LBA-Bilge-9B-Chat/tree/main/run
- Resultados de cuantización: https://github.com/lutfuuaslan/LBA-Bilge-9B-Chat/blob/main/results/quantization.csv
- Comprobaciones en turco: https://github.com/lutfuuaslan/LBA-Bilge-9B-Chat/blob/main/results/turkish-checks.csv
- Ejemplos de respuestas: https://github.com/lutfuuaslan/LBA-Bilge-9B-Chat/blob/main/examples/answers.md
- Resultados RAG: https://github.com/lutfuuaslan/LBA-Bilge-9B-Chat/blob/main/results/rag.csv
