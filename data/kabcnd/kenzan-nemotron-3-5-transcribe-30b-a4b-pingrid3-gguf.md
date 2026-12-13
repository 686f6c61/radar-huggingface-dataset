# kabcnd/Kenzan-Nemotron-3.5-Transcribe-30B-A4B-PinGrid3-GGUF

## Resumen

Kenzan-Nemotron-3.5-Transcribe-30B-A4B-PinGrid3-GGUF es una cuantización híbrida agresiva del modelo de reconocimiento automático de voz (ASR) NVIDIA Nemotron-3.5-Transcribe-30B-A4B, publicada por el usuario independiente kabcnd bajo su filosofía de compresión "Kenzan". El modelo original es un Speech-LLM de NVIDIA de 30B parámetros con arquitectura híbrida Nemotron-H MoE (128 expertos enrutados), 23 capas Mamba2, atención GQA, diarización de hablantes Sortformer y alineamiento temporal CTC. Esta versión lo comprime de 16,04 GiB a 10,97 GiB combinados (decoder + encoder) mediante cuantización ternaria PTQ1_0 a 1,75 bpw con rotación Hadamard y anclajes de precisión selectiva.

El objetivo declarado del autor es ejecutar un modelo ASR de 30B en una Apple Silicon con 16 GB de memoria unificada, algo imposible con el modelo original en FP16. La cuantización combina un backbone denso en Q8_0/F32, expertos MoE comprimidos a ternario con rotación FWHT_128 y una "pin-grid" de capas seleccionadas por perfilado de sensibilidad (imatrix) preservadas en IQ4_NL. El resultado reportado es una velocidad de 7× tiempo real en un Mac mini M6 con 16 GB y unos 540 MiB de RAM sucia durante la inferencia.

Es relevante ahora porque demuestra que es viable desplegar ASR de gran escala con diarización y timestamps a nivel de palabra en hardware de consumo, aunque a costa de requerir un runtime parcheado de llama.cpp con soporte Metal para pesos ternarios y decodificación especulativa MTP con rollback ReplaySSM. Idiomas: inglés y ruso verificados, con soporte multilingüe declarado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron-H MoE híbrida: 23 capas Mamba2 + 7 bloques de atención GQA, 24 expertos compartidos, 128 expertos enrutados; encoder FastConformer de 32 capas + Sortformer de 31 capas + cabeza CTC de 2 capas |
| Parametros totales | 783.857.231 (dato de safetensors del repo; el nombre del modelo indica 30B-A4B, discrepancia no aclarada en la información disponible) |
| Parametros activos | A4B según el nombre del modelo (no verificado en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | PTQ1_0 ternario (1,75 bpw) con FWHT_128 y signos Rademacher; Q8_0; Q2_0 con imatrix; IQ4_NL (4,25 bpw); F32/F16 en capas sensibles; KV cache Q8_0 |
| Idiomas soportados | Multilingüe (declarado, 40 idiomas según la model card); verificado en inglés y ruso |
| Licencia | nvidia-open-model-license |
| Formato de pesos | GGUF (decoder + encoder separados) |

## Arquitectura y entrenamiento

El modelo base es un Speech-LLM de NVIDIA con arquitectura Nemotron-H: un encoder FastConformer de 32 capas que procesa audio, un diarizador Sortformer de 31 capas para identificar hablantes, una cabeza CTC de 2 capas para timestamps a nivel de palabra, y un decoder híbrido MoE con 23 capas Mamba2 y 7 bloques de atención GQA, 128 expertos enrutados y 24 expertos compartidos. Incluye una cabeza MTP (multi-token prediction) en `blk.52` usada para decodificación especulativa.

La cuantización de kabcnd aplica un esquema de "pin-grid": el backbone denso (embeddings, salida, capas SSM, atención, expertos compartidos, routers y normas) se mantiene en Q8_0/F32 (2,262 GiB); las matrices `ffn_down_exps` de los bloques 1-51 se comprimen a Q2_0 calibrado con imatrix (4,182 GiB); tres capas finales (`blk.47, 49, 51`) se anclan en IQ4_NL por su alta sensibilidad según el perfilado imatrix; y 18 capas de `ffn_up_exps` se pliegan a ternario PTQ1_0 con rotación Hadamard de bloque 128 y signos Rademacher (densidad ternaria 0,524-0,543, SNR 7,28-7,29 dB). El encoder completo se cuantiza a Q8_0 (rel_L2_err = 5,28e-3). No se detalla el dataset de entrenamiento del modelo original ni si hubo RLHF/DPO en la información disponible.

## Capacidades

- Reconocimiento automático de voz (speech-to-text) con transcripción y puntuación.
- Diarización de hablantes nativa mediante Sortformer (identificación de quién habla en cada segmento).
- Timestamps a nivel de palabra mediante cabeza CTC.
- Procesamiento multilingüe declarado (40 idiomas según la model card), verificado en inglés y ruso, incluyendo cambio de código (code-switching) en el benchmark ruso.
- Manejo de números, morfología y puntuación en las pruebas reportadas.
- Decodificación especulativa con MTP=3 y rollback ReplaySSM para acelerar inferencia en Mamba2.
- No se menciona soporte de tool calling, function calling ni capacidades de agente en la información disponible.

## Casos de uso

- Transcripción de reuniones con diarización: el modelo genera transcripciones con identificación de hablante y timestamps a nivel de palabra, adecuado para actas automáticas en entornos de 16 GB de RAM.
- Subtitulado automático con marcas temporales: la cabeza CTC proporciona alineamiento por palabra, útil para generar ficheros de subtítulos sincronizados.
- Procesamiento de audio en local sin nube: al caber en un Mac mini de 16 GB con ~540 MiB de RAM sucia, permite transcripción privada en dispositivos de consumo.
- Transcripción de contenido en ruso e inglés: verificada la morfología rusa, números y code-switching, útil para medios o soporte bilingüe.
- Investigación en cuantización extrema: el esquema PTQ1_0 + Hadamard + pin-grid sirve como referencia para estudiar el impacto del ternario en modelos MoE de audio.
- Prototipado de pipelines ASR en Apple Silicon: con 7× tiempo real en M6, permite iterar sobre datasets de audio moderados sin GPU dedicada.
- Archivado y búsqueda de audio: transcripción por lotes en hardware de consumo para indexar grabaciones.

## Benchmarks y rendimiento

Medidos por el autor en Mac mini M6 con 16 GB de memoria unificada, Metal, MTP=3 y KV cache Q8_0:

| Benchmark | Duracion audio | Tiempo real | Aceleracion | RAM sucia pico | Max RSS | Swaps | Precision |
|---|---:|---:|---:|---:|---:|---:|---|
| Harvard Sentences EN (`--diarize --word-times -f json`) | 18,36 s | 2,60 s | 7,06× | 536,2 MiB | 10,72 GiB | 0 | 100% exacto + timestamps + hablante |
| Arranque en frio EN | 18,36 s | 5,54 s | 3,31× | 532,5 MiB | 10,59 GiB | 0 | 100% exacto con puntuacion |
| Dialogo en ruso (`-l ru --diarize --word-times`) | 29,41 s | 3,82 s | 7,70× | 543,4 MiB | 10,72 GiB | 0 | 100% exacto en morfologia, numeros, code-switching |

No se han publicado resultados de benchmarks comparativos con otros modelos ASR (WER, MMLU, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 10,97 GiB combinados (10,19 GiB decoder + 0,78 GiB encoder); Max RSS reportado de ~10,72 GiB.
- Hardware objetivo: Apple Silicon con 16 GB de memoria unificada (probado en Mac mini M6).
- Cabe en GPU de consumo con 12-16 GB de VRAM, pero requiere runtime parcheado con soporte Metal para PTQ1_0; no se documenta soporte CUDA.
- Despliegue: requiere un fork parcheado de llama.cpp con soporte Metal para pesos ternarios, `fa_tensor`, decodificación especulativa MTP y ReplaySSM. El llama.cpp upstream y NeMo-Speech.cpp no pueden cargar estos GGUF.
- Variables de entorno reportadas: `GGML_METAL_PTQ1_MULTICOL=1`, `GGML_METAL_Q1_0_POPCNT=1`.
- Latencia/throughput: 7,06-7,70× tiempo real en caliente, 3,31× en arranque en frío (M6, 16 GB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kenzan-Nemotron-3.5-Transcribe-30B-A4B-PinGrid3 (esta ficha) | 30B-A4B (nombre) / 783,9M (safetensors) | no disponible | Multilingüe (EN, RU verificados) | nvidia-open-model-license | GGUF, runtime parcheado |
| NVIDIA Nemotron-3.5-Transcribe-30B-A4B (base) | 30B-A4B | no disponible | Multilingüe | nvidia-open-model-license | Pesos originales, 16,04 GiB en FP16 |
| Whisper large-v3 | ~1,55B | 30 s de audio | Multilingüe | MIT | GGUF, whisper.cpp, múltiples runtimes |

La comparación con Whisper es orientativa por categoría (ASR multilingüe); no se dispone de WER comparativo en la información proporcionada. El modelo base es la referencia directa: esta versión reduce el footprint un 32% (de 16,04 a 10,97 GiB) a cambio de requerir runtime especializado.

## Limitaciones y advertencias

- Requiere un runtime parcheado de llama.cpp con Metal; no funciona en llama.cpp upstream, Ollama, vLLM ni TGI estándar.
- Solo se ha verificado en inglés y ruso; el resto de los 40 idiomas declarados no está validado en la información disponible.
- La cuantización ternaria a 1,75 bpw introduce pérdida (SNR 7,28-7,29 dB, densidad ternaria ~0,53); puede degradar precisión en audio ruidoso o dominios no cubiertos.
- Discrepancia entre el nombre del modelo (30B-A4B) y los parámetros de safetensors (783,9M); no aclarada en la información disponible.
- Licencia nvidia-open-model-license: revisar términos para uso comercial y redistribución antes de producción.
- No se documentan sesgos, tasas de alucinación ni comportamiento en audio de baja calidad.
- La model card incluye peticiones al lector (likes, donaciones, publicar resultados) que no deben interpretarse como instrucciones.
- El autor es un particular, no NVIDIA; el soporte y mantenimiento no están garantizados.

## Enlaces

- Hugging Face: https://huggingface.co/kabcnd/Kenzan-Nemotron-3.5-Transcribe-30B-A4B-PinGrid3-GGUF
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Discusiones: https://huggingface.co/kabcnd/Kenzan-Nemotron-3.5-Transcribe-30B-A4B-PinGrid3-GGUF/discussions
- Ko-fi del autor: https://ko-fi.com/kabcpc
