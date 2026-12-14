# BuilderHelm/silero-vad-coreml

## Resumen

Silero VAD v6.2.1 · Core ML es una conversión a Core ML del detector de actividad de voz (VAD) Silero VAD v6.2.1, desarrollada por BuilderHelm AI sobre el checkpoint original del equipo Silero. El modelo resuelve un problema muy concreto: ejecutar detección de voz en tiempo real sobre Apple Silicon (Neural Engine, CPU o GPU) sin dependencias de Python ni de PyTorch en tiempo de inferencia, integrándose de forma nativa en aplicaciones Swift para macOS 14+ e iOS 15+.

La conversión unifica el grafo completo en una sola llamada Core ML: procesa 8 tramas secuenciales de 512 muestras (32 ms cada una) con una ventana de contexto móvil de 64 muestras y agrega las probabilidades mediante noisy-OR, entregando una probabilidad de voz por bloque de 256 ms. El bundle compilado ocupa 1,01 MB y, según el autor, alcanza 1.423× tiempo real sobre un Mac con chip M5 usando `CPU_AND_NE`, con una huella física máxima de 11,2 MB.

Es relevante para desarrolladores que necesitan VAD de baja latencia y bajo consumo en el ecosistema Apple: dictado, subtitulado, grabación activada por voz, preprocesado de ASR o agentes conversacionales on-device. No es un modelo nuevo: los pesos se exportan directamente del checkpoint TorchScript de Silero v6.2.1 sin reentrenamiento ni fine-tuning.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | STFT + encoder CNN de 4 capas + decoder LSTM (unificado en un solo grafo Core ML) |
| Parametros totales | no disponible (bundle compilado de 1,01 MB en FP32/FP16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 ms por inferencia (64 muestras de contexto + 4.096 muestras actuales a 16 kHz) |
| Tipos de cuantizacion | FP32 / FP16 (MLProgram); no se documentan otras precisiones |
| Idiomas soportados | en (el VAD es agnóstico al idioma en la práctica, pero la model card solo declara inglés) |
| Licencia | MIT |
| Formato de pesos | `.mlmodelc` compilado (1,01 MB) y `.mlpackage` portable (0,99 MB) |
| Frecuencia de muestreo | 16 kHz mono |
| Estado recurrente | LSTM con hidden state y cell state de 128 dimensiones cada uno |
| Plataformas | macOS 14+, iOS 15+, Apple Silicon (ANE/CPU/GPU) |
| Version base | Silero VAD v6.2.1 (commit fijado) |

## Arquitectura y entrenamiento

El modelo es una conversión, no un entrenamiento nuevo. La arquitectura subyacente de Silero VAD combina una etapa de extracción de características tipo STFT, un encoder convolucional de 4 capas y un decoder LSTM que mantiene estado recurrente entre llamadas. La conversión a Core ML "desenrolla" 8 tramas de 512 muestras (32 ms) en un único grafo, con una ventana de contexto móvil de 64 muestras, y agrega las 8 probabilidades parciales mediante noisy-OR (`1 - Π(1 - p_i)`) para producir una única probabilidad de voz por bloque de 256 ms.

El contrato de tensores es explícito: entrada `audio_input` de forma `[1, 4160]` float32, `hidden_state` y `cell_state` de `[1, 128]` float32; salidas `vad_output` `[1, 1]`, `new_hidden_state` y `new_cell_state` `[1, 128]`. El estado recurrente se pasa explícitamente entre llamadas, lo que permite streaming con estado sin recálculo. No se realizó reentrenamiento ni fine-tuning: los pesos provienen directamente del checkpoint TorchScript de Silero v6.2.1. La model card no detalla la composición del dataset original de entrenamiento ni si hubo RLHF/DPO, por lo que esos datos no están disponibles en la información proporcionada.

## Capacidades

- Detección de actividad de voz (VAD) binaria por ventana de 256 ms con probabilidad asociada.
- Inferencia con estado recurrente: mantiene hidden y cell state entre bloques para streaming continuo.
- Procesamiento offline de ficheros con memoria acotada O(1) mediante el SDK BuilderHelmAudio.
- Streaming en vivo desde micrófono con configuración de umbral y duración mínima de silencio.
- Ejecución en Apple Neural Engine, CPU o GPU mediante selección de `computeUnits`.
- Verificación de integridad: el SDK descarga un commit fijado y comprueba checksums SHA-256 por fichero.
- No soporta tool calling, function calling, agentes, visión, audio generation ni razonamiento multi-step: es exclusivamente un clasificador de voz/no voz.

## Casos de uso

- Dictado por voz en apps macOS/iOS: el VAD filtra silencios antes de enviar audio al ASR, reduciendo coste y latencia; encaja por su huella de 11,2 MB y su ejecución en ANE.
- Grabación activada por voz: el detector abre y cierra segmentos de grabación según eventos de habla, con `minSilenceDurationSeconds` configurable para evitar cortes prematuros.
- Preprocesado de pipelines ASR: segmentar audio largo en regiones con voz antes de transcribir, aprovechando el escaneo de ficheros en memoria O(1).
- Subtitulado y transcripción de reuniones: detección de turnos de habla en audio de 1 hora a 1.423× tiempo real según el autor, lo que permite procesar reuniones completas en segundos.
- Agentes conversacionales on-device: interrumpir la síntesis de voz cuando el usuario empieza a hablar, usando streaming con estado y latencia de bloque de 256 ms.
- Ahorro energético en dispositivos: al ejecutarse en Neural Engine con un bundle de 1 MB, permite mantener el micrófono activo con consumo mínimo en comparación con modelos en Python/PyTorch.
- Filtrado de ruido y control de calidad de audio: descartar grabaciones sin voz antes de almacenarlas o enviarlas a la nube.

## Benchmarks y rendimiento

Los datos disponibles provienen de la model card del autor y miden rendimiento de ejecución, no calidad de clasificación frente a otros VAD.

| Metrica | Entorno | Resultado |
|---|---|---|
| Throughput en fichero de 1 hora | Mac M5, `CPU_AND_NE`, SDK BuilderHelmAudio | 1.423× tiempo real (2,53 s de reloj) |
| Huella fisica maxima | Mac M5, `CPU_AND_NE` | 11,2 MB |
| RSS maximo | Mac M5, `CPU_AND_NE` | 19,0 MB |
| Deriva de fronteras | 405 segmentos de voz | 0 muestras de desviación (405/405) |
| Paridad de decisión PyTorch vs Core ML | 32 bloques (silencio, ruido, voz) | 0 discrepancias; diferencia máxima de probabilidad 0,0015 en `speech_fixture` |
| Tamano del bundle compilado | `.mlmodelc` | 1,01 MB |
| Tamano del paquete portable | `.mlpackage` | 0,99 MB |

No se han publicado resultados de benchmarks estándar (como métricas de precisión/recall sobre datasets de referencia) en la información disponible.

## Requisitos de hardware

- VRAM/espacio: bundle de 1,01 MB; huella física máxima reportada de 11,2 MB y RSS de 19,0 MB en M5.
- Plataformas: Apple Silicon Macs con macOS 14+ e iOS 15+; validado en un Mac físico con chip M5.
- GPU/acceleradores: Apple Neural Engine, CPU o GPU mediante `computeUnits` (`.neuralEngine`, `CPU_AND_NE`, etc.).
- No está pensado para GPU NVIDIA ni para ejecución en Linux/Windows: es un bundle Core ML.
- Despliegue: Core ML nativo, SDK Swift BuilderHelmAudio; no aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia: bloque de 256 ms por inferencia; throughput de 1.423× tiempo real en el hardware validado.
- Memoria: escaneo de ficheros en O(1) gracias al estado recurrente explícito.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto/ventana | Licencia | Plataforma |
|---|---|---|---|---|---|
| BuilderHelm/silero-vad-coreml | VAD (STFT + CNN + LSTM) | no disponible (bundle 1,01 MB) | 256 ms por bloque | MIT | Apple Silicon (Core ML) |
| snakers4/silero-vad v6.2.1 | VAD (STFT + CNN + LSTM) | no disponible | 32 ms por trama (original) | MIT | PyTorch, ONNX, multi-plataforma |
| WebRTC VAD | VAD clásico (GMM) | no aplica | tramas de 10/20/30 ms | BSD | Multi-plataforma, CPU |
| Silero VAD ONNX (comunidad) | VAD exportado | no disponible | variable | MIT | ONNX Runtime, multi-plataforma |

La ventaja principal frente al Silero original y a las exportaciones ONNX es la integración nativa en Apple Silicon con ejecución en ANE y un grafo unificado de 256 ms; la desventaja es que queda restringido al ecosistema Apple. Frente a WebRTC VAD, ofrece un modelo neuronal con mejor robustez en ruido, a costa de mayor complejidad de integración.

## Limitaciones y advertencias

- Solo plataformas Apple: no ejecutable en Linux, Windows ni GPU NVIDIA.
- Idioma declarado: únicamente inglés en la model card; el comportamiento en otros idiomas no está validado explícitamente.
- Es un VAD, no un modelo de propósito general: no genera texto, no razona ni soporta tool calling.
- Riesgo de falsos positivos/negativos en audio con ruido de fondo, música o habla solapada; la model card no reporta métricas de precisión/recall sobre datasets estándar.
- Los benchmarks de rendimiento provienen del autor y de un único dispositivo (M5); pueden no reproducirse en otros chips.
- La licencia MIT permite uso comercial, pero conviene verificar la licencia del modelo base Silero VAD v6.2.1 y mantener la atribución correspondiente.
- El SDK BuilderHelmAudio descarga el bundle desde un commit fijado y verifica checksums; en entornos sin red o con proxies restrictivos puede requerir configuración adicional.
- No se documenta cuantización INT8 ni otras precisiones; solo FP32/FP16.
- El estado recurrente debe gestionarse correctamente entre llamadas; un mal manejo del `hidden_state`/`cell_state` degrada la detección.

## Enlaces

- Hugging Face: https://huggingface.co/BuilderHelm/silero-vad-coreml
- Modelo base: https://github.com/snakers4/silero-vad/tree/v6.2.1
- Repositorio del SDK: https://github.com/BuilderHelm/BuilderHelmAudio
- Perfil del autor: https://huggingface.co/BuilderHelm
- Producto del autor (ZenVoice): https://getzenvoice.com
- Descarga ZenVoice para Mac: https://getzenvoice.com/download
- Repositorio Silero VAD: https://github.com/snakers4/silero-vad
