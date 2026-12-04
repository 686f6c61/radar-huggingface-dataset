# moonbox-dev/MeanVC-ONNX

## Resumen

MeanVC-ONNX es una exportación a formato ONNX del modelo MeanVC, un sistema de conversión de voz zero-shot desarrollado originalmente por ASLP-lab. La conversión de voz (voice conversion) consiste en transformar una grabación de audio para que suene con la voz de un hablante de referencia, manteniendo intactos el contenido lingüístico y la cadencia temporal del audio original. MeanVC aborda esta tarea en modo streaming, con un modelo pensado para funcionar con fragmentos de 200 ms y flujos medios (mean flows) que reducen el coste computacional respecto a los modelos de difusión convencionales.

Esta versión, publicada por moonbox-dev, no incluye los pesos en PyTorch sino cuatro grafos ONNX (encoder de contenido, extractor de locutor, DiT y vocoder) acompañados de un pequeño script `pipeline.py` en NumPy que reproduce la inferencia oficial. El objetivo es el despliegue en dispositivo (on-device) mediante ONNX Runtime en CPU, CUDA o DirectML, con dos precisiones disponibles: fp16 (unos 737 MB en total) e int8 (unos 402 MB). La salida es audio a 16 kHz y el modelo base se distribuye bajo licencia dual Apache-2.0 y CC-BY-SA-3.0.

La relevancia actual de esta ficha radica en que ofrece una alternativa ligera y portable para conversión de voz en tiempo real sin depender de PyTorch, lo que facilita su integración en aplicaciones de escritorio, navegador o dispositivos con recursos limitados. El repositorio tiene un tamaño de 1,1 GB y se publicó el 2 de diciembre de 2026.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline de conversión de voz: encoder de contenido FastU2++ (Conformer de 7 capas), extractor de locutor WavLM-Large + ECAPA-TDNN, DiT con flujos medios y vocoder Vocos |
| Parámetros totales | No disponible (el repositorio no publica el recuento; los grafos suman 737 MB en fp16 y 402 MB en int8) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica en el sentido de tokens; procesa audio en streaming con fragmentos de 200 ms (20 tramas de mel) y mantiene cachés de hasta 10 pasos en el encoder y 100 tramas en el DiT |
| Tipos de cuantización | fp16 e int8 (dos carpetas independientes con grafos ONNX) |
| Idiomas soportados | No disponible (la model card no enumera idiomas; los benchmarks usan inglés y chino) |
| Licencia | Apache-2.0 y CC-BY-SA-3.0 (licencia dual, ver NOTICE) |
| Formato de pesos | ONNX (grafos `content.onnx`, `speaker.onnx`, `dit.onnx`, `vocoder.onnx`) más `mel_basis.npy` y `pipeline.py` |

## Arquitectura y entrenamiento

MeanVC es un sistema de conversión de voz zero-shot que combina varias etapas. El encoder de contenido es un FastU2++ de wenet, un Conformer de 7 capas que procesa ventanas de fbank Kaldi de 80 bins (23 tramas por paso) y produce características de contenido a 25 Hz (256 dimensiones), que luego se sobremuestrean 4x de forma lineal hasta la tasa de mel de 100 Hz. El extractor de locutor es WavLM-Large seguido de ECAPA-TDNN, el modelo de verificación de locutor de Microsoft UniSpeech que carga el código oficial, y genera un embedding de 256 dimensiones a partir de audio de referencia a 16 kHz. El generador es un DiT (Diffusion Transformer) fragmentado que opera con flujos medios: en lugar de una difusión completa, aplica dos pasos de flujo medio (t = 1, 0.8, 0) sobre fragmentos de 20 tramas, con un encoder de timbre sobre el mel de referencia y cachés de atención que acumulan hasta 100 tramas del fragmento anterior. El vocoder es Vocos, que convierte el mel en espectro (parte real e imaginaria) y deja la STFT inversa (640 puntos, hop 160) a NumPy.

El entrenamiento original corresponde a ASLP-lab; esta exportación no documenta el dataset ni el número de tokens de entrenamiento, y no se indica si hubo RLHF o DPO (no aplica en un modelo de conversión de voz). La innovación destacable es el uso de flujos medios en lugar de difusión estándar, que reduce el número de pasos de inferencia a dos y permite streaming con fragmentos de 200 ms. La exportación reconstruye el encoder como módulos planos porque el `forward_encoder_chunk` scriptado no era exportable, y el pipeline en NumPy reproduce la inferencia offline oficial (`src/infer/infer_ref.py`, 200 ms, fragmentos de 20 tramas, 2 pasos de flujo medio). El ruido inicial de cada fragmento proviene del generador de NumPy, por lo que una semilla da siempre la misma salida (distinta de la de PyTorch con esa semilla).

## Capacidades

- Conversión de voz zero-shot: re-voicea una grabación con la voz de unos segundos de audio de referencia, conservando palabras y tiempos.
- Streaming: procesa audio en fragmentos de 200 ms con cachés de estado, adecuado para aplicaciones en tiempo real.
- Salida a 16 kHz con vocoder Vocos y STFT inversa en NumPy.
- Multilingüe según los benchmarks (inglés y chino), aunque la model card no enumera idiomas oficialmente.
- Ejecución en ONNX Runtime con CPU, CUDA y DirectML.
- Dos precisiones (fp16 e int8) con métricas de calidad publicadas.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso.
- No incluye el runner de tiempo real oficial (`src/runtime/run_rt.py`, streaming por micrófono).
- No incluye visión ni audio de entrada más allá del propio audio de conversión.

## Casos de uso

- Anonimización de voz en grabaciones: convertir la voz de un hablante a una voz de referencia para proteger su identidad en entrevistas o datasets, manteniendo el contenido y la cadencia; el modo streaming de 200 ms permite procesar audio largo por fragmentos.
- Doblaje y localización: re-voicear un audio en inglés o chino con la voz de un actor de referencia, conservando la sincronía temporal, gracias a que el modelo mantiene palabras y tiempos.
- Prototipado de asistentes de voz personalizados: integrar el pipeline ONNX en una aplicación de escritorio o móvil para que el asistente hable con una voz concreta, usando int8 (402 MB) para reducir el espacio en disco y la VRAM.
- Investigación en conversión de voz: comparar la calidad de fp16 e int8 con las métricas publicadas (WER, CER, similitud de locutor, DNSMOS) y usar el pipeline NumPy como referencia reproducible con semilla.
- Aplicaciones de accesibilidad: generar una voz de referencia para personas con dificultades del habla, re-voiceando su audio hacia una voz más inteligible, con despliegue local sin conexión.
- Integración en pipelines de audio en producción: usar ONNX Runtime con CUDA o DirectML para procesar lotes de audio en un servidor o en un equipo con GPU de consumo, evitando la dependencia de PyTorch.
- Evaluación de modelos de conversión de voz: usar los grafos exportados como baseline para comparar con MeanVC2 (moonbox-dev/MeanVC2-ONNX) u otros sistemas.

## Benchmarks y rendimiento

Los datos publicados en la model card comparan la exportación con el modelo PyTorch original sobre un conjunto de conversión de voz de Moonbox (grabaciones inglesas de LibriSpeech y chinas de AISHELL-1, cada una convertida a una voz objetivo inglesa y otra china). Se muestra la tasa de error de una transcripción Whisper de la salida frente a la transcripción de la fuente (WER para inglés, CER para chino), la similitud de locutor con la voz objetivo y DNSMOS.

| Métrica | fp16 | int8 | Original PyTorch (CPU) |
|---|---|---|---|
| WER (inglés) | 13,7 % | 13,2 % | 14,2 % |
| CER (chino) | 6,3 % | 6,3 % | 8,3 % |
| Similitud de locutor (inglés) | 0,749 | 0,752 | 0,757 |
| Similitud de locutor (chino) | 0,700 | 0,707 | 0,704 |
| DNSMOS (inglés) | 3,19 | 3,11 | 3,17 |
| DNSMOS (chino) | 3,21 | 3,20 | 3,14 |
| RTF (CUDA) | 0,18 | 0,17 | No disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; los grafos suman 737 MB en fp16 y 402 MB en int8, por lo que la VRAM necesaria será del orden de 1-2 GB en fp16 y menos de 1 GB en int8, dependiendo de las cachés y del tamaño del audio.
- GPU recomendadas: no se especifican; el modelo se ejecuta con ONNX Runtime en CPU, CUDA y DirectML. Para CUDA se puede usar cualquier GPU compatible con onnxruntime-gpu (por ejemplo, RTX 4090, A100, H100), aunque no hay datos de rendimiento por modelo.
- Cabe en GPU de consumo: sí, por el tamaño de los grafos (menos de 1 GB en int8) y el RTF de 0,18 en CUDA, que indica inferencia más rápida que tiempo real.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, DirectML), con `pipeline.py` en NumPy; requiere numpy, onnxruntime (u onnxruntime-gpu) y soundfile. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: RTF de 0,18 en fp16 y 0,17 en int8 sobre CUDA (según la model card); no hay datos de latencia por fragmento ni de throughput en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / streaming | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MeanVC-ONNX (este) | No disponible (737 MB fp16 / 402 MB int8) | Streaming, fragmentos de 200 ms | WER 13,7 % / CER 6,3 %; similitud 0,749 / 0,700; DNSMOS 3,19 / 3,21; RTF 0,18 (CUDA) | Apache-2.0 y CC-BY-SA-3.0 | Hugging Face (moonbox-dev/MeanVC-ONNX) |
| MeanVC (ASLP-lab) | No disponible | Streaming, fragmentos de 200 ms | WER 14,2 % / CER 8,3 %; similitud 0,757 / 0,704; DNSMOS 3,17 / 3,14 (CPU) | No disponible en la información | Hugging Face (ASLP-lab/MeanVC) |
| MeanVC2-ONNX (moonbox-dev) | No disponible | Streaming (sucesor) | No disponible en la información | No disponible en la información | Hugging Face (moonbox-dev/MeanVC2-ONNX) |

No se dispone de datos de otros modelos comparables de conversión de voz en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al ser un modelo de voz, puede heredar sesgos de los datos de entrenamiento (idioma, acento, género) no especificados.
- Riesgo de alucinación: no aplica en el sentido de texto, pero la conversión puede introducir artefactos o distorsiones en el audio, reflejados en las métricas de WER/CER y DNSMOS.
- Limitaciones de contexto o idioma: la model card no enumera idiomas oficialmente; los benchmarks solo cubren inglés y chino. El procesamiento es por fragmentos de 200 ms, lo que puede afectar a la coherencia en audios muy largos.
- Restricciones de licencia: licencia dual Apache-2.0 y CC-BY-SA-3.0; es necesario revisar el NOTICE para uso comercial, ya que CC-BY-SA-3.0 impone compartir bajo la misma licencia las obras derivadas.
- El ruido inicial de cada fragmento depende de la semilla de NumPy y no coincide con la salida de PyTorch con la misma semilla.
- No se incluye el runner de tiempo real oficial (`src/runtime/run_rt.py`), por lo que el streaming por micrófono debe implementarse aparte.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica poca validación comunitaria.
- La fecha de creación (2026-12-02) es futura respecto a la información habitual; conviene verificar la vigencia del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/moonbox-dev/MeanVC-ONNX
- Modelo base: https://huggingface.co/ASLP-lab/MeanVC
- Sucesor: https://huggingface.co/moonbox-dev/MeanVC2-ONNX
- Licencia (NOTICE): https://huggingface.co/moonbox-dev/MeanVC-ONNX/blob/main/NOTICE
- Paper (arXiv:2510.08392): https://arxiv.org/abs/2510.08392
