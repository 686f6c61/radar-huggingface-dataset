# Maxkuo/Qwen3-ASR-1.7B-zh-TW-mlx-q8

## Resumen

Qwen3-ASR-1.7B-zh-TW-mlx-q8 es una version cuantizada a 8 bits en formato MLX del modelo de reconocimiento automatico del habla Maxkuo/Qwen3-ASR-1.7B-zh-TW, un ajuste fino de Qwen3-ASR-1.7B orientado a mandarin de Taiwan y a la alternancia de codigo mandarin-ingles (code-switching). Lo publica el usuario Maxkuo y esta pensado para ejecutarse en Apple Silicon mediante la libreria mlx-qwen3-asr, que actua como sustituto directo del modelo base en el mismo formato (mismo tamano de 2,17 GB y misma velocidad).

El modelo resuelve el problema de transcribir audio en mandarin taiwanes y en conversaciones que mezclan mandarin e ingles, un escenario habitual en clases universitarias, reuniones tecnicas y sesiones parlamentarias de Taiwan. Frente al modelo base sin ajuste, reduce la tasa de error en mandarin de Taiwan y en code-switching, y mejora la recuperacion de terminos tecnicos en ingles. La cuantizacion a 8 bits con grupo de 64 permite ejecutarlo en un portatil con 16 GB de memoria unificada.

La relevancia actual reside en que demuestra que un ASR de 1.700 millones de parametros puede desplegarse localmente en hardware de consumo Apple manteniendo una precision practicamente identica a la del modelo servido con vLLM en fp8 (diferencias inferiores a 0,3 puntos en todos los conjuntos evaluados).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3-ASR-1.7B; encoder de audio y decoder de texto) |
| Parametros totales | 1.700 millones (1,7B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits, group_size 64 (una escala y un sesgo por cada 64 pesos) |
| Idiomas soportados | zh (mandarin, con enfasis en mandarin de Taiwan), en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); weights.safetensors de 2.169.903.389 bytes |

## Arquitectura y entrenamiento

El modelo es una conversion cuantizada del ajuste fino Maxkuo/Qwen3-ASR-1.7B-zh-TW, que a su vez parte de Qwen3-ASR-1.7B. La arquitectura concreta del modelo base no se detalla en la informacion disponible; por la nomenclatura se trata de un sistema ASR con encoder de audio y decoder de texto, con el lm_head atado a los embeddings (no se almacena por separado). La conversion se realizo con `mlx_qwen3_asr.convert.quantize_model(model, bits=8, group_size=64)` sobre el modelo cargado en float16, aplicando cuantizacion de 8 bits a todas las capas lineales y de embedding (encoder de audio, decoder de texto y embeddings).

Los datos de entrenamiento del ajuste fino no se detallan en esta ficha; la model card remite a la del modelo de precision completa. Se sabe que el modelo base emplea corpus con licencia CC BY-SA 4.0 y que el ajuste fino se centro en mandarin de Taiwan y en code-switching mandarin-ingles. El modelo cuantizado conserva la configuracion y el tokenizador del modelo fuente sin cambios.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) en mandarin de Taiwan y en ingles.
- Manejo de alternancia de codigo mandarin-ingles dentro de una misma frase o intervencion.
- Transcripcion de terminos tecnicos y vocabulario de cursos universitarios (mejora la recuperacion de terminos del curso NTUML del 90,6 % al 96,5 %).
- Deteccion de puntuacion en la salida (las metricas ignoran puntuacion y mayusculas, pero el modelo produce texto continuo).
- Salida en caracteres simplificados en algunas entradas; requiere conversion con OpenCC (`s2tw`) si se necesita chino tradicional.
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla de la transcripcion.
- Soporte multilingue limitado a chino y ingles segun los metadatos del modelo.

## Casos de uso

- Transcripcion de clases universitarias en mandarin taiwanes: el modelo reduce la tasa de error de caracteres del 6,15 % al 4,35 % en las clases de NTUML2021, lo que lo hace adecuado para generar apuntes automaticos de asignaturas tecnicas.
- Subtitulado de sesiones parlamentarias: en el conjunto Legislative Yuan IVOD mantiene una tasa de error del 5,46 % (frente al 5,66 % del base), suficiente para actas y busquedas sobre el hemiciclo.
- Reuniones tecnicas con mezcla de ingles y mandarin: en el conjunto ASCEND de code-switching baja del 10,31 % al 8,31 %, lo que lo hace util para equipos de ingenieria que alternan idiomas.
- Dictado en portatil: en 20 frases de dictado con terminos tecnicos y palabras en ingles, comete 11 errores frente a 18 del modelo base, lo que lo hace viable como herramienta de escritura por voz local.
- Transcripcion de podcasts y entrevistas en mandarin de Taiwan: la mejora de 1,63 puntos en Common Voice 19 zh-TW (del 5,14 % al 3,51 %) lo situa como opcion para archivado y busqueda de contenido en audio.
- Procesamiento por lotes en un MacBook Air con 16 GB: con una latencia mediana de 0,493 s por utterance de 3 a 10 segundos, permite transcribir cientos de fragmentos en una sola sesion sin GPU dedicada.
- Evaluacion de corpus en ingles: mantiene un rendimiento similar al base (13,73 % frente a 14,42 % de WER), por lo que puede usarse en entornos bilingues donde el ingles es secundario.

## Benchmarks y rendimiento

Resultados medidos en un MacBook Air (Apple M5, 16 GB) con mlx 0.32.4 y mlx-qwen3-asr 0.4.4, `Session(dtype=float16)`, `transcribe(audio, language=None, context="")`. Tasas de error en porcentaje: CER para chino, WER para ingles; se ignoran puntuacion y mayusculas; simplificado plegado a tradicional.

| Conjunto de prueba | Utterances | Qwen3-ASR-1.7B (MLX 8-bit) | Este modelo | Diferencia |
|---|---|---|---|---|
| Common Voice 19 zh-TW test | 400 | 5,14 | 3,51 | −1,63 |
| Legislative Yuan IVOD (sustituciones + eliminaciones) | 288 | 5,66 | 5,46 | −0,20 |
| NTUML2021 lectures, mandarin | 209 | 6,15 | 4,35 | −1,80 |
| NTUML2021 lectures, code-switching | 188 | 12,27 | 9,23 | −3,04 |
| ASCEND test (code-switching) | 439 | 10,31 | 8,31 | −2,00 |
| GigaSpeechBench mandarin | 400 | 3,94 | 3,94 | 0,00 |
| Frases en ingles (media de 3 conjuntos) | 600 | 14,42 | 13,73 | −0,69 |

Promediado sobre mandarin de Taiwan y code-switching, la tasa de error es 1,86 puntos inferior a la del modelo base (IC 95 %: 1,31 a 2,44; mandarin de Taiwan −1,21, code-switching −2,52). En ingles la diferencia es de −0,69 (IC 95 %: −1,67 a +0,22, es decir, aproximadamente igual). La recuperacion de palabras en ingles pasa del 77,9 % al 83,1 % y la de terminos del curso NTUML del 90,6 % al 96,5 %. No se observan bucles de repeticion.

Velocidad: 100 utterances de ASCEND de 3 a 10 segundos, una a una, dos rondas intercaladas con el modelo base: mediana de 0,493 s frente a 0,470 s del base (1,05x). El modelo en este formato queda a menos de 0,3 puntos del mismo modelo servido con vLLM fp8 en todos los conjuntos, por lo que son aplicables los resultados de la model card de precision completa.

## Requisitos de hardware

- Memoria: el repositorio ocupa 2,2 GB; medido en un MacBook Air con Apple M5 y 16 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (M5 medido; no se documentan otras variantes). No se han publicado mediciones en GPU NVIDIA o AMD.
- Cabe en hardware de consumo Apple: si, con 16 GB de memoria unificada.
- Opciones de despliegue: mlx-qwen3-asr (libreria MLX). El modelo base de precision completa puede servirse con vLLM en fp8, segun la model card.
- Latencia: mediana de 0,493 s por utterance de 3 a 10 segundos en Apple M5; no se documenta throughput agregado ni latencia en otros equipos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-ASR-1.7B-zh-TW-mlx-q8 (este) | 1,7B | no disponible | CER 3,51 % en CV19 zh-TW; 8,31 % en ASCEND | Apache 2.0 | MLX, Apple Silicon |
| Maxkuo/Qwen3-ASR-1.7B-mlx-q8 | 1,7B | no disponible | CER 5,14 % en CV19 zh-TW; 10,31 % en ASCEND | Apache 2.0 | MLX, Apple Silicon |
| Maxkuo/Qwen3-ASR-1.7B-zh-TW (precision completa) | 1,7B | no disponible | Resultados de referencia completos en su model card | Apache 2.0 | safetensors / vLLM fp8 |
| Qwen3-ASR-1.7B (modelo base sin ajuste) | 1,7B | no disponible | No disponible en la informacion proporcionada | Apache 2.0 | no disponible |

## Limitaciones y advertencias

- El modelo puede generar caracteres simplificados en algunas entradas; es necesario convertir con OpenCC (`s2tw`) si se requiere chino tradicional.
- Solo se ha medido en un unico modelo de Mac (MacBook Air con M5 y 16 GB); no hay datos de rendimiento en otros equipos Apple ni en GPU NVIDIA.
- Las reuniones no se evaluaron en el Mac, segun la propia model card.
- Los resultados se obtuvieron sobre subconjuntos muestreados de los conjuntos de prueba, por lo que no son directamente comparables con las cifras de la model card de precision completa.
- El modelo esta especializado en mandarin de Taiwan y code-switching mandarin-ingles; no se documenta soporte para otros idiomas distintos del chino y el ingles.
- No se detallan sesgos conocidos ni tasas de alucinacion especificas en la informacion disponible.
- Los datos de entrenamiento del modelo base incluyen corpus con licencia CC BY-SA 4.0; conviene revisar la model card de precision completa antes de un uso comercial.
- Licencia Apache 2.0, la misma que el modelo base, con el cambio de conversion a MLX 8-bit.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW-mlx-q8
- Modelo de precision completa: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW
- Modelo base en formato MLX 8-bit: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-mlx-q8
- Libreria mlx-qwen3-asr: https://github.com/moona3k/mlx-qwen3-asr
