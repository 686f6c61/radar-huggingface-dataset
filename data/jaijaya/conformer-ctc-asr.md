# JaiJaya/conformer-ctc-asr

## Resumen

Conformer-CTC ASR es un checkpoint experimental de reconocimiento automático del habla (ASR) en inglés, desarrollado desde cero por el autor JaiJaya. Se trata de un modelo pequeño de 21,55 millones de parámetros entrenado sobre LibriSpeech (1000 h) en una única GPU RTX 3060 de 12 GB, inspirado en la arquitectura `stt_en_conformer_ctc_small_ls` de NVIDIA NeMo. El modelo sigue una arquitectura Conformer con CTC como función de pérdida, sin decodificador autorregresivo ni módulo de atención sobre texto.

El modelo resuelve la transcripción de audio a texto en inglés con una ventana de contexto acústico limitada a segmentos de hasta 15 segundos. Su relevancia radica en que demuestra que es posible entrenar un sistema ASR funcional en hardware de consumo, algo útil para investigadores que quieran reproducir o modificar el pipeline completo sin grandes presupuestos de cómputo. No obstante, el propio autor lo etiqueta como experimental y sus resultados quedan lejos de los modelos de referencia de NVIDIA.

La arquitectura emplea `Conv2dSubsampling` 4× para reducir la señal a tramas de 25 Hz (40 ms), nueve bloques Conformer tipo Macaron con `d_model=320`, cuatro cabezas de atención y una convolución depthwise de kernel 15, seguida de una proyección lineal a 29 clases CTC (caracteres ASCII). El vocabulario es a nivel de carácter, no de subpalabra.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Conformer (encoder) + CTC, `TinyCTCModel` |
| Parámetros totales | 21.551.037 (21,55 M) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | segmentos de audio de hasta 15 s (filtro de duración en evaluación) |
| Tipos de cuantización | no disponible (solo checkpoint PyTorch FP32) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`best_wer_model.pt`, 253,12 MiB), no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es un encoder Conformer puro con cabeza CTC. La entrada de audio pasa por `Conv2dSubsampling` con factor 4, que reduce la resolución temporal a 25 Hz (tramas de 40 ms). A continuación se apilan 9 bloques `ConformerBlock` en configuración Macaron, con `d_model=320`, 4 cabezas de atención, `dim_feedforward=1280` y activación SiLU. Cada bloque incorpora una convolución depthwise `Conv1d(kernel_size=15)` con `BatchNorm1d`, y la salida final pasa por `LayerNorm` y una capa `Linear(320 → 29)` que produce las posteriores CTC sobre un vocabulario de 29 símbolos (blank=0, a-z=1..26, apóstrofo=27, espacio=28).

El entrenamiento se realizó sobre LibriSpeech (configuración de 1000 h), con precisión mixta (AMP) en una RTX 3060 de 12 GB. El checkpoint `best_wer_model.pt` se guardó en la época 48, paso 384.000, con un WER de desarrollo en `dev-clean` de 6,83 % en AMP. No se menciona en la información disponible el uso de RLHF, DPO ni datos adicionales fuera de LibriSpeech. El repo incluye un léxico de 40.000 palabras (`vocab_lexicon.json`) para el decodificador Prefix Beam-25 y un archivo `config_1000h.yaml` con la configuración de entrenamiento.

## Capacidades

- Transcripción de voz a texto en inglés a nivel de carácter (salida CTC sin puntuación ni mayúsculas).
- Decodificación greedy CTC y decodificación Prefix Beam-25 con léxico externo de 40.000 palabras.
- Decodificación con "snapping" (ajuste por similitud `difflib`) sobre las hipótesis del beam search.
- Procesamiento de segmentos de audio de hasta 15 segundos.
- Inferencia en CPU con RTF bajo (hasta 437,5× en el checkpoint temprano y 60,6× con beam search en el modelo final, según el autor).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multimodales.
- No soporta otros idiomas distintos del inglés.

## Casos de uso

- Transcripción offline de audios cortos en inglés: el modelo puede integrarse en scripts locales para convertir archivos WAV de hasta 15 s en texto, con un coste computacional mínimo y sin dependencia de servicios en la nube.
- Prototipado académico de pipelines ASR: sirve como base reproducible para estudiar el efecto del vocabulario, el decodificador o el tamaño del modelo sin necesidad de GPUs de gama alta.
- Evaluación comparativa de decodificadores CTC: al incluir léxico y scripts de beam search, permite medir la diferencia entre greedy, beam sin léxico y beam con léxico en un mismo checkpoint.
- Aplicaciones de voz en tiempo real en CPU: su RTF de 0,00659 en greedy (151,8× tiempo real) lo hace viable para demos de transcripción en vivo en portátiles sin GPU.
- Generación de datasets etiquetados: puede usarse para preanotar audio en inglés y revisar manualmente, reduciendo el coste de transcripción en proyectos de investigación.
- Docencia y formación: su tamaño reducido y su código fuente abierto permiten explicar el funcionamiento interno de un Conformer-CTC paso a paso en cursos de aprendizaje profundo aplicado al habla.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre LibriSpeech (test-clean y test-other, filtro de duración ≤15 s). Ninguno está verificado de forma independiente (`verified: false`).

| Modo de decodificación | test-clean WER | test-clean CER | test-other WER | test-other CER | RTF CPU (4 hilos) |
|---|---|---|---|---|---|
| Greedy CTC | 6,97 % | 2,10 % | 17,41 % | 6,51 % | 0,00659 (151,8×) |
| Beam-25 sin léxico | 6,90 % | 2,08 % | 17,16 % | 6,44 % | no disponible |
| Beam-25 + léxico 40k, sin snapping | 6,34 % | 1,99 % | 16,29 % | 6,30 % | no disponible |
| Beam-25 + léxico 40k + snapping | 6,07 % | 2,08 % | 15,51 % | 6,44 % | 0,01651 (60,6×) |
| Referencia NVIDIA NeMo `stt_en_conformer_ctc_small_ls` (~13 M) | ~3,4 % (~2,4 % con LM) | no disponible | ~8,8 % (~5,8 % con LM) | no disponible | referencia |

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en FP32 para el checkpoint de 253 MiB; no se han publicado requisitos oficiales.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el autor lo entrenó en una RTX 3060 de 12 GB, pero la inferencia cabe en GPUs mucho menores.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1650, RTX 3050, RTX 4060, etc.) e incluso en CPU.
- Opciones de despliegue: scripts propios del repositorio (`scripts/3_cpu_live_eval.py`), aplicación Gradio (`app.py`), y descarga vía `huggingface_hub`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo CTC de este tipo).
- Latencia y throughput: RTF de 0,00659 en greedy CTC y 0,01651 con Beam-25 + léxico + snapping, medidos en CPU con 4 hilos según el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | WER test-clean | WER test-other | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Conformer-CTC ASR (JaiJaya) | 21,55 M | audio ≤15 s | 6,07 % (beam + léxico) | 15,51 % | Apache 2.0 | Hugging Face + GitHub |
| NVIDIA NeMo `stt_en_conformer_ctc_small_ls` | ~13 M | audio variable | ~3,4 % (~2,4 % con LM) | ~8,8 % (~5,8 % con LM) | no disponible en la información | NGC / NeMo |
| `facebook/wav2vec2-base-960h` | ~95 M | audio variable | no disponible en la información | no disponible en la información | no disponible en la información | Hugging Face |
| `openai/whisper-small` | ~244 M | 30 s | no disponible en la información | no disponible en la información | no disponible en la información | Hugging Face |

Los datos de NeMo provienen de la propia model card del autor; los de wav2vec2 y Whisper no se detallan en la información proporcionada.

## Limitaciones y advertencias

- Modelo marcado como experimental por el propio autor; no apto para producción sin validación adicional.
- WER notablemente superior al de la referencia NeMo (6,07 % frente a ~3,4 % en test-clean), pese a tener más parámetros.
- Solo inglés y solo vocabulario de caracteres ASCII: sin mayúsculas, sin puntuación y sin dígitos (los números deben deletrearse).
- Ventana de audio limitada a 15 s por segmento; no gestiona audio largo de forma nativa.
- Riesgo de alucinación y errores en palabras poco frecuentes o nombres propios, especialmente en test-other (17,41 % WER en greedy).
- Sin datos publicados sobre sesgos demográficos, acentos o variedades dialectales; el entrenamiento se limita a LibriSpeech, que está sesgado hacia inglés americano leído.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías y los resultados no están verificados de forma independiente.
- No dispone de pesos en safetensors ni GGUF, lo que complica su integración con ecosistemas de inferencia optimizada.
- El checkpoint incluye estados del optimizador y del scaler, lo que aumenta el tamaño del archivo innecesariamente para inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/JaiJaya/conformer-ctc-asr
- Repositorio GitHub: https://github.com/Jaya325/conformer-ctc-asr
- Modelo de referencia NVIDIA NeMo: https://catalog.ngc.nvidia.com/orgs/nvidia/nemo/models/stt_en_conformer_ctc_small_ls/
- Dataset LibriSpeech: https://huggingface.co/datasets/openslr/librispeech_asr
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
