# AXERA-TECH/Fun-ASR-Nano-2512-AX8860-llama.cpp

## Resumen

Fun-ASR-Nano-2512-AX8860 es una adaptación del modelo de reconocimiento automático del habla (ASR) Fun-ASR-Nano-2512 de FunAudioLLM, empaquetada por AXERA-TECH para ejecutarse en la NPU de cuatro núcleos del SoC AX8860 mediante un fork de llama.cpp con backend ggml-axera. El modelo completo ocupa unos 596 millones de parámetros (metadatos del Hub) y combina un codificador de audio SAN-M de 70 capas con un adaptador de 2 capas y un decodificador de lenguaje basado en Qwen3-0.6B.

Resuelve el problema del reconocimiento de voz multilingüe (chino, inglés, japonés y cantonés) directamente en el borde, sin depender de GPU ni de la nube: procesa fragmentos de hasta 30 segundos con una tasa de tiempo real (RTF) de 0,024 a 0,031 en el núcleo y de 0,055 a 0,061 en HTTP de extremo a extremo. Es relevante porque demuestra la viabilidad de ASR de alta precisión en hardware especializado con 2.300 MB de memoria CMM (4,8 % de los 48.128 MB disponibles).

La distribución incluye binarios estáticos AArch64 (llama-mtmd-cli, llama-server, llama-completion), los kernels NPU compilados para AX8860, los pesos GGUF en BF16 y un servidor compatible con OpenAI.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de audio SAN-M de 70 capas + adaptador de 2 capas + LLM Qwen3-0.6B |
| Parametros totales | 596.049.920 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 (parámetro `c4096` en kernels), fragmento de audio máximo de 30 s |
| Tipos de cuantizacion | LLM en BF16 (GGUF); audio codificador/adaptador en BF16 o Q8_0; kernels NPU en audio BF16 con residuos FP32 y LLM MXFP8 |
| Idiomas soportados | Chino (zh), inglés (en), japonés (ja), cantonés (yue) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), `.axmodel` (kernels NPU AX8860) |

Otros datos relevantes de la ficha: script `bench.sh` de autocomprobación determinista; binarios estáticos AArch64; dependencia del SDK `ax_sys V0.13.1`; el archivo `fun-asr-nano-2512-bf16.gguf` ocupa 1,2 GB, el `mmproj` BF16 448 MB y su variante Q8_0 242 MB; el repositorio completo ocupa 3,9 GB.

## Arquitectura y entrenamiento

La arquitectura sigue el esquema encoder-adaptador-decoder. El codificador de audio SAN-M de 70 capas transforma la señal acústica; un adaptador de 2 capas proyecta la salida hacia el espacio de embebidos del decodificador de lenguaje Qwen3-0.6B, que genera el texto transcrito. El despliegue en AX8860 divide la carga en tres kernels `.axmodel`: el codificador más el adaptador (1,2 MB), el prefilling de Qwen3-0.6B con ventana `prefill256` (1,8 MB) y el decodificado con `lm_head` fusionado y `g28` (6,2 MB). Un `manifest.json` describe el modelo (`fun_asr_nano`) con 40 bancos compartidos.

En el backend, el decodificado del LLM usa MXFP8 con `lm_head` fusionado y el codificador usa BF16 con residuos FP32; la precisión del codificador de audio frente a la referencia PyTorch FP32 en host alcanza un coseno de 0,9895 a 0,9998 (11 de 12 tokens superan 0,9982). No se detallan en la información disponible los datos de entrenamiento (número de tokens, composición del corpus, uso de RLHF/DPO), que pertenecen al modelo base FunAudioLLM/Fun-ASR-Nano-2512; esta tarjeta solo recoge la adaptación de despliegue.

## Capacidades

- Reconocimiento automático del habla en chino, inglés, japonés y cantonés.
- Transcripción con detección de idioma en fragmentos de hasta 30 segundos.
- Procesamiento directo de audio `.wav`, `.mp3` y `.flac` sin necesidad de `ffmpeg` en el dispositivo (decodificación integrada mediante miniaudio en llama.cpp).
- Servidor HTTP compatible con OpenAI mediante `llama-server`, con restricción a una petición concurrente (`-np 1`) en el backend AXERA.
- Modo de decodificación determinista (`--temp 0 --top-k 1`) y control de longitud de salida (`-n`).
- Uso mediante CLI (`llama-mtmd-cli`) o API HTTP; el modelo no es un asistente generalista, sino un transcriptor especializado de voz a texto.
- Capacidad de conversación multi-turno en el pipeline declarado (etiqueta `conversational`), pero sin `tool calling` ni agentes descritos en la información disponible.

## Casos de uso

- Transcripción de reuniones y notas de voz: con una ventana de 30 segundos por fragmento y RTF de 0,024-0,061, el modelo procesa audio en tiempo real o más rápido en un dispositivo AX8860, permitiendo resúmenes locales sin enviar audio a la nube.
- Subtitulado y doblaje: la salida en chino, inglés, japonés y cantonés cubre los cuatro idiomas de la plataforma; con la API HTTP compatible con OpenAI es posible alimentar un servicio de subtítulos en directo.
- Asistentes de voz en el borde: con un codificador de 1,2 MB y decodificación a 162-176 tok/s, un asistente embebido puede transcribir comandos de voz con latencia de 132-223 ms de núcleo.
- Servicio de transcripción de archivos: el servidor HTTP permite procesar lotes de grabaciones (podcasts, entrevistas) desde un cliente Python estándar sin dependencias de `ffmpeg`.
- Investigación en ASR y reproducción de resultados: al incluir `ref/host_golden_summary.json` y `bench.sh`, es útil para comparar precisión de proxies sobre NPU frente a la referencia PyTorch FP32.
- Integración en dispositivos de terceros sobre AX8860: gracias a los kernels `.axmodel` y al `manifest.json` con 40 bancos compartidos, se puede integrar el modelo en firmware con el SDK `ax_sys V0.13.1`.
- Evaluación de backend ggml-axera: el fork de llama.cpp con soporte AXERA sirve de banco de pruebas para cuantizaciones MXFP8 y fusión de `lm_head`.

## Benchmarks y rendimiento

Rendimiento medido en AX8860 de 4 núcleos NPU (`ax_sys V0.13.1`, `mmproj` BF16, CMM 2.300/48.128 MB):

| Caso de uso | Duración audio | Enc+Prefill | Decode | Velocidad decoding | Tiempo núcleo | RTF núcleo | HTTP extremo a extremo | RTF HTTP |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| zh.mp3 | 5,62 s | 75,0 ms | 57,6 ms (11 tok) | 173,5 tok/s | 132,6 ms | 0,0236 | 312,1 ms | 0,0556 |
| en.mp3 | 7,18 s | 97,2 ms | 123,1 ms (21 tok) | 162,4 tok/s | 220,4 ms | 0,0307 | 434,1 ms | 0,0605 |
| ja.mp3 | 7,22 s | 74,6 ms | 148,6 ms (27 tok) | 175,0 tok/s | 223,2 ms | 0,0309 | 437,2 ms | 0,0605 |
| yue.mp3 | 5,18 s | 74,3 ms | 73,7 ms (14 tok) | 176,5 tok/s | 148,7 ms | 0,0287 | 315,8 ms | 0,0609 |

Precisión: el codificador de audio frente a FP32 del host presenta coseno de 0,9895 a 0,9998 (11 de 12 tokens por encima de 0,9982).

No se han publicado resultados de benchmarks comparativos (WER por idioma, MMLU, etc.) en la información disponible.

## Requisitos de hardware

- Acelerador: NPU AX8860 de 4 núcleos (obligatorio en esta arquitectura de kernels). No hay soporte documentado para GPU convencional en esta tarjeta.
- Memoria de kernel: 2.300 MB de CMM de 48.128 MB totales (4,8 % del presupuesto).
- Almacenamiento: 3,9 GB para el repositorio completo; 1,2 GB el GGUF del LLM BF16; 448 MB `mmproj` BF16 o 242 MB en Q8_0.
- SDK/prerrequisitos: `ax_sys V0.13.1`; binarios estáticos AArch64; no requiere `ffmpeg` en el dispositivo.
- Opciones de despliegue: `llama-mtmd-cli` (CLI), `llama-server` (API compatible con OpenAI, restringido a `-np 1` en este backend), `llama-completion`; scripts `run.sh`, `client.py`, `bench.sh`.
- Latencia y throughput: RTF núcleo 0,0236-0,0309 y HTTP 0,0556-0,0609; decoding de 162,4 a 176,5 tok/s en estado estacionario.
- Nota sobre GPU de consumo: no aplica para esta variante; los requisitos de hardware se definen por el SoC AX8860, no por VRAM de GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fun-ASR-Nano-2512-AX8860 (esta ficha) | ~596 M (70L SAN-M + Qwen3-0.6B) | 4096, fragmento 30 s | RTF 0,024-0,061; 162-176 tok/s | Apache 2.0 | Hub HF, binarios NPU AX8860 |
| FunAudioLLM/Fun-ASR-Nano-2512 (modelo base) | No disponible en esta ficha | No disponible | No disponible | Apache 2.0 (heredada) | Hub HF |
| Fun-ASR-MLT-Nano-2512 (rama multilingüe) | No disponible en esta ficha | No disponible | No disponible | Apache 2.0 | Rama del mismo repositorio, 31 idiomas |

No se dispone en la información de benchmarks comparativos frente a otros modelos ASR de la misma categoría.

## Limitaciones y advertencias

- Idiomas: la rama `main` solo cubre chino, inglés, japonés y cantonés; el coreano (`audio/ko.mp3`) produce transcripciones erróneas en esta variante. Para más idiomas hay que usar la rama `Fun-ASR-MLT-Nano-2512`.
- Longitud: cada fragmento de audio se limita a 30 segundos (`FUNASR_CHUNK_SEC=30`, `c4096`), por lo que audios más largos exigen segmentación externa.
- Concurrencia: el backend AXERA impone `-np 1`, de modo que el servidor atiende una petición simultánea por proceso.
- Dependencia de hardware: el modelo está acoplado a AX8860 y al SDK `ax_sys V0.13.1`; los kernels `.axmodel` no se ejecutan en CPUs o GPUs convencionales.
- Determinismo y calidad: las métricas publicadas son de RTF y velocidad; no hay WER por idioma ni evaluación de sesgos, por lo que la calidad de transcripción en dominios concretos debe validarse localmente contra `ref/host_golden_summary.json`.
- Riesgo de alucinación: como modelo generativo ASR, puede producir texto no presente en el audio en condiciones de ruido o idiomas no soportados.
- Licencia: Apache 2.0 de FunAudioLLM, permite uso comercial con atribución y conservación de avisos; sin embargo, los kernels y binarios propios de AXERA-TECH se distribuyen en el mismo repositorio y no se detalla en esta ficha su licencia específica más allá de la etiqueta Apache 2.0.
- Tamaño de muestra: la tarjeta solo evalúa 4-5 audios de ejemplo; las cifras de RTF pueden variar en otros contenidos y en otras cargas del SoC.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AXERA-TECH/Fun-ASR-Nano-2512-AX8860-llama.cpp
- Modelo base: https://huggingface.co/FunAudioLLM/Fun-ASR-Nano-2512
- Rama multilingüe (31 idiomas): https://huggingface.co/AXERA-TECH/Fun-ASR-Nano-2512-AX8860-llama.cpp/tree/Fun-ASR-MLT-Nano-2512
- Fork de llama.cpp: https://github.com/ZY-2012/llama.cpp/tree/fun-asr-nano
- Kernels ax-dsl: https://github.com/ZY-2012/ax-dsl-kernels/tree/fun-asr-nano
