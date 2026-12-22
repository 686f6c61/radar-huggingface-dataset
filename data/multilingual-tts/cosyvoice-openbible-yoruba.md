# multilingual-tts/CosyVoice-OpenBible-Yoruba

## Resumen

CosyVoice-OpenBible-Yoruba es una variante del sistema de síntesis de voz (text-to-speech) CosyVoice, publicada por el usuario `multilingual-tts` en Hugging Face con una licencia Apache 2.0. Se trata de un modelo de TTS basado en un LLM de audio (arquitectura de lenguaje aplicada a la generación de tokens de habla) que sintetiza voz a partir de texto y permite clonación de voz zero-shot, control de emociones, dialectos y velocidad mediante instrucciones en lenguaje natural. El repositorio ocupa 13,7 GB e incluye pesos en safetensors y exportaciones ONNX.

La model card del repositorio reproduce la documentación oficial de la familia CosyVoice (CosyVoice 1.0, 2.0 y Fun-CosyVoice 3.0), desarrollada por FunAudioLLM. La versión de referencia de la familia es Fun-CosyVoice3-0.5B-2512, con 0,5B parámetros, soporte para 9 idiomas, más de 18 dialectos chinos, streaming bidireccional con latencia de hasta 150 ms e inpainting de pronunciación. El nombre del repositorio sugiere un ajuste o adaptación orientada a yoruba y a contenido bíblico (OpenBible), aunque la model card no documenta ese ajuste específico. Es relevante ahora porque la familia CosyVoice 3.0 ha publicado recientemente modelos base y modelos con RL, scripts de entrenamiento e inferencia, y soporte de runtimes como vLLM y TRT-LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLM de audio para TTS (familia CosyVoice, basada en modelo de lenguaje para generacion de tokens de habla y flow matching) |
| Parametros totales | 0,5B (modelo de referencia Fun-CosyVoice3-0.5B-2512); no disponible para este repositorio concreto |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuyen safetensors y ONNX; no se detallan cuantizaciones) |
| Idiomas soportados | zh, en, fr, es, ja, ko, it, ru, de (segun tags y model card); yoruba no aparece listado en los tags |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX (tag tensorboard en el repo) |

## Arquitectura y entrenamiento

La familia CosyVoice emplea un modelo de lenguaje de audio que genera tokens discretos de habla a partir de texto, combinado con un módulo de flow matching para la síntesis de la forma de onda. La versión 3.0 introduce mejoras en consistencia de contenido, similitud de hablante y naturalidad prosódica respecto a CosyVoice 2.0, y está diseñada para síntesis multilingüe zero-shot en condiciones reales. Incluye normalización de texto sin frontend tradicional, inpainting de pronunciación (pinyin chino y fonemas CMU ingleses) y streaming bidireccional texto-entrada/audio-salida con latencia de hasta 150 ms.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens, la composición de los datos ni si hubo etapas de RLHF o DPO para este repositorio concreto. La familia oficial menciona en su hoja de ruta la publicación de un modelo RL (Fun-CosyVoice3-0.5B-2512_RL) y soporte de entrenamiento GRPO para CosyVoice2, pero la model card de este repositorio no detalla el proceso de ajuste para yoruba ni para el corpus OpenBible.

## Capacidades

- Síntesis de voz multilingüe zero-shot en 9 idiomas (chino, inglés, francés, español, japonés, coreano, italiano, ruso y alemán) y más de 18 dialectos o acentos chinos.
- Clonación de voz zero-shot multilingüe y cross-lingual a partir de audio de referencia.
- Control mediante instrucciones en lenguaje natural: idioma, dialecto, emoción, velocidad y volumen.
- Streaming bidireccional con latencia de hasta 150 ms.
- Inpainting de pronunciación para pinyin chino y fonemas CMU ingleses.
- Normalización de texto integrada (números, símbolos y formatos especiales) sin frontend tradicional.
- Conversión de voz (voice conversion) en la línea 25 Hz de CosyVoice-300M.
- No se documenta soporte de tool calling, agentes ni visión; es un modelo exclusivamente de texto a voz.

## Casos de uso

- Audiolibros y lectura de textos largos: el modelo puede narrar capítulos completos con control de velocidad y entonación mediante instrucciones, y su normalización de texto integrada evita errores en números y abreviaturas.
- Doblaje multilingüe: con clonación de voz zero-shot y soporte de 9 idiomas, permite generar versiones dobladas de un mismo contenido manteniendo la voz del hablante original.
- Asistentes de voz en tiempo real: el streaming bidireccional con latencia de hasta 150 ms lo hace adecuado para integraciones en agentes conversacionales donde la respuesta hablada debe llegar sin retardo perceptible.
- Accesibilidad y lectura de pantalla: síntesis de voz natural para aplicaciones de accesibilidad, con control de volumen y velocidad para usuarios con necesidades específicas.
- Generación de contenido para medios y publicidad: creación de locuciones con emociones y estilos controlados por instrucciones, reduciendo la dependencia de grabaciones humanas.
- Contenido religioso o educativo en yoruba: por el nombre del repositorio (OpenBible-Yoruba), podría emplearse para narrar textos bíblicos o material educativo en yoruba, aunque la model card no confirma el soporte de ese idioma.
- Integración en pipelines de producción con vLLM o TRT-LLM: la familia CosyVoice 3.0 incluye soporte de runtimes optimizados, lo que facilita el despliegue en servicios de TTS a escala.

## Benchmarks y rendimiento

Los datos de la model card corresponden a la familia Fun-CosyVoice3-0.5B-2512 y a modelos comparables, no específicamente a este repositorio. Se reproducen a continuación.

| Modelo | Open-Source | Tamano | test-zh CER (%) ↓ | test-zh Similitud (%) ↑ | test-en WER (%) ↓ | test-en Similitud (%) ↑ | test-hard CER (%) ↓ | test-hard Similitud (%) ↑ |
|---|---|---|---|---|---|---|---|---|
| Human | - | - | 1,26 | 75,5 | 2,14 | 73,4 | - | - |
| Seed-TTS | No | - | 1,12 | 79,6 | 2,25 | 76,2 | 7,59 | 77,6 |
| MiniMax-Speech | No | - | 0,83 | 78,3 | 1,65 | 69,2 | - | - |
| F5-TTS | Si | 0,3B | 1,52 | 74,1 | 2,00 | 64,7 | 8,67 | 71,3 |
| Spark TTS | Si | 0,5B | 1,2 | 66,0 | 1,98 | 57,3 | - | - |
| CosyVoice2 | Si | 0,5B | 1,45 | 75,7 | 2,57 | 65,9 | 6,83 | 72,4 |
| FireRedTTS2 | Si | 1,5B | 1,14 | 73,2 | 1,95 | 66,5 | - | - |
| Index-TTS2 | Si | 1,5B | 1,03 | 76,5 | 2,23 | 70,6 | 7,12 | 75,5 |
| VibeVoice-1.5B | Si | 1,5B | 1,16 | 74,4 | 3,04 | 68,9 | - | - |
| VibeVoice-Realtime | Si | 0,5B | - | - | 2,05 | 63,3 | - | - |
| HiggsAudio-v2 | Si | 3B | 1,50 | 74,0 | 2,44 | 67,7 | - | - |
| VoxCPM | Si | 0,5B | 0,93 | 77,2 | 1,85 | 72,9 | 8,87 | 73,0 |
| GLM-TTS | Si | 1,5B | 1,03 | 76,1 | - | - | - | - |
| GLM-TTS RL | Si | 1,5B | 0,89 | 76,4 | - | - | - | - |
| Fun-CosyVoice3-0.5B-2512 | Si | 0,5B | 1,21 | 78,0 | 2,24 | 71,8 | 6,71 | 75,8 |
| Fun-CosyVoice3-0.5B-2512_RL | Si | 0,5B | 0,81 | 77,4 | 1,68 | 69,5 | 5,44 | 75,0 |

No hay benchmarks específicos del repositorio CosyVoice-OpenBible-Yoruba ni evaluaciones en yoruba.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Para un modelo de 0,5B, la inferencia en fp16 requiere del orden de 1-2 GB de VRAM para los pesos, más el coste del módulo de flow matching y el códec de audio; el repositorio de 13,7 GB incluye múltiples artefactos y exportaciones.
- GPU recomendadas: no se especifican en la model card. Por tamaño, cabría en GPUs de consumo como RTX 3060, RTX 4070 o RTX 4090; para producción se mencionan runtimes optimizados (vLLM, TRT-LLM con Triton) que suelen desplegarse en A100, H100 o L40S.
- Cabe en GPU de consumo: sí, previsiblemente, dado el tamaño de 0,5B, aunque no se confirma con requisitos oficiales.
- Opciones de despliegue: scripts oficiales de CosyVoice (Python), FastAPI server y client, soporte de vLLM para CosyVoice2-0.5B, soporte de Triton TRT-LLM, y exportaciones ONNX presentes en este repositorio.
- Latencia y throughput: la familia declara latencia de hasta 150 ms en streaming bidireccional; no se publican cifras de throughput para este repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Streaming | Clonacion zero-shot | Disponibilidad |
|---|---|---|---|---|---|---|
| CosyVoice-OpenBible-Yoruba (este repo) | 0,5B (referencia) | 9 segun tags; yoruba no listado | Apache 2.0 | Si (familia) | Si (familia) | Hugging Face |
| Fun-CosyVoice3-0.5B-2512 | 0,5B | 9 + dialectos chinos | Apache 2.0 | Si, 150 ms | Si | Hugging Face, ModelScope |
| CosyVoice2-0.5B | 0,5B | Multiples | Apache 2.0 | Si | Si | Hugging Face, ModelScope |
| F5-TTS | 0,3B | Multiples | Abierta (no detallada aqui) | No disponible | Si | Hugging Face |
| VoxCPM | 0,5B | No disponible | Abierta | No disponible | Si | Hugging Face |

## Limitaciones y advertencias

- La model card no documenta el ajuste específico para yoruba ni para el corpus OpenBible; el soporte real de yoruba no está confirmado y los tags de idioma no lo incluyen.
- El repositorio tiene 0 descargas y 0 likes, sin evidencia de validación por la comunidad ni evaluación independiente.
- Riesgo de alucinación y errores de pronunciación en idiomas o dominios poco representados en el entrenamiento; la familia declara inpainting de pronunciación solo para pinyin chino y fonemas CMU ingleses.
- No se publican datos de sesgos, composición del dataset ni evaluaciones de robustez para este repositorio.
- Aunque la licencia es Apache 2.0, el uso comercial de voces clonadas puede estar sujeto a derechos de imagen y voz de los hablantes de referencia; se recomienda revisar la normativa aplicable.
- El tamaño del repositorio (13,7 GB) incluye artefactos adicionales (ONNX, tensorboard) que pueden no ser necesarios para inferencia; conviene seleccionar solo los pesos requeridos.
- La model card reproduce documentación de la familia CosyVoice y no describe cambios concretos de esta variante, por lo que el comportamiento real puede diferir del modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/multilingual-tts/CosyVoice-OpenBible-Yoruba
- Fun-CosyVoice3-0.5B-2512 en Hugging Face: https://huggingface.co/FunAudioLLM/Fun-CosyVoice3-0.5B-2512
- Fun-CosyVoice3-0.5B-2512 en ModelScope: https://www.modelscope.cn/models/FunAudioLLM/Fun-CosyVoice3-0.5B-2512
- CosyVoice2-0.5B en Hugging Face: https://huggingface.co/FunAudioLLM/CosyVoice2-0.5B
- CosyVoice2-0.5B en ModelScope: https://www.modelscope.cn/models/iic/CosyVoice2-0.5B
- CosyVoice-300M en Hugging Face: https://huggingface.co/FunAudioLLM/CosyVoice-300M
- CosyVoice-300M en ModelScope: https://www.modelscope.cn/models/iic/CosyVoice-300M
- Repositorio GitHub de CosyVoice: https://github.com/FunAudioLLM/CosyVoice
- Demos de CosyVoice 3.0: https://funaudiollm.github.io/cosyvoice3/
- Demos de CosyVoice 2.0: https://funaudiollm.github.io/cosyvoice2/
- Demos de CosyVoice 1.0: https://fun-audio-llm.github.io
- Paper de Fun-CosyVoice 3.0: https://arxiv.org/abs/2505.17589
- Paper de CosyVoice 2.0: https://arxiv.org/abs/2412.10117
- Paper de CosyVoice 1.0: https://funaudiollm.github.io/pdf/CosyVoice_v1.pdf
- Conjunto de evaluación CV3-Eval: https://github.com/FunAudioLLM/CV3-Eval
