# iNdioNicarao/Qwen3-TTS-12Hz-0.6B-CustomVoice-ONNX

## Resumen

Qwen3-TTS-12Hz-0.6B-CustomVoice-ONNX es una exportacion cuantizada a ONNX Runtime del modelo de sintesis de voz Qwen3-TTS-12Hz-0.6B-CustomVoice, desarrollado originalmente por el equipo Qwen de Alibaba Cloud. Esta version, publicada por el usuario iNdioNicarao, empaqueta los pesos en formato ONNX con cuantizacion de solo pesos Q8 mediante el operador `MatMulNBits`, con el objetivo de habilitar inferencia local rapida y con bajo consumo de memoria en CPU, tanto en Windows x64 (AVX2/VNNI) como en Windows ARM64 (Snapdragon X Elite con NEON `sdot`).

El modelo resuelve el problema de desplegar un sistema TTS de calidad en hardware sin GPU dedicada, algo relevante para aplicaciones de escritorio, asistentes locales y dispositivos ARM. Frente a los pesos originales en PyTorch FP32 (2.493,9 MB), el paquete ONNX ocupa 1.828,3 MB (1,74 GiB) y reduce el pico de RAM de 7,73 GiB a 1,99 GiB en x64, con una aceleracion de 2,80x en RTF segun las mediciones del autor.

La arquitectura subyacente es un sistema TTS de dos etapas: un Talker de 28 capas tipo Qwen3 con cache KV, un Code Predictor de 5 capas con 15 cabezas LM y un decodificador de voz a 12 Hz basado en RVQ y transformer de 8 capas con convoluciones SnakeBeta. El modelo base tiene 0,6B parametros y soporta diez idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS en dos etapas: Talker (transformer Qwen3 de 28 capas con cache KV) + Code Predictor (5 capas, 15 cabezas LM) + decodificador de voz 12 Hz (RVQ + transformer de 8 capas + SnakeBeta) |
| Parametros totales | 0,6B (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8 weight-only (`MatMulNBits`, bits=8, block_size=128, is_symmetric=True, accuracy_level=4); RMSNorms, `codec_head` y decodificador en FP32; embeddings de texto en BF16 |
| Idiomas soportados | en, zh, ja, ko, de, fr, ru, pt, es, it |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`.onnx`), embeddings `.npy` (BF16) y `.npz`, mas JSON de configuracion y tokenizer |

## Arquitectura y entrenamiento

El modelo base Qwen3-TTS-12Hz-0.6B-CustomVoice es un sistema de sintesis de voz que combina un modelo de lenguaje tipo transformer (Talker) con un decodificador de audio. En esta exportacion, el Talker conserva 28 capas con cache KV y equivalencia 1D RoPE; sus pesos lineales se cuantizan a Q8 `MatMulNBits` con kernel MLAS INT8xINT8 de activacion dinamica, mientras que las RMSNorm y la cabeza de codec se mantienen en FP32. El Code Predictor consta de un backbone de 5 capas con cache KV y 15 cabezas LM planas en Q8, separadas del flujo de control `If` de ONNX para eliminar la sobrecarga de despacho de subgrafos.

El decodificador de voz a 12 Hz (`Qwen3TTSTokenizerV2Decoder`) se mantiene en FP32 e incluye RVQ, un transformer de 8 capas y convoluciones SnakeBeta, excluyendo el codificador de voz no utilizado. Los embeddings de texto se almacenan como tabla BF16 en `uint16` cargada con `mmap_mode="r"`, lo que reduce el RSS a menos de 1 MB frente a 1.245 MB en FP32. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Sintesis de voz multilingue en diez idiomas: en, zh, ja, ko, de, fr, ru, pt, es, it.
- Generacion de voz con voz personalizada (CustomVoice) a partir de un hablante de referencia.
- Decodificacion de audio a 12 Hz mediante tokenizador RVQ.
- Inferencia en CPU sin GPU, optimizada para x64 (AVX2/VNNI) y ARM64 (Snapdragon X Elite, NEON `sdot`).
- Ejecucion con cache KV en el Talker y en el Code Predictor.
- Compatibilidad con ONNX Runtime >= 1.20 (probado en 1.24.4 x64 y 1.25.1 ARM64).
- No se menciona soporte de tool calling, agentes ni vision en la informacion disponible.

## Casos de uso

- Lectura por voz de documentos en aplicaciones de escritorio: el modelo puede sintetizar texto en diez idiomas con un pico de RAM de aproximadamente 2 GiB, lo que lo hace viable en portatiles sin GPU dedicada.
- Asistentes de voz locales en Windows: al ejecutarse sobre ONNX Runtime en CPU x64 o ARM64, permite integrar TTS en aplicaciones de escritorio sin depender de servicios en la nube.
- Accesibilidad en dispositivos Snapdragon X Elite: con un RTF de 1,09x y 2,03 GiB de RAM en ARM64, es adecuado para lectores de pantalla y narracion en equipos ultraligeros.
- Generacion de audiolibros y contenido narrado: la voz personalizada permite mantener una identidad de hablante consistente a lo largo de textos largos.
- Prototipado de interfaces conversacionales: la licencia Apache-2.0 y el formato ONNX facilitan la integracion en pipelines de CI/CD y en entornos de desarrollo sin GPU.
- Localizacion de contenido multimedia: el soporte de diez idiomas permite generar pistas de voz en varios idiomas desde un mismo flujo de trabajo.
- Investigacion en TTS eficiente: el paquete sirve como referencia para estudiar cuantizacion Q8 `MatMulNBits` y optimizacion de hilos en CPUs multichip.

## Benchmarks y rendimiento

Resultados verificados por el autor sobre 20 frases en EN/RU/ES/FR/ZH con el hablante `vivian`, comparando PyTorch FP32 en CPU con ONNX Q8 y verificacion WER con `whisper-large-v3-turbo`:

| Plataforma | RTF PyTorch FP32 | RTF ONNX Q8 | Aceleracion (RTF) | WER | RAM pico |
|---|---:|---:|---:|---:|---:|
| Windows 11 x64 (6 nucleos, ORT 1.24.4) | 5,60x | 2,00x | 2,80x | 0,00% (0/249) | 1,99 GiB (vs. 7,73 GiB PT) |
| Snapdragon X Elite ARM64 (threads=4, ORT 1.25.1) | 4,95x | 1,09x | 4,53x | 0,00% (0/249) | 2,03 GiB (vs. 5,43 GiB PT) |

El autor reporta 0/20 desbordamientos de tokens maximos, 0/20 formas de onda degeneradas y 0/20 alucinaciones finales en ambas plataformas. En CPUs ARM64 multichip como Snapdragon X Elite, limitar los hilos intra-op del Talker y del Code Predictor a 2-4 ofrece casi el doble de rendimiento que 12 hilos.

## Requisitos de hardware

- VRAM: no aplica, el modelo esta disenado para inferencia en CPU.
- RAM estimada: aproximadamente 1,99 GiB de pico en x64 y 2,03 GiB en ARM64.
- CPU recomendadas: x64 con AVX2/VNNI (probado en 6 nucleos) y ARM64 con Snapdragon X Elite (NEON `sdot`, probado con 4 hilos).
- No requiere GPU; no se han publicado datos de inferencia en GPU para este paquete.
- Despliegue: ONNX Runtime >= 1.20 (probado en 1.24.4 x64 y 1.25.1 ARM64), integrado en QWEN TTS Studio.
- Latencia y throughput: RTF de 2,00x en x64 y 1,09x en Snapdragon X Elite segun las mediciones del autor.
- En ARM64 multichip, configurar los hilos intra-op del Talker y del Code Predictor entre 2 y 4 para maximizar el rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|---|
| Qwen3-TTS-12Hz-0.6B-CustomVoice-ONNX (este) | 0,6B | No disponible | 10 | Apache-2.0 | ONNX Q8 | TTS en CPU x64/ARM64 |
| Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice (base) | 0,6B | No disponible | 10 | Apache-2.0 | PyTorch | TTS en PyTorch |
| Alternativas TTS de 0,5-1B | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos con otros modelos TTS en la informacion proporcionada.

## Limitaciones y advertencias

- El paquete esta optimizado para Windows x64 y Windows ARM64; no se documenta soporte para Linux, macOS ni otras plataformas.
- Requiere ONNX Runtime >= 1.20; versiones anteriores pueden no soportar los kernels `MatMulNBits` utilizados.
- La cuantizacion Q8 es weight-only; el decodificador y las RMSNorm permanecen en FP32, por lo que el ahorro de memoria es parcial.
- El rendimiento en ARM64 depende de la configuracion de hilos; con 12 hilos el throughput puede ser aproximadamente la mitad que con 2-4 hilos en CPUs multichip.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion o limitaciones de contexto del modelo base en la informacion proporcionada.
- La licencia Apache-2.0 permite uso comercial, pero se debe mantener la atribucion al modelo base de Qwen Team / Alibaba Cloud.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria independiente.
- El WER del 0,00% reportado por el autor se ha medido con `whisper-large-v3-turbo` sobre 20 frases; no constituye una evaluacion exhaustiva.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/iNdioNicarao/Qwen3-TTS-12Hz-0.6B-CustomVoice-ONNX
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
