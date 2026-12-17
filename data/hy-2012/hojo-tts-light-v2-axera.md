# HY-2012/Hojo-TTS-Light-V2.AXERA

## Resumen

Hojo-TTS-Light-V2.AXERA es un paquete de despliegue precompilado para NPU Axera AX650 del modelo de síntesis de voz Hojo-TTS-Light-V2, desarrollado por HojoAI y portado por el usuario HY-2012. El modelo original es un sistema de text-to-speech de 157 millones de parámetros que combina un LM Qwen3 de 7 capas (86,5 M) con un AudioDiT de un solo paso (70,5 M), capaz de clonar voces en modo zero-shot en chino e inglés a 24 kHz.

La relevancia de esta variante concreta es su enfoque en inferencia en el borde: todos los pesos se han convertido a formato `axmodel` (8 ficheros) para ejecutarse íntegramente en la NPU del AX650N/AX8850, con un runtime en C++ que decodifica en streaming por bloques de 80 ms. El autor reporta un RTF de 0,25–0,33 y un TTFA (time-to-first-audio) de 0,06 s en placa, lo que lo hace adecuado para aplicaciones de voz en tiempo real sobre hardware empotrado de bajo consumo.

El repositorio de Hugging Face ocupa 0,6 GB e incluye binarios C++, SDK de Python, modelos precompilados y ejemplos de audio. La licencia no está declarada en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: LM Qwen3 de 7 capas (86,5 M) + AudioDiT de un paso (70,5 M) + VAE de audio + encoder ECAPA de hablante |
| Parametros totales | 157 M (86,5 M LM + 70,5 M AudioDiT) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (referencia de audio ≤ 4,8 s; ventanas de prefill 256 y 512 tokens) |
| Tipos de cuantizacion | Activaciones U16, pesos S8, salidas U16, SmoothQuant activado (Pulsar2 8.0) |
| Idiomas soportados | Chino (zh) e inglés (en), con mezcla zh-en |
| Licencia | No disponible |
| Formato de pesos | `axmodel` (8 ficheros), assets auxiliares en binario y JSON; el modelo base está en formato original de HojoAI |

## Arquitectura y entrenamiento

Hojo-TTS-Light-V2 se compone de dos bloques principales: un modelo de lenguaje Qwen3 de 7 capas con 86,5 M de parámetros que modela los tokens latentes de audio, y un AudioDiT de 70,5 M que genera cada frame latente en un único paso (single-step). A esto se añaden un VAE de audio (encoder y decoder por chunks causales de 80 ms) y un encoder ECAPA para extraer el embedding de la voz de referencia, lo que permite la clonación zero-shot.

El proceso de conversión a AX650 es un pipeline estático: `Hojo-TTS-Light-V2 → ONNX estático → Pulsar2 8.0 (AX650, U16/S8 + SmoothQuant) → 8 axmodel`. Los 8 ficheros son: `audio_vae_encode`, `audio_vae_decode_chunk`, `spk_body`, `hojo_dit_frame_cached_1`, `hojo_qwen_prefill_{256,512}` y `hojo_qwen_decode_{256,512}`. El decoder VAE expone 18 estados de convolución causal explícitamente para permitir streaming por bloques. El prefill y decode de Qwen3 usan máscaras float y RoPE como entradas, devolviendo solo las K/V nuevas por frame para evitar reenviar el bloque KV completo. El autor reporta una fidelidad numérica en placa de coseno mínimo 0,9989 y medio 0,9999 por tensor.

No se detallan en la información disponible los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) ni detalles del proceso de alineación del modelo base.

## Capacidades

- Síntesis de voz (text-to-speech) a 24 kHz mono en chino e inglés, con mezcla zh-en.
- Clonación de voz zero-shot a partir de una referencia de hasta 4,8 s (cualquier frecuencia de muestreo, se remuestrea automáticamente a 24 kHz).
- Streaming por frames de 80 ms con decodificación causal, apto para reproducción en tiempo real.
- Generación de audio de longitud variable mediante `--max-new-frames` y control de semilla (`--seed`).
- Segmentación automática de textos largos con `--split` (cada frase se genera por separado y se concatena).
- Caché de embedding de voz de referencia en `cache/ref/` para reutilizar el mismo timbre entre procesos.
- Inferencia íntegra en NPU AX650 (8 axmodel) mediante runtime C++ (por defecto) o SDK de Python sin dependencias de `torch` ni `onnxruntime`.
- No se mencionan capacidades de tool calling, agentes, visión o audio de entrada más allá de la referencia de voz.

## Casos de uso

- Asistentes de voz empotrados: integración en dispositivos con AX650N (M4N-Dock, AI Pyramid, M.2 Accelerator Card) para leer respuestas de un LLM en tiempo real, aprovechando el TTFA de 0,06 s y el RTF de 0,25–0,33.
- Clonación de voz personalizada en el borde: el usuario graba una referencia de hasta 4,8 s y el sistema sintetiza cualquier texto con ese timbre, útil en interfaces de accesibilidad o domótica.
- Narración de contenidos largos: el modo `--split` permite leer artículos, noticias o guiones extensos troceando por frases y concatenando los WAV resultantes.
- Sistemas de megafonía o avisos en comercio: generación offline de locuciones zh-en en un dispositivo local sin conexión a la nube.
- Prototipado de aplicaciones TTS con SDK de Python: el paquete incluye `demo.py`, `board_check.py`, `board_bench.py` y `asr_check.py` para validar la cadena completa texto → audio → reconocimiento (SenseVoice) en placa.
- Evaluación de portabilidad a NPU: útil como referencia para ingenieros que quieran replicar el pipeline ONNX + Pulsar2 + C++ con otros modelos de voz.
- Doctores o demos de investigación en TTS zero-shot: los ejemplos `samples/listen/` permiten escuchar resultados generados en placa con C++.

## Benchmarks y rendimiento

Los datos de rendimiento que aparecen en la model card son de inferencia en placa AX650N, no benchmarks académicos (MMLU, HumanEval, etc.):

| Metrica | Valor |
|---|---|
| RTF (C++, AX650N, frases de 3–8 s) | 0,25–0,33 |
| TTFA (time-to-first-audio, con caché de referencia) | 0,06 s |
| TTFT de primer latente (con caché de referencia) | 0,06 s |
| Fidelidad numérica en placa (coseno mínimo por tensor, 164 tensores) | 0,9989 |
| Fidelidad numérica media | 0,9999 |
| Frecuencia de muestreo de salida | 24 kHz mono |
| Consistencia de texto con ASR (SenseVoice) | Coincide con el texto de entrada en los ejemplos publicados |

No se han publicado resultados de benchmarks estándar (MOS, WER, similitud de hablante) en la información disponible.

## Requisitos de hardware

- NPU objetivo: Axera AX650N o AX8850 (ChipType MC50). Plataformas soportadas: M4N-Dock (爱芯派 Pro), AI Pyramid y M.2 Accelerator Card.
- No es ejecutable en GPU consumer (RTX 4090, etc.) con este paquete: los pesos están en formato `axmodel` y el runtime es específico de Axera.
- Para ejecutar el modelo base Hojo-TTS-Light (no esta variante), se requiere el repositorio upstream de HojoAI; los requisitos de VRAM no están disponibles en la información proporcionada.
- Despliegue en placa: `bin/hojo_tts_ax650` (C++) o `python/` (SDK Python con `numpy`, `scipy`, `soundfile`, `sentencepiece`, `axengine`). El C++ no depende de Python.
- Recomendación de uso: `LD_LIBRARY_PATH=/soc/lib:$LD_LIBRARY_PATH` antes de ejecutar el binario.
- No se dispone de datos de VRAM ni de throughput fuera de la NPU AX650.

## Comparativa con modelos similares

No se dispone de comparaciones publicadas con otros modelos TTS en la información proporcionada. Como referencia cualitativa, este paquete se diferencia de alternativas como XTTS-v2 o CosyVoice en que está precompilado para NPU Axera y ofrece un runtime C++ específico, mientras que los modelos citados suelen distribuirse para GPU/CPU con PyTorch. No se han encontrado tablas comparativas en la model card ni en los enlaces proporcionados.

| Modelo | Parametros | Contexto / audio | Licencia | Plataforma |
|---|---|---|---|---|
| Hojo-TTS-Light-V2.AXERA | 157 M | Referencia ≤ 4,8 s; 24 kHz | No disponible | NPU AX650N/AX8850 |
| Hojo-TTS-Light (base) | 157 M | No disponible | No disponible | No disponible |
| XTTS-v2 | No disponible | No disponible | No disponible | GPU/CPU (PyTorch) |
| CosyVoice | No disponible | No disponible | No disponible | GPU/CPU (PyTorch) |

Los datos de XTTS-v2 y CosyVoice se incluyen solo como referencia de categoría; no proceden de la información proporcionada y deben verificarse en sus respectivas fichas.

## Limitaciones y advertencias

- La licencia no está declarada: no se puede asumir uso comercial sin consultar al autor del modelo base (HojoAI) y al autor del port (HY-2012).
- El paquete está atado a la NPU Axera AX650: no es portable a GPU o CPU sin reconvertir los pesos.
- El modelo solo soporta chino e inglés; no hay evidencia de otros idiomas.
- La longitud de la referencia de audio está limitada a 4,8 s; referencias más largas no están soportadas según la model card.
- La calidad de la clonación depende del timbre de referencia y de la coincidencia de idioma; no se han publicado métricas objetivas de similitud de hablante.
- El pipeline de conversión usa `compiler.check=0` (sin simulación), por lo que la validación se hace directamente en placa; posibles diferencias numéricas entre entornos deben verificarse.
- Riesgo de alucinación o artefactos en textos muy largos: el modo `--split` trocea por frases, pero no se documenta manejo de errores de prosodia en fronteras de frase.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción por terceros.
- Los ejemplos de audio publicados están generados en placa con C++; no se garantiza que el SDK de Python produzca exactamente la misma salida.
- No se documentan sesgos del modelo base ni comportamiento ante contenido sensible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/HY-2012/Hojo-TTS-Light-V2.AXERA
- Código fuente, scripts de conversión y C++: https://github.com/ZY-2012/Hojo-TTS-Light-V2.AXERA
- Modelo base: https://huggingface.co/HojoAI/Hojo-TTS-Light
- Código de inferencia upstream: https://github.com/HojoAI/Hojo-TTS-Light
- Ejemplos de audio en placa: https://huggingface.co/HY-2012/Hojo-TTS-Light-V2.AXERA/tree/main/samples/listen
- Referencias de audio: https://huggingface.co/HY-2012/Hojo-TTS-Light-V2.AXERA/tree/main/samples
