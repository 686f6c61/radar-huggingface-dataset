# Maxkuo/Qwen3-ASR-0.6B-zh-TW-mlx-q8

## Resumen

Qwen3-ASR-0.6B-zh-TW-mlx-q8 es una cuantizacion en 8 bits del modelo de reconocimiento automatico del habla Maxkuo/Qwen3-ASR-0.6B-zh-TW, un fine-tuning de Qwen3-ASR-0.6B orientado a mandarin de Taiwan y a la alternancia de codigo mandarin-ingles. Lo publica el usuario Maxkuo y esta empaquetado en formato MLX para ejecutarse en Apple Silicon mediante la libreria mlx-qwen3-asr. El modelo no anade capacidades nuevas respecto a su base: es una conversion de pesos que busca ofrecer el mismo comportamiento con un coste de memoria reducido.

La relevancia practica esta en el rendimiento en errores frente al modelo base en la misma cuantizacion: segun la model card, reduce la tasa de error en 2,81 puntos de media en mandarin de Taiwan y alternancia de codigo (intervalo de confianza del 95 % de 2,20 a 3,46), con una mejora especialmente marcada en code-switching (4,28 puntos). Mantiene el mismo tamano de archivo (0,84 GB) y la misma velocidad de inferencia que la version MLX 8-bit del modelo original.

El modelo tiene 0,6 mil millones de parametros, licencia Apache 2.0 y esta pensado para transcripcion en local en equipos Apple. No es un modelo de proposito general: es un ASR especializado, y sus datos de rendimiento se han medido en un unico MacBook Air con chip M5 y 16 GB de memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-ASR (encoder de audio y decoder de texto transformer), cuantizada en MLX 8-bit |
| Parametros totales | 0,6 mil millones (aproximado, segun el nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits, group_size 64, una escala y un sesgo por cada 64 pesos |
| Idiomas soportados | zh (mandarin de Taiwan), en; alternancia de codigo mandarin-ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 835.619.431 bytes; lm_head atado a los embeddings y no almacenado |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-ASR-0.6B: un encoder de audio acoplado a un decoder de texto de tipo transformer. Esta version concreta no reentrena nada; aplica `quantize_model(model, bits=8, group_size=64)` de mlx-qwen3-asr 0.4.4 sobre el modelo fuente cargado en float16, cuantizando todas las capas lineales y de embedding (encoder de audio, decoder de texto y embeddings). El script aplicado al Qwen3-ASR-0.6B base reproduce bit a bit los pesos de Maxkuo/Qwen3-ASR-0.6B-mlx-q8, lo que confirma que la conversion es determinista y no altera la topologia.

El fine-tuning subyacente (Maxkuo/Qwen3-ASR-0.6B-zh-TW) se entreno para mandarin de Taiwan y alternancia de codigo, pero la model card de esta version cuantizada no detalla el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO; remite a la model card del modelo de precision completa. Los datos de entrenamiento de ese modelo incluyen corpus con licencia CC BY-SA 4.0.

## Capacidades

- Transcripcion de voz a texto en mandarin de Taiwan con salida en caracteres chinos.
- Reconocimiento de alternancia de codigo mandarin-ingles dentro de una misma frase.
- Transcripcion de ingles, con mejora del recuerdo de palabras respecto al modelo base (del 74,2 % al 82,0 %).
- Manejo de vocabulario tecnico y terminos de curso: el recuerdo de terminos de NTUML sube del 83,5 % al 97,6 %.
- Inferencia local en Apple Silicon mediante MLX, con `Session(dtype=float16)` y `transcribe(audio, language=None, context="")`.
- Parametro `language` para forzar idioma y parametro `context` para sesgar la transcripcion.
- Sin bucles de repeticion segun la model card.
- No se documentan tool calling, capacidades de agente, vision ni audio mas alla de la propia transcripcion.

## Casos de uso

- Transcripcion de reuniones y sesiones legislativas: el modelo se evaluo sobre el corpus Legislative Yuan IVOD y obtiene una tasa de error del 6,30 % en sustituciones y eliminaciones, por lo que es adecuado para actas y subtitulado de sesiones parlamentarias en mandarin de Taiwan.
- Clases y conferencias universitarias: en las clases de NTUML2021 reduce el error al 4,95 % en mandarin y al 7,59 % en segmentos con alternancia de codigo, lo que lo hace util para apuntes automaticos de asignaturas tecnicas impartidas en chino con terminos en ingles.
- Dictado local en portatiles Apple: con 0,21 s de mediana por utterance de 3 a 10 s en un M5, encaja en herramientas de dictado que deban funcionar sin conexion y sin GPU dedicada.
- Subtitulado de contenido audiovisual taiwanes: el modelo esta ajustado al acento y al registro de Taiwan, lo que reduce errores frente a modelos genericos de mandarin en series, podcasts y videos locales.
- Preprocesado de corpus para investigacion linguistica: permite transcribir entrevistas con code-switching y conservar los terminos en ingles, util para estudios de contacto de lenguas.
- Prototipado rapido en macOS: al ser un reemplazo directo de Maxkuo/Qwen3-ASR-0.6B-mlx-q8 con el mismo tamano y velocidad, se puede integrar en pipelines existentes de mlx-qwen3-asr cambiando solo el identificador del modelo.

## Benchmarks y rendimiento

Resultados de la model card, medidos en un MacBook Air (Apple M5, 16 GB) con mlx 0.32.4 y mlx-qwen3-asr 0.4.4. Tasas de error en porcentaje: CER para chino, WER para ingles; se ignoran puntuacion y mayusculas, y el simplificado se pliega a tradicional. Son subconjuntos muestreados de los conjuntos de prueba del modelo de precision completa, por lo que no son directamente comparables con sus cifras.

| Conjunto de prueba | Enunciados | Qwen3-ASR-0.6B (MLX 8-bit) | Este modelo | Diferencia |
|---|---|---|---|---|
| Common Voice 19 zh-TW test | 400 | 6,96 | 4,98 | −1,98 |
| Legislative Yuan IVOD, sustituciones y eliminaciones | 288 | 6,80 | 6,30 | −0,50 |
| NTUML2021 lectures, mandarin | 209 | 6,45 | 4,95 | −1,50 |
| NTUML2021 lectures, code-switching | 188 | 13,96 | 7,59 | −6,37 |
| ASCEND test (code-switching) | 439 | 11,51 | 9,31 | −2,20 |
| GigaSpeechBench mandarin | 400 | 5,06 | 4,81 | −0,25 |
| Frases en ingles, media de 3 conjuntos | 600 | 18,08 | 16,54 | −1,54 |

En la media de mandarin de Taiwan (Common Voice, IVOD, NTUML mandarin) y alternancia de codigo (NTUML code-switching, ASCEND), la tasa de error es 2,81 puntos inferior al modelo base (IC 95 % de 2,20 a 3,46; mandarin de Taiwan −1,33, code-switching −4,28). En velocidad, la mediana es de 0,211 s por utterance para ambos modelos en 100 utterances de ASCEND de 3 a 10 s. En 20 frases de dictado con terminos tecnicos mezclados con ingles (387 tokens), el modelo base cometio 31 errores y este 26. El modelo en este formato queda a menos de 0,3 puntos del mismo modelo servido con vLLM fp8 en todos los conjuntos.

## Requisitos de hardware

- VRAM o memoria unificada: aproximadamente 0,84 GB de pesos en 8 bits; con overhead de ejecucion en float16 conviene disponer de al menos 2-4 GB libres.
- Hardware objetivo: Apple Silicon (se midio en un MacBook Air con M5 y 16 GB); la libreria MLX no esta pensada para GPU NVIDIA.
- Cabe en cualquier Mac moderno con memoria unificada de 8 GB o superior, aunque la model card solo documenta pruebas con 16 GB.
- Despliegue: mlx-qwen3-asr sobre MLX (`Session` + `transcribe`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este formato; la comparacion con vLLM fp8 de la model card se refiere al modelo de precision completa, no a estos pesos MLX.
- Latencia: mediana de 0,211 s por utterance de 3 a 10 s en un M5, procesando una utterance cada vez.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Este modelo (Qwen3-ASR-0.6B-zh-TW-mlx-q8) | 0,6 B | no disponible | zh-TW, en | Apache 2.0 | MLX safetensors 8-bit | Ajustado a mandarin de Taiwan y code-switching; 0,84 GB |
| Qwen3-ASR-0.6B-mlx-q8 (MLX 8-bit) | 0,6 B | no disponible | zh, en | Apache 2.0 | MLX safetensors 8-bit | Modelo base en el mismo formato; misma velocidad, mayor tasa de error en zh-TW y code-switching |
| Qwen3-ASR-0.6B-zh-TW (precision completa) | 0,6 B | no disponible | zh-TW, en | Apache 2.0 | safetensors | Modelo fuente del fine-tuning; la model card indica que este formato MLX queda a menos de 0,3 puntos de el con vLLM fp8 |

No se dispone de datos en la informacion proporcionada para comparar con otros sistemas ASR de tamano similar (por ejemplo Whisper small o variantes de Paraformer) en estos mismos conjuntos.

## Limitaciones y advertencias

- El modelo puede emitir caracteres simplificados en algunas entradas; la model card recomienda convertir con OpenCC (`s2tw`) si se necesita chino tradicional.
- Solo se ha medido en un unico modelo de Mac (MacBook Air M5, 16 GB); no hay datos de otros equipos Apple ni de GPUs NVIDIA.
- Las reuniones no se probaron en el Mac segun la model card.
- Los resultados de los benchmarks son subconjuntos muestreados y no directamente comparables con las cifras del modelo de precision completa.
- El ambito linguistico es limitado: mandarin de Taiwan e ingles; no se documenta rendimiento en otros idiomas ni en mandarin continental en esta version.
- No se detallan en esta model card los sesgos del modelo ni el riesgo de alucinacion en transcripcion; se remite a la model card del modelo de precision completa.
- Los datos de entrenamiento del modelo fuente incluyen corpus con licencia CC BY-SA 4.0, lo que puede imponer obligaciones de atribucion o compartir igual segun el uso.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los corpus CC BY-SA 4.0 subyacentes.
- Dependencia de la libreria mlx-qwen3-asr y de MLX: no hay ruta de despliegue documentada en servidores Linux con GPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW-mlx-q8
- Modelo fuente en precision completa: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW
- Modelo base en el mismo formato MLX 8-bit: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-mlx-q8
- Libreria de inferencia mlx-qwen3-asr: https://github.com/moona3k/mlx-qwen3-asr
