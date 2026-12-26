# iclropen/evidence-audit-timer1-7b-pc-a01-s0

## Resumen

El modelo `iclropen/evidence-audit-timer1-7b-pc-a01-s0` es un adaptador LoRA publicado por el equipo anónimo ICLRROPEN sobre el modelo base `Boshenxx/Time-R1-7B`, un modelo multimodal de 7.000 millones de parámetros orientado a la localización temporal de eventos en vídeo. El adaptador se entrena con un objetivo denominado "placebo-controlled" que penaliza que el modelo acierte la respuesta sin depender realmente de la evidencia visual del vídeo. Es decir, busca que la respuesta correcta se base en lo que aparece en el vídeo y no en atajos estadísticos o sesgos del conjunto de datos.

El trabajo forma parte del artículo *Accuracy Is Not Evidence: Measuring and Training Evidence Dependence in Video Temporal Grounding*, aceptado en ICLR 2027, cuyo objetivo es medir y mejorar la dependencia de la evidencia visual en tareas de video temporal grounding. El adaptador concreto corresponde a la configuración con α = 0,1 y semilla 0, y aparece en las tablas 6, 7, 10, 13, 14 y 18, además de las figuras 1 y 4 del artículo.

Su relevancia radica en que aborda un problema poco estudiado: modelos que obtienen métricas altas en Charades-STA pero que no están mirando realmente el vídeo. El adaptador se ha entrenado con 2.400 pares del split de entrenamiento de Charades-STA y requiere la librería PEFT junto con transformers 5.x para cargarse correctamente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre un transformer multimodal (base: Time-R1-7B, una variante basada en Qwen2.5-VL) |
| Parámetros totales | No disponible (repo de 0,2 GB; el adaptador LoRA tiene r=16, alpha=32) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (los pesos del adaptador se guardan en safetensors) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Boshenxx/Time-R1-7B`, un modelo base de tipo Qwen2.5-VL de 7B, mediante LoRA con rango 16, alpha 32, dropout 0,05 y aplicación en las proyecciones q/k/v/o y gate/up/down. Se entrena con un objetivo "placebo-controlled" que combina dos términos: la probabilidad de la respuesta anotada (ponderada por α = 0,1) y dos márgenes por operador de edición. En concreto, la respuesta anotada debe ser más probable en el vídeo limpio, y en un vídeo con una edición placebo fuera del evento, que en un vídeo con el evento editado. Un término hinge limita la caída de probabilidad bajo la edición placebo a `1,25 × drop de referencia + 0,10`.

Los pesos de los operadores se calculan con Group-DRO. Se usan cinco operadores de edición —swap, mask, blur, tshift y shuffle— aplicando dos por ejemplo. El entrenamiento se realiza sobre 2.400 pares del split de entrenamiento de Charades-STA, con 300 pasos del optimizador, acumulación de gradiente de 8, learning rate 5e-6 y semilla 0. La entrada de vídeo se muestrea a 2 fps y con un máximo de 768 fotogramas. El prompt template utilizado es `timer1_default`.

## Capacidades

- Localización temporal de eventos en vídeo (video temporal grounding) sobre el conjunto Charades-STA.
- Razonamiento multimodal con entrada de vídeo a 2 fps y hasta 768 fotogramas.
- Dependencia de evidencia visual mejorada mediante el objetivo placebo-controlled (penaliza el uso de atajos sesgados).
- Generación de texto multimodal propia del modelo base Time-R1-7B / Qwen2.5-VL (no evaluada de forma específica en este adaptador).
- Soporte de tool calling, agentes y multimodalidad extendida: no disponible en la información proporcionada para este adaptador.
- Capacidades multilingües: no disponible.

## Casos de uso

- Evaluación de "evidence dependence" en modelos de localización temporal: el adaptador sirve como referencia experimental para medir si un modelo responde por evidencia visual real o por atajos, aplicando ediciones controladas sobre el vídeo de prueba.
- Investigación sobre robustez a perturbaciones: comparar la respuesta del adaptador frente a swap, mask, blur, tshift y shuffle permite cuantificar la degradación ante ediciones fuera y dentro del evento.
- Reproducibilidad de resultados de ICLR 2027: el checkpoint se usa para reproducir las tablas 6, 7, 10, 13, 14 y 18 del artículo sobre Charades-STA.
- Análisis de sesgo de conjunto de datos en grounding: el objetivo placebo-controlled ayuda a detectar modelos que aciertan por estadísticas del split en lugar de por el contenido del vídeo.
- Como base para adaptar el esquema de entrenamiento a otros dominios de grounding temporal (por ejemplo auditoría de respuestas de un modelo de vídeo antes de desplegarlo en producción).
- Estudio de metodologías de datos sintéticos de auditoría: los operadores de edición y el término hinge se pueden reutilizar para construir conjuntos de auditoría sobre otros modelos de vídeo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El artículo menciona que este adaptador aparece en las tablas 6, 7, 10, 13, 14 y 18 y en las figuras 1 y 4, pero los números concretos no se han incluido en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia del modelo completo: no disponible en la información proporcionada; por el tamaño del base (7B) se sitúa habitualmente en el rango de una GPU de 16-24 GB en bf16, aunque no se confirma en la model card.
- GPU recomendadas: no disponibles en la información proporcionada.
- Encaje en GPU de consumo: no disponible en la información proporcionada.
- Opciones de despliegue: carga mediante transformers (>= 5.12) y peft (>= 0.19.1); se recomienda usar exactamente transformadores 5.x, ya que adaptadores guardados en transformers 4.51 y 5 usan nombres de módulo distintos y, si se carga la versión equivocada, el LoRA queda sin efecto sin lanzar error. El repositorio de código incluye `tools/check_lora_keys.py` para verificarlo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| iclropen/evidence-audit-timer1-7b-pc-a01-s0 | Adaptador LoRA sobre 7B | No disponible | Video temporal grounding con dependencia de evidencia | Apache 2.0 | Hugging Face (esta ficha) |
| Boshenxx/Time-R1-7B | 7B (base) | No disponible | Modelo base multimodal con capa de razonamiento temporal | No disponible | Hugging Face |
| Modelos de temporal grounding sobre Charades-STA (familia general) | No disponible | No disponible | Grounding temporal | Variable | No disponible |

No se han localizado en la información proporcionada resultados cuantitativos que permitan una comparación numérica con alternativas concretas.

## Limitaciones y advertencias

- El adaptador está entrenado exclusivamente sobre Charades-STA (2.400 pares del split de entrenamiento), por lo que su generalización fuera de ese dominio y de ese tipo de prompts no está validada.
- Requiere cargarse con transformers >= 5.12 y peft >= 0.19.1. Con transformers 4.51 o versiones antiguas, los pesos LoRA pueden quedar silenciosamente sin usar, sin lanzar error.
- La entrada de vídeo se limita a 2 fps y 768 fotogramas como máximo; vídeos más largos o con eventos muy breves pueden quedar fuera de la ventana efectiva.
- Riesgo de alucinación y sesgos: el propio artículo trata de medir la dependencia de evidencia, lo que sugiere que el modelo base tiende a acertar por atajos en algunos casos; el adaptador reduce ese comportamiento, pero no lo elimina.
- Idiomas soportados y capacidades multilingües: no disponibles.
- Licencia Apache 2.0 en el adaptador; no se especifica la licencia del modelo base en la información provided, por lo que conviene revisar la del base antes de uso comercial.
- El checkpoint se publica como copia anónima para la revisión de ICLR 2027, por lo que su estado es el de material de revisión y no necesariamente una versión final.
- Repo de tamaño reducido (0,2 GB), solo con los pesos del adaptador; el modelo base debe descargarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/iclropen/evidence-audit-timer1-7b-pc-a01-s0
- Modelo base: https://huggingface.co/Boshenxx/Time-R1-7B
- Paper (arXiv): https://arxiv.org/abs/2611.30320
- Código: https://github.com/jinzijie-bupt/Accuracy-Is-Not-Evidence
- Modelos y datos del proyecto: https://huggingface.co/jinzijie-bupt
- Página del proyecto: https://jinzijie-bupt.github.io/Accuracy-Is-Not-Evidence/
- Repositorio adicional de código/datos: https://huggingface.co/iclropen/evidence-audit-code
