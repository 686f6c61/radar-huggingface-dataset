# IteraCompute/Marlin-4B-NVFP4

## Resumen

Marlin-4B-NVFP4 es una cuantización en NVFP4 (formato FP4 de NVIDIA, pesos de 4 bits con activaciones en 16 bits, esquema W4A16) del modelo SimeronAI/Marlin-4B, un ajuste fino con "silent-reasoning" derivado de Qwen/Qwen3.5-4B. Lo publica IteraCompute, un equipo centrado en inferencia de modelos open-weight y cuantización reproducible en GPUs NVIDIA. El problema que resuelve es el despliegue en GPUs de consumo: el checkpoint original en BF16 ocupa 7,83 GiB y requiere al menos 12 GB de VRAM, mientras que esta versión lo reduce a 3,06 GiB (un 60,9 % menos), lo que permite ejecutarlo en tarjetas de 6–8 GB como la RTX 3060 o la RTX 4060.

El modelo base es un transformer híbrido de 4B parámetros que combina capas Gated DeltaNet (recurrentes lineales) con capas de atención completa. La cuantización usa el formato estándar `compressed-tensors` `nvfp4-pack-quantized` de vLLM, con escalas de grupo de 16 elementos en FP8 E4M3 y escala global en FP32, y protege en BF16 las puertas de estado de DeltaNet, los embeddings, el `lm_head` y todas las normalizaciones. Su relevancia ahora es práctica: ofrece un formato compatible con Ampere, Ada, Hopper y Blackwell listo para servir con vLLM, con una pérdida de reconstrucción medida de 20,456 dB de SQNR.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: Gated DeltaNet (atención lineal recurrente) + atención completa, 32 capas |
| Parámetros totales | 4B (modelo base Qwen3.5-4B; recuento sin verificar en el repo) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens en la configuración de ejemplo de vLLM; contexto nativo del base no disponible |
| Tipos de cuantización | NVFP4 W4A16 (`compressed-tensors` `nvfp4-pack-quantized`): E2M1, grupo de 16, escala de bloque FP8 E4M3 + escala global FP32 |
| Idiomas soportados | Inglés, chino y multilingüe |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (1 shard, 3,29 GB / 3,06 GiB) |

## Arquitectura y entrenamiento

El modelo base, Qwen/Qwen3.5-4B, es un transformer híbrido en el que las capas Gated DeltaNet se intercalan con capas de atención completa. Las capas DeltaNet mantienen un estado recurrente que permite propagar información a lo largo de secuencias largas con coste lineal, mientras que las capas de atención completa aportan recuperación exacta de contexto. Sobre esa base, SimeronAI/Marlin-4B introduce un ajuste fino orientado a "silent-reasoning" (razonamiento silencioso), es decir, razonamiento interno sin emitir texto intermedio al usuario. Los detalles del dataset de entrenamiento, el número de tokens y si hubo RLHF o DPO no están disponibles en la información proporcionada. El paper asociado al modelo base es arXiv:2612.39723.

La contribución de esta versión es la cuantización. IteraCompute cuantiza 200 matrices lineales del decodificador (1,87 GiB empaquetados) y mantiene 1,19 GiB en BF16 nativo: las puertas de estado y convolución de DeltaNet (`A_log`, `conv1d`, `dt_bias`, `in_proj_a`, `in_proj_b`), `embed_tokens`, `lm_head` (atado) y todas las capas de normalización (`input_layernorm`, `post_attention_layernorm`, `q_norm`, `k_norm`, `linear_attn.norm`). Las proyecciones hermanas comparten escalas globales unificadas (`weight_global_scale`) para una carga limpia en el kernel Marlin FP4 de vLLM. La reconstrucción de pesos de 826 tensores de salida frente al checkpoint BF16 original (`92fcf688`) tiene un SQNR medio de 20,456 dB (mínimo 20,43 dB, RMSE equivalente del 9,49 %). La verificación incluye divisibilidad por grupos de 16, formas correctas de las dobles escalas, ausencia de NaN/Inf y `SHA256SUMS`.

## Capacidades

- Generación de texto conversacional en inglés, chino y otros idiomas.
- Razonamiento en modo silencioso (silent-reasoning): el modelo elabora razonamiento interno sin exponerlo en la salida. La model card no menciona etiquetas think.
- Síntesis y seguimiento de instrucciones para conversaciones multi-turno.
- Procesamiento de contexto largo (configuración de hasta 32.768 tokens en vLLM) gracias a las capas DeltaNet.
- Generación con formato estructurado (JSON, código) en la medida en que el modelo base lo soporte; no hay detalles específicos en la información disponible.
- No se declaran capacidades de visión, audio ni tool calling en la ficha del modelo.
- Integración con el ecosistema de transformes y `compressed-tensors`.

## Casos de uso

- Despliegue local en portátil con GPU de 6–8 GB: con 3,06 GiB en NVFP4, el modelo cabe en tarjetas como RTX 3060, RTX 4060 o GPU de portátil, lo que permite usarlo sin conexión en un asistente personal.
- Asistente de programación en entornos con VRAM limitada: como modelo de 4B con contexto de 32k, puede completar y revisar código y mantener conversaciones largas con archivos de proyecto sin salir de una GPU de consumo.
- Chat multilingüe inglés-chino: el modelo cubre ambos idiomas nativamente y sirve para atención al cliente o soporte técnico bilingüe en un único endpoint vLLM.
- Prototipado de modelos híbridos en investigación: las capas DeltaNet con contexto largo hacen del modelo una base barata para experimentar con estado recurrente y compararlo con transformadores de atención completa.
- Banco de pruebas de cuantización: el formato NVFP4 W4A16 de `compressed-tensors` permite comparar calidad y latencia frente a MXFP4, FP8 y BF16 sobre el mismo modelo base en la misma GPU.
- Generación de texto sin conexión para aplicaciones embebidas: con `--max-model-len` ajustable y memoria controlada (`--gpu-memory-utilization 0.90`), encaja en un contenedor con una única GPU de 8 GB en producción o en una máquina virtual de laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El model-index de la model card declara la entrada "Marlin-4B-NVFP4" sin resultados. El único dato cuantitativo publicado es la fidelidad de reconstrucción de pesos: SQNR medio de 20,456 dB (mínimo 20,43 dB, RMSE equivalente del 9,49 %) sobre 826 tensores de salida frente a SimeronAI/Marlin-4B.

| Métrica de calidad | Valor |
|---|---|
| SQNR de reconstrucción de pesos (826 tensores, vs. BF16) | 20,456 dB medio |
| SQNR mínimo | 20,43 dB |
| RMSE equivalente | 9,49 % |
| Tamaño del artefacto | 3,06 GiB (3,29 GB, 1 shard) frente a 7,83 GiB (8,41 GB) en BF16 |

## Requisitos de hardware

- VRAM estimada para inferencia: ~3,06 GiB de pesos en NVFP4; con caché KV y overhead de vLLM, el modelo se sirve holgadamente en una GPU de 6–8 GB con `--gpu-memory-utilization 0.90`.
- GPU recomendadas: Ampere (A100, RTX 30xx), Ada (L40S, RTX 40xx), Hopper (H100, H200) y Blackwell, según la model card.
- Caben en GPU de consumo: RTX 3060, RTX 4060 y GPU de portátil con 6–8 GB de VRAM; en las GPUs Blackwell se usa el kernel Marlin FP4 nativo.
- Opciones de despliegue: vLLM (>= 0.8.5) con `compressed-tensors` y `transformers >= 4.51.0`, mediante `vllm serve IteraCompute/Marlin-4B-NVFP4 --dtype bfloat16 --max-model-len 32768 --gpu-memory-utilization 0.90`. También se puede cargar con transformers + compressed-tensors. El soporte para llama.cpp, Ollama o TGI en formato NVFP4 no está documentado en la información disponible.
- Latencia y throughput: no disponibles; la model card no publica mediciones de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Formato | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCompute/Marlin-4B-NVFP4 | NVFP4 W4A16 (compressed-tensors) | 4B | 32.768 (config. vLLM) | Apache 2.0 | Hugging Face |
| SimeronAI/Marlin-4B | BF16 | 4B | no disponible | Apache 2.0 | Hugging Face |
| IteraCompute/Marlin-4B-MXFP4 | MXFP4 (OCP) | 4B | no disponible | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B | BF16 | 4B | no disponible | no disponible | Hugging Face (base) |

La variante NVFP4 se diferencia de la MXFP4 por la escalada de dos niveles (grupos de 16 con escala FP8 E4M3 y escala global FP32) y por su ruta de ejecución específica en vLLM (Marlin FP4). Ninguna de estas fichas publica benchmarks, por lo que no es posible comparar calidad de salida entre variantes con datos disponibles.

## Limitaciones y advertencias

- Sesgos: no hay evaluación publicada de sesgos del modelo ni del ajuste de SimeronAI; al ser un modelo multilingüe hereda los sesgos del modelo base.
- Alucinación: no se han publicado evaluaciones de veracidad; el modo de razonamiento silencioso puede dificultar la depuración de respuestas erróneas al no exponer el razonamiento.
- La fidelidad de la cuantización se mide solo en reconstrucción de pesos (SQNR de 20,456 dB); la calidad de servicio en GPU es distinta y no está documentada.
- El recuento de parámetros del repo está sin verificar y no debe usarse para inferir el tamaño de los pesos ni la VRAM.
- El contexto de 32.768 tokens es la configuración de ejemplo; el contexto nativo del base no está documentado en la información disponible.
- El soporte de formatos de despliegue distintos de vLLM/transformers no está documentado.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las licencias de los modelos base (SimeronAI/Marlin-4B y Qwen/Qwen3.5-4B) antes de producción.
- Por ser una cuantización de solo pesos, el rendimiento real dependerá de la GPU y del kernel Marlin; en modelos híbridos con DeltaNet, los kernels de atención lineal de vLLM pueden ser el cuello de botella.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/Marlin-4B-NVFP4
- Modelo base: https://huggingface.co/SimeronAI/Marlin-4B
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-4B
- Paper: https://arxiv.org/abs/2612.39723
- Variante MXFP4: https://huggingface.co/IteraCompute/Marlin-4B-MXFP4
- Colección de cuantizaciones NVFP4, MXFP4 y FP8: https://huggingface.co/collections/IteraCompute/nvfp4-mxfp4-and-fp8-open-weight-quantizations-174-models-6b17b7402d966c3919ccd775
- Notebook de reproducción en Colab: https://colab.research.google.com/github/IteraCompute/qwen4-35b-a3b-quant/blob/main/notebooks/62_colab_marlin_4b_nvfp4_mxfp4.ipynb
- Repositorio compressed-tensors: https://github.com/vllm-project/compressed-tensors
- Sitio web de IteraCompute: https://iteracompute.com/
- IteraCompute API: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
- Perfil de IteraCompute en Hugging Face: https://huggingface.co/IteraCompute
