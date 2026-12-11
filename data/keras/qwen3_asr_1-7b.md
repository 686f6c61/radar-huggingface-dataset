# keras/qwen3_asr_1.7b

## Resumen

Qwen3-ASR 1.7B es un modelo denso de audio-lenguaje de tipo decoder causal, desarrollado por el equipo Qwen de Alibaba Cloud, especializado en reconocimiento automatico del habla (ASR) e identificacion del idioma hablado. Se construye sobre Qwen3-Omni y combina un codificador de audio con un decoder de texto denso Qwen3 para convertir audio hablado en transcripciones limpias y puntuadas, abarcando idiomas, acentos y dialectos de todo el mundo.

La version publicada por el equipo de Keras (keras/qwen3_asr_1.7b) es un port a KerasHub del checkpoint oficial Qwen/Qwen3-ASR-1.7B, con 2.040 millones de parametros. Permite transcripcion en una sola llamada mediante `generate()` y ajuste fino con `fit()`, incluyendo adaptacion con LoRA sobre el backbone. La familia incluye un preset compacto de 782,43 millones de parametros (qwen3_asr_0.6b) orientado a alto rendimiento y baja latencia.

El modelo es relevante porque ofrece pesos abiertos (Apache 2.0) para una tarea tradicionalmente dominada por APIs cerradas, con deteccion automatica de idioma y transcripcion puntuada en un unico paso generativo. Su integracion en KerasHub facilita el despliegue en entornos JAX, TensorFlow y PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder causal denso audio-lenguaje (codificador de audio + decoder de texto Qwen3), basado en Qwen3-Omni |
| Parametros totales | 2,04B (2.040 millones) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Multiples idiomas, acentos y dialectos (deteccion automatica o idioma objetivo por prompt); lista concreta no disponible |
| Licencia | Apache 2.0 (pesos); codigo Keras Apache 2.0 |
| Formato de pesos | Pesos Keras/KerasHub (no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de decoder causal denso que empareja un codificador de audio con un decoder de texto Qwen3. El audio de entrada se convierte en caracteristicas mel-espectrograma mediante `Qwen3ASRAudioConverter`, que se proyectan al espacio del decoder para generar la transcripcion de forma autorregresiva. La generacion por defecto identifica primero el idioma hablado y despues emite la transcripcion puntuada; con `strip_prompt=True` se devuelve solo la respuesta generada.

El entrenamiento se apoya en Qwen3-Omni como base, aunque la model card no detalla el numero de tokens, la composicion del dataset ni si hubo etapas de RLHF o DPO. El decodificador por defecto es greedy, con opcion de muestreo nucleus (Top-P). Se soporta ajuste fino con LoRA sobre el backbone para adaptar el modelo a terminologia, acentos o condiciones acusticas especificas.

## Capacidades

- Reconocimiento automatico del habla (ASR) multilingue con transcripciones puntuadas.
- Identificacion automatica del idioma hablado, o seguimiento de un idioma objetivo indicado en el prompt.
- Procesamiento por lotes de clips de distinta duracion en una sola llamada.
- Entrada de audio mono a 16 kHz en formato float32 (waveform 1D).
- Generacion de texto condicionada por audio mediante decoder causal.
- Decodificacion configurable: greedy por defecto o muestreo nucleus (Top-P con temperatura).
- Ajuste fino con LoRA y `fit()` para dominios especializados.
- Inspeccion de caracteristicas mel-espectrograma y de token IDs mediante el conversor de audio y el tokenizador.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de vision o audio mas alla del ASR: no disponible.

## Casos de uso

- Transcripcion de reuniones y actas: el modelo convierte audio de reuniones en texto puntuado con deteccion automatica de idioma, adecuado para equipos multilingues.
- Subtitulado y generacion de transcripciones para contenido audiovisual: procesa lotes de clips de distinta duracion en una sola llamada, lo que simplifica pipelines de postproduccion.
- Atencion al cliente y centros de contacto: transcripcion de llamadas grabadas para analitica, con adaptacion por LoRA a vocabulario sectorial.
- Documentacion clinica o legal dictada: el ajuste fino con LoRA permite adaptar el modelo a terminologia especializada y acentos concretos.
- Sistemas de notas de voz y asistentes de productividad: transcripcion rapida de audios cortos con el preset compacto o el de 1.7B segun el presupuesto de latencia.
- Investigacion en ASR y linguistica: evaluacion de rendimiento en idiomas, acentos y dialectos, y experimentacion con tecnicas de adaptacion.
- Pipelines de datos para entrenamiento de otros modelos: conversion masiva de audio a texto para generar corpus etiquetados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 2,04B parametros, en precision completa (fp32) rondaria los 8 GB y en fp16/bf16 unos 4 GB, sin contar el codificador de audio ni el overhead de activaciones.
- GPU recomendadas: no especificadas en la model card; por tamano, una GPU consumer de gama alta (RTX 4090, 24 GB) o profesional (A100, H100) cubriria la inferencia en fp16/bf16.
- Cabe en GPU consumer: previsiblemente si en tarjetas con 8-16 GB en fp16, aunque no se confirma en la documentacion.
- Opciones de despliegue: KerasHub con backend JAX, TensorFlow o PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3-ASR 1.7B (este modelo) | 2,04B | No disponible | Apache 2.0 | Pesos abiertos en Hugging Face (KerasHub) |
| Qwen3-ASR 0.6B | 782,43M | No disponible | Apache 2.0 | Pesos abiertos en Hugging Face (KerasHub) |
| Whisper large-v3 (OpenAI) | ~1,55B | No disponible | MIT | Pesos abiertos en Hugging Face |
| Otros modelos ASR comparables | No disponible | No disponible | No disponible | No disponible |

La comparativa de rendimiento entre estos modelos no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo.
- Riesgo de alucinacion inherente a los modelos generativos: puede producir transcripciones plausibles pero incorrectas en audio ruidoso o con acentos poco representados.
- No se especifica la lista concreta de idiomas soportados ni la cobertura por dialecto.
- No se detalla la longitud de contexto del decoder, lo que limita la planificacion de audios largos.
- El rendimiento en dominios especializados puede requerir ajuste fino con LoRA.
- La licencia de los pesos es Apache 2.0, lo que permite uso comercial; el codigo Keras tambien es Apache 2.0. Verificar terminos de la model card oficial de Qwen para cualquier restriccion adicional.
- El port a KerasHub puede no replicar exactamente el comportamiento del checkpoint original de Qwen; conviene validar en produccion.
- No se documentan opciones de cuantizacion ni formatos GGUF, lo que limita el despliegue en entornos de bajos recursos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/keras/qwen3_asr_1.7b
- Model card oficial Qwen3-ASR-1.7B: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Repositorio Qwen3-ASR en GitHub: https://github.com/QwenLM/Qwen3-ASR
- Licencia Apache 2.0 de Qwen3-ASR: https://github.com/QwenLM/Qwen3-ASR/blob/main/LICENSE
- Guia de inicio de KerasHub: https://keras.io/guides/keras_hub/getting_started/
- Guia de publicacion de modelos KerasHub: https://keras.io/guides/keras_hub/upload/
- Licencia de KerasHub: https://github.com/keras-team/keras-hub/blob/master/LICENSE
