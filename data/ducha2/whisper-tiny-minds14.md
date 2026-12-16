# ducha2/whisper-tiny-minds14

## Resumen

`ducha2/whisper-tiny-minds14` es un ajuste fino de Whisper Tiny, el modelo de reconocimiento automatico del habla (ASR) de OpenAI, especializado en el dominio de consultas bancarias en ingles estadounidense. Lo publica el usuario ducha2 como entrega de la unidad 5 del curso de audio de Hugging Face, y se ha entrenado sobre el split `en-US` del conjunto de datos PolyAI/minds14.

El modelo parte de los 37,76 millones de parametros de Whisper Tiny y aplica un ajuste con el codificador congelado y solo el decodificador entrenable, durante 5 epocas con una tasa de aprendizaje de 7e-6 sobre 478 clips de audio. Es relevante como ejemplo reproducible de ajuste fino de bajo coste para dominios concretos, no como un modelo de proposito general: su WER de 0,3464 en evaluacion retenida es alto comparado con Whisper Tiny sin ajustar en benchmarks generales, lo que sugiere un sobreajuste al dominio o un conjunto de evaluacion muy reducido (85 clips).

Se distribuye en formato safetensors bajo licencia Apache 2.0, con un tamano de repositorio de 0,2 GB, lo que permite desplegarlo en cualquier GPU consumer e incluso en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) |
| Parametros totales | 37.760.640 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (Whisper Tiny procesa ventanas de 30 segundos de audio) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre split en-US de minds14) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Whisper Tiny: un transformer encoder-decoder con 4 capas en cada bloque, 384 dimensiones de modelo y 6 cabezas de atencion, disenado para transcribir audio de hasta 30 segundos. En este ajuste se ha congelado el codificador y se ha entrenado unicamente el decodificador, una estrategia habitual cuando el presupuesto de computo es limitado y el dominio objetivo comparte caracteristicas acusticas con el corpus original.

El entrenamiento se realizo sobre el split `en-US` de PolyAI/minds14, con 478 clips de audio, 5 epocas y una tasa de aprendizaje de 7e-6. La evaluacion se hizo sobre 85 clips retenidos, aplicando normalizacion de minusculas y eliminacion de puntuacion tanto en referencias como en hipotesis. No se documentan tecnicas de RLHF, DPO ni decodificacion especulativa.

## Capacidades

- Transcripcion de voz a texto en ingles estadounidense para el dominio de consultas bancarias (minds14).
- Generacion de transcripciones con normalizacion de puntuacion y mayusculas en la evaluacion.
- Inferencia sobre audio de hasta 30 segundos por ventana, segun la arquitectura base de Whisper.
- No se documenta soporte de tool calling, function calling ni agentes.
- No se documenta soporte multilingue especifico; el ajuste se limita al split en-US.
- No se documentan capacidades de vision, audio generativo ni modo de razonamiento explicito.

## Casos de uso

- Transcripcion de llamadas de atencion al cliente bancaria: el modelo puede convertir grabaciones de consultas sobre saldos, transferencias o tarjetas en texto para su posterior analisis, aprovechando que el ajuste se ha hecho sobre el dominio minds14.
- Prototipado academico de ASR: sirve como ejemplo reproducible de ajuste fino con codificador congelado para estudiantes del curso de audio de Hugging Face.
- Clasificacion de intenciones en call centers: las transcripciones alimentan un clasificador posterior de intenciones (por ejemplo, "pago de factura", "bloqueo de tarjeta") en un pipeline de atencion automatizada.
- Generacion de subtitulos para demos internas: util en entornos de baja latencia y sin requisitos de precision alta, dado su tamano reducido de 0,2 GB.
- Evaluacion comparativa de estrategias de fine-tuning: permite medir el efecto de congelar el codificador frente a ajustar el modelo completo en un corpus pequeno.
- Despliegue en dispositivos con recursos limitados: al caber en CPU y en GPUs consumer, puede ejecutarse en entornos edge para transcripcion offline de audios cortos.

## Benchmarks y rendimiento

| Modelo | Tarea | Dataset | Metrica | Valor |
|---|---|---|---|---|
| whisper-tiny-minds14 | Automatic Speech Recognition | PolyAI/minds14 (en-US) | WER | 0,3464 |

El valor declarado por el autor no esta verificado (`verified: false`) y corresponde a 85 clips retenidos con normalizacion de minusculas y eliminacion de puntuacion. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 150 MB para los pesos (37,76 M de parametros), mas overhead de activaciones y buffers de audio; en la practica cabe en cualquier GPU con 1 GB o mas.
- En cuantizacion de 8 bits o 4 bits el consumo baja por debajo de 100 MB, aunque no se documentan formatos de cuantizacion especificos para este checkpoint.
- GPU recomendadas: cualquier GPU consumer (GTX 1050, RTX 3060, RTX 4090) es suficiente; tambien funciona en CPU.
- Opciones de despliegue: transformers (pipeline `automatic-speech-recognition`), llama.cpp no aplica (es un modelo de audio), y servidores de inferencia como TGI o vLLM no estan documentados para este checkpoint.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER en minds14 (en-US) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-tiny-minds14 | 37,76 M | 30 s de audio por ventana | 0,3464 | apache-2.0 | Hugging Face |
| openai/whisper-tiny | 37,76 M | 30 s de audio por ventana | no disponible en la informacion | apache-2.0 | Hugging Face |
| openai/whisper-base | 74,4 M | 30 s de audio por ventana | no disponible en la informacion | apache-2.0 | Hugging Face |

No se dispone de resultados comparativos publicados para los modelos base en el mismo split; la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- WER de 0,3464 sobre 85 clips retenidos, un valor alto que indica precision limitada y posible sobreajuste al dominio minds14.
- El conjunto de entrenamiento es muy pequeno (478 clips), lo que reduce la generalizacion a otros dominios o acentos.
- Entrenado solo sobre el split `en-US`; no se garantiza un rendimiento aceptable en otros idiomas o variantes del ingles.
- El codificador esta congelado, por lo que las representaciones acusticas no se han adaptado al dominio.
- Riesgo de alucinacion en pasajes de audio con ruido o silencios, comportamiento conocido en modelos Whisper.
- Licencia Apache 2.0 permite uso comercial, pero el modelo se publica como entrega academica sin garantias de calidad para produccion.
- No se documentan sesgos especificos, pero al derivar de Whisper Tiny hereda los sesgos del corpus de entrenamiento original de OpenAI.

## Enlaces

- Hugging Face: https://huggingface.co/ducha2/whisper-tiny-minds14
- Dataset PolyAI/minds14: https://huggingface.co/datasets/PolyAI/minds14
- Modelo base Whisper Tiny: https://huggingface.co/openai/whisper-tiny
- Curso de audio de Hugging Face: https://huggingface.co/learn/audio-course
