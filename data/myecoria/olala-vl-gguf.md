# MyEcoria/olala-VL-GGUF

## Resumen

olala-VL-GGUF es el repositorio de cuantizaciones GGUF del modelo multimodal olala-VL (v3), desarrollado por MyEcoria sobre el modelo base OVHaiLLM/Olala-v1.0-mini-7A1B y el codificador visual google/siglip2-so400m-patch16-naflex. Se trata de un modelo de vision-lenguaje (image-text-to-text) con arquitectura híbrida que combina bloques Mamba3 y mezcla de expertos (MoE), con aproximadamente 6.775 millones de parámetros totales y alrededor de 1.000 millones activos. La licencia es Apache 2.0 y los idiomas declarados son inglés y francés.

El repositorio ofrece 23 variantes cuantizadas con calibración imatrix y protección dinámica de tensores (esquema UD-*), desde BF16 (12,66 GiB) hasta cuantizaciones de 2 y 3 bits, además de proyectores multimodales mmproj (BF16, F16 y Q8_0) para el codificador SigLIP2-SO400M-NaFlex. Es relevante porque permite ejecutar un VLM MoE de ~7B en hardware de consumo mediante llama.cpp, con una horquilla de tamaños de 3 a 12,7 GiB y métricas publicadas de fidelidad (PPL), razonamiento (ARC-C), matemáticas (GSM8K), alucinación visual (RePOPE) y conteo (CountBenchQA).

Una advertencia importante: el soporte de visión requiere compilar un fork específico de llama.cpp (OVHai-LLM/llama.cpp) con el parche incluido olala-vl-llama-cpp.patch, que añade los 36 bloques VisionFFN y el tipo de proyector PROJECTOR_TYPE_OLALA_VL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba3 + MoE (mezcla de expertos) con codificador visual SigLIP2-SO400M-NaFlex y proyector MLP 2×2 Unshuffle |
| Parametros totales | 6.775.272.608 (~6,78B) |
| Parametros activos | ~1B (según model card: ~7B total / ~1B activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q8_0, UD-Q8_K_XL, UD-Q6_K_XL, UD-Q6_K, UD-Q5_K_XL, UD-Q5_K_M, UD-Q5_K_S, UD-Q4_K_XL, UD-Q4_K_M, UD-Q4_K_S, UD-IQ4_NL, UD-IQ4_XS, UD-Q3_K_XL, UD-IQ3_S, UD-IQ3_XXS, UD-Q2_K_XL, UD-IQ2_M, UD-IQ2_S, UD-IQ2_XS (imatrix + dynamic quantization) |
| Idiomas soportados | en, fr |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con mmproj GGUF para visión: BF16, F16, Q8_0) |

## Arquitectura y entrenamiento

El modelo combina bloques Mamba3 con capas de mezcla de expertos (MoE), lo que da un total de ~6,78B parámetros con ~1B activos por token. La parte visual emplea SigLIP2-SO400M-NaFlex (variante de resolución nativa flexible) seguida de un proyector MLP con 2×2 Unshuffle y un token image_newline. En el lado de texto, la model card menciona 36 bloques VisionFFN (opción 3a) y un tipo de proyector específico PROJECTOR_TYPE_OLALA_VL implementado en el fork de llama.cpp.

Según la model card del repositorio, el modelo base olala-VL (v3) se entrenó con una etapa "Stage 5C", una fase "Phase 4 CoT/Dr.GRPO" (razonamiento encadenado con GRPO) y un "Norm-Preserving Model Soup" con mezcla 35/65. No se detallan el número de tokens de entrenamiento ni la composición del dataset. Las cuantizaciones se generaron con un imatrix calibrado sobre 120 chunks (olala-vl.imatrix) y protección dinámica de tensores: ffn_latent_up, attn_output y ffn_down_shexp en BF16, capas pico blk.(0|1|5|19) protegidas y los 36 bloques VisionFFN protegidos en Q6_K/Q8_0/BF16.

## Capacidades

- Generación de texto conversacional (pipeline image-text-to-text, tag conversational).
- Comprensión de imágenes: descripción, respuesta a preguntas visuales (VQA), conteo de objetos (evaluado con CountBenchQA) y razonamiento visual (evaluado con RePOPE).
- Razonamiento matemático (evaluado con GSM8K) y razonamiento de sentido común (ARC-Challenge).
- Modo de razonamiento encadenado (CoT) entrenado mediante Dr.GRPO, según la model card.
- Capacidades multilingües limitadas a inglés y francés.
- No se documenta soporte de tool calling, function calling ni uso como agente multi-paso en la información disponible.
- No se documenta soporte de audio ni de otras modalidades distintas de texto e imagen.

## Casos de uso

- Descripción automática de imágenes en inglés o francés: el modelo recibe una imagen más un prompt textual y genera una descripción; su codificador SigLIP2-NaFlex permite procesar imágenes a resolución nativa sin recortes fijos.
- Atención al cliente con soporte visual: un usuario envía una captura o foto de un producto o error y el modelo responde en inglés o francés; la cuantización UD-Q4_K_M (4,62 GiB) permite desplegarlo en una GPU de consumo.
- Conteo y verificación de inventario en imágenes: CountBenchQA (85% en BF16) respalda tareas de contar objetos en fotografías, útil en control de stock o auditoría visual.
- Asistente de accesibilidad: generar texto alternativo para imágenes en aplicaciones web o pipelines de publicación de contenidos, con la variante UD-Q5_K_S (4,96 GiB) como compromiso entre calidad (79,7% global) y tamaño.
- Evaluación de documentos escaneados en francés o inglés: extracción de información de capturas y formularios mediante preguntas visuales, aprovechando el pipeline image-text-to-text.
- Despliegue en portátiles o equipos sin GPU dedicada: las variantes UD-IQ3_S (3,96 GiB) o UD-Q4_K_S (4,35 GiB) caben en memoria unificada o VRAM modesta y mantienen un rendimiento global de 77,7%–82,2% según la tabla del autor.
- Prototipado de investigación en VLM MoE: el repositorio incluye 23 cuantizaciones con métricas comparativas, útil para estudiar el impacto de la cuantización en modelos híbridos Mamba3+MoE.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (evaluados con mmproj-Q8_0.gguf; ARC-C n=50, GSM8K n=25, RePOPE n=30, CountBenchQA n=20):

| Variante | Tamaño | WikiText-2 PPL (fidelidad) | ARC-C | GSM8K | RePOPE | Count | Global | Velocidad CPU |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BF16 | 12,66 GiB | 15,18 (100,0%) | 70% | 80% | 96,7% | 85% | 82,9% | 14,6 t/s |
| UD-Q8_K_XL | 7,36 GiB | 15,18 (100,0%) | 70% | 80% | 96,7% | 80% | 81,7% | 19,5 t/s |
| Q8_0 | 6,40 GiB | 15,15 (100,0%) | 68% | 80% | 96,7% | 80% | 81,2% | 22,0 t/s |
| UD-Q6_K_XL | 6,39 GiB | 15,15 (100,0%) | 68% | 76% | 96,7% | 75% | 78,9% | 22,2 t/s |
| UD-Q6_K | 6,17 GiB | 15,16 (100,0%) | 70% | 76% | 96,7% | 80% | 80,7% | 24,3 t/s |
| UD-Q5_K_XL | 6,23 GiB | 15,20 (99,9%) | 68% | 76% | 96,7% | 80% | 80,2% | 22,3 t/s |
| UD-Q5_K_M | 5,95 GiB | 15,23 (99,7%) | 66% | 68% | 96,7% | 75% | 76,4% | 25,3 t/s |
| UD-Q5_K_S | 4,96 GiB | 15,21 (99,8%) | 70% | 72% | 96,7% | 80% | 79,7% | 25,6 t/s |
| UD-Q4_K_XL | 5,23 GiB | 15,33 (99,0%) | 70% | 84% | 96,7% | 75% | 81,4% | 22,3 t/s |
| UD-Q4_K_M | 4,62 GiB | 15,44 (98,3%) | 72% | 76% | 96,7% | 80% | 81,2% | 26,5 t/s |
| UD-IQ4_NL | 4,33 GiB | 15,57 (97,5%) | 62% | 76% | 96,7% | 75% | 77,4% | 26,6 t/s |
| UD-Q4_K_S | 4,35 GiB | 15,51 (97,9%) | 72% | 80% | 96,7% | 80% | 82,2% | 26,7 t/s |
| UD-IQ4_XS | 4,25 GiB | 15,59 (97,4%) | 66% | 80% | 96,7% | 85% | 81,9% | 26,9 t/s |
| UD-Q3_K_XL | 4,65 GiB | 16,27 (93,3%) | 66% | 80% | 96,7% | 85% | 81,9% | 22,7 t/s |
| UD-IQ3_S | 3,96 GiB | 16,61 (91,4%) | 66% | 68% | 96,7% | 80% | 77,7% | 24,6 t/s |
| UD-IQ3_XXS | 3,83 GiB | 17,17 (88,4%) | 72% | 72% | 90,0% | 85% | 79,8% | 25,7 t/s |
| UD-Q2_K_XL | 4,34 GiB | 17,34 (87,5%) | 62% | 64% | 93,3% | 85% | 76,1% | 22,8 t/s |
| UD-IQ2_M | 3,06 GiB | 57,49 (26,4%) | 0% | 0% | 0,0% | 0% | 0,0% | 0,0 t/s |
| UD-IQ2_S | 2,98 GiB | 71,40 (21,3%) | 0% | 0% | 0,0% | 0% | 0,0% | 0,0 t/s |
| UD-IQ2_XS | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Paridad BF16 PyTorch frente a llama.cpp GGUF (n=50 imágenes diversas): 61,8% en PyTorch BF16 frente a 52,0% en llama.cpp GGUF, con acuerdo de puntuación del 76,0% y coincidencia exacta del 56,0%.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos; sumar ~550–806 MiB para el mmproj): BF16 ~12,7 GiB; Q8_0 ~6,4 GiB; Q6 ~6,2–6,4 GiB; Q5 ~5,0–6,2 GiB; Q4 ~4,3–5,2 GiB; Q3 ~3,8–4,7 GiB; Q2_K_XL ~4,3 GiB.
- GPU recomendadas: no se especifican modelos concretos en la información disponible. Por tamaño, las variantes Q4 y Q5 caben en GPUs de consumo con 8 GB de VRAM (por ejemplo, RTX 3060 Ti, RTX 4060, RTX 3070) y con margen en 12 GB (RTX 3060 12 GB, RTX 4070); BF16 requiere 16 GB o más (RTX 4080, RTX 4090, A100, H100).
- Cabe en GPU de consumo: sí, desde UD-IQ3_S (3,96 GiB) hasta UD-Q5_K_M (5,95 GiB) en tarjetas de 8 GB; BF16 y Q8 en tarjetas de 16 GB o superiores.
- Opciones de despliegue: llama.cpp (obligatorio el fork OVHai-LLM/llama.cpp con el parche olala-vl-llama-cpp.patch para visión); el repositorio incluye tag endpoints_compatible. No se documenta compatibilidad con vLLM, Ollama ni TGI.
- Latencia y throughput: velocidades en CPU publicadas por el autor entre 14,6 t/s (BF16) y 26,9 t/s (UD-IQ4_XS). No se publican cifras de throughput en GPU.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información disponible. El repositorio únicamente compara sus propias variantes de cuantización entre sí (ver tabla de benchmarks). Como referencia de categoría, los modelos comparables serían VLM de ~7B con licencia permisiva (por ejemplo, familias Qwen2-VL o Llama-3.2-Vision de tamaño similar), pero no hay datos de rendimiento cruzado en la información proporcionada.

## Limitaciones y advertencias

- Idiomas limitados a inglés y francés; no se declara soporte de español.
- Riesgo de alucinación visual: el autor reporta una caída de rendimiento en la paridad llama.cpp frente a PyTorch BF16 (52,0% frente a 61,8% en n=50 imágenes), lo que indica degradación en la ruta GGUF.
- Las cuantizaciones de 2 bits UD-IQ2_M y UD-IQ2_S están rotas (0% en todas las métricas, PPL 57,49 y 71,40); no deben usarse.
- La visión requiere compilar un fork específico de llama.cpp con un parche; no funciona con builds estándar de llama.cpp, Ollama o vLLM.
- La longitud de contexto no está documentada; no se puede garantizar el comportamiento en conversaciones largas.
- Las evaluaciones publicadas usan muestras pequeñas (ARC-C n=50, GSM8K n=25, RePOPE n=30, CountBenchQA n=20), por lo que la varianza estadística es alta y los porcentajes deben interpretarse con cautela.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las licencias de los modelos base (OVHaiLLM/Olala-v1.0-mini-7A1B y google/siglip2-so400m-patch16-naflex) antes de producción.
- El tamaño del repositorio es de 247,4 GB por incluir las 23 variantes; la descarga selectiva de un solo archivo es imprescindible.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/MyEcoria/olala-VL-GGUF
- Modelo base: https://huggingface.co/MyEcoria/olala-VL
- Modelo base original: https://huggingface.co/OVHaiLLM/Olala-v1.0-mini-7A1B
- Codificador visual: https://huggingface.co/google/siglip2-so400m-patch16-naflex
- Fork de llama.cpp: https://github.com/OVHai-LLM/llama.cpp (según la model card; parche incluido en el repositorio como olala-vl-llama-cpp.patch)
