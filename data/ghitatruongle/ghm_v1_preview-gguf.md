# ghitatruongle/GHM_V1_Preview-GGUF

## Resumen

GHM V1 Preview GGUF es la versión cuantizada en formato GGUF de GHM V1 Preview, un modelo de generación musical derivado de ACE-Step v15 base mediante la fusión de un adaptador LyCORIS LoKr + DoRA en FP32 (192 tensores del decodificador modificados, con diferencia máxima absoluta de pesos de 0.0). El autor, ghitatruongle, lo orienta a la generación de música vocal e instrumental vinculada al patrimonio musical de Huế (Ca Huế, Nhã nhạc), con soporte principal para vietnamita.

El modelo combina tres componentes: un DiT (Diffusion Transformer) cuantizado en GGUF, un codificador de texto basado en Qwen3-Embedding-0.6B (con embeddings de vocabulario cuantizados en Q6_K) y un VAE Oobleck en BF16. Está diseñado específicamente para el runtime acestep.cpp y para despliegue en Apple Silicon y dispositivos móviles iOS/Android con 4 GB de RAM, usando streaming de capas del DiT (DIT_STREAM_LAYERS=1) para reducir el pico de memoria.

Su relevancia actual radica en que demuestra que es posible ejecutar un pipeline completo de generación musical (texto a música y cover) en hardware móvil de gama media con calidad acústica verificada y paridad de audio respecto a la inferencia en Mac M4 Metal. El repositorio ocupa 1.3 GB y el modelo cuenta con 595.776.512 parámetros totales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) sobre ACE-Step v15 base + adaptador LyCORIS LoKr/DoRA fusionado; TextEnc Qwen3-Embedding-0.6B; VAE Oobleck (encoder/decoder compartido) |
| Parámetros totales | 595.776.512 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | DiT: Q5_K_M, Q4_K_M (mencionados también Q3_K_M, Q2_K en pruebas); TextEnc: Q5_K_M-embQ6, Q4_K_M-embQ6, Q8_0; VAE: BF16 |
| Idiomas soportados | vi (vietnamita) |
| Licencia | other |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de difusión para generación de audio: un DiT de 24 capas que opera sobre latentes, un codificador de texto Qwen3-Embedding-0.6B que procesa los prompts y un VAE Oobleck en BF16 que codifica y decodifica audio (con vae_chunk configurable a 256 o 512). El adaptador LyCORIS LoKr + DoRA se fusionó en FP32 sobre ACE-Step v15 base con diferencia máxima absoluta de pesos de 0.0 y 192 tensores del decodificador modificados, lo que garantiza que la fusión no introduce desviación numérica.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. La innovación técnica destacable es el streaming de capas del DiT (DIT_STREAM_LAYERS=1, con lectura pread por capa sobre las 24 capas), que permite ejecutar el modelo con picos de memoria por debajo de 1 GB en móvil y que, según el autor, es bit-exacto (max_abs_wave_diff = 0.0, chroma_cos_pct = 100.00% frente a la ejecución sin streaming) en las cuantizaciones probadas.

## Capacidades

- Generación de música a partir de texto (T2M) en vietnamita, orientada a repertorio de Huế (Ca Huế, Nhã nhạc).
- Generación de covers: transformación de una referencia de audio en una nueva versión con el estilo del modelo.
- Generación vocal con métricas acústicas verificadas (HNR, jitter, shimmer) sobre un suite de 4 pistas vocales.
- Generación instrumental (por ejemplo, solo de đàn nguyệt) con evaluación de resonancia en la banda 200-800 Hz.
- Control de pasos de difusión (8 pasos para cover, 32 pasos para T2M en los benchmarks móviles).
- Ejecución en Apple Silicon (Metal) y en CPU ARM64 con Apple Accelerate.
- Ejecución en dispositivos iOS/Android con 4 GB de RAM mediante streaming de capas.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Generación de covers de Ca Huế en móvil: el modelo permite tomar una referencia vocal y producir una nueva versión con 8 pasos de difusión en unos 167-182 segundos en un iPhone 11, con un pico de memoria de 1.096 MB, lo que lo hace viable en apps de patrimonio musical sin conexión.
- Composición de piezas de Nhã nhạc a partir de texto: el modo T2M con 32 pasos genera 30 segundos de audio en 262-322 segundos en iPhone 11, adecuado para demos educativas de música de corte vietnamita.
- Aplicaciones móviles de preservación del patrimonio: el bundle compacto (2.029 GiB con Q4_K_M) cabe en dispositivos de 4 GB de RAM y permite distribuir un generador musical offline para talleres y museos.
- Prototipado rápido en Apple Silicon: con Metal en un Mac M4, un cover de 30 segundos tarda 21,17-21,65 segundos y un T2M de 30 segundos 39,98-42,24 segundos, útil para iterar sobre prompts y semillas en estudios de producción.
- Evaluación de cuantizaciones para audio: el repositorio incluye 24 muestras WAV comparando BF16, Q5_K_M y Q4_K_M, lo que sirve para elegir el compromiso calidad/tamaño antes de desplegar (Q5_K_M conserva el 98,43% de similitud de chroma T2M frente a Q5+Q8; Q4_K_M baja al 95,22%).
- Investigación en adaptadores LoKr/DoRA para audio: la fusión verificada con max_weight_abs_diff = 0.0 y las métricas de chroma al 99,8-99,9% frente a la referencia BF16 permiten estudiar el efecto de la cuantización en modelos de difusión musical.
- Integración en pipelines de CI para validación acústica: el archivo benchmark_summary.json y las métricas Praat/Demucs permiten automatizar comprobaciones de HNR, jitter y shimmer en cada nueva cuantización.

## Benchmarks y rendimiento

Evaluación vocal Ca Huế (4 pistas, Praat/Demucs, Mac M4 Metal):

| Configuración | Bundle | HNR medio (dB) | Jitter (%) | Shimmer (%) | Chroma cover vs ref (%) | Chroma T2M vs Q5+Q8 (%) | T2M / Cover 30 s | Pico phys_footprint T2M / Cover (MB) |
|---|---|---:|---:|---:|---:|---:|---|---:|
| baseline_bf16 (PyTorch MPS) | ~4,5 GiB | 13,796 | 1,089 | 8,743 | 99,862 | no aplica | 111,98 s / 50,06 s | no disponible |
| dit_q5_te_q8 (referencia) | 2,628 GiB | 14,907 | 1,469 | 9,612 | 99,817 | 100,00 | 39,60 s / 21,58 s | 1.212,83 / 1.235,08 |
| Candidate #1 (Q5 + Q5-embQ6) | 2,311 GiB | 14,825 | 1,399 | 9,609 | 99,828 | 98,430 (Mel 99,925) | 42,24 s / 21,65 s | 882,41 / 902,63 |
| Candidate #2 (Q4 + Q4-embQ6) | 2,029 GiB | 14,376 | 1,185 | 9,616 | 99,295 | 95,220 | 39,98 s / 21,17 s | 843,14 / 865,49 |

Verificación en simulador iPhone 11 (iOS 27.0, CPU + Accelerate, 5 hilos, DIT_STREAM_LAYERS=1, vae_chunk=256):

| Benchmark | Candidate #1 (Q5 + Q5-embQ6) | Candidate #2 (Q4 + Q4-embQ6) |
|---|---|---|
| Cover 30 s (8 pasos) | 182,49 s (1.096,27 MB pico, HNR 14,50 dB) | 167,04 s (1.096,33 MB pico, HNR 14,28 dB) |
| T2M 30 s (32 pasos) | 321,84 s (1.082,97 MB pico, HNR 15,44 dB) | 262,30 s (1.081,53 MB pico, HNR 14,51 dB) |
| Cover 60 s (8 pasos) | 376,26 s (1.120,82 MB pico, HNR 14,09 dB) | 345,29 s (1.119,30 MB pico, HNR 13,78 dB) |
| Paridad de audio vs Mac M4 Metal (30 s) | Chroma 99,068% (T2M) / 99,996% (Cover) | Chroma 99,697% (T2M) / 99,992% (Cover) |

Instrumental Nhã nhạc Xuân nữ (cover, Mac M4, TextEnc Q8_0): chroma vs referencia 99,62% (BF16), 99,75% (Q5_K_M), 99,72% (Q4_K_M); chroma vs BF16 99,90% (Q5_K_M) y 99,85% (Q4_K_M). Solo Đàn Nguyệt (T2M): resonancia de madera 200-800 Hz del 52,59% (Q5_K_M) y 52,45% (Q4_K_M); chroma vs Q8_0 99,47% (Q5_K_M) y 98,19% (Q4_K_M).

## Requisitos de hardware

- VRAM/RAM estimada: bundle completo de 2,029 GiB (Q4_K_M) o 2,311 GiB (Q5_K_M); con streaming de capas el pico medido baja a 843-903 MB en Mac M4 y a unos 1.081-1.120 MB en simulador iPhone 11.
- GPU recomendadas: Apple Silicon (M4 con Metal) para el mejor rendimiento; CPU ARM64 con Apple Accelerate como alternativa funcional.
- Cabe en GPU de consumo: no se documenta soporte para GPU NVIDIA ni CUDA en la información disponible; el objetivo declarado son Apple Silicon y móviles iOS/Android con 4 GB de RAM.
- Opciones de despliegue: runtime acestep.cpp exclusivamente (no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: en Mac M4 Metal, cover de 30 s en 21,17-21,65 s y T2M de 30 s en 39,98-42,24 s; en iPhone 11 (simulador, CPU) cover de 30 s en 167-182 s y T2M de 30 s en 262-322 s.
- Optimizaciones: DIT_STREAM_LAYERS=1 (streaming bit-exacto), vae_chunk=256 o 512, F_NOCACHE=1 para reducir el pico de memoria (603,55 MB en T2M para Q5_K_M).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GHM V1 Preview GGUF | 595.776.512 | no disponible | Generación musical vietnamita (Ca Huế, Nhã nhạc), GGUF para móvil | other | Hugging Face |
| ACE-Step v15 base | no disponible | no disponible | Generación musical general, base del modelo | no disponible | Hugging Face |
| Qwen3-Embedding-0.6B | no disponible | no disponible | Codificador de texto/embeddings, componente del pipeline | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos frente a otros modelos de generación musical en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en vietnamita y en repertorio de Huế; no se documenta soporte para otros idiomas.
- La licencia es "other": es necesario revisar los términos exactos antes de cualquier uso comercial, especialmente por la combinación de ACE-Step v15 base y Qwen3-Embedding-0.6B.
- Riesgo de alucinación y de artefactos vocales: el shimmer ronda el 9,6% y el jitter el 1,2-1,5%, valores que pueden producirse en pasajes vocales complejos.
- La cuantización Q4_K_M reduce la similitud de chroma T2M al 95,22% frente a la referencia Q5+Q8, por lo que puede degradar la fidelidad tonal en piezas con armonía compleja.
- Los benchmarks en iPhone 11 se ejecutaron en simulador sobre CPU (sin BF16 ni simdgroup_reduction); el rendimiento en dispositivo físico con Metal 3 puede diferir.
- El modelo depende del runtime acestep.cpp; no hay soporte documentado para otros motores de inferencia.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso, por lo que no es adecuado para tareas de ese tipo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validación comunitaria externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ghitatruongle/GHM_V1_Preview-GGUF
- Modelo base GHM V1 Preview: https://huggingface.co/ghitatruongle/GHM_V1_Preview
- ACE-Step v15 base: https://huggingface.co/ACE-Step/acestep-v15-base
- Qwen3-Embedding-0.6B: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Muestras de audio: https://huggingface.co/ghitatruongle/GHM_V1_Preview-GGUF/tree/main/samples
- benchmark_summary.json: https://huggingface.co/ghitatruongle/GHM_V1_Preview-GGUF/blob/main/benchmark_summary.json
- model_info.json: https://huggingface.co/ghitatruongle/GHM_V1_Preview-GGUF/blob/main/model_info.json
