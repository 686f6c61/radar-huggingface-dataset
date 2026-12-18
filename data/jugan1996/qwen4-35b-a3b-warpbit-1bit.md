# Jugan1996/Qwen4-35B-A3B-WarpBit-1Bit

## Resumen

Qwen4-35B-A3B-WarpBit-1Bit es una compresión weight-only de 1 bit del modelo MoE Qwen/Qwen4-35B-A3B (56,8B parámetros totales, unos 3B activos por token), publicada por el usuario Jugan1996 y construida con el runtime WarpBit v0.6. El objetivo es reducir el footprint en GPU de aproximadamente 113,6 GiB en BF16 a 6,92 GiB residentes (7,39 GiB de pico), lo que permite ejecutar el modelo completo en una única GPU de consumo como una RTX 3060 de 12 GB.

La compresión es 100 % data-free: no hay fine-tuning, ni dataset de calibración, ni destilación KL posterior. El autor combina una pre-rotación ortogonal F2-Chirp con un trellis de 1024 estados para los 256 expertos enrutados, mantiene las capas de atención y GDN en H4-Chirp (4,125 b/w) y transmite desde disco la tabla PLE (n-gram) de 20,5B parámetros, que no ocupa VRAM. El contexto nativo de 1.048.576 tokens se mantiene sin cambios.

Es relevante ahora porque demuestra que un MoE de casi 57B puede desplegarse en hardware de consumo con decodificación especulativa nativa (MTP) sin pérdida de calidad frente a greedy, y porque el autor publica métricas verificadas de PPL, VRAM y throughput en una sola RTX 3060 12 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida: 40 capas (10 bloques × [3 × Gated DeltaNet linear-attn + 1 × Qwen Sparse Attention]), 256 expertos enrutados Top-8 + 1 experto compartido por capa, más MTP de 1 capa |
| Parametros totales | 56,8B (33,0B MoE 256E + 2,75B dense + 20,5B PLE + 0,57B norms/routers/MTP) |
| Parametros activos | ~3B por token (Top-8 de 256 expertos + experto compartido) |
| Longitud de contexto | 1.048.576 tokens (nativo, sin cambios) |
| Tipos de cuantizacion | 1,00-bit en MoE 256E (WarpBit v0.6, trellis 1024 estados), 4,125-bit H4-Chirp en dense/atención, 4-bit en PLE en CPU/SSD |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 (pesos); runtime WarpBit AGPL-3.0 / comercial |
| Formato de pesos | safetensors (repo de 36,6 GB; PLE 4-bit en SSD de 9,84 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE de 40 capas con una topología híbrida: 10 bloques, cada uno con tres capas de Gated DeltaNet (atención lineal con estado recurrente) y una capa de Qwen Sparse Attention. El enrutamiento MoE usa 256 expertos con Top-8 activos más un experto compartido por capa; la dimensión oculta es 2.048 y el vocabulario de 248.320 tokens. Incluye además una tabla PLE (Per-Layer n-gram Embedding / Engram) de 20,5B parámetros y una cabeza MTP (Multi-Token Prediction) de 1 capa para decodificación especulativa nativa.

WarpBit v0.6 es una técnica de cuantización weight-only sin datos. Para evitar el "sub-3-bit cliff" que destruye la geometría de los subespacios MLP de los 256 expertos, aplica una pre-rotación ortogonal F2-Chirp (H_128 D_F2 H_128) seguida de un trellis con clave de 384 bytes y 1024 estados (F2-FastReg). Las capas de atención y GDN se aíslan en H4-Chirp a 4,125 b/w. La tabla PLE se sirve desde SSD mediante POSIX_FADV_RANDOM y os.pread con 16 hilos, con una latencia aproximada de 1,5 ms en frío y 0,05 ms en caché. No se ha realizado calibración, destilación ni ajuste fino; el tokenizador, la plantilla de chat y la topología de enrutamiento del modelo base permanecen intactos.

## Capacidades

- Generación de texto y razonamiento en inglés y chino.
- Procesamiento de imagen y texto (pipeline image-text-to-text), lo que implica capacidad multimodal de entrada.
- Soporte de contexto largo: hasta 1.048.576 tokens nativos; el runtime WarpInf-F2 permite además contexto "infinite" con 920.384 tokens residentes en GPU y derrame a NVMe de 1M a 10M+ tokens.
- Decodificación especulativa nativa mediante la cabeza MTP de 1 capa, con paridad sin pérdida frente a greedy B=1.
- Capacidad de cómputo MoE con 256 expertos y Top-8, lo que da una huella activa de unos 3B parámetros por token.
- Capacidades de tool calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de razonamiento con etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en GPU de consumo: ejecutar un MoE de 56,8B en una RTX 3060 12 GB con 6,92 GiB residentes y 7,39 GiB de pico, algo imposible en BF16 (113,6 GiB), útil para prototipado y demos locales.
- Atención al cliente y chat multi-turno en inglés o chino: el contexto nativo de 1.048.576 tokens permite mantener historiales muy largos sin truncado agresivo.
- Procesamiento de documentos extensos: análisis de contratos, informes o libros completos gracias a la ventana de 1M tokens y al derrame NVMe de WarpInf-F2 para volúmenes mayores.
- Razonamiento multimodal básico: el pipeline image-text-to-text permite tareas de pregunta-respuesta sobre imágenes combinadas con texto largo.
- Inferencia de baja latencia en edge: 40 tok/s en B=1 y 58,87 tok/s con MTP en una RTX 3060 12 GB, adecuado para asistentes locales en estaciones de trabajo sin GPU de datacenter.
- Investigación en cuantización extrema: referencia reproducible para estudiar el efecto del trellis 1024 estados y la pre-rotación F2-Chirp en MoE de 256 expertos, con métricas de PPL y logit cosine publicadas.
- Evaluación de decodificación especulativa: la cabeza MTP nativa permite medir aceptación y speedup sin pérdida de calidad frente a greedy.

## Benchmarks y rendimiento

| Metrica | Resultado | Protocolo |
|---|---|---|
| WikiText-2 Test PPL | 15,8239 | wikitext-2-raw-v1 test Parquet, 32 × 512 = 16.352 tokens, ctx=512, sin calibración |
| VRAM GPU residente | 6,92 GiB | 40L 256E MoE + Dense + MTP de 1 capa; 16,4× menos que BF16 (~113,6 GiB) |
| VRAM GPU pico | 7,39 GiB | Incluye CUDA Graphs, estado Triton GDN y KV cache |
| Huella PLE en CPU | 9,84 GiB en disco / 0,00 GiB en GPU | 4-bit mmap / os.pread |
| Decodificación B=1 | 40,00 tok/s | RTX 3060 12 GB, CUDA 13.0, Triton 3.x |
| Decodificación con MTP | 58,87 tok/s | Speedup frente a B=1; paridad sin pérdida vs. greedy |
| Carga en frío | 7,44 s | Carga directa de safetensors a GPU en RTX 3060 |
| Similitud logit (WarpInf-F2) | 0,9862 (2-bit) / 0,9936 (4-bit) | Cosine vs. BF16 |

No se han publicado resultados en la información disponible para benchmarks estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: 6,92 GiB residentes y 7,39 GiB de pico en la configuración cuantizada de 1 bit; el modelo base en BF16 requiere ~113,6 GiB.
- GPU recomendadas: una única NVIDIA RTX 3060 12 GB es suficiente; cualquier GPU con 8 GB o más de VRAM debería poder alojar los pesos residentes.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB (verificado por el autor); en GPUs con 8 GB el margen sería ajustado.
- Almacenamiento: el repo pesa 36,6 GB; la tabla PLE 4-bit ocupa 9,84 GiB en SSD y se accede vía mmap/os.pread, por lo que se recomienda SSD NVMe.
- Opciones de despliegue: runtime WarpBit v0.6 (etiqueta "trellis" en Hugging Face, soporte ROCm y CUDA); no disponible información sobre vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 40,00 tok/s en B=1 y 58,87 tok/s con MTP en RTX 3060 12 GB; carga en frío de 7,44 s; acceso PLE ~1,5 ms en frío y ~0,05 ms en caché.
- Contexto extendido: WarpInf-F2 permite 920.384 tokens residentes en GPU con 9,50 GiB de pico y derrame a NVMe de 1M a 10M+ tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 56,8B totales / ~3B activos | 1.048.576 | BF16 | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-WarpBit-1Bit | 56,8B totales / ~3B activos | 1.048.576 | 1-bit MoE + 4,125-bit dense + 4-bit PLE | Apache-2.0 (pesos) | Hugging Face, ModelScope |

La información proporcionada no incluye otros modelos comparables de la misma categoría (MoE de ~57B con cuantización sub-2-bit); no disponible.

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; no se declara soporte para español ni otros idiomas.
- La cuantización a 1 bit introduce degradación: la PPL de 15,8239 en WikiText-2 (protocolo no estándar de 16.352 tokens y ctx=512) no es directamente comparable con cifras publicadas en contextos más largos.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual ni benchmarks de razonamiento; el modelo hereda los sesgos y riesgos del base Qwen4-35B-A3B.
- La tabla PLE requiere acceso a disco (SSD NVMe recomendado); sin almacenamiento rápido la latencia de decodificación puede degradarse.
- El runtime WarpBit se distribuye bajo AGPL-3.0 o licencia comercial; el uso en producción puede requerir revisar los términos de la licencia comercial.
- El repo pesa 36,6 GB, muy por encima de la VRAM necesaria; el despliegue exige gestionar almacenamiento y carga desde disco.
- La model card no documenta tool calling, agentes ni modo de razonamiento explícito; no asumir estas capacidades sin verificación.
- El autor es un particular (Jugan1996) con 166 descargas y 0 likes; la reproducibilidad de las métricas no está verificada de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jugan1996/Qwen4-35B-A3B-WarpBit-1Bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio WarpBit: https://github.com/Lishu-Technologies/WarpBit
- Licencia comercial de WarpBit: https://github.com/Lishu-Technologies/WarpBit/blob/main/COMMERCIAL_LICENSE.md
- Telemetría raw JSON v0.6: https://github.com/Lishu-Technologies/WarpBit/blob/main/results/v0.6/README.md
- Espejo en ModelScope: https://modelscope.cn/models/jugan96/Qwen4-35B-A3B-WarpBit-1Bit
