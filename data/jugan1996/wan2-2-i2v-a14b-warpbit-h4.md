# Jugan1996/Wan2.2-I2V-A14B-WarpBit-H4

## Resumen

Wan2.2-I2V-A14B-WarpBit-H4 es una cuantización de 4 bits (4,125 bits por peso, esquema H4-Chirp) del modelo de generación de vídeo a partir de imagen Wan2.2-I2V-A14B-Diffusers de Wan-AI (Alibaba). Lo publica el usuario Jugan1996 con la herramienta WarpBit v0.6 de Lishu Technologies, y comprime los dos transformadores DiT de 14B en arquitectura MoE (un experto de ruido alto y otro de ruido bajo, ~57 GiB en BF16) hasta 14,40 GiB totales, es decir, 7,20 GiB por experto activo (reducción de 3,96×).

La relevancia práctica es que Wan2.2 solo activa un experto de 14B por fase de denoising (t ≥ 900 usa el experto de ruido alto; t < 900, el de ruido bajo), de modo que cada experto cuantizado cabe en una GPU de consumo de 12 GB (RTX 3060, RTX 4070) con acumulación FP16 y SageAttention. El proceso es zero-calibration y zero-distillation: no requiere datos de calibración ni destilación, y reporta un RMSE ponderado del 10,125 % (~20 dB de SQNR) frente al modelo BF16.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DiT 3D (WanTransformer3DModel) con MoE de dos expertos (High-Noise y Low-Noise) |
| Parámetros totales | ~27B (dos expertos de 14B; ~800 capas lineales cuantizadas, 98,33 % de cobertura) |
| Parámetros activos | ~14B (un experto por fase de denoising) |
| Longitud de contexto | No disponible (modelo de difusión vídeo; resolución de referencia 832×480×33 frames) |
| Tipos de cuantización | WarpBit H4-Chirp, 4,125 bits/peso nominales (4,328 b/w efectivos) |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 (pesos); runtime WarpBit: AGPL-3.0 o licencia comercial |
| Formato de pesos | Pesos cuantizados WarpBit cargados vía librería `warpbit` sobre Diffusers (no GGUF/safetensors estándar) |

## Arquitectura y entrenamiento

El modelo base es un transformer de difusión (DiT) para image-to-video con dos expertos MoE de 14B cada uno: `transformer` (High-Noise, 400 capas lineales cuantizadas) y `transformer_2` (Low-Noise, 400 capas lineales cuantizadas). La cuantización WarpBit v0.6 H4-Chirp se aplica sobre el 98,33 % de las capas lineales, con 4,125 bits/peso nominales y 4,328 b/w efectivos, sin datos de calibración ni destilación. Cada subcarpeta de experto ocupa 7,200 GiB y presenta un RMSE ponderado de 10,124 % (High-Noise) y 10,126 % (Low-Noise), con 10,125 % combinado.

No se dispone de información sobre los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) en la información proporcionada. La innovación técnica destacable es el esquema de cuantización data-free de WarpBit, junto con la aceleración mediante kernels CUDA propios y SageAttention (contexto SDPA optimizado) y la acumulación en FP16 (`set_dit_fast_fp16_acc`).

## Capacidades

- Generación de vídeo a partir de una imagen (image-to-video) con el pipeline de Diffusers `WanTransformer3DModel`.
- Generación de vídeo a 832×480 con 33 frames en la configuración de referencia verificada.
- Inferencia en dos fases de denoising: experto High-Noise para t ≥ 900 y Low-Noise para t < 900.
- Soporte de prompt en inglés y chino (idiomas declarados en la model card).
- Aceleración con SageAttention y acumulación FP16 (modo "Full-Turbo" 80/80 SageAttn).
- Integración con la librería `warpbit` para carga de pesos cuantizados en módulos Diffusers.
- No se declaran capacidades de tool calling, agentes, razonamiento multi-paso ni visión/audio adicionales (el modelo es un generador de vídeo, no un LLM).

## Casos de uso

- Generación de vídeo en GPU de consumo: crear clips de 832×480×33 frames en una RTX 4090 24 GB o incluso en una RTX 3060/4070 de 12 GB, ya que cada experto activo ocupa 7,20 GiB y el pico medido en RTX 4090 es de 10,794 GiB.
- Prototipado de pipelines image-to-video en investigación: permite iterar sobre prompts y parámetros de denoising sin necesidad de GPUs de datacenter (A100/H100), manteniendo una similitud coseno frente a BF16 de 0,999833–0,999903.
- Animación de imágenes fijas para marketing y redes sociales: convertir fotografías de producto o ilustraciones en clips cortos de 33 frames con prompts en inglés o chino.
- Previsualización de storyboards: generar secuencias animadas de baja resolución (832×480) para validar guiones antes de renderizar en mayor calidad con el modelo base BF16.
- Despliegue en entornos con VRAM limitada: servir el modelo en una única GPU de 12 GB mediante la librería WarpBit y Diffusers, con un pico de VRAM de 10,794 GiB documentado.
- Benchmarking de cuantización: usar este checkpoint como referencia para evaluar el impacto de esquemas de cuantización data-free (WarpBit H4 vs. T2.5 de 4,56 GiB por experto) en calidad de vídeo generado.
- Investigación en eficiencia de modelos de difusión: analizar la degradación de calidad (RMSE del 10,125 %, similitud coseno >0,999) frente al modelo BF16 en tareas image-to-video.

## Benchmarks y rendimiento

Mediciones en vivo verificadas en una NVIDIA RTX 4090 24 GB (sm_89, CUDA 12.6, PyTorch 2.6, Diffusers `WanTransformer3DModel`), configuración 832×480×33 frames:

| Etapa del experto | VRAM residente / pico | BF16-SDPA | Full-Turbo (80/80 SageAttn) | Coseno vs BF16 | Finito |
|---|---|---|---|---|---|
| High-Noise (`transformer`, 400L) | 7,256 / 10,794 GiB | 5,637 s/pass | 5,358 s/pass (1,05×) | 0,999833 | True |
| Low-Noise (`transformer_2`, 400L) | 7,256 / 10,794 GiB | 5,654 s/pass | 5,366 s/pass (1,05×) | 0,999903 | True |

Métricas de compresión: RMSE ponderado del 10,125 % (~20 dB SQNR), 4,125 b/w nominales (4,328 b/w efectivos), reducción de 3,96× frente a los ~57 GiB en BF16, 98,33 % de cobertura de capas lineales cuantizadas.

## Requisitos de hardware

- VRAM estimada: 7,20 GiB por experto activo (residente medido 7,256 GiB); pico medido de 10,794 GiB en RTX 4090 para 832×480×33f.
- GPU recomendadas: NVIDIA RTX 4090 24 GB (verificado); el autor indica que cada experto activo de 7,20 GiB cabe en RTX 3060 o RTX 4070 de 12 GB.
- Cabe en GPU de consumo: sí, en tarjetas de 12 GB o superiores (con pico de ~10,8 GiB); existe una variante T2.5 de 4,56 GiB por experto (8,11 GiB de pico) para GPUs de 8 GB.
- Opciones de despliegue: Diffusers (`WanTransformer3DModel`) con la librería `warpbit` (instalación vía `pip install --no-build-isolation -e .` y `warpbit build`), SageAttention para aceleración, acumulación FP16. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusión).
- Latencia y throughput: 5,358 s/pass (High-Noise) y 5,366 s/pass (Low-Noise) en RTX 4090 con Full-Turbo SageAttn; 5,637 y 5,654 s/pass con BF16-SDPA.

## Comparativa con modelos similares

| Modelo | Parámetros | Experto activo / VRAM | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wan2.2-I2V-A14B-WarpBit-H4 (este) | ~27B (2×14B MoE) | 7,20 GiB por experto; pico 10,794 GiB | 4,125 b/w (H4-Chirp) | Apache-2.0 (pesos) | Hugging Face, ModelScope |
| Wan2.2-I2V-A14B-WarpBit-T2.5 | ~27B (2×14B MoE) | 4,56 GiB por experto; pico 8,11 GiB | ~2,5 b/w | Apache-2.0 (pesos) | Hugging Face |
| Wan-AI/Wan2.2-I2V-A14B-Diffusers (base BF16) | ~27B (2×14B MoE) | ~57 GiB totales BF16 | Sin cuantizar | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos frente a otros modelos de image-to-video (por ejemplo, de otras familias) en la información proporcionada.

## Limitaciones y advertencias

- La cuantización introduce pérdida de calidad: RMSE ponderado del 10,125 % (~20 dB SQNR) y similitud coseno de 0,9998–0,9999 frente a BF16; puede haber degradación perceptible en detalles finos.
- El runtime WarpBit y sus kernels CUDA están bajo AGPL-3.0 o licencia comercial; el uso comercial del runtime requiere revisar los términos (contacto: founder@lishudijun.com). Los pesos derivados son Apache-2.0.
- La cuantización cubre el 98,33 % de las capas lineales; el 1,67 % restante permanece sin cuantizar, por lo que el ahorro de memoria no es completo.
- Requiere la librería `warpbit` y compilación de kernels CUDA; no es un checkpoint estándar cargable directamente con Diffusers sin esta dependencia.
- Idiomas limitados a inglés y chino según la model card; el rendimiento con prompts en otros idiomas no está documentado.
- No hay información sobre sesgos del modelo base ni sobre su comportamiento en escenarios de contenido sensible en la información proporcionada.
- Modelo de terceros no afiliado ni respaldado por Alibaba/Wan-AI; la reproducibilidad depende de la versión de WarpBit v0.6.
- Los benchmarks de VRAM y latencia solo están verificados en RTX 4090 (sm_89); el rendimiento en otras GPUs (incluidas las de 12 GB mencionadas) no está medido en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Jugan1996/Wan2.2-I2V-A14B-WarpBit-H4
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B-Diffusers
- Repositorio WarpBit: https://github.com/Lishu-Technologies/WarpBit
- Licencia comercial de WarpBit: https://github.com/Lishu-Technologies/WarpBit/blob/main/COMMERCIAL_LICENSE.md
- Telemetría JSON de verificación en RTX 4090: https://github.com/Lishu-Technologies/WarpBit/blob/main/results/v0.6/verify_24gb_h4_rtx4090_part2.json
- Espejo en ModelScope: https://modelscope.cn/models/jugan96/Wan2.2-I2V-A14B-WarpBit-H4
- Variante T2.5 para 8 GB: https://huggingface.co/Jugan1996/Wan2.2-I2V-A14B-WarpBit-T2.5
