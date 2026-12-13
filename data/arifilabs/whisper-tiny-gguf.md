# ArifiLabs/Whisper-Tiny-GGUF

## Resumen

Whisper-Tiny-GGUF es una conversión a formato GGUF del modelo de reconocimiento automático de voz openai/whisper-tiny, publicada por ArifiLabs. El modelo original es un transformer encoder-decoder de OpenAI entrenado para transcripción y traducción de voz a texto, y esta versión empaqueta sus pesos en cuantizaciones Q5_0, Q8_0 y F16 para su uso con el motor llama-voice.cpp, una implementación nativa en C++20 sobre ggml que elimina la dependencia de Python y de frameworks como PyTorch.

Con 37,7 millones de parámetros y un tamaño de repositorio de 0,2 GB, la variante Q5_0 ocupa solo 36,9 MiB, lo que permite ejecutar reconocimiento de voz local en placas de placa única con 2-4 GB de RAM y en contenedores Docker solo-CPU. El modelo soporta 99 idiomas en la práctica según la model card, aunque los metadatos declaran 12 idiomas principales, y ofrece transcripción, traducción y exportación de marcas de tiempo en formato SRT y VTT.

Su relevancia actual reside en la combinación de licencia MIT, huella mínima y despliegue sin dependencias pesadas, lo que lo hace adecuado para dispositivos embebidos, edge computing y entornos con requisitos estrictos de privacidad donde no se puede enviar audio a la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | 37.776.720 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s por defecto en Whisper) |
| Tipos de cuantizacion | Q5_0, Q8_0, F16 |
| Idiomas soportados | 99 idiomas segun model card; metadatos declaran en, es, fr, de, it, pt, zh, ja, ko, ar, hi, ru |
| Licencia | MIT |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Whisper de OpenAI: un encoder-decoder transformer con atención multi-cabeza, diseñado para procesar espectrogramas de audio de 30 segundos y generar texto de forma autorregresiva. Whisper-tiny es la variante más pequeña de la familia, con 4 capas en encoder y decoder, dimensión de modelo de 384 y 6 cabezas de atención. Los detalles de entrenamiento (número de tokens, composición del dataset, uso de RLHF) no están disponibles en la información proporcionada, aunque se sabe que Whisper se entrenó con 680.000 horas de audio débilmente supervisado según la documentación original de OpenAI.

La innovación principal de esta publicación no es arquitectónica sino de empaquetado: la conversión a GGUF para llama-voice.cpp permite ejecución nativa en CPU sin Python ni PyTorch, con soporte para exportación de subtítulos SRT y VTT con marcas de tiempo. No se documentan técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Reconocimiento automático de voz (ASR) multilingüe en 99 idiomas según la model card.
- Traducción de voz a texto en inglés desde los idiomas soportados.
- Exportación de transcripciones con marcas de tiempo en formato SRT y VTT.
- Ejecución en CPU sin Python ni dependencias de frameworks de deep learning.
- Despliegue en contenedores Docker solo-CPU y en placas de placa única con 2-4 GB de RAM.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.
- No se documentan capacidades de visión, audio generativo ni modo thinking.

## Casos de uso

- Subtitulado automático en dispositivos embebidos: el modelo puede transcribir audio y generar archivos SRT o VTT directamente en una Raspberry Pi o placa similar con 2-4 GB de RAM, gracias a su huella de 36,9 MiB en Q5_0.
- Transcripción privada en local: al ejecutarse íntegramente en CPU sin conexión, es adecuado para entornos sanitarios, legales o industriales donde el audio no puede salir del dispositivo.
- Contenedores Docker ligeros: su naturaleza GGUF y la ausencia de Python permiten integrarlo en imágenes Docker mínimas para pipelines de transcripción por lotes.
- Prototipado rápido de ASR: sirve como línea base para validar flujos de reconocimiento de voz antes de escalar a modelos mayores como Cohere-Transcribe-2.0-Nano.
- Traducción de voz a inglés en kioscos o terminales de bajo consumo: el modelo puede traducir audio de los idiomas soportados a texto en inglés en tiempo real en hardware modesto.
- Indexación de audio para búsqueda: la transcripción con marcas de tiempo permite generar índices buscables de archivos de audio o vídeo en sistemas con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona que para los 14 idiomas principales existe una alternativa de mayor precisión (Cohere-Transcribe-2.0-Nano-GGUF) con 38,9x tiempo real en CPU y 56,4x en Vulkan, pero no se aportan métricas de WER ni de latencia para Whisper-Tiny-GGUF.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en modo CPU; en GPU, menos de 1 GB para todas las cuantizaciones.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria; no se documentan requisitos específicos.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en iGPU.
- RAM mínima: 2-4 GB según la model card para placas de placa única.
- Opciones de despliegue: llama-voice.cpp (motor oficial), con CLI `llama-voice-cli`; no se documenta soporte de vLLM, llama.cpp estándar, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Whisper-Tiny-GGUF (ArifiLabs) | 37,7 M | no disponible | 99 (12 en metadatos) | MIT | GGUF |
| openai/whisper-tiny | 37,7 M | no disponible | 99 | MIT | safetensors, PyTorch |
| Cohere-Transcribe-2.0-Nano-GGUF (ArifiLabs) | no disponible | no disponible | 14 principales | no disponible | GGUF (273 MiB Q4_K) |

La alternativa de ArifiLabs Cohere-Transcribe-2.0-Nano ofrece mayor precisión en 14 idiomas principales a costa de un tamaño 7,4 veces mayor (273 MiB frente a 36,9 MiB) y un consumo de recursos superior. Whisper-Tiny-GGUF sigue siendo la opción más ligera para despliegues con restricciones extremas de memoria.

## Limitaciones y advertencias

- Precisión limitada: al ser la variante tiny de Whisper, su tasa de error es notablemente superior a modelos mayores; la propia model card recomienda Cohere-Transcribe-2.0-Nano para los 14 idiomas principales.
- Riesgo de alucinación: Whisper puede generar texto plausible en segmentos de silencio o ruido, un comportamiento conocido en la familia.
- Idiomas: aunque la model card declara 99 idiomas, los metadatos solo listan 12; el rendimiento en idiomas no listados puede ser deficiente.
- Contexto de audio: ventana de 30 segundos por segmento, lo que limita la transcripción de audio largo sin segmentación previa.
- Licencia MIT: permite uso comercial sin restricciones, pero el usuario debe verificar el cumplimiento de la licencia del modelo base openai/whisper-tiny.
- Ecosistema: solo se documenta compatibilidad con llama-voice.cpp; no hay garantía de funcionamiento con otras herramientas GGUF.
- Sin datos de benchmarks: no se dispone de métricas de WER ni de latencia para evaluar su rendimiento real en producción.

## Enlaces

- Hugging Face: https://huggingface.co/ArifiLabs/Whisper-Tiny-GGUF
- Modelo base: https://huggingface.co/openai/whisper-tiny
- Motor llama-voice.cpp: https://github.com/ArifiLabs/llama-voice.cpp
- Alternativa de mayor precisión: https://huggingface.co/ArifiLabs/Cohere-Transcribe-2.0-Nano-GGUF
- Bundle smart home: https://huggingface.co/ArifiLabs/llama-voice-gguf
