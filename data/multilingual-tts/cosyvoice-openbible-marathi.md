# multilingual-tts/CosyVoice-OpenBible-Marathi

## Resumen

CosyVoice-OpenBible-Marathi es un repositorio de la organizacion `multilingual-tts` que empaqueta una variante de CosyVoice, el sistema de sintesis de voz (text-to-speech) basado en modelos de lenguaje grande desarrollado por FunAudioLLM (Alibaba). El pipeline declarado es `text-to-speech` y la model card reproduce la documentacion oficial de la familia CosyVoice, con foco en Fun-CosyVoice 3.0, la version mas reciente publicada en diciembre de 2025.

El modelo resuelve sintesis de voz multilingue zero-shot, incluyendo clonacion de voz a partir de una referencia de audio, con cobertura de nueve idiomas (chino, ingles, japones, coreano, aleman, espanol, frances, italiano y ruso) y mas de 18 dialectos chinos. La arquitectura combina un backbone LLM de aproximadamente 0,5B de parametros con un modulo de generacion de audio basado en flow matching, lo que permite streaming bidireccional con latencias declaradas de hasta 150 ms.

La relevancia actual radica en que la familia CosyVoice 3.0 compite en la frontera de TTS open source con licencia Apache 2.0, ofreciendo control fino mediante instrucciones (idioma, dialecto, emocion, velocidad, volumen) y una evaluacion publica reproducible (CV3-Eval). El repositorio concreto analizado pesa 13,7 GB e incluye pesos en safetensors y ONNX, aunque no presenta descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLM autoregresivo para tokens de voz + modulo generador de audio con flow matching (familia CosyVoice) |
| Parametros totales | 0,5B (referencia Fun-CosyVoice3-0.5B-2512); no disponible para esta variante concreta |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | zh, en, fr, es, ja, ko, it, ru, de (mas 18+ dialectos chinos segun la model card); el nombre del repo sugiere marathi, no listado en la ficha del autor |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, onnx (tags del repo); tamano del repo 13,7 GB |

## Arquitectura y entrenamiento

CosyVoice es un sistema TTS basado en un modelo de lenguaje grande que modela tokens discretos de voz de forma autoregresiva, seguido de un modulo de generacion de audio entrenado con flow matching para producir la onda final. La version 3.0 mantiene el backbone de 0,5B parametros de CosyVoice 2.0 y anade mejoras en consistencia de contenido, similitud de hablante y naturalidad prosodica, segun la model card.

Entre las innovaciones tecnicas documentadas destacan: soporte de streaming bidireccional (entrada de texto y salida de audio simultaneas) con latencia declarada de 150 ms; Repetition Aware Sampling (RAS) para estabilidad de la generacion autoregresiva; cache KV y SDPA para optimizacion de RTF; pronunciation inpainting sobre pinyin chino y fonemas CMU ingleses; y normalizacion de texto sin frontend tradicional (numeros, simbolos y formatos especiales). La roadmap menciona entrenamiento con GRPO para la version RL y soporte de runtime Triton/TRT-LLM aportado por NVIDIA. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Sintesis de voz multilingue en nueve idiomas (zh, en, fr, es, ja, ko, it, ru, de) y mas de 18 dialectos o acentos chinos.
- Clonacion de voz zero-shot, incluyendo escenarios multi-lingue y cross-lingue (referencia en un idioma, sintesis en otro).
- Control mediante instrucciones naturales: idioma, dialecto, emocion, velocidad y volumen.
- Pronunciation inpainting de pinyin chino y fonemas CMU ingleses para control fino de pronunciacion.
- Streaming bidireccional de texto y audio con latencia declarada de hasta 150 ms.
- Normalizacion de texto integrada (numeros, simbolos, formatos) sin modulo frontend tradicional.
- Repetition Aware Sampling (RAS) para mejorar la estabilidad de la generacion.
- Soporte de conversion de voz (voice conversion) en la version 25hz de CosyVoice-300M.
- No es un modelo de chat ni de razonamiento: no se documenta tool calling, agentes ni generacion de codigo.

## Casos de uso

- Audiolibros y narracion automatica: el modelo puede sintetizar texto largo con control de velocidad y emocion por instruccion, y su normalizacion integrada evita errores de lectura en cifras y simbolos.
- Clonacion de voz para doblaje: con una muestra de referencia de unos segundos, permite generar la misma voz en varios idiomas, util para localizacion de contenido sin regrabar al actor.
- Asistentes de voz en tiempo real: el streaming bidireccional con latencia de 150 ms lo hace apto para interfaces conversacionales donde el primer audio debe llegar antes de que el LLM termine de generar texto.
- Contenido en dialectos chinos: la cobertura de 18+ dialectos (cantonés, minnan, sichuanes, dongbei, etc.) permite atender mercados regionales donde los TTS genericos fallan.
- Produccion de material educativo multilingue: generacion de lecciones en audio en varios idiomas con una sola voz consistente, reduciendo coste de estudio de grabacion.
- Accesibilidad y lectura de pantalla: sintesis de alta fidelidad para lectores de pantalla en aplicaciones con requisitos de naturalidad prosodica.
- Prototipado de experiencias de voz en producto: la licencia Apache 2.0 y los formatos safetensors/ONNX facilitan la integracion en pipelines propios sin restricciones de uso comercial.

## Benchmarks y rendimiento

Los resultados publicados en la model card corresponden a la familia Fun-CosyVoice3-0.5B-2512 (no especificamente a esta variante OpenBible-Marathi). Se reproducen a continuacion:

| Modelo | Open source | Tamano | test-zh CER (%) | test-zh SS (%) | test-en WER (%) | test-en SS (%) | test-hard CER (%) | test-hard SS (%) |
|---|---|---|---|---|---|---|---|---|
| Human | - | - | 1,26 | 75,5 | 2,14 | 73,4 | - | - |
| Seed-TTS | No | - | 1,12 | 79,6 | 2,25 | 76,2 | 7,59 | 77,6 |
| F5-TTS | Si | 0,3B | 1,52 | 74,1 | 2,00 | 64,7 | 8,67 | 71,3 |
| Spark TTS | Si | 0,5B | 1,20 | 66,0 | 1,98 | 57,3 | - | - |
| CosyVoice2 | Si | 0,5B | 1,45 | 75,7 | 2,57 | 65,9 | 6,83 | 72,4 |
| Index-TTS2 | Si | 1,5B | 1,03 | 76,5 | 2,23 | 70,6 | 7,12 | 75,5 |
| VoxCPM | Si | 0,5B | 0,93 | 77,2 | 1,85 | 72,9 | 8,87 | 73,0 |
| Fun-CosyVoice3-0.5B-2512 | Si | 0,5B | 1,21 | 78,0 | 2,24 | 71,8 | 6,71 | 75,8 |
| Fun-CosyVoice3-0.5B-2512_RL | Si | 0,5B | 0,81 | 77,4 | 1,68 | 69,5 | 5,44 | 75,0 |

No se han publicado resultados de benchmarks especificos para la variante OpenBible-Marathi en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un backbone de 0,5B en FP16 se puede estimar en torno a 1-2 GB de pesos, mas el modulo de flow matching y el vocoder, lo que situa el consumo total tipicamente en un rango de pocos GB. No hay cifras oficiales en la informacion proporcionada.
- GPU recomendadas: no documentadas en la model card; la roadmap menciona soporte de runtime Triton/TRT-LLM, lo que sugiere uso en GPUs NVIDIA.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; por el tamano del backbone (0,5B), es razonable esperar que quepa en GPUs de consumo actuales, pero no hay dato oficial.
- Opciones de despliegue: script de inferencia oficial del repositorio CosyVoice, servidor FastAPI y cliente incluidos, soporte de vLLM para CosyVoice2-0.5B, y runtime Triton/TRT-LLM anadido en agosto de 2025.
- Latencia y throughput: latencia declarada de hasta 150 ms en modo streaming bidireccional; no se publican cifras de throughput.
- El repositorio pesa 13,7 GB, por lo que el almacenamiento local necesario para el snapshot completo es de al menos esa cifra.

## Comparativa con modelos similares

| Modelo | Parametros | Open source | Licencia | CER test-zh (%) | WER test-en (%) | SS test-zh (%) |
|---|---|---|---|---|---|---|
| Fun-CosyVoice3-0.5B-2512 | 0,5B | Si | Apache 2.0 (familia CosyVoice) | 1,21 | 2,24 | 78,0 |
| CosyVoice2 | 0,5B | Si | Apache 2.0 | 1,45 | 2,57 | 75,7 |
| F5-TTS | 0,3B | Si | no disponible en la informacion | 1,52 | 2,00 | 74,1 |
| Spark TTS | 0,5B | Si | no disponible en la informacion | 1,20 | 1,98 | 66,0 |
| VoxCPM | 0,5B | Si | no disponible en la informacion | 0,93 | 1,85 | 77,2 |
| Index-TTS2 | 1,5B | Si | no disponible en la informacion | 1,03 | 2,23 | 76,5 |

La comparativa se limita a los datos de la tabla de evaluacion de la model card; no se dispone de informacion sobre contexto, licencias de los modelos competidores ni caracteristicas de streaming de los mismos.

## Limitaciones y advertencias

- La model card no documenta sesgos especificos del modelo; al tratarse de un TTS entrenado con datos web, es esperable sesgo de acento, genero y calidad de grabacion en la clonacion de voz, pero no hay analisis publicado en la informacion disponible.
- Riesgo de alucinacion en TTS: la model card menciona Repetition Aware Sampling para mitigar inestabilidad, lo que sugiere que la generacion autoregresiva puede producir repeticiones o artefactos sin esas tecnicas.
- El nombre del repositorio indica "Marathi", pero la lista oficial de idiomas de la model card no incluye marathi (solo zh, en, fr, es, ja, ko, it, ru, de); conviene verificar la cobertura real de ese idioma antes de usarlo en produccion.
- La licencia Apache 2.0 permite uso comercial, pero no se detalla en la informacion disponible si los datos de entrenamiento o las voces de referencia tienen restricciones adicionales.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo dia (2026-12-22); no hay evidencia de validacion comunitaria ni de mantenimiento.
- La model card esta truncada en la seccion de instalacion ("better text norma"), por lo que los pasos completos de instalacion no estan disponibles.
- No se documenta el tratamiento de contenido sensible ni filtros de seguridad en la sintesis.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/multilingual-tts/CosyVoice-OpenBible-Marathi
- Repositorio GitHub oficial: https://github.com/FunAudioLLM/CosyVoice
- Paper Fun-CosyVoice 3.0: https://arxiv.org/abs/2505.17589
- Paper CosyVoice 2.0: https://arxiv.org/abs/2412.10117
- Paper CosyVoice 1.0: https://funaudiollm.github.io/pdf/CosyVoice_v1.pdf
- Demos Fun-CosyVoice 3.0: https://funaudiollm.github.io/cosyvoice3/
- Demos CosyVoice 2.0: https://funaudiollm.github.io/cosyvoice2/
- Demos CosyVoice 1.0: https://fun-audio-llm.github.io
- Modelo Fun-CosyVoice3-0.5B-2512 en Hugging Face: https://huggingface.co/FunAudioLLM/Fun-CosyVoice3-0.5B-2512
- Modelo Fun-CosyVoice3-0.5B-2512 en ModelScope: https://www.modelscope.cn/models/FunAudioLLM/Fun-CosyVoice3-0.5B-2512
- Modelo CosyVoice2-0.5B en Hugging Face: https://huggingface.co/FunAudioLLM/CosyVoice2-0.5B
- Modelo CosyVoice2-0.5B en ModelScope: https://www.modelscope.cn/models/iic/CosyVoice2-0.5B
- Modelo CosyVoice-300M en Hugging Face: https://huggingface.co/FunAudioLLM/CosyVoice-300M
- Modelo CosyVoice-300M en ModelScope: https://www.modelscope.cn/models/iic/CosyVoice-300M
- Conjunto de evaluacion CV3-Eval: https://github.com/FunAudioLLM/CV3-Eval
