# ekremcet/cohere-transcribe-2.0-nano-tr

## Resumen

`ekremcet/cohere-transcribe-2.0-nano-tr` es un ajuste fino (fine-tune) de reconocimiento automatico del habla (ASR) para turco, derivado del modelo `CohereLabs/cohere-transcribe-2.0-nano`. Lo desarrolla el usuario ekremcet y resuelve un problema concreto: el modelo base, pese a estar preentrenado en 14 idiomas, no incluye el turco entre ellos, lo que se traduce en un WER del 103,51 % en FLEURS-TR en modo zero-shot (es decir, practicamente inutilizable para ese idioma). El fine-tune reduce ese WER al 13,46 % con decodificacion greedy y al 13,02 % con beam de 4.

Arquitectonicamente hereda la estructura del modelo base: un encoder FastConformer de 24 capas con un decoder de 4 capas con atencion de grupo (GQA), con 455.985.527 parametros totales y pesos en bfloat16 de aproximadamente 912 MB. La licencia es Apache 2.0 y el modelo es compatible de forma directa con el procesador `CohereAsrV2Processor` de transformers, lo que permite sustituirlo sin cambios en el pipeline de inferencia.

Es relevante ahora porque demuestra que un modelo compacto (menos de 500 M de parametros) puede cubrir un idioma ausente en el preentrenamiento mediante fine-tuning completo, manteniendo la robustez frente a condiciones telefonicas y ruido, y con requisitos de hardware muy bajos (menos de 1,5 GB de VRAM). Esto lo hace util para despliegues en produccion con recursos limitados y para transcripcion de audio telefonico en turco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (encoder de 24 capas) + decoder de 4 capas con GQA |
| Parametros totales | 455.985.527 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura del base: un encoder FastConformer de 24 capas y un decoder autorregresivo de 4 capas con atencion de grupo (GQA). El tokenizador conserva el token `<|tr|>` (id=186) con fallback de bytes UTF-8 sin perdida, lo que permite representar texto turco aunque el preentrenamiento no lo cubriera. El fine-tune se realizo con actualizacion completa de parametros en bfloat16.

El entrenamiento utilizo mas de 540 000 enunciados en turco que combinan habla leida limpia, habla espontanea, digitos y nombres, simulacion de ancho de banda telefonico de 8 kHz con compresion μ-law, ruido de fondo real con SNR entre 3 y 22 dB, negativos de silencio y ruido para evitar alucinaciones, y aumentacion de datos con SpecAugment. El modelo predice capitalizacion, apostrofos, numeros y puntuacion (token `<|pnc|>`), y admite los modos `verbatim` y `clean`. No se detalla en la informacion disponible si se aplico RLHF o DPO.

## Capacidades

- Reconocimiento automatico del habla en turco con salida puntuada y con mayusculas.
- Soporte nativo de `language="tr"` y de `language=None` en el procesador `CohereAsrV2Processor`.
- Modos de transcripcion `verbatim` y `clean`.
- Robustez ante audio telefonico (8 kHz, μ-law) y entornos con ruido (SNR 3-22 dB).
- Manejo de digitos y nombres propios en la transcripcion.
- Resistencia a alucinaciones en segmentos de silencio o ruido gracias a los negativos de entrenamiento.
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla de ASR.

## Casos de uso

- Transcripcion de llamadas de atencion al cliente: el modelo esta entrenado con simulacion telefonica de 8 kHz y μ-law, por lo que puede procesar grabaciones de call centers en turco con ruido de fondo y devolver texto puntuado listo para analisis.
- Subtitulado y transcripcion de reuniones: con salida con mayusculas y puntuacion, la transcripcion se puede publicar o archivar sin postprocesado adicional.
- Generacion de actas y resumenes a partir de audio: la salida limpia en modo `clean` sirve como entrada a un pipeline posterior de resumen o busqueda.
- Dictado y asistentes de voz en turco: el tamano reducido (menos de 1,5 GB de VRAM) permite ejecutarlo en GPUs de consumo para aplicaciones de escritorio o moviles con backend remoto.
- Analitica de calidad en centros de contacto: transcripcion masiva de grabaciones para extraer palabras clave, cumplimiento y sentimiento en turco.
- Investigacion en ASR de bajos recursos: sirve como referencia de fine-tuning completo sobre un modelo base multilingue sin el idioma objetivo, con metricas reproducibles en FLEURS-TR.
- Sistemas de accesibilidad: conversion de voz a texto en turco para personas con discapacidad auditiva en entornos ruidosos.

## Benchmarks y rendimiento

Resultados sobre el conjunto sellado `FLEURS-TR test` (n=715), WER y CER normalizados en minusculas y sin puntuacion:

| Modelo | Decodificacion | WER ↓ | CER ↓ |
|---|---|---:|---:|
| `CohereLabs/cohere-transcribe-2.0-nano` (zero-shot) | Greedy | 103,51 % | 81,99 % |
| `ekremcet/cohere-transcribe-2.0-nano-tr` | Greedy | 13,46 % | 4,14 % |
| `ekremcet/cohere-transcribe-2.0-nano-tr` | Beam (num_beams=4) | 13,02 % | 3,90 % |

No se han publicado resultados de benchmarks adicionales (por ejemplo, en otros conjuntos o tareas) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1,5 GB segun el autor, con pesos en bfloat16 de aproximadamente 912 MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en RTX 4090, A100 y H100 sin aprovechar su capacidad completa, y en GPUs de consumo como RTX 3060 o superiores.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna con 2 GB o mas de VRAM.
- Opciones de despliegue: transformers (version main, con `AutoProcessor` y `AutoModelForSpeechSeq2Seq`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idioma | WER FLEURS-TR | Licencia | Contexto |
|---|---|---:|---:|---|---|
| `ekremcet/cohere-transcribe-2.0-nano-tr` | 456 M | Turco | 13,02 % (beam=4) | Apache 2.0 | no disponible |
| `CohereLabs/cohere-transcribe-2.0-nano` | 456 M | 14 idiomas (sin turco) | 103,51 % (zero-shot) | Apache 2.0 | no disponible |

No se dispone en la informacion proporcionada de otros modelos comparables de ASR en turco con los que contrastar parametros, contexto y rendimiento. La comparativa se limita al modelo base del que deriva.

## Limitaciones y advertencias

- El modelo solo soporta turco; no se debe esperar calidad en otros idiomas aunque el tokenizador herede el multilingue del base.
- El WER del 13,02 % en FLEURS-TR es la unica metrica publicada; el rendimiento en dominios distintos (medico, legal, acentos regionales) no esta documentado.
- Riesgo de alucinacion en audio muy ruidoso o fuera de dominio, aunque se mitigo con negativos de silencio y ruido durante el entrenamiento.
- La salida incluye puntuacion y mayusculas, pero los benchmarks se reportan normalizados; la comparacion directa con otros sistemas puede requerir normalizacion equivalente.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base `CohereLabs/cohere-transcribe-2.0-nano` y de los datos de entrenamiento no documentados.
- Requiere la version main de transformers para usar `CohereAsrV2Processor`; versiones estables anteriores pueden no ser compatibles.
- No se documentan limites de longitud de audio ni de contexto; audios muy largos pueden requerir segmentacion manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ekremcet/cohere-transcribe-2.0-nano-tr
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Repositorio de transformers: https://github.com/huggingface/transformers
