# FujitsuPolycom/kokoro-cuda-fp16

## Resumen

`FujitsuPolycom/kokoro-cuda-fp16` es un paquete de pesos preempaquetados en FP16, embeddings de voz y binarios compilados para el motor `kokoro-cuda`, un runtime CUDA en C puro de 266 KiB que ejecuta el modelo de síntesis de voz `hexgrad/Kokoro-82M` sin dependencias de cuDNN. Lo publica FujitsuPolycom y su objetivo es ofrecer una ruta de despliegue de TTS de baja latencia y sin Python sobre NVIDIA Jetson Orin (`aarch64`, `sm_87`), aunque los ficheros de pesos son reutilizables en cualquier GPU SM80+ recompilando el motor.

El bundle (~170 MiB) incluye los pesos de Kokoro-82M con 447 tensores pre-doblados (`weight_norm` plegado, biases de LSTM pre-sumados, matrices FP16 y parámetros FP32 como normas, biases, `alpha` de Snake, `F0`, `N` y `m_source`), los 54 embeddings de hablante de Kokoro v1.0 en FP16 (`54 × 510 × 256`), el vocabulario de 114 fonemas IPA y binarios `aarch64` (`libkokoro_cuda.so` y `kokoro-cli`) con checksums SHA-256.

Su relevancia radica en el consumo de recursos: 156,10 MiB de pesos más 70,73 MiB de scratchpad estático (226,83 MiB de asignación total en GPU, sin asignaciones dinámicas por llamada) y un rendimiento medido de 10,1–10,4× en tiempo real a 24 kHz mono PCM sobre una Jetson Orin Nano de 8 GiB, con correlación de Pearson de 0,9922 en la forma de onda final frente a la referencia PyTorch FP32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kokoro-82M (modelo base `hexgrad/Kokoro-82M`): red neuronal de TTS con encoder de duración tipo BERT (`bert_dur`), predictor de `F0` y `N`, decodificador con bloques `ups.{0,1}`, convoluciones (`conv_post`) y activaciones Snake |
| Parametros totales | 82 M (modelo base Kokoro-82M); 447 tensores en el bundle FP16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de TTS; la entrada es texto/fonemas IPA, no ventana de contexto) |
| Tipos de cuantizacion | FP16 para matrices de pesos y embeddings de voz; FP32 para normas, biases, `alpha` de Snake, `F0`, `N` y `m_source` |
| Idiomas soportados | en, es, fr, hi, it, ja, pt, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | binario propio (`kokoro_fp16.bin`, `voices_fp16.bin`, `tokens.txt`); no safetensors ni GGUF |
| Tamano del repo | 0,2 GB (~170 MiB de bundle) |
| Pipeline | text-to-speech |
| Voces incluidas | 54 embeddings de hablante Kokoro v1.0 (`54 × 510 × 256` FP16) |
| Vocabulario | 114 entradas de fonemas IPA (`tokens.txt`, 687 B) |
| Binarios incluidos | `bin/aarch64-sm87/libkokoro_cuda.so` (266,4 KiB), `bin/aarch64-sm87/kokoro-cli` (76,8 KiB) |
| Dependencias en runtime | solo `libcuda.so.1` (vía `dlopen`); `libespeak-ng.so.1` opcional para texto a fonemas |

## Arquitectura y entrenamiento

El modelo subyacente es `hexgrad/Kokoro-82M`, un modelo de síntesis de voz de 82 millones de parámetros. El bundle no reentrena el modelo: redistribuye los pesos del modelo base ya transformados para inferencia en el motor `kokoro-cuda`. Las transformaciones aplicadas incluyen el plegado previo de `weight_norm`, la pre-suma de los biases de las LSTM, la preparación de los bloques `ups.{0,1}` para GEMM y la separación entre matrices en FP16 y parámetros sensibles a precisión (normas, biases, `alpha` de Snake, `F0`, `N`, `m_source`) en FP32.

El motor `kokoro-cuda` es una biblioteca compartida de 266,4 KiB escrita en C que abre `libcuda.so.1` mediante `dlopen` y no enlaza cuDNN ni otras bibliotecas de cálculo. Según la auditoría de enlaces publicada, `readelf -d` muestra únicamente `libstdc++`, `libm`, `libgcc_s` y `libc`, y `/proc/self/maps` solo `libcuda.so.1` y `libkokoro_cuda.so`. Los pesos están alineados a 256 bytes y el scratchpad de 70,73 MiB es estático, sin asignaciones dinámicas por llamada.

La paridad numérica frente a la referencia PyTorch FP32 se reporta con correlación de Pearson de 0,9999+ en todas las capas intermedias (`bert_dur`, `d`, `F0_pred`, `N_pred`, `t_en`, `asr`, `dec_x`, `conv_post`) y 0,9922 en la forma de onda final. No se proporcionan datos sobre el dataset de entrenamiento, número de tokens, ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Síntesis de voz (text-to-speech) a 24 kHz mono PCM a partir de texto o fonemas IPA.
- Multilingüe en 8 idiomas: inglés, español, francés, hindi, italiano, japonés, portugués y chino.
- 54 voces de hablante preentrenadas (embeddings Kokoro v1.0), seleccionables con `--voice` (por ejemplo `af_heart`).
- Conversión de texto a fonemas opcional mediante `espeak-ng` del sistema, abierto dinámicamente con `dlopen`; también acepta fonemas IPA directamente con `--phonemes`, lo que permite operar sin `espeak-ng`.
- Ejecución sin Python: el CLI `kokoro-cli` es un binario nativo con `RUNPATH=$ORIGIN`.
- Inferencia con asignación de memoria estática en GPU (sin asignaciones dinámicas por llamada).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada.

## Casos de uso

- Asistentes de voz embebidos en dispositivos Jetson Orin: el bundle incluye binarios `aarch64` `sm_87` listos para ejecutar, con 226,83 MiB de asignación total en GPU, lo que deja margen en equipos de 8 GiB como la Orin Nano.
- Locución en tiempo real en aplicaciones de borde: con 10,1–10,4× RTFx a 24 kHz, un fragmento de 10 segundos de audio se sintetiza en torno a 1 segundo, adecuado para respuestas interactivas.
- Sistemas de megafonía o avisos en producción industrial: el motor no depende de cuDNN ni de Python, lo que simplifica el empaquetado y la auditoría de dependencias en entornos restringidos.
- Generación de audio para contenidos multilingües: las 54 voces y los 8 idiomas permiten producir narraciones en inglés, español, francés, hindi, italiano, japonés, portugués y chino desde un único despliegue.
- Integración en pipelines de accesibilidad (lectura de textos, interfaces para personas con discapacidad visual): el CLI acepta texto o fonemas IPA y escribe WAV directamente, lo que facilita invocarlo desde scripts o servicios.
- Evaluación y prototipado de TTS en GPU de escritorio: los ficheros `kokoro_fp16.bin`, `voices_fp16.bin` y `tokens.txt` son reutilizables en cualquier GPU SM80+ recompilando `libkokoro_cuda.so` y `kokoro-cli` con `make` desde el repositorio `kokoro-cuda`.
- Verificación de integridad en despliegues: el bundle incluye `SHA256SUMS.txt` para validar todos los ficheros antes de ejecutar en producción.

## Benchmarks y rendimiento

Datos medidos por el autor sobre Jetson Orin Nano 8 GiB (`sm_87`):

| Metrica | Valor |
|---|---|
| Huella en GPU (pesos) | 156,10 MiB |
| Huella en GPU (scratchpad estático) | 70,73 MiB |
| Asignacion total en GPU | 226,83 MiB |
| Throughput | 10,1–10,4× RTFx a 24 kHz mono PCM |
| Correlacion de Pearson vs. PyTorch FP32 (capas intermedias) | 0,9999+ |
| Correlacion de Pearson vs. PyTorch FP32 (forma de onda final) | 0,9922 |
| Asignaciones dinamicas por llamada | cero |

No se han publicado resultados de benchmarks estandar (MOS, WER, MMLU u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 226,83 MiB de asignación total en GPU (156,10 MiB de pesos + 70,73 MiB de scratchpad estático).
- GPU objetivo de los binarios incluidos: NVIDIA Jetson Orin (`aarch64`, `sm_87`).
- Otras GPU: cualquier GPU SM80+ puede usar los mismos ficheros de pesos recompilando el motor con `make` desde el repositorio `kokoro-cuda`; no se especifican modelos concretos (A100, H100, RTX 4090) en la información disponible.
- Cabe en GPU de consumo: sí, por huella de memoria (menos de 250 MiB), siempre que se compile el motor para la arquitectura correspondiente.
- Opciones de despliegue: `kokoro-cli` (binario nativo, sin Python) y `libkokoro_cuda.so` (biblioteca compartida enlazable); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 10,1–10,4× RTFx a 24 kHz mono PCM en Jetson Orin Nano 8 GiB; no se proporcionan latencias absolutas por petición.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FujitsuPolycom/kokoro-cuda-fp16 | 82 M (Kokoro-82M) | no aplica (TTS) | 10,1–10,4× RTFx en Jetson Orin Nano; correlación 0,9922 vs. PyTorch FP32 | Apache 2.0 | Hugging Face, binarios `aarch64` `sm_87` incluidos |
| hexgrad/Kokoro-82M | 82 M | no aplica (TTS) | no disponible en la información proporcionada | Apache 2.0 | Hugging Face (modelo base) |
| Otras alternativas de TTS de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa disponible es con el modelo base `hexgrad/Kokoro-82M`, del que este bundle deriva: mismos parámetros y licencia, pero con pesos preempaquetados en FP16 y un motor CUDA sin cuDNN ni Python. No se dispone de datos de otros modelos de TTS comparables en la información proporcionada.

## Limitaciones y advertencias

- Los binarios precompilados solo funcionan en `aarch64` con `sm_87` (Jetson Orin); en `x86_64` u otras SM hay que recompilar el motor desde el repositorio fuente.
- El modelo es exclusivamente de texto a voz: no admite tool calling, agentes, visión ni otras modalidades.
- La conversión de texto a fonemas en `kokoro-cli` abre dinámicamente `libespeak-ng.so.1` (GPLv3) del sistema; no se enlaza ni redistribuye `espeak-ng`, pero en despliegues comerciales conviene revisar la implicación de licencia de esa dependencia opcional. Se puede evitar pasando `--phonemes "<IPA>"`.
- La calidad de la síntesis depende de la corrección de la transcripción fonética; en texto libre sin `espeak-ng` es necesario aportar los fonemas IPA manualmente.
- No se documentan sesgos conocidos, tasas de alucinación ni limitaciones por idioma más allá de la lista de 8 idiomas soportados.
- No se proporcionan métricas subjetivas (MOS) ni de inteligibilidad (WER) que permitan evaluar la calidad percibida frente a otros sistemas TTS.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria publicada.
- La licencia Apache 2.0 permite uso comercial de los pesos, las voces, el vocabulario y los binarios, con atribución a `hexgrad/Kokoro-82M`.

## Enlaces

- Hugging Face: https://huggingface.co/FujitsuPolycom/kokoro-cuda-fp16
- Modelo base: https://huggingface.co/hexgrad/Kokoro-82M
- Repositorio del motor: https://github.com/FujitsuPolycom/kokoro-cuda
