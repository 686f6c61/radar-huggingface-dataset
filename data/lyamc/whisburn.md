# lyamc/whisburn

## Resumen

Whisburn es una colección de pesos preconvertidos para el motor de inferencia [whisburn](https://github.com/Lyamc/whisburn), una implementación en Rust sobre el framework Burn 0.21 orientada a reconocimiento automático de habla (ASR). El repositorio, publicado por el usuario lyamc, no contiene un modelo propio entrenado desde cero, sino un conjunto de bundles que empaquetan pesos de terceros (OpenAI Whisper, NVIDIA Parakeet, Qwen3-ASR, Microsoft VibeVoice, Moonshine, Silero VAD, entre otros) en formatos compatibles con Burn: `model.mpk.gz`, safetensors y GGUF. El tamaño total del repositorio es de 66,3 GB y el mayor tensor individual declarado en safetensors suma 8.330.325.888 parámetros.

El propósito es facilitar el despliegue de ASR en producción sin necesidad de convertir pesos localmente: el comando `models download` del CLI descarga estos bundles y solo recurre a conversión local como fallback. Incluye además componentes auxiliares de detección de actividad de voz (Silero VAD, TEN-VAD) y de diarización de hablantes (pyannote/wespeaker y NVIDIA TitaNet), lo que lo convierte en una base práctica para pipelines completos de transcripción y segmentación.

Es relevante para desarrolladores que quieran ejecutar ASR en Rust con Burn, con independencia de Python, y para quienes necesiten comparar arquitecturas ASR heterogéneas (encoder-decoder transformer tipo Whisper, RNN-T/CTC tipo Parakeet, modelos compactos como Moonshine) bajo una misma interfaz de inferencia. La licencia del repositorio es MIT, pero los pesos subyacentes conservan sus licencias originales, algunas de ellas no comerciales o con condiciones adicionales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Colección heterogénea: Whisper (encoder-decoder transformer), Parakeet (FastConformer TDT/CTC), RNN-T streaming, CTC, Moonshine, Qwen3-ASR, VibeVoice-ASR, Phonon-2 |
| Parámetros totales | 8.330.325.888 (tensor máximo declarado en safetensors; varía por bundle, desde ~39M en whisper-tiny hasta ~1,1B en parakeet-ctc-1.1b) |
| Parámetros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (ventanas de audio variables; nemotron usa máscara de atención de 56 frames izquierda / 3 derecha por ventana) |
| Tipos de cuantización | float32 safetensors, `model.mpk.gz` (Burn), GGUF q4_k (vibevoice-asr) |
| Idiomas soportados | no disponible en la información; nemotron-3.5-asr-streaming-0.6b usa prompt de inglés (`en`/`en-US`); qwen3-0.6b es sumarizador offline en inglés |
| Licencia | MIT para el repositorio; pesos con licencias originales: MIT (Whisper, Moonshine, VibeVoice), CC-BY-4.0 (Parakeet, Phonon-2, diarización), Apache-2.0 (Qwen3, T-one), Apache-2.0 con condiciones extra (TEN-VAD), OpenMDW-1.1 (nemotron) |
| Formato de pesos | safetensors, `model.mpk.gz` (Burn), GGUF; metadatos `.burn_version` 0.21.0 y ficheros `*_runtime.json` |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo: agrupa pesos ya entrenados por terceros y los adapta al grafo de ejecución de Burn 0.21. Cada bundle corresponde a una familia arquitectónica distinta. Los Whisper (`tiny` a `large-v3-turbo`, más las variantes destiladas `distil-medium.en` y `distil-large-v3`) son encoder-decoder transformer con atención completa. Los Parakeet de NVIDIA (`tdt-0.6b-v2`, `tdt-0.6b-v3`, `ctc-0.6b`, `ctc-1.1b`) son FastConformer con decodificación TDT o CTC. `nemotron-3.5-asr-streaming-0.6b` es un RNN-T en streaming con máscara de atención limitada. Moonshine (`tiny`, `base`), T-one, Phonon-2 y VibeVoice-ASR completan el catálogo con arquitecturas compactas o especializadas.

No se documentan en la información disponible los volúmenes de datos de entrenamiento, la composición de los datasets ni si hubo RLHF/DPO, ya que esos detalles pertenecen a las model cards de los modelos originales. Sí se documenta un detalle operativo relevante: cada modelo pasó una verificación de transcripción sobre `samples/jfk.wav` antes de subirse. Phonon-2, expandido sobre el grafo Parakeet TDT v3, devuelve una frase parcial y pierde la cláusula inicial en ese audio; con un clip en inglés de 1,62 horas alcanzó un RTF de 0,12 (715 s). `vibevoice-asr` no completó la prueba JFK en 40 minutos. `nemotron-3.5-asr-streaming-0.6b` transcribe en modo offline codificando cada ventana con su máscara de atención y decodificación RNN-T voraz.

## Capacidades

- Transcripción de voz a texto con múltiples arquitecturas: Whisper (multilingüe y variantes `.en` solo inglés), Parakeet TDT/CTC, RNN-T streaming, Moonshine, T-one, Phonon-2, VibeVoice-ASR y Qwen3-ASR (0.6B y 1.7B).
- Detección de actividad de voz (VAD) mediante Silero VAD y TEN-VAD, con ficheros `vad_runtime.json` para su integración en el pipeline.
- Diarización de hablantes mediante embeddings de pyannote/wespeaker-voxceleb-resnet34-LM y NVIDIA TitaNet large.
- Streaming ASR con `nemotron-3.5-asr-streaming-0.6b` (RNN-T con atención restringida).
- Sumarización offline en inglés con `qwen3-0.6b`, pensada como postproceso de transcripciones, no como ASR.
- Ejecución nativa en Rust sobre Burn 0.21, sin dependencia de Python en tiempo de inferencia.
- No se documentan tool calling, function calling, capacidades de agente, visión ni audio más allá del propio ASR.

## Casos de uso

- Transcripción por lotes de reuniones y entrevistas: usando `whisper-large-v3-turbo` o `parakeet-tdt-0.6b-v3` con VAD previo (Silero) para segmentar y evitar silencios, reduciendo coste de cómputo y mejorando la alineación temporal.
- Subtitulado de vídeo en pipelines de CI/CD: el CLI `whisburn-cli transcribe` permite integrar la transcripción como paso reproducible en Rust, sin contenedores Python, con modelos `small` o `base` para latencia baja.
- Diarización de llamadas de atención al cliente: combinando `diarization-3.1` o `nemo-diarization` con un modelo ASR para separar turnos de agente y cliente y generar actas estructuradas.
- Transcripción en streaming para asistentes de voz: `nemotron-3.5-asr-streaming-0.6b` con su máscara de atención de 56/3 frames está diseñado para decodificación incremental con latencia controlada, adecuado para dictado en vivo en inglés.
- Despliegue en entornos sin Python: al estar implementado en Rust con Burn, encaja en servicios embebidos, CLI de escritorio o backends de bajo consumo donde no se quiere arrastrar el stack de PyTorch.
- Comparación de arquitecturas ASR en investigación: el catálogo permite evaluar Whisper, Parakeet, Moonshine y RNN-T sobre el mismo audio y la misma interfaz, útil para estudios de robustez o de RTF.
- Postproceso de transcripciones largas: `qwen3-0.6b` como sumarizador offline en inglés para condensar actas a partir de la salida ASR.
- Procesamiento de audio de larga duración: Phonon-2 sobre el grafo Parakeet TDT v3 procesó 1,62 horas en 715 s (RTF 0,12), útil para archivos de podcast o clases.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento documentado es el RTF de 0,12 de `phonon-2` sobre un clip en inglés de 1,62 horas (715 s), y la verificación cualitativa de transcripción de `samples/jfk.wav` para los bundles marcados como JFK-checked. No se aportan cifras de WER, MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM estimada: no disponible de forma agregada. Como referencia por familia, Whisper tiny/base/small caben en menos de 4 GB en fp16; `large-v3-turbo` y `parakeet-ctc-1.1b` requieren del orden de 4-8 GB en fp16; `vibevoice-asr` en GGUF q4_k reduce sustancialmente su huella frente a fp32.
- GPU recomendadas: no especificadas por el autor. Por tamaño, RTX 3060/4060 bastan para modelos pequeños; RTX 4090 o A100/H100 son adecuadas para `large-v3-turbo`, `parakeet-ctc-1.1b` y `vibevoice-asr`.
- Cabe en GPU de consumo: sí para los bundles pequeños y medianos; los grandes dependen de la cuantización.
- Opciones de despliegue: el CLI `whisburn-cli` (Rust/Burn) es la vía oficial; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI. Los GGUF de `vibevoice-asr` podrían cargarse con runtimes GGUF, pero no está confirmado en la información.
- Latencia y throughput: solo el RTF 0,12 de `phonon-2` en un clip de 1,62 horas; el resto no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / ventana | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| whisburn (whisper-large-v3-turbo bundle) | ~809M | 30 s por ventana | MIT | Hugging Face (este repo) | Pesos convertidos a Burn 0.21 |
| openai/whisper-large-v3-turbo | ~809M | 30 s por ventana | MIT | Hugging Face | Original en PyTorch |
| nvidia/parakeet-tdt-0.6b-v3 | ~0,6B | no disponible | CC-BY-4.0 | Hugging Face (original y bundle) | FastConformer TDT, inglés |
| nvidia/nemotron-3.5-asr-streaming-0.6b | ~0,6B | streaming, máscara 56/3 frames | OpenMDW-1.1 | Hugging Face (original y bundle) | RNN-T streaming |
| UsefulSensors/moonshine-base | ~61M | no disponible | MIT | Hugging Face (original y bundle) | Modelo compacto para edge |

## Limitaciones y advertencias

- No es un modelo único: es un repositorio de pesos convertidos. Cualquier evaluación de calidad debe hacerse por bundle, no sobre "whisburn" en conjunto.
- Licencias mixtas: aunque el repositorio declare MIT, los pesos de Parakeet, Phonon-2 y los embeddings de diarización son CC-BY-4.0, TEN-VAD es Apache-2.0 con condiciones adicionales y nemotron usa OpenMDW-1.1. El uso comercial requiere revisar cada licencia por separado.
- `vibevoice-asr` no completó la prueba JFK en 40 minutos según el propio autor; su viabilidad en producción no está demostrada.
- `phonon-2` devuelve una frase parcial y pierde la cláusula inicial en `samples/jfk.wav`; puede degradar transcripciones cortas.
- `qwen3-0.6b` es un sumarizador offline en inglés, no un modelo ASR; no debe usarse para transcribir.
- Idiomas soportados no documentados de forma agregada; las variantes `.en` y nemotron están limitadas al inglés.
- Riesgo de alucinación inherente a los modelos ASR tipo Whisper en audio con ruido o silencios largos; se recomienda VAD previo.
- No se documentan sesgos específicos en la información disponible.
- El repositorio tiene 11 descargas y 0 likes; es un proyecto joven (creado en septiembre de 2026) sin validación comunitaria amplia.
- No se documentan benchmarks de WER ni comparativas cuantitativas con los modelos originales.

## Enlaces

- Hugging Face: https://huggingface.co/lyamc/whisburn
- Repositorio whisburn: https://github.com/Lyamc/whisburn
- Licencia OpenMDW-1.1 (aplicable a nemotron): https://openmdw.ai/license/1-1/
- openai/whisper-tiny: https://huggingface.co/openai/whisper-tiny
- openai/whisper-large-v3-turbo: https://huggingface.co/openai/whisper-large-v3-turbo
- nvidia/parakeet-tdt-0.6b-v3: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- nvidia/nemotron-3.5-asr-streaming-0.6b: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- UsefulSensors/moonshine-base: https://huggingface.co/UsefulSensors/moonshine-base
- Qwen/Qwen3-ASR-0.6B: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- microsoft/VibeVoice-ASR-HF: https://huggingface.co/microsoft/VibeVoice-ASR-HF
- snakers4/silero-vad: https://huggingface.co/snakers4/silero-vad
- pyannote/wespeaker-voxceleb-resnet34-LM: https://huggingface.co/pyannote/wespeaker-voxceleb-resnet34-LM
