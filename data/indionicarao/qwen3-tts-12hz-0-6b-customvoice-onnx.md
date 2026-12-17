# iNdioNicarao/Qwen3-TTS-12Hz-0.6B-CustomVoice-ONNX

## Resumen

Qwen3-TTS-12Hz-0.6B-CustomVoice-ONNX es una exportación a ONNX Runtime del modelo de síntesis de voz Qwen3-TTS-12Hz-0.6B-CustomVoice de Alibaba Qwen, preparada por el usuario iNdioNicarao. Se trata de un pack de inferencia en CPU con cuantización híbrida INT8 (`MatMulNBits`, `block_size=128`, `accuracy_level=4`) y capas críticas en FP32, pensado para ejecutar TTS local sin dependencia de PyTorch.

El modelo base es un TTS de 0,6B parámetros con 10 voces integradas y soporte para diez idiomas (inglés, chino, japonés, coreano, alemán, francés, ruso, portugués, español e italiano). La exportación reduce el peso del repositorio a 1,8 GB y el pico de RAM a menos de 2 GiB, con una aceleración declarada de 2,80× en CPU x64 y 4,53× en ARM64 (Snapdragon X Elite) frente a PyTorch FP32, sin pérdida de WER.

Su relevancia radica en que permite desplegar un TTS multilingüe de calidad en portátiles, mini-PCs y dispositivos ARM64 sin GPU ni stack de PyTorch, algo útil para aplicaciones offline, audiolibros y doblaje automatizado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | TTS de lenguaje discreto a 12 Hz: Talker de 28 capas + Code Predictor de 5 capas con caché KV + decoder de audio a 24 kHz |
| Parámetros totales | 0,6B (modelo base Qwen3-TTS-12Hz-0.6B-CustomVoice) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | INT8 weight-only `MatMulNBits` (block_size=128, accuracy_level=4) en Talker y Code Predictor; FP32 en RMSNorms, codec_head y decoder; BF16 en embeddings de texto |
| Idiomas soportados | en, zh, ja, ko, de, fr, ru, pt, es, it |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`.onnx`), más `.npy` (BF16 mmap) y `.npz` para embeddings y proyecciones |

## Arquitectura y entrenamiento

El modelo base sigue un esquema de TTS autoregresivo sobre tokens discretos de audio a 12 Hz. La arquitectura se compone de un Talker de 28 capas que genera tokens de código acústico, un Code Predictor de 5 capas con caché KV que refina los códigos RVQ, y un decoder de audio a 12 Hz que produce PCM a 24 kHz. Esta exportación mantiene el Talker y el Code Predictor en INT8 `MatMulNBits` con kernels dinámicos MLAS (`MlasDynamicQGemm` con AVX2/VNNI en x64 y `sdot` NEON en ARM64), mientras que las RMSNorms, el `codec_head` y el decoder permanecen en FP32 exacto para preservar el 100% de acuerdo en el codebook RVQ.

La optimización incluye la separación de las 15 cabezas del Code Predictor (`cp_heads/head_{0..14}_q8.onnx`) fuera de subgrafos `If` de ONNX, reduciendo la sobrecarga de 100,9 ms/frame a 3,35 ms/frame. Los embeddings de texto BF16 (`text_embed_bf16.npy`, 622 MB) se cargan con `mmap_mode="r"` para mantener el RSS por debajo de 1 MB. No se dispone de información sobre el dataset de entrenamiento, número de tokens, ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Síntesis de voz multilingüe en diez idiomas con diez voces integradas: `vivian`, `serena`, `ryan`, `aiden`, `eric`, `dylan`, `uncle_fu`, `ono_anna` y `sohee`.
- Generación de audio PCM a 24 kHz a partir de tokens discretos a 12 Hz.
- Ejecución 100% local y offline sin dependencia de PyTorch (solo `numpy`, `onnxruntime`, `tokenizers` y `scipy`).
- Inferencia en CPU x64 y ARM64, con ajuste específico para clústeres Oryon del Snapdragon X Elite.
- Estabilidad declarada: 0/20 run-ons de EOS, 0/20 waveforms degeneradas y 0/20 alucinaciones finales en las pruebas del autor.
- No se mencionan capacidades de clonación de voz zero-shot, diseño de voz ni tool calling en esta exportación concreta (aunque el modelo base y la app asociada sí las ofrecen).

## Casos de uso

- Audiolibros offline: el pack permite convertir EPUB o PDF a M4B en un portátil sin GPU, con pico de RAM inferior a 2 GiB y diez voces para asignar personajes.
- Doblaje automático de vídeo en local: al soportar diez idiomas y ejecutarse sin conexión, es adecuado para pipelines de doblaje con requisitos de privacidad.
- Asistentes de voz en dispositivos ARM64: la aceleración de 4,53× en Snapdragon X Elite y el RTF de 1,09× lo hacen viable en portátiles Windows on ARM.
- Sistemas de accesibilidad: lectura de texto a voz en tiempo casi real en CPUs sin GPU, útil para lectores de pantalla y terminales de kiosco.
- Integración en aplicaciones de escritorio: el script `run_onnx.py` de ~300 líneas facilita incrustar TTS en apps nativas sin empaquetar PyTorch.
- Generación de avisos y locuciones en servidores sin GPU: el bajo consumo de RAM (1,99 GiB en x64) permite múltiples instancias en máquinas modestas.
- Prototipado de investigación en TTS: al ser Apache-2.0 y estar en ONNX, sirve como baseline reproducible para comparar cuantizaciones.

## Benchmarks y rendimiento

Datos declarados por el autor (20 frases en EN/RU/ES/FR/ZH, WER con `whisper-large-v3-turbo`):

| Plataforma | PyTorch FP32 RTF | ONNX Q8 RTF | Aceleración | WER | Pico de RAM |
|---|---|---|---|---|---|
| Windows 11 x64 (`onnxruntime 1.24.4`) | 5,60× | 2,00× | 2,80× | 0,00% (0/249) | 1,99 GiB (vs. 7,73 GiB PT) |
| Snapdragon X Elite ARM64 (`X1E80100`, `onnxruntime 1.25.1`) | 4,95× | 1,09× | 4,53× | 0,00% (0/249) | 2,03 GiB (vs. 5,43 GiB PT) |

No se han publicado resultados de benchmarks comparativos con otros modelos TTS en la información disponible.

## Requisitos de hardware

- VRAM: no aplica; la inferencia es en CPU. Pico de RAM de 1,99 GiB en x64 y 2,03 GiB en ARM64.
- GPU recomendadas: no requerida. El pack está optimizado para CPU x64 con AVX2/VNNI y ARM64 con NEON `sdot`.
- Cabe en cualquier CPU moderna x64 o ARM64; no necesita GPU de consumo.
- Despliegue: ONNX Runtime (versiones 1.24.4 en x64 y 1.25.1 en ARM64 probadas), con script `run_onnx.py` basado en `numpy`, `onnxruntime`, `tokenizers` y `scipy`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTF de 2,00× en x64 y 1,09× en Snapdragon X Elite ARM64 según el autor. En ARM64 se recomienda fijar los hilos intra-op del Talker y Code Predictor a 2-4 para evitar bloqueos entre clústeres.
- Tamaño del repo: 1,8 GB (1.828,3 MB / 1,74 GiB), frente a 2,49 GB del PyTorch original.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-TTS-12Hz-0.6B-CustomVoice-ONNX (este) | 0,6B | No disponible | RTF 2,00× x64 / 1,09× ARM64, WER 0,00% | Apache-2.0 | ONNX, CPU |
| Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice (base) | 0,6B | No disponible | RTF 5,60× x64 / 4,95× ARM64 (FP32) | Apache-2.0 | PyTorch |
| Otras variantes Qwen3-TTS ONNX Q8 del mismo autor | No disponible | No disponible | 2,8×-4,5× de aceleración declarada | Apache-2.0 | ONNX, CPU |

No se dispone de datos de benchmarks frente a modelos TTS de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- El modelo es una exportación de terceros (iNdioNicarao), no oficial de Alibaba Qwen; la reproducibilidad de los benchmarks depende del autor.
- Los benchmarks se limitan a 20 frases en cinco idiomas; no hay evaluación exhaustiva en los diez idiomas soportados.
- No se dispone de información sobre sesgos, riesgo de alucinación en texto o restricciones específicas más allá de la licencia Apache-2.0.
- La cuantización INT8 `MatMulNBits` está calibrada para preservar prosodia y WER en este modelo concreto; otros modelos o configuraciones podrían degradarse.
- El rendimiento en ARM64 depende del ajuste de hilos por clúster; configuraciones por defecto pueden ser hasta 2× más lentas.
- La app asociada (QWEN TTS Studio) es un producto de terceros con tier gratuito y de pago; no forma parte del repositorio.
- No se mencionan capacidades de clonación de voz ni diseño de voz en esta exportación, aunque el modelo base las soporte.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/iNdioNicarao/Qwen3-TTS-12Hz-0.6B-CustomVoice-ONNX
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice
- Aplicación QWEN TTS Studio (Microsoft Store): https://apps.microsoft.com/detail/9NGTVKWXGGVB
- Script de inferencia: https://huggingface.co/iNdioNicarao/Qwen3-TTS-12Hz-0.6B-CustomVoice-ONNX/resolve/main/run_onnx.py
