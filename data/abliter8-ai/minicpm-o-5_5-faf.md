# abliter8-ai/MiniCPM-o-5_5-FAF

## Resumen

MiniCPM-o-5_5-FAF es un paquete de pesos omni-modales nativos en formato `.faf` derivado de `openbmb/MiniCPM-o-5_5`, empaquetado por abliter8-ai para ejecutar el modelo completo en AMD Strix Halo (`gfx1151`) mediante ROCm y el motor de inferencia C++/HIP `Cheblan/faf`. El paquete descompone el modelo en seis ficheros modulares: columna vertebral LLM MoE 35B-A3B, torre de visión SigLIP, codificador de audio Whisper en streaming, decodificador de tokens de habla, red de Flow Matching y vocoder.

Su relevancia radica en que demuestra la ejecución nativa de los cinco componentes neuronales de MiniCPM-o 5.5 en C++/HIP sobre una APU de memoria unificada de 128 GB, sin dependencia de PyTorch, manteniendo el ciclo dúplex completo (voz y cámara a 1 FPS) por debajo del presupuesto de 1.000 ms necesario para habla en tiempo real. El repositorio ocupa 0,0 GB según la API de Hugging Face y no tiene descargas ni likes registrados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLM MoE Qwen3.5-MoE (35B-A3B) + torre de visión SigLIP de 27 capas con `vit_merger` y Resampler 2x2 + codificador de audio Whisper streaming de 24 capas + decodificador de habla Llama de 20 capas a 25 Hz + Flow Matching DiT CosyVoice2 de 10 pasos + vocoder CausalHiFTGenerator a 24 kHz |
| Parametros totales | 35B en el LLM (A3B activos); no disponible el total agregado de todas las torres |
| Parametros activos | 3B (skipping MoE A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8 denso / Q5 g64 en el LLM (`weights_t1_q8d_q5g64.faf`); BF16 en visión, TTS y audio; FP32 con weight-norm plegada en Flow Matching y HIFT |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | `.faf` (LLM, visión, TTS, audio) y `.safetensors` FP32 (Flow Matching y vocoder) |

## Arquitectura y entrenamiento

El paquete hereda la arquitectura omni-modal de `openbmb/MiniCPM-o-5_5`: un LLM MoE 35B-A3B basado en Qwen3.5-MoE, una torre de visión SigLIP de 27 capas con `vit_merger` y Resampler 2x2, un codificador de audio Whisper en streaming de 24 capas con proyector, un decodificador de tokens de habla Llama de 20 capas (25 Hz), una red Flow Matching DiT CosyVoice2 de 10 pasos y un vocoder CausalHiFTGenerator a 24 kHz. Los pecados de visión, TTS y audio se empaquetan en `.faf` en BF16; el Flow Matching y el vocoder se almacenan en `.safetensors` FP32 con weight-norm plegada y son cargados por el lector C++ nativo de `faf`.

El autor indica que la implementación nativa C++20/HIP del runtime soporta `qwen35moe` y el modo omni-modal, verificado en Strix Halo `gfx1151` con cero derrames de registros en 2.788 kernels. Se mencionan innovaciones de ejecución como atención Split-KV de 8 vías, bucle de decodificación HIP fusionado y caché de prompt en GPU con instantáneas de 1 ms, que reducen el primer chunk de Token2Wav de 470 ms a 164 ms. No se han publicado datos sobre el entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento mediante el LLM MoE 35B-A3B.
- Comprensión de imagen a través de la torre SigLIP con Resampler 2x2 (procesamiento aproximado de 40 ms por fotograma).
- Entrada de audio en streaming mediante Whisper (21-30 ms/s).
- Salida de voz con TTS en streaming (58-77 ms por chunk de 26 tokens).
- Modo dúplex completo (full-duplex): diálogo de voz simultáneo en ambas direcciones.
- Tool calling y function calling, según la descripción del modelo base en la model card.
- Soporte de agentes y razonamiento multi-paso, según la model card.
- Capacidades omni-modales any-to-any.
- Clonación de voz cero-shot mediante 16 perfiles de voz pregenerados y voz personalizada (en la interfaz `faf live`).
- Interrupción de turno (barge-in) en sesiones de voz.

## Casos de uso

- Asistente de voz en tiempo real en local: el modo dúplex completo permite mantener conversaciones habladas continuas con latencia de tick entre 588 y 697 ms, apto para aplicaciones de asistencia personal en una APU Strix Halo sin GPU dedicada.
- Atención al cliente con audio y vídeo: combinando entrada de voz y cámara a 1 FPS, el modelo puede atender consultas donde el usuario muestre un producto o documento, con respuesta hablada generada en streaming.
- Transcripción y análisis de audio: el codificador Whisper streaming procesa audio a 21-30 ms/s, útil para pipelines de actas, subtítulos o vigilancia de audio en tiempo real.
- Generación de voz sintética: el decodificador TTS con 16 voces pregeneradas y clonación cero-shot permite crear locuciones personalizadas o audiolibros en local, con chunks de 26 tokens generados en 58-77 ms.
- Automatización de agentes con llamadas a herramientas: el soporte de tool calling del LLM MoE permite encadenar consultas a APIs y ejecutar acciones desde un asistente de voz.
- Prototipado de interfaces multimodales en navegador: la UI `OpenBMB-omni-faf-live` expone el modelo vía WebSocket (`/ws/live`), facilitando demos interactivas de voz, cámara y pantalla.
- Evaluación comparativa de runtimes: el empaquetado modular permite sustituir la torre LLM por otros niveles de cuantización sin cambiar visión, audio, TTS y vocoder.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card incluye únicamente métricas de latencia y throughput en AMD Strix Halo `gfx1151` (Ryzen AI Max+ 395, 128 GB de memoria unificada, ROCm):

| Etapa / carga de trabajo | HIP nativo (ms) | Híbrido PyTorch previo (ms) | Cambio clave |
|---|---:|---:|---|
| Cámara + voz (tick pico) | 697 | 1.097 | Sin sobrepasos del presupuesto de 1 s |
| Cámara + voz (típico) | 642 | 969 | Margen de 300-412 ms en tiempo real (rango 588-697 ms) |
| Solo voz (típico) | 589 | 856 | Rango 508-670 ms |
| Primer chunk de Token2Wav | 164 | 470 | Instantánea de caché de prompt en GPU de 1 ms |
| Chunk TTS de 26 tokens (`t = 10 s`) | 77 | 229 | Atención Split-KV de 8 vías y bucle HIP fusionado |
| Audio Whisper streaming (`t = 10 s`) | 30 | 58 | Atención Split-KV de 8 vías |

Además, se reporta throughput del LLM de 45,5 tok/s en solitario y 82,0 tok/s agregado con concurrencia `c=4`. El vocoder CausalHiFTGenerator opera a 11,0 ms/s, equivalente a 90,6x tiempo real, y la torre de visión a aproximadamente 40 ms por fotograma.

## Requisitos de hardware

- Memoria: el paquete requiere aproximadamente 27,3 GiB de pesos (23,51 GiB del LLM Q8/Q5 + 1,03 GiB de visión + 751 MiB de TTS + 598 MiB de audio + 595 MiB de Flow Matching + 80 MiB de vocoder). La plataforma de referencia dispone de 128 GB de memoria unificada.
- GPU/APU recomendada: AMD Ryzen AI Max+ 395 (Strix Halo, `gfx1151`) con ROCm, único hardware verificado en la información disponible.
- GPU consumer: no se indica soporte para GPUs NVIDIA ni Radeon consumer; el LLM de 23,51 GiB en Q8/Q5 excede la VRAM de la mayoría de tarjetas consumer (24 GB solo si se reserva casi toda la memoria al modelo, sin margen para las otras torres).
- Opciones de despliegue: motor `Cheblan/faf` (C++20/HIP nativo) y la interfaz de navegador `abliter8-ai/OpenBMB-omni-faf-live` mediante WebSocket `/ws/live`. No se indica soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ticks de cámara+voz de 588-697 ms, TTS de 58-77 ms por chunk de 26 tokens, Whisper de 21-30 ms/s, LLM a 45,5 tok/s en solitario y 82,0 tok/s agregado con `c=4`.
- Estado del runtime: el PR upstream a `Cheblan/faf` está pendiente de la versión `faf` v2.4.0 antes de fusionarse, según indica el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MiniCPM-o-5_5-FAF | 35B MoE (3B activos) + torres omni-modales | no disponible | no disponible | `.faf` y `.safetensors` en Hugging Face; runtime `faf` pendiente de merge | Paquete específico para AMD Strix Halo `/ gfx1151` |
| `openbmb/MiniCPM-o-5_5` | 35B MoE (3B activos) | no disponible | no disponible | pesos estándar en Hugging Face | Modelo base; requiere PyTorch u otro runtime convencional |
| `openbmb/MiniCPM-o-4_5` | no disponible | no disponible | no disponible | no disponible | Generación anterior; no se dispone de comparativa cuantitativa en la información |

## Limitaciones y advertencias

- Licencia no disponible: no se puede determinar si el paquete permite uso comercial ni las condiciones de redistribución.
- Idiomas soportados no disponibles: no se puede confirmar el rendimiento multilingüe.
- Longitud de contexto no disponible: no se puede garantizar el manejo de conversaciones o documentos largos.
- Hardware muy específico: solo está verificado en Strix Halo `gfx1151` con ROCm; no hay pruebas publicadas en GPUs NVIDIA u otras aceleradoras.
- Dependencia del runtime: el PR a `Cheblan/faf` está pendiente de `faf` v2.4.0; la ficha se apoya en soporte no fusionado con la rama principal.
- Repositorio sin tracción: 0 descargas y 0 likes en la información disponible, lo que implica un modelo poco validado por la comunidad.
- Riesgo de alucinación: el paquete hereda las limitaciones del modelo base `openbmb/MiniCPM-o-5_5`, del que no se publican benchmarks de precisión ni análisis de sesgos en esta información.
- Peso de la torre LLM (23,51 GiB) hace inviable su ejecución en GPUs consumer de 16 GB o menos con el formato proporcionado.
- Las métricas de latencia publicadas corresponden a monólogos continuos de 10-12 segundos y al endpoint `/ws/live`; no cubren cargas de concurrencia alta salvo el dato `c=4`.

## Enlaces

- Hugging Face: https://huggingface.co/abliter8-ai/MiniCPM-o-5_5-FAF
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-5_5
- Motor de inferencia `Cheblan/faf`: https://github.com/Cheblan/faf
- Interfaz `faf live`: https://github.com/abliter8-ai/OpenBMB-omni-faf-live
- Autor en Hugging Face: https://huggingface.co/abliter8-ai
- Descarga via CLI: `hf download abliter8-ai/MiniCPM-o-5_5-FAF --local-dir ./minicpm-o-55-faf`
