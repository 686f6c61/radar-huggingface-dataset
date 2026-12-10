# NAMAA-Space/Cohere-Speech-Tashkeel-3

## Resumen

Cohere-Speech-Tashkeel-3 es un modelo de reconocimiento automatico del habla (ASR) en arabe especializado en la anotacion de signos diacriticos (tashkeel), desarrollado por NAMAA-Space. Se construye mediante fine-tuning del modelo CohereLabs/cohere-transcribe-2.0 y resuelve un problema concreto: anadir vocalizacion completa al texto arabe sin degradar la transcripcion base. La innovacion principal es el modo "Letter-Locked Tashkeel" (LLT), que desacopla la decision de las letras de la de los diacriticos, forzando al decodificador a preservar exactamente las letras producidas por el modelo base.

El modelo cuenta con aproximadamente 2.147 millones de parametros (2,1 mil millones) y se distribuye en formato safetensors bajo licencia Apache 2.0. Esta orientado exclusivamente al arabe y sucede a Cohere-Speech-Tashkeel-2B. Es relevante porque aborda un fallo documentado del fine-tuning directo para diacritizacion: en su evaluacion sobre podcasts saudies, el fine-tuning directo elevo el WER del texto sin diacriticos del 17,54% al 45,79%, mientras que el enfoque LLT preserva la transcripcion base por construccion.

La propuesta practica es doble: un modo `direct` para arabe formal y de lectura, y un modo `locked` (LLT) para dialectos, conversaciones y podcasts donde prima conservar la transcripcion original. El modelo procesa grabaciones largas en fragmentos de 35 segundos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ASR (cohere_asr_v2), fine-tuning de CohereLabs/cohere-transcribe-2.0 |
| Parametros totales | 2.147.268.983 (~2,1 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como contexto de texto; procesa audio en fragmentos de 35 segundos |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Arabe (ar) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura `cohere_asr_v2` del modelo Cohere Transcribe 2.0, sobre el que se aplica un fine-tuning supervisado para la tarea de diacritizacion. La innovacion tecnica central es la decodificacion restringida del modo LLT: en cada paso de decodificacion, el modelo solo puede emitir tokens que continuen la transcripcion base sin alterar su texto sin diacriticos, o bien anadir marcas diacriticas permitidas. De este modo, si se eliminan los diacriticos del resultado, se recupera exactamente la transcripcion del modelo base.

El pipeline combina dos modelos: Cohere Transcribe 2 genera la transcripcion base y Tashkeel-3 anade los diacriticos escuchando el mismo audio. Para grabaciones largas se procesa en fragmentos de 35 segundos, cada uno bloqueado a su transcripcion base correspondiente; si la decodificacion restringida no puede completarse, el sistema recurre a la transcripcion base sin diacriticos. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Reconocimiento automatico del habla en arabe con salida de texto y diacritizacion completa.
- Modo `direct`: genera letras y diacriticos conjuntamente; recomendado para arabe formal y de lectura.
- Modo `locked` (Letter-Locked Tashkeel): preserva las letras de la transcripcion base y anade diacriticos bajo restriccion de decodificacion.
- Procesamiento de audio largo en fragmentos de 35 segundos con bloqueo por fragmento.
- Mecanismo de fallback a transcripcion sin diacriticos si la decodificacion restringida falla.
- Capacidad de recuperar la transcripcion base exacta eliminando los diacriticos del resultado (en modo locked).
- Soporte multilingue: limitado exclusivamente al arabe.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio mas alla de la transcripcion.

## Casos de uso

- Subtitulado y transcripcion de podcasts en arabe dialectal: el modo `locked` preserva la transcripcion del modelo base mientras anade vocalizacion, adecuado para contenido conversacional donde el fine-tuning directo degrada el WER.
- Produccion de material didactico de arabe: el modo `direct` ofrece la menor tasa de error de diacritizacion (5,44 DER) en habla de lectura, util para generar textos vocalizados para estudiantes.
- Archivado y busqueda de grabaciones largas: el procesamiento en fragmentos de 35 segundos permite transcribir y diacritizar entrevistas o conferencias extensas manteniendo coherencia por fragmento.
- Generacion de transcripciones vocalizadas para TTS: el texto diacritizado mejora la pronunciacion en sintesis de voz, usando el modo `direct` para registros formales.
- Investigacion linguistica y corpus de arabe vocalizado: permite anotar grandes volumenes de audio con diacriticos preservando la transcripcion original como referencia verificable.
- Sistemas de accesibilidad y lectura asistida: la vocalizacion completa facilita la lectura a personas con dificultades o aprendices, con la garantia de que las letras no se alteran respecto a la transcripcion base.

## Benchmarks y rendimiento

Diacritizacion en conjunto de test de habla de lectura reservado (260 clips de audio):

| Modelo | DER ↓ | DER sin terminaciones de caso ↓ | Precision de diacriticos ↑ | WER sin diacriticos ↓ |
|---|---:|---:|---:|---:|
| Tashkeel-2B (anterior) | 6,54 | 5,66 | 95,26% | 7,21 |
| Tashkeel-3 `direct` | 5,44 [4,73–6,25] | 4,72 | 95,87% | 6,21 |
| Tashkeel-3 `locked` | 7,09 [5,78–8,72] | 6,23 | 94,36% | 8,82 |

Transcripcion por estilos de habla (WER sin diacriticos ni puntuacion):

| Conjunto de evaluacion | Cohere Transcribe 2 | Tashkeel-2B | Tashkeel-3 |
|---|---:|---:|---:|
| FLEURS arabe · 428 clips | 3,92 | — | 3,92 |
| Casablanca · 8 dialectos, 6.818 clips | 45,68 | 57,55 | 62,49 |
| Podcasts saudies · 1.009 clips | 17,54 | — | 45,79 |

Nota del autor: los resultados finales de evaluacion de formato largo con el codigo de inferencia por fragmentos estan pendientes de reejecucion. El modo `direct` reduce el DER aproximadamente un 17% relativo frente a Tashkeel-2B.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con ~2,1 mil millones de parametros, en FP16 requiere aproximadamente 4,3 GB solo para pesos, mas memoria para activaciones y el modelo base en modo locked.
- El modo `locked` requiere cargar dos modelos (Cohere Transcribe 2 y Tashkeel-3), por lo que duplica los requisitos de memoria respecto al modo `direct`.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, el modelo es apto para GPU de consumo con suficiente VRAM (por ejemplo, RTX 4090 de 24 GB) en ambos modos.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano, aunque no se confirma en la model card.
- Opciones de despliegue: transformers (libreria indicada), con helper de inferencia `tashkeel3_infer.py` descargable desde el repositorio; requiere `peft`, `soundfile` y `librosa`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / procesamiento | DER (lectura) | WER sin diacriticos | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Cohere-Speech-Tashkeel-3 | ~2,1 mil M | fragmentos de 35 s | 5,44 (direct) / 7,09 (locked) | 6,21 (direct) | Apache 2.0 | Hugging Face |
| Cohere-Speech-Tashkeel-2B | no disponible | no disponible | 6,54 | 7,21 | no disponible en la informacion | Hugging Face |
| Cohere Transcribe 2.0 (base) | no disponible | no disponible | no aplica (sin diacriticos) | 3,92 en FLEURS | no disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- El modo LLT preserva la transcripcion base, incluidos sus errores; no garantiza que cada diacritico anadido sea correcto.
- El modo `locked` obtiene peor DER que `direct` en habla de lectura (7,09 frente a 5,44) porque hereda los errores de transcripcion del modelo base.
- En podcasts saudies el WER sin diacriticos sube al 45,79% en la evaluacion mostrada, frente al 17,54% del modelo base; los resultados de formato largo estan pendientes de reejecucion.
- El fine-tuning directo para diacritizacion puede empeorar la transcripcion conversacional (17,54% a 45,79% de WER en podcasts saudies).
- Cobertura linguistica limitada exclusivamente al arabe; no soporta otros idiomas.
- El modo `locked` requiere ambos modelos y mas tiempo de inferencia que el modo `direct`.
- Si la decodificacion restringida no se completa, se recurre a la transcripcion sin diacriticos, perdiendo la vocalizacion.
- No se documentan sesgos especificos ni riesgos de alucinacion mas alla de los errores de transcripcion heredados.
- Licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NAMAA-Space/Cohere-Speech-Tashkeel-3
- Demo: https://huggingface.co/spaces/Omartificial-Intelligence-Space/Cohere-Speech-Tashkeel-3-demo
- Variante Nano: https://huggingface.co/NAMAA-Space/Cohere-Speech-Tashkeel-3-Nano
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Version anterior: https://huggingface.co/NAMAA-Space/Cohere-Speech-Tashkeel-2B
- Video de presentacion: https://cdn-uploads.huggingface.co/production/uploads/628f7a71dd993507cfcbe587/Ypb2BIQC9iy3M11Coyvr0.mp4
