# kattmedsvans/CosyVoice2-0.5B

## Resumen

CosyVoice2-0.5B es un modelo de síntesis de voz (text-to-speech) basado en modelos de lenguaje de gran tamano, desarrollado originalmente por FunAudioLLM (Alibaba) y redistribuido en este repositorio por el usuario kattmedsvans. El modelo resuelve el problema de la síntesis de voz multilingüe zero-shot con clonación de voz, es decir, generar audio en la voz de un hablante a partir de unos pocos segundos de referencia, sin necesidad de reentrenamiento. La versión 2.0 introduce una representación de tokens a 25 Hz y soporte de streaming bidireccional (entrada de texto y salida de audio simultáneas) con latencias de hasta 150 ms.

Con 0,5B parámetros, el modelo es lo suficientemente pequeno para ejecutarse en GPU de consumo, lo que lo hace relevante para despliegues en producción de asistentes de voz, audiolibros y sistemas de atención al cliente. El repositorio incluye pesos en safetensors y ONNX, y una licencia Apache 2.0 permisiva para uso comercial. La model card también referencia la versión más reciente Fun-CosyVoice 3.0, que mejora la consistencia de contenido y la similitud de hablante respecto a esta versión 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLM-based TTS (modelo autorregresivo de tokens de audio con flow matching) |
| Parametros totales | 0,5B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors y ONNX) |
| Idiomas soportados | zh, en, fr, es, ja, ko, it, ru, de |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

CosyVoice2-0.5B es un sistema TTS basado en un modelo de lenguaje autorregresivo que genera tokens de audio a 25 Hz. El pipeline combina un LLM que predice tokens de habla con un módulo de flow matching para la síntesis de la forma de onda, y utiliza una representación de tokens de audio de 25 Hz introducida en la versión 2.0. La arquitectura soporta streaming bidireccional: tanto la entrada de texto como la salida de audio pueden fluir de forma incremental, lo que permite latencias de hasta 150 ms con caché KV y atención SDPA para optimizar el factor de tiempo real (RTF).

El entrenamiento incluye soporte para flow matching, Repetition Aware Sampling (RAS) para estabilidad en la inferencia del LLM y, según la hoja de ruta del proyecto, soporte de entrenamiento GRPO (refuerzo con preferencias) anadido en agosto de 2025. La model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset. La versión 2.0 se publicó en diciembre de 2024 con representación de 25 Hz, y en mayo de 2025 se anadió soporte para vLLM.

## Capacidades

- Síntesis de voz multilingüe en 9 idiomas: chino, inglés, francés, español, japonés, coreano, italiano, ruso y alemán.
- Clonación de voz zero-shot, tanto multilingüe como cross-lingual (usar una voz de un idioma para hablar otro).
- Soporte de más de 18 dialectos y acentos del chino (cantonés, minnan, sichuanés, dongbei, shanxi, shanghai, tianjin, shandong, etc.).
- Streaming bidireccional de texto y audio con latencia de hasta 150 ms.
- Control por instrucciones: idioma, dialecto, emoción, velocidad y volumen.
- Normalización de texto integrada (números, símbolos especiales y formatos diversos) sin módulo frontend tradicional.
- Soporte de pronunciation inpainting con pinyin chino y fonemas CMU ingleses (funcionalidad documentada para la versión 3.0).
- Conversión de voz (voice conversion) disponible en la línea CosyVoice-300M de septiembre de 2024.
- Inferencia acelerada con vLLM, TensorRT-LLM y Triton (soporte anadido por contribución de NVIDIA en agosto de 2025).

## Casos de uso

- Asistentes de voz en tiempo real: el streaming bidireccional con latencia de 150 ms permite integrar el modelo en agentes conversacionales donde el usuario espera respuesta inmediata, manteniendo la coherencia de la voz del hablante a lo largo de la conversación.
- Audiolibros y narración multilingüe: con 9 idiomas y clonación zero-shot, se puede generar un audiolibro completo en la voz del autor a partir de una muestra corta, cambiando de idioma sin reentrenar.
- Atención al cliente automatizada: el control por instrucciones de emoción, velocidad y volumen permite adaptar el tono de la respuesta según el contexto de la llamada, y la normalización de texto integrada evita errores al leer números de pedido o importes.
- Doblaje y localización de contenido: la clonación cross-lingual permite mantener la voz del actor original al doblar a otro idioma, reduciendo costes frente a contratar voces nuevas por idioma.
- Generación de voces para videojuegos y animación: los 18+ dialectos chinos y el control de emoción permiten crear variantes de personajes sin grabar a actores para cada acento.
- Sistemas de accesibilidad: lectura de texto en voz alta para personas con discapacidad visual, con la posibilidad de clonar la voz de un familiar o cuidador para aumentar la familiaridad.
- Prototipado de interfaces de voz: el tamano de 0,5B y el soporte de ONNX permiten ejecutar el modelo en equipos de desarrollo sin GPU dedicada para iterar rápidamente en el diseno de la experiencia de voz.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa de la versión Fun-CosyVoice3-0.5B-2512 (no de CosyVoice2-0.5B, aunque esta última aparece como fila de comparación). Los datos disponibles son:

| Modelo | Open-source | Tamano | test-zh CER (%) ↓ | test-zh Similitud hablante (%) ↑ | test-en WER (%) ↓ | test-en Similitud hablante (%) ↑ | test-hard CER (%) ↓ | test-hard Similitud hablante (%) ↑ |
|---|---|---|---|---|---|---|---|---|
| Humano | - | - | 1,26 | 75,5 | 2,14 | 73,4 | - | - |
| Seed-TTS | No | - | 1,12 | 79,6 | 2,25 | 76,2 | 7,59 | 77,6 |
| MiniMax-Speech | No | - | 0,83 | 78,3 | 1,65 | 69,2 | - | - |
| F5-TTS | Sí | 0,3B | 1,52 | 74,1 | 2,00 | 64,7 | 8,67 | 71,3 |
| Spark TTS | Sí | 0,5B | 1,20 | 66,0 | 1,98 | 57,3 | - | - |
| CosyVoice2 | Sí | 0,5B | 1,45 | 75,7 | 2,57 | 65,9 | 6,83 | 72,4 |
| FireRedTTS2 | Sí | 1,5B | 1,14 | 73,2 | 1,95 | 66,5 | - | - |
| Index-TTS2 | Sí | 1,5B | 1,03 | 76,5 | 2,23 | 70,6 | 7,12 | 75,5 |
| VibeVoice-1.5B | Sí | 1,5B | 1,16 | 74,4 | 3,04 | 68,9 | - | - |
| VibeVoice-Realtime | Sí | 0,5B | - | - | 2,05 | 63,3 | - | - |
| HiggsAudio-v2 | Sí | 3B | 1,50 | 74,0 | 2,44 | 67,7 | - | - |
| VoxCPM | Sí | 0,5B | 0,93 | 77,2 | 1,85 | 72,9 | 8,87 | 73,0 |
| GLM-TTS | Sí | 1,5B | 1,03 | 76,1 | - | - | - | - |
| GLM-TTS RL | Sí | 1,5B | 0,89 | 76,4 | - | - | - | - |
| Fun-CosyVoice3-0.5B-2512 | Sí | 0,5B | 1,21 | 78,0 | 2,24 | 71,8 | 6,71 | 75,8 |
| Fun-CosyVoice3-0.5B-2512_RL | Sí | 0,5B | 0,81 | 77,4 | 1,68 | 69,5 | 5,44 | 75,0 |

No se han publicado resultados de benchmarks específicos de CosyVoice2-0.5B en la información disponible, aunque aparece como fila comparativa en la tabla anterior.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 0,5B parámetros, la inferencia en fp16 requiere aproximadamente 1-2 GB de VRAM para los pesos, más el overhead del runtime de audio (valores orientativos, no confirmados en la documentación).
- GPU recomendadas: no disponible. El soporte de vLLM, TensorRT-LLM y Triton sugiere compatibilidad con GPU NVIDIA de datacenter (A100, H100) y de consumo (RTX 4090).
- Compatibilidad con GPU de consumo: previsiblemente sí, dado el tamano de 0,5B y el soporte de ONNX, pero no se confirma en la documentación.
- Opciones de despliegue: vLLM (soporte anadido en mayo de 2025), TensorRT-LLM y Triton (soporte anadido en agosto de 2025), servidor FastAPI y cliente (disponible desde julio de 2024), y pesos ONNX para despliegue en entornos sin PyTorch.
- Latencia y throughput: latencia de hasta 150 ms en modo streaming bidireccional, según la model card. No se proporcionan cifras de throughput.

## Comparativa con modelos similares

| Modelo | Tamano | Idiomas | Licencia | Open-source | CER test-zh (%) | Similitud hablante test-zh (%) |
|---|---|---|---|---|---|---|
| CosyVoice2-0.5B | 0,5B | 9 | Apache 2.0 | Sí | 1,45 | 75,7 |
| F5-TTS | 0,3B | no disponible | no disponible | Sí | 1,52 | 74,1 |
| Spark TTS | 0,5B | no disponible | no disponible | Sí | 1,20 | 66,0 |
| VibeVoice-Realtime | 0,5B | no disponible | no disponible | Sí | - | - |
| VoxCPM | 0,5B | no disponible | no disponible | Sí | 0,93 | 77,2 |

CosyVoice2-0.5B se posiciona en la gama de 0,5B con 9 idiomas soportados, una cobertura superior a la de los comparables de la tabla (cuyos idiomas no se detallan). En CER para chino, VoxCPM (0,93) y Spark TTS (1,20) obtienen mejores resultados que CosyVoice2 (1,45), mientras que CosyVoice2 supera a Spark TTS en similitud de hablante (75,7 frente a 66,0) y queda por debajo de VoxCPM (77,2). La versión 3.0 de CosyVoice mejora estos números (CER 1,21 en base y 0,81 en RL).

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible. Al ser un modelo entrenado principalmente con datos en chino e inglés, el rendimiento en los otros 7 idiomas puede ser inferior.
- Riesgo de alucinación: en TTS, el riesgo se manifiesta como errores de pronunciación, omisiones o repeticiones de texto. La model card menciona Repetition Aware Sampling (RAS) para mitigar inestabilidad en la inferencia del LLM, pero no cuantifica la tasa de errores.
- Limitaciones de contexto: no se especifica la longitud máxima de texto de entrada. El streaming bidireccional sugiere que el modelo procesa texto de forma incremental, pero no se detalla el límite.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución. No se identifican restricciones adicionales en la información disponible.
- Caveats para producción: el repositorio tiene solo 5 descargas y 0 likes, lo que sugiere que es una réplica no oficial del modelo original de FunAudioLLM. Se recomienda verificar la integridad de los pesos frente al repositorio oficial FunAudioLLM/CosyVoice2-0.5B antes de usarlo en producción. La model card recomienda descargar también el recurso CosyVoice-ttsfrd para una mejor normalización de texto.
- La clonación de voz plantea riesgos de uso indebido (suplantación de identidad, deepfakes de audio); no se documentan mecanismos de marca de agua o detección en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kattmedsvans/CosyVoice2-0.5B
- Repositorio oficial CosyVoice2-0.5B: https://huggingface.co/FunAudioLLM/CosyVoice2-0.5B
- Repositorio oficial Fun-CosyVoice3-0.5B-2512: https://huggingface.co/FunAudioLLM/Fun-CosyVoice3-0.5B-2512
- ModelScope CosyVoice2-0.5B: https://www.modelscope.cn/models/iic/CosyVoice2-0.5B
- ModelScope Fun-CosyVoice3-0.5B-2512: https://www.modelscope.cn/models/FunAudioLLM/Fun-CosyVoice3-0.5B-2512
- Repositorio GitHub: https://github.com/FunAudioLLM/CosyVoice
- Paper CosyVoice 2.0: https://arxiv.org/abs/2412.10117
- Paper Fun-CosyVoice 3.0: https://arxiv.org/abs/2505.17589
- Paper CosyVoice 1.0: https://arxiv.org/abs/2407.05407
- Demos CosyVoice 2.0: https://funaudiollm.github.io/cosyvoice2/
- Demos Fun-CosyVoice 3.0: https://funaudiollm.github.io/cosyvoice3/
- Demos CosyVoice 1.0: https://fun-audio-llm.github.io
- Conjunto de evaluación CV3-Eval: https://github.com/FunAudioLLM/CV3-Eval
