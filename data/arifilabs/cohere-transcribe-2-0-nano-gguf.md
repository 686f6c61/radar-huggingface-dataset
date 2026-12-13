# ArifiLabs/Cohere-Transcribe-2.0-Nano-GGUF

## Resumen

Cohere Transcribe 2.0 Nano (GGUF) es una cuantización en formato GGUF del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0-nano, publicada por Arifi Labs para su motor de inferencia nativo en C++ llama-voice.cpp. El modelo base lo desarrolla Cohere Labs y esta disenado para transcripcion de voz a texto multilingue en 14 idiomas, con un total de 455.944.695 parametros, lo que lo situa en la categoria de modelos ASR compactos aptos para hardware de consumo.

La propuesta de valor de esta publicacion es el rendimiento en tiempo real sobre CPU e iGPU sin depender de Python ni de PyTorch: segun la model card, alcanza 38,9x de tiempo real en CPU AVX-512 con la cuantizacion Q4_K (273 MiB, 0 MiB de VRAM) y 56,4x en una iGPU Vulkan (137 ms por segmento), con una tasa de error de palabra (WER) de en torno al 7 % en las cuantizaciones Q4_K y Q5_0. La version v0.6.0 del motor anade batching de Conformer con relleno 4D, decodificacion greedy con reduccion dinamica del lote activo y un endpoint HTTP de transcripcion por lotes.

Es relevante ahora porque cubre el nicho de STT local de baja latencia para domotica, asistentes de voz y transcripcion en dispositivos sin GPU dedicada, con licencia Apache-2.0 y pesos de entre 273 y 467 MiB segun cuantizacion, lo que facilita su integracion en entornos embebidos y despliegues de borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (encoder de atencion y convolucion) para ASR; cuantizado con ggml |
| Parametros totales | 455.944.695 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa audio por segmentos; batching automatico para audio de mas de 35 s) |
| Tipos de cuantizacion | Q4_K (273,4 MiB), Q5_0 (315,2 MiB), Q8_0 (467,1 MiB) |
| Idiomas soportados | en, fr, de, it, es, pt, el, nl, pl, ar, vi, zh, ja, ko (14 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es un sistema de reconocimiento automatico del habla basado en arquitectura Conformer, que combina mecanismos de atencion con capas convolucionales para capturar dependencias locales y globales en la senal de audio. La publicacion de Arifi Labs es una conversion y cuantizacion a GGUF mediante la libreria ggml, pensada para ejecutarse con el motor llama-voice.cpp, que implementa batching de Conformer con relleno 4D y decodificacion greedy con reduccion dinamica del lote activo, con paridad exacta respecto a la inferencia con lote de tamano 1.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de audio utilizados en el entrenamiento, la composicion del dataset, ni si el modelo base empleo tecnicas de RLHF o DPO. La model card del autor de la cuantizacion menciona integracion con el modelo de reduccion de ruido DPDFNet Natural Mode v3, con el que se alcanza un 3,4 % de WER en condiciones de ruido de ventilador de cocina a -6 dB, y funciones de autocorreccion progresiva (holdback de una palabra y correccion en vivo) implementadas en el motor, no en los pesos.

## Capacidades

- Transcripcion de voz a texto (ASR/STT) en 14 idiomas: ingles, frances, aleman, italiano, espanol, portugues, griego, neerlandes, polaco, arabe, vietnamita, chino, japones y coreano.
- Generacion de marcas de tiempo a nivel de palabra mediante la CLI de llama-voice.cpp.
- Diarizacion de multiples hablantes (etiqueta diarization en la model card; el flujo de reunion se ilustra en la documentacion del autor).
- Procesamiento por lotes: batching automatico de segmentos de audio de mas de 35 s y endpoint HTTP POST /v1/batches/transcriptions con respuesta JSON y streaming SSE ordenado por duracion.
- Autocorreccion en vivo con retencion de una palabra (frontier holdback) y correccion en blanco y ambar durante la transcripcion.
- Inferencia en CPU pura (--stt-cpu) sin uso de VRAM, o aceleracion por iGPU mediante Vulkan.
- Integracion con Home Assistant mediante Wyoming para voz en domotica.
- No se documentan capacidades de tool calling, razonamiento multi-paso ni procesamiento de vision o audio mas alla de la transcripcion.

## Casos de uso

- Domotica y asistentes de voz locales: el modelo Q5_0 (315 MiB) se integra con Home Assistant via Wyoming y responde en 58 ms en turnos cortos sobre iGPU Vulkan, lo que permite comandos de voz con latencia imperceptible sin enviar audio a la nube.
- Transcripcion en portatiles sin GPU: con la cuantizacion Q4_K (273 MiB) y el modo --stt-cpu se obtiene 38,9x de tiempo real en CPU AVX-512 con 0 MiB de VRAM, adecuado para dictado y notas de voz en equipos de 8 GB.
- Actas de reuniones con multiples hablantes: la diarizacion y las marcas de tiempo por palabra permiten generar transcripciones atribuidas por hablante en flujos de reunion ilustrados por el autor.
- Procesamiento por lotes de archivos de audio: el endpoint POST /v1/batches/transcriptions y el batching automatico para audio de mas de 35 s (136,3x de tiempo real) permiten transcribir archivos largos o colas de grabaciones de forma eficiente.
- Transcripcion en entornos ruidosos: combinado con DPDFNet Natural Mode v3 alcanza un 3,4 % de WER con ruido de ventilador a -6 dB, util para cocinas, talleres o espacios con ruido de fondo constante.
- Subtitulado y busqueda de contenido audiovisual: las marcas de tiempo por palabra facilitan la generacion de subtitulos sincronizados y la indexacion de audio para busqueda.
- Despliegue en dispositivos de borde: el tamano reducido (menos de 500 MiB en todas las cuantizaciones) permite ejecutar la transcripcion en mini-PC, Raspberry Pi con CPU moderna o dispositivos embebidos con iGPU.

## Benchmarks y rendimiento

Datos publicados en la model card del autor de la cuantizacion (no se dispone de resultados de benchmarks del modelo base en la informacion proporcionada):

| Metrica | Q4_K | Q5_0 | Q8_0 |
|---|---|---|---|
| Tamano | 273,4 MiB | 315,2 MiB | 467,1 MiB |
| WER | 7,0 % | 7,1 % | no disponible |
| Velocidad CPU AVX-512 | 38,9x tiempo real | no disponible | no disponible |
| Velocidad iGPU Vulkan | no disponible | 56,4x tiempo real (137 ms) | no disponible |
| VRAM | 0 MiB (modo CPU) | 0 MiB (modo CPU) | no disponible |

Otras cifras de la model card: 177,4x de tiempo real en Vulkan0 con batching (410,2 ms para 72,8 s de audio), 78,7x en CPU pura con 0 MiB de VRAM y paridad exacta del 100 % respecto a lote de tamano 1; 22,7x mas rapido que PyTorch en CPU; 3,4 % de WER con DPDFNet Natural Mode v3 en ruido de -6 dB. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) por tratarse de un modelo ASR.

## Requisitos de hardware

- VRAM: 0 MiB en modo CPU (--stt-cpu); en iGPU Vulkan la huella es minima, aunque la model card no especifica el consumo exacto de VRAM en ese modo.
- GPU recomendadas: iGPU AMD Radeon 780M, Apple Silicon o NVIDIA con soporte Vulkan; no se requiere GPU dedicada.
- CPU: funciona en cualquier CPU de portatil; el rendimiento de 38,9x tiempo real se mide en CPU con AVX-512.
- Cabe en GPU de consumo: si, y tambien en mini-PC de 8 GB sin GPU dedicada (recomendado Q4_K).
- Opciones de despliegue: llama-voice.cpp (CLI y servidor HTTP con endpoint de lotes); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 137 ms por segmento en Vulkan (56,4x tiempo real), 58 ms en turnos cortos, 38,9x tiempo real en CPU AVX-512, 136,3x tiempo real con batching automatico para audio de mas de 35 s.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 Nano (GGUF) | 455,9 M | 14 | GGUF | Apache-2.0 | Cuantizaciones de 273 a 467 MiB; CPU e iGPU |
| Cohere Transcribe 2.0 (GGUF) | no disponible (modelo de 2B segun la model card) | no disponible | GGUF | Apache-2.0 | Version de maxima precision para dictado, segun el autor |
| Whisper (variantes pequenas) | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion |

No se dispone de datos de benchmarks comparativos con otros modelos ASR en la informacion proporcionada.

## Limitaciones y advertencias

- El WER de las cuantizaciones Q4_K y Q5_0 ronda el 7 %, frente a la precision del modelo base sin cuantizar, que no se detalla; para maxima fidelidad el autor recomienda Q8_0 o la version de 2B.
- El rendimiento de 3,4 % de WER en ruido depende de combinar el modelo con DPDFNet Natural Mode v3; sin reduccion de ruido el WER en condiciones adversas sera mayor.
- La cobertura linguistica se limita a los 14 idiomas listados; no se documenta el rendimiento por idioma.
- La cuantizacion GGUF esta pensada para llama-voice.cpp; su uso en otros motores (llama.cpp, Ollama, vLLM) no esta documentado y puede no ser compatible.
- No se documentan sesgos conocidos, riesgos de alucinacion especificos ni limitaciones de contexto en la informacion proporcionada.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar los terminos del modelo base CohereLabs/cohere-transcribe-2.0-nano antes de desplegarlo en produccion.
- Las cifras de velocidad y WER provienen de la model card del autor de la cuantizacion y no han sido verificadas de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/ArifiLabs/Cohere-Transcribe-2.0-Nano-GGUF
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Motor de inferencia: https://github.com/ArifiLabs/llama-voice.cpp
- Version de 2B: https://huggingface.co/ArifiLabs/Cohere-Transcribe-2.0-GGUF
- Reduccion de ruido: https://huggingface.co/ArifiLabs/DPDFNet-GGUF
- Paquete para domotica: https://huggingface.co/ArifiLabs/llama-voice-gguf
