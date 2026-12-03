# DanteTrinh/echonus-qwen3-asr-1.7b-q4

## Resumen

Echonus Qwen3-ASR 1.7B Q4_K_M es una cuantizacion en formato GGUF del modelo de reconocimiento automatico del habla Qwen3-ASR 1.7B, desarrollado originalmente por el equipo Qwen de Alibaba. La publica el usuario DanteTrinh como artefacto auxiliar para la aplicacion de escritorio echo-minutes, que la distribuye bajo la etiqueta "Qwen3-ASR 1.7B compact" para equipos Mac con 8 GB de memoria. No se trata de una publicacion oficial de Qwen.

El modelo base resuelve la transcripcion de audio a texto con un transformer de 2.031.739.904 parametros (aproximadamente 1,7 B, de ahi el nombre comercial). Esta variante reduce el peso desde el Q8_0 original de ggml-org hasta Q4_K_M, lo que rebaja el tamano del fichero a 1,28 GB y permite ejecutarlo en hardware de gama consumer con recursos limitados. La licencia Apache-2.0 se hereda del modelo original.

Su relevancia actual esta en el nicho de la transcripcion local y privada: al ser un GGUF cuantizado a 4 bits, se puede ejecutar con llama.cpp sin GPU dedicada, algo critico para aplicaciones de escritorio que procesan reuniones y audio sensible sin enviar datos a la nube. El coste es una perdida medible de precision: el WER sube del 20,8 % al 27,0 % en el conjunto de referencia del propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer para reconocimiento automatico del habla (modelo base Qwen3-ASR) |
| Parametros totales | 2.031.739.904 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (esta variante); el origen ggml-org ofrece Q8_0 |
| Idiomas soportados | no disponible en la informacion proporcionada (el conjunto de referencia del autor es vietnamita-ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen3-ASR 1.7B es un sistema de reconocimiento automatico del habla que combina un encoder de audio con un decoder de lenguaje de tipo transformer. Esta ficha no dispone de los detalles de entrenamiento del modelo original (numero de tokens, composicion del dataset, uso de RLHF o DPO), que deben consultarse en la model card oficial de Qwen/Qwen3-ASR-1.7B.

La innovacion tecnica de esta publicacion concreta es el proceso de cuantizacion. El autor re-cuantiza desde el fichero Q8_0 de ggml-org (revision 36a678687ba7d07a74ca70ccb0e36902e005fb80, sha256 58e22d05...) mediante `llama-quantize --allow-requantize` con la build 11960 de llama.cpp (commit 8642541b2). La decision de partir de Q8_0 en lugar de los pesos originales busca mantener la coherencia con el proyector de audio de la misma revision. El proyector de audio no se incluye en este repositorio: hay que usar `mmproj-Qwen3-ASR-1.7B-Q8_0.gguf` de la misma revision de ggml-org.

## Capacidades

- Transcripcion de audio a texto (automatic-speech-recognition) en formato conversacional.
- Procesamiento de audio multilingue, con evidencia de manejo de vietnamita e ingles en el conjunto de referencia del autor.
- Ejecucion local mediante llama.cpp con el proyector de audio correspondiente.
- Integracion en aplicaciones de escritorio con memoria limitada (8 GB en Mac).
- Compatibilidad con endpoints (tag endpoints_compatible).
- No se documentan en la informacion disponible capacidades de traduccion, diarizacion de hablantes, tool calling ni razonamiento multi-paso.

## Casos de uso

- Transcripcion de reuniones en local: la aplicacion echo-minutes usa esta variante para convertir audio de reuniones en texto sin salir del equipo, adecuada para Macs de 8 GB donde el Q8_0 no cabria con holgura.
- Actas y resumenes de reuniones: al integrarse en un pipeline de escritorio, el texto transcrito alimenta la generacion de minutos; el WER del 27 % exige revision humana en terminos criticos.
- Notas de voz personales: transcripcion de grabaciones cortas en portatiles consumer, con privacidad total al no requerir conexion.
- Subtitulado offline de contenido propio: generacion de subtitulos para videos internos procesados por lotes en CPU.
- Prototipado de asistentes de voz: base para experimentar con ASR local antes de invertir en infraestructura GPU.
- Cumplimiento y sectores regulados: transcripcion de audio sensible (legal, sanitario) en entornos donde no se permite enviar datos a servicios en la nube.
- Evaluacion comparativa de cuantizaciones: referencia practica para medir la degradacion Q8_0 frente a Q4_K_M en tareas ASR.

## Benchmarks y rendimiento

El autor publica una medicion propia sobre un conjunto de referencia de reuniones vietnamita-ingles de 9 minutos, en word error rate (WER):

| Modelo | WER | Tamano relativo |
|---|---|---|
| Qwen3-ASR-1.7B Q8_0 | 20,8 % | referencia |
| Qwen3-ASR-1.7B Q4_K_M (esta variante) | 27,0 % | unos 0,9 GB menor |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) para este modelo, ni comparaciones con otros sistemas ASR. El autor indica que la velocidad en Apple Silicon es la misma que la de Q8_0.

## Requisitos de hardware

- VRAM/RAM estimada: el fichero GGUF ocupa 1.282.435.008 bytes (unos 1,28 GB); con el proyector de audio Q8_0 y el contexto de ejecucion, el consumo total ronda los 2 GB, aunque el dato exacto no esta disponible.
- Cabe en Macs con 8 GB de memoria, segun el caso de uso declarado por el autor.
- GPU recomendadas: no disponible; el modelo esta pensado para ejecucion en CPU y Apple Silicon.
- Despliegue: llama.cpp (build 11960 o posterior) con el mmproj de la misma revision; compatible con endpoints.
- Latencia y throughput: no disponibles; el autor solo afirma que la velocidad es identica a la de Q8_0 en Apple Silicon.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER (referencia del autor) | Licencia | Formato |
|---|---|---|---|---|---|
| Echonus Qwen3-ASR 1.7B Q4_K_M | 2,03 B | no disponible | 27,0 % | Apache-2.0 | GGUF |
| Qwen3-ASR 1.7B Q8_0 (ggml-org) | 2,03 B | no disponible | 20,8 % | Apache-2.0 | GGUF |
| Qwen3-ASR 1.7B (original) | 2,03 B | no disponible | no disponible | Apache-2.0 | safetensors |

No se dispone de datos para comparar con otros sistemas ASR de tamano similar (por ejemplo, Whisper) en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion Q4_K_M degrada la precision: el WER pasa del 20,8 % al 27,0 % en el conjunto de referencia, una perdida de 6,2 puntos porcentuales.
- El conjunto de evaluacion es pequeno (9 minutos) y bilingue vietnamita-ingles; el rendimiento en otros idiomas o dominios no esta medido.
- No es una publicacion oficial de Qwen; la garantia de calidad y el mantenimiento dependen de un autor individual.
- Requiere descargar por separado el proyector de audio `mmproj-Qwen3-ASR-1.7B-Q8_0.gguf` de la revision correcta de ggml-org; una version distinta puede degradar los resultados.
- Riesgo de alucinacion y errores en audio con ruido, acentos o solapamiento de hablantes, comun en sistemas ASR; no se documentan sesgos especificos.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base en su model card oficial.
- Para produccion con requisitos de precision alta, el Q8_0 o el modelo original son opciones mas seguras.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/DanteTrinh/echonus-qwen3-asr-1.7b-q4
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- GGUF de origen: https://huggingface.co/ggml-org/Qwen3-ASR-1.7B-GGUF
- Aplicacion echo-minutes: no disponible (no se proporciona enlace en la informacion)
