# IteraCompute/edama-petit-0.1-31b-a3b-MXFP4

## Resumen

edama-petit-0.1-31b-a3b-MXFP4 es una cuantización en OCP MXFP4 (formato FP4 de 4 bits con escalas E8M0 por bloques de 32) del modelo third-intelligence/edama-petit-0.1-31b-a3b, publicada por IteraCompute. El modelo base es un transformer híbrido de arquitectura NemotronH que intercala bloques Mamba-2 (state-space), bloques MoE dispersos con 128 expertos enrutados y 6 bloques de atención GQA, con 31.000 millones de parámetros totales y 3.000 millones activos.

La relevancia de esta versión reside en la reducción del peso del checkpoint: pasa de 58,16 GiB en BF16 a 16,57 GiB (-71,5%), lo que permite ejecutar un modelo de 31B en una única GPU de 24 GB (RTX 4090, L4) o 32 GB (RTX 5090), cuando el original requería una GPU de 80 GB (H100/A100). IteraCompute mantiene en precisión nativa los routers MoE, los expertos compartidos, los tensores de estado de Mamba-2, las LayerNorms, los embeddings y el lm_head, cuantizando únicamente las proyecciones lineales grandes.

El modelo soporta japonés e inglés, tiene una ventana de contexto de 262.144 tokens, licencia Apache 2.0 y está orientado a generación de texto, razonamiento y conversación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NemotronH (híbrida: 23 bloques Mamba-2, 23 bloques MoE, 6 bloques atención GQA), 52 capas |
| Parametros totales | 31B (31.000 millones) |
| Parametros activos | 3B (3.000 millones, MoE top-6 de 128 expertos + 1 experto compartido) |
| Longitud de contexto | 262.144 tokens (65.536 recomendados en el ejemplo de despliegue vLLM) |
| Tipos de cuantizacion | OCP MXFP4 (E2M1, grupo 32, escala E8M0 uint8 por búsqueda MSE de 3 candidatos); W4A4 nativo en Blackwell SM100+ y W4A16 Marlin en Ampere/Hopper SM80+ y ROCm |
| Idiomas soportados | Japonés (ja), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), 4 shards, 17,79 GB |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura NemotronH (`NemotronHForCausalLM`), una topología híbrida que combina bloques de espacio de estados Mamba-2 con bloques de mezcla de expertos dispersos y bloques de atención GQA. En concreto: 23 bloques Mamba-2, 23 bloques MoE con 128 expertos enrutados (top-6 activos más 1 experto compartido) y 6 bloques de atención GQA con hidden_size=2688, 32 cabezas Q y 2 cabezas KV. El vocabulario es de 65.280 tokens. Los detalles sobre datos de entrenamiento (número de tokens, composición del dataset) y si hubo RLHF o DPO no están disponibles en la información proporcionada.

La cuantización de IteraCompute aplica OCP MXFP4 a 5.958 proyecciones lineales (15,04 GiB empaquetados) mediante una búsqueda MSE de 3 candidatos para las escalas E8M0. Se protegen en precisión nativa 1,52 GiB de tensores: los 23 routers `mixer.gate` con su `e_score_correction_bias` en F32, los 23 `shared_experts.{up,down}_proj`, los parámetros recurrentes de Mamba-2 (`A_log`, `D`, `conv1d`, `dt_bias`), `backbone.embeddings`, `lm_head` y 76 LayerNorms. La reconstrucción de pesos medida alcanza un SQNR medio de 19,004 dB (mínimo 18,77 dB, equivalente a RMSE del 11,21%) sobre 12.201 tensores de salida frente al checkpoint upstream.

## Capacidades

- Generación de texto en japonés e inglés.
- Razonamiento y modo conversacional (etiquetas think, según los tags del modelo).
- Mezcla de expertos dispersa con 128 expertos y top-6 activos, que reduce el coste computacional por token a 3B parámetros activos.
- Contexto largo de hasta 262.144 tokens, adecuado para documentos extensos y conversaciones multi-turno prolongadas.
- Bloques de atención GQA intercalados con Mamba-2, que combinan eficiencia de estado recurrente con recuperación precisa de información.
- Compatibilidad con vLLM (>=0.8.5) y Transformers (>=4.51.0) mediante compressed-tensors.
- Ejecución nativa W4A4 en Blackwell (SM100+ con FlashInfer) y W4A16 Marlin en Ampere/Hopper (SM80+) y AMD ROCm.

## Casos de uso

- Atención al cliente automatizada en japonés e inglés: el modelo gestiona conversaciones multi-turno con hasta 262.144 tokens de contexto, lo que permite mantener el historial completo de una sesión sin truncar.
- Procesamiento de documentos extensos: resumen y extracción de información de contratos, informes o artículos largos aprovechando la ventana de 256K tokens y la combinación de Mamba-2 y atención.
- Despliegue en infraestructura de gama media: al caber en una RTX 4090 (24 GB) o RTX 5090 (32 GB), es viable para equipos con presupuesto limitado que necesitan un modelo de 31B con razonamiento.
- Asistentes de código y razonamiento en producción: el modo think y los 3B parámetros activos ofrecen un equilibrio entre calidad y coste de inferencia para pipelines de generación y revisión de código.
- Chatbots bilingües japonés-inglés: el soporte nativo de ambos idiomas permite atender usuarios japoneses sin modelos auxiliares de traducción.
- Servicio de inferencia con vLLM en una sola GPU: el ejemplo oficial de despliegue con `--max-model-len 65536` y `--gpu-memory-utilization 0.92` está pensado para servir peticiones concurrentes en una GPU de 24-32 GB.
- Investigación sobre cuantización FP4: el modelo sirve como referencia reproducible (con notebook de Colab) para estudiar el impacto de MXFP4 en arquitecturas híbridas Mamba-MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El model-index del autor declara una lista de resultados vacía.

El único dato de rendimiento publicado es la fidelidad de reconstrucción de pesos: SQNR medio de 19,004 dB (mínimo 18,77 dB, RMSE equivalente del 11,21%) medido sobre 12.201 tensores de salida frente al checkpoint BF16 upstream `third-intelligence/edama-petit-0.1-31b-a3b@acb8d1a0`.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 16,57 GiB (17,79 GB en 4 shards). Con overhead de runtime y caché KV, el objetivo mínimo de GPU única es de 24 GB (RTX 4090, L4) o 32 GB (RTX 5090, Blackwell).
- GPU recomendadas: RTX 4090 o L4 (24 GB) como mínimo; RTX 5090 (32 GB) para margen adicional; H100 o A100 (80 GB) si se quiere contexto completo de 262K o mayor concurrencia.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y RTX 5090 (32 GB). El modelo BF16 original requería 80 GB.
- Opciones de despliegue: vLLM (>=0.8.5, opción recomendada con compressed-tensors), Transformers (>=4.51.0). En Blackwell se usa W4A4 nativo con FlashInfer; en Ampere/Hopper y AMD ROCm, W4A16 Marlin.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| edama-petit-0.1-31b-a3b-MXFP4 (este) | 31B totales / 3B activos | 262.144 | Apache 2.0 | Hugging Face, 16,57 GiB |
| edama-petit-0.1-31b-a3b (BF16 upstream) | 31B totales / 3B activos | 262.144 | Apache 2.0 | Hugging Face, 58,16 GiB |
| edama-petit-0.1-31b-a3b-NVFP4 (IteraCompute) | 31B totales / 3B activos | 262.144 | Apache 2.0 | Hugging Face, cuantización NVFP4 |

La comparativa con modelos de otras familias (por ejemplo, MoE de tamaño similar) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La cuantización MXFP4 introduce pérdida de fidelidad en los pesos: SQNR medio de 19,004 dB y RMSE del 11,21% frente al BF16. No hay benchmarks publicados que cuantifiquen el impacto en calidad de generación.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información disponible; es un riesgo inherente a los modelos de lenguaje.
- Idiomas: solo japonés e inglés. No hay soporte declarado de español ni de otros idiomas.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base upstream.
- El recuento de parámetros no está verificado según la información de Hugging Face; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- La compatibilidad de runtime está restringida: W4A4 nativo solo en Blackwell (SM100+); en Ampere/Hopper se recurre a W4A16 Marlin, con el rendimiento asociado.
- El modelo se publicó el 23 de diciembre de 2026 y no registra descargas ni likes en el momento de la consulta; no hay evidencia comunitaria de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/edama-petit-0.1-31b-a3b-MXFP4
- Modelo base: https://huggingface.co/third-intelligence/edama-petit-0.1-31b-a3b
- Edición NVFP4: https://huggingface.co/IteraCompute/edama-petit-0.1-31b-a3b-NVFP4
- Colección de cuantizaciones FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Repositorio compressed-tensors: https://github.com/vllm-project/compressed-tensors
- Notebook de reproducción en Colab: https://colab.research.google.com/github/IteraCompute/qwen4-35b-a3b-quant/blob/main/notebooks/36_colab_edama_petit_0_1_31b_a3b_nvfp4_mxfp4.ipynb
- Web de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
