# moonbox-dev/Fun-CosyVoice3-0.5B-2512-TensorRT

## Resumen

Fun-CosyVoice3-0.5B-2512-TensorRT es una compilación a motores TensorRT del modelo de síntesis de voz CosyVoice 3 (Fun-CosyVoice3-0.5B-2512), desarrollado originalmente por FunAudioLLM y empaquetado por moonbox-dev para GPUs NVIDIA RTX. El modelo base es un generador de voz de 0,5 mil millones de parámetros que clona una voz a partir de unos pocos segundos de audio de referencia y su transcripción, con soporte para chino, inglés y otros idiomas, y salida a 24 kHz.

La relevancia de esta ficha concreta no está en el modelo lingüístico subyacente, sino en el formato de despliegue: motores TensorRT compilados con compatibilidad de hardware (Ampere y posteriores: RTX 30, 40 y 50) y de versión (cualquier TensorRT 10.x desde 10.13 mediante el runtime ligero), de modo que no es necesario recompilar para cada GPU. El paquete incluye un runner en numpy con Polygraphy que evita depender de PyTorch en tiempo de inferencia.

El repositorio ocupa 4,7 GB e incluye los motores de cada componente del pipeline (tokenizador de habla, encoder de flujo, estimador de flujo, HiFiT, embeddings de texto y habla, decoder dividido en dos motores, etc.), junto con scripts de orquestación y ficheros auxiliares (mel filterbanks, ruido de flujo, tokenizador). La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline TTS de CosyVoice 3 (modelo autorregresivo de habla + flow matching + vocoder HiFiT), compilado a motores TensorRT |
| Parametros totales | 0,5 mil millones (modelo base Fun-CosyVoice3-0.5B-2512) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16 (unica precision publicada en el repo) |
| Idiomas soportados | chino, ingles y otros (la model card menciona "Chinese, English and more"); lista completa no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | motores TensorRT (.engine), ficheros .npy/.npz auxiliares, tokenizer.json; no incluye safetensors ni GGUF |
| Frecuencia de muestreo de salida | 24 kHz |
| Compatibilidad de hardware | Ampere y posteriores (RTX 30, 40 y 50 series) |
| Compatibilidad de runtime | TensorRT 10.x desde 10.13 (runtime ligero) |
| Tamano del repo | 4,7 GB |
| Libreria | tensorrt |

## Arquitectura y entrenamiento

El modelo base CosyVoice 3 es un sistema de síntesis de voz por clonación que combina un modelo autorregresivo de tokens de habla con un módulo de flow matching y un vocoder HiFiT para generar la forma de onda a 24 kHz. El pipeline empaquetado aquí descompone ese sistema en motores independientes: `speech_tokenizer_v3.engine` (tokenizador de habla), `text_embed.engine` y `speech_embed.engine` (embeddings), `lm_head.engine`, `flow_encoder.engine`, `flow_estimator.engine`, `hift.engine` (vocoder) y dos motores de decoder (`decoder_0.engine`, `decoder_1.engine`) descritos por `decoder_split.json`. Se incluyen además `campplus.engine` (embedding de locutor) y `f0_predictor.npz` (predicción de F0).

La compilación se ha hecho con compatibilidad de hardware y de versión, lo que implica una ligera pérdida de velocidad frente a un motor compilado para una GPU concreta, a cambio de no requerir recompilación. El runner (`trt_runner.py`) usa únicamente TensorRT, Polygraphy y numpy, sin PyTorch. No se detallan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO); la model card del autor de esta compilación no los reproduce y remite al modelo original FunAudioLLM/Fun-CosyVoice3-0.5B-2512.

## Capacidades

- Síntesis de voz (text-to-speech) a 24 kHz.
- Clonación de voz zero-shot a partir de unos pocos segundos de audio de referencia y su transcripción.
- Multilingüe: chino, inglés y otros idiomas (lista completa no disponible).
- Predicción de F0 (tono) integrada mediante `f0_predictor.npz`.
- Embedding de locutor mediante CampPlus para preservar la identidad de la voz.
- Inferencia sin PyTorch: el runner solo necesita TensorRT, Polygraphy y numpy.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio de entrada más allá de la referencia de clonación, ni modo de razonamiento.

## Casos de uso

- Clonación de voz para doblaje y localización: a partir de unos segundos de audio de referencia y su transcripción, el modelo genera habla en la voz del locutor original, lo que permite doblar contenido a otros idiomas manteniendo el timbre.
- Audiolibros y narración automatizada: el pipeline acepta texto y una referencia de voz para producir narración a 24 kHz; el RTF de 0,37-0,38 en fp16 permite generar audio más rápido que en tiempo real en GPUs RTX.
- Asistentes de voz en aplicaciones de escritorio: al no requerir PyTorch en inferencia, el paquete se integra en aplicaciones ligeras que solo despliegan el runtime de TensorRT y numpy.
- Generación de voces para videojuegos y contenido interactivo: la clonación zero-shot permite crear voces de personajes a partir de muestras cortas sin entrenamiento adicional.
- Accesibilidad: conversión de texto a voz personalizada con la voz del propio usuario a partir de una grabación breve, útil en sistemas de comunicación aumentativa.
- Prototipado en GPUs de consumo: los motores están compilados para RTX 30, 40 y 50, lo que permite desplegar el pipeline completo en estaciones de trabajo con GPU de gama consumer sin recompilar.
- Producción de contenido multilingüe: la combinación de clonación de voz y soporte de chino e inglés facilita generar versiones de un mismo contenido en varios idiomas con la misma identidad vocal.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden a la build fp16 y comparan con una build ONNX fp16. Los valores se presentan como pares (probablemente por dos condiciones de evaluación, no especificadas en la información disponible).

| Metrica | TensorRT fp16 | ONNX fp16 |
|---|---|---|
| WER | 1,2 % | 0,0 % |
| CER | 0,65 % | 0,0 % |
| Similitud de locutor | 0,967 / 0,959 | 0,972 / 0,956 |
| DNSMOS | 3,22 / 2,92 | 3,29 / 2,80 |
| RTF | 0,37-0,38 | 0,46-0,48 |
| Memoria | 4,7 GB | 3,1 GB |

No se han publicado en la información disponible resultados de benchmarks estándar de TTS (por ejemplo, MMLU, HumanEval o GSM8K no aplican; para TTS serían relevantes MOS, WER/CER sobre corpus de referencia y similitud de locutor, que aquí solo se dan de forma agregada) frente a otros modelos de la categoría.

## Requisitos de hardware

- VRAM estimada: el pipeline fp16 ocupa 4,7 GB según la model card (frente a 3,1 GB de la build ONNX). Es una cifra de memoria del pipeline, no un desglose por motor.
- GPU compatibles: Ampere y posteriores, es decir, RTX 30, 40 y 50 series, además de GPUs de datacenter de esas generaciones (A100, H100) por compatibilidad de arquitectura.
- Cabe en GPU consumer: sí, en RTX 30/40/50 con al menos ~5 GB de VRAM libre para el pipeline fp16.
- Despliegue: runtime TensorRT 10.x desde 10.13 mediante `tensorrt-cu12` y `tensorrt-lean-cu12`, más Polygraphy y numpy. No se soportan vLLM, llama.cpp, Ollama ni TGI para este paquete, que es específico de TensorRT.
- Latencia y throughput: RTF de 0,37-0,38 en fp16, lo que equivale a generar aproximadamente 2,6-2,7 segundos de audio por segundo de cómputo. La compilación con compatibilidad de hardware y versión implica una ligera penalización de velocidad frente a un motor específico para una GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Fun-CosyVoice3-0.5B-2512-TensorRT (este) | 0,5 B | no disponible | chino, ingles y otros | Apache 2.0 | motores TensorRT fp16 | Compilado para RTX 30/40/50, sin PyTorch en inferencia |
| FunAudioLLM/Fun-CosyVoice3-0.5B-2512 (base) | 0,5 B | no disponible | chino, ingles y otros | Apache 2.0 | safetensors (presumiblemente) | Modelo original; requiere el stack de FunAudioLLM |
| Build ONNX fp16 (mencionada en la model card) | 0,5 B | no disponible | chino, ingles y otros | no disponible | ONNX fp16 | RTF 0,46-0,48, 3,1 GB, WER/CER 0,0 % en la evaluacion reportada |

No se dispone en la información proporcionada de comparaciones con otros sistemas TTS de clonación de voz (por ejemplo, XTTS, F5-TTS o similares), por lo que la comparativa se limita a las variantes del propio modelo.

## Limitaciones y advertencias

- Solo se publica precisión fp16; no hay motores int8 ni fp32 en el repositorio.
- La compilación prioriza compatibilidad sobre velocidad: un motor compilado para una GPU concreta sería más rápido.
- Los motores están limitados a Ampere y posteriores; no funcionan en GPUs anteriores (Turing, Pascal) ni en hardware no NVIDIA.
- El paquete no incluye safetensors ni GGUF, por lo que no es utilizable con llama.cpp, Ollama, vLLM ni TGI.
- La model card reporta WER y CER peores que la build ONNX (1,2 %/0,65 % frente a 0,0 %/0,0 %) y un DNSMOS ligeramente inferior en una de las dos condiciones (2,92 frente a 2,80 en la otra), lo que sugiere una degradación de calidad medible frente a la referencia ONNX.
- El consumo de memoria es mayor que la build ONNX (4,7 GB frente a 3,1 GB).
- Riesgo de alucinación y artefactos de audio: no se documentan en la información disponible; en TTS el riesgo se traduce en prosodia incorrecta, pronunciación errónea o inestabilidad en voces clonadas, pero no hay datos publicados aquí.
- Sesgos: no se documentan sesgos conocidos en la información disponible; al ser un modelo multilingüe entrenado con datos no descritos, pueden existir sesgos de acento, género o idioma no evaluados.
- La clonación de voz plantea riesgos de suplantación de identidad y uso indebido; la licencia Apache 2.0 no impone restricciones de uso, por lo que la responsabilidad ética y legal recae en el desplegador.
- La lista completa de idiomas soportados no está disponible; la model card solo menciona chino, inglés y "más".
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicación reciente y sin validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/moonbox-dev/Fun-CosyVoice3-0.5B-2512-TensorRT
- Modelo base: https://huggingface.co/FunAudioLLM/Fun-CosyVoice3-0.5B-2512
- Paper referenciado (arXiv:2505.17589): https://arxiv.org/abs/2505.17589
- Paper referenciado (arXiv:2412.10117): https://arxiv.org/abs/2412.10117
- Paper referenciado (arXiv:2407.05407): https://arxiv.org/abs/2407.05407
- Runtime TensorRT (instalación): `pip install "tensorrt-cu12>=10.13,<11" "tensorrt-lean-cu12>=10.13,<11" polygraphy numpy`
