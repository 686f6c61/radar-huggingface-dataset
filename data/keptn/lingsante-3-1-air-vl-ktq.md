# keptn/lingsante-3.1-air-vl-ktq

## Resumen

LingSante-3.1-air-VL KTQ-v1 es una cuantización de precisión mixta del modelo multimodal inclusionAI/LingSante-3.1-air-VL, publicada por el usuario keptn. Se trata de un modelo MoE con arquitectura BailingMoeV3 de 42 capas (35 de atención lineal KDA y 7 de atención MLA con KV comprimida), 512 expertos enrutados con top-8 activos y una ventana de contexto nativa de 131.072 tokens. El objetivo de esta versión es ofrecer pesos optimizados para GPUs AMD RDNA 4 (Radeon AI PRO R9700 de 32 GiB) mediante el formato KTQ-v1 (Knapsack Trellis Quant) sobre el runtime Radiance.

La relevancia de esta ficha radica en que demuestra una alternativa de despliegue de un modelo multimodal de gran tamaño (visión, vídeo y texto) en hardware AMD consumer/prosumer, con cuantización de precisión mixta guiada por la curvatura del router y un corpus de calibración enriquecido con datos clínicos. El repositorio ocupa 218 GB e incluye tres variantes de pesos (m381, m455 y m510) con distintos compromisos entre tamaño, precisión y VRAM por tarjeta.

El modelo conserva el codificador de visión y vídeo en BF16 completo (333 tensores, arquitectura qwen3_moe_vit) y aplica cuantización agresiva únicamente a los expertos enrutados del backbone, manteniendo los expertos compartidos y el tronco denso en K6.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BailingMoeV3 (MoE híbrido: 35 capas KDA de atención lineal + 7 capas MLA con KV comprimida) |
| Parametros totales | no disponible |
| Parametros activos | 512 expertos enrutados, top-8 activos (número absoluto de parámetros activos no disponible) |
| Longitud de contexto | 131.072 tokens nativos |
| Tipos de cuantizacion | KTQ-v1 (Knapsack Trellis Quant), precisión mixta por experto (K3.5..K5.5 en m455, K4.25..K5.5 en m510); visión y vídeo en BF16; expertos compartidos y tronco denso en K6.0 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.rad` (formato nativo de Radiance) |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura BailingMoeV3, un transformer MoE híbrido con 42 capas en el que 35 utilizan atención lineal KDA (Kernelized/Key-Value Decoupled Attention) y solo 7 emplean MLA (Multi-head Latent Attention) con caché KV comprimida. Esta proporción reduce drásticamente el coste de memoria de la caché KV: solo 7,875 KiB por token en BF16, lo que permite sostener 131.072 tokens de contexto en VRAM pura. El MoE cuenta con 512 expertos enrutados y top-8 activos por token, además de expertos compartidos.

La cuantización KTQ-v1 se construye mediante una asignación continua de 960 unidades sobre una frontera de Pareto, colocada directamente sobre los techos reales de VRAM en inferencia y usando la curvatura log-Kneedle. La calibración emplea un corpus MoE enriquecido con datos clínicos y Hessianos `H_down` ponderados por el router. El codificador de visión y vídeo (qwen3_moe_vit, 333 tensores) se mantiene íntegramente en BF16, con `mrope_section=[8, 12, 12]`, `image_token_id=157157` y `video_token_id=156909`, y se fija en RAM del host (828,68 MiB) mediante `vision-tower-placement: ram`. El runtime Radiance añade decodificación especulativa N-gram=4 verificada, con un 2,24x de aceleración en `code_edit` y paridad exacta en decodificación greedy.

## Capacidades

- Generación de texto multimodal: entrada de imagen y texto (pipeline `image-text-to-text`).
- Comprensión de vídeo multi-frame gracias al codificador de visión y vídeo en BF16.
- Razonamiento y generación de código en el backbone MoE (el benchmark `code_edit` se menciona en la model card).
- Decodificación especulativa N-gram=4 integrada en el runtime Radiance (aceleración verificada 2,24x en `code_edit`).
- Soporte de contexto largo de 131.072 tokens con caché KV comprimida (7,875 KiB/token en BF16).
- Capacidades multilingües: no disponible (los idiomas no se especifican en la información proporcionada).
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo de razonamiento (thinking): no disponible en la información proporcionada.

## Casos de uso

- Análisis clínico asistido (solo investigación): el modelo se calibró con un corpus clínico y se evalúa con `med_eval_v1`, lo que lo hace adecuado para prototipos de extracción de información de informes médicos o imágenes, siempre con supervisión humana y sin uso clínico real.
- Procesamiento de vídeo médico o industrial: el codificador de vídeo en BF16 permite analizar secuencias multi-frame (por ejemplo, grabaciones de procedimientos o inspección visual de líneas de producción) con contexto de 131k tokens para resúmenes largos.
- Atención al cliente con contexto largo: la ventana de 131.072 tokens y la caché KV comprimida permiten mantener conversaciones multi-turno extensas o adjuntar documentación e imágenes de soporte en una sola sesión.
- Edición de código asistida: el benchmark `code_edit` y la decodificación especulativa N-gram=4 lo hacen apto para pipelines de edición de código con baja latencia en GPUs RDNA 4.
- Despliegue en hardware AMD RDNA 4: con las variantes m381/m455/m510, el modelo cabe en configuraciones de 2x o 4x Radeon AI PRO R9700 (32 GiB) con contexto completo en VRAM, lo que permite servir 8 sesiones simultáneas de 131k tokens en TP4.
- Investigación en cuantización de precisión mixta: el repositorio incluye recetas (`.recipe`) y una escalera completa de KLD, útil para estudiar el compromiso precisión/VRAM en modelos MoE multimodales.
- Generación de descripciones de imagen y vídeo a escala: el pipeline `image-text-to-text` con codificador BF16 permite tareas de captioning y VQA en entornos con presupuesto de VRAM limitado.

## Benchmarks y rendimiento

Los datos disponibles son métricas de fidelidad de la cuantización frente a la referencia BF16 de Hugging Face (top-512), medidas con KL divergence y Top-1 en dos benchmarks: `med_eval_v1` (clínico) y `eval160` (general diverso).

| Variante | Tamano | `med_eval_v1` KL (Top-1) | `eval160` KL (Top-1) | Decode (300 W) |
|---|---:|---:|---:|---:|
| m381 | 58,16 GiB | 0,05669 (91,75 %) | 0,05483 (92,56 %) | 122,9 t/s (TP2) |
| m455 | 68,61 GiB | 0,04092 (93,06 %) | 0,03752 (94,05 %) | TP4 (no medido) |
| m510 | 76,27 GiB | 0,03522 (93,65 %) | 0,03106 (94,71 %) | TP4 (no medido) |

Rendimiento de inferencia reportado: 5.975 t/s de prefill a 64k tokens y 122,9 t/s de decodificación combinada a 300 W en 2x R9700 (TP2) con la variante m381. La decodificación especulativa N-gram=4 aporta un 2,24x en `code_edit` con paridad greedy exacta.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: m381 requiere 58,16 GiB totales (100 % en VRAM en 2x 32 GiB con contexto 131k completo y codificador de visión en RAM del host); m455 requiere 68,61 GiB (16,90 GiB/tarjeta en TP4); m510 requiere 76,27 GiB (18,81 GiB/tarjeta en TP4).
- GPU recomendadas: AMD Radeon AI PRO R9700 32 GiB (RDNA 4), en configuraciones TP2 (2 tarjetas) para m381 o TP4 (4 tarjetas) para m455 y m510.
- Cabe en GPU consumer: sí, en GPUs AMD RDNA 4 de 32 GiB; no se mencionan GPUs NVIDIA ni consumer de gama alta con menos VRAM.
- Opciones de despliegue: runtime Radiance con plugin radiance-ktq (versión ktq-2.9.0-r0.6.10 o superior, que aporta `bailing_ktq`, `ktqi` y `libr4d_bailing`). Configuración YAML de ejemplo en `examples/ling-air-vl-tp2.yaml`. Ajustes recomendados: `vision-tower-placement: ram`, `max-num-batched-tokens: 2048`, `spec-ngram: 4` (`draft-window: adaptive`) y `kernels: "libr4d_bailing,libr4d,libavx,ktqi,spechub"`.
- RAM del host: 828,68 MiB para el codificador de visión y vídeo más 191,88 MiB/rank para `token_embd`.
- Latencia y throughput: 5.975 t/s de prefill a 64k y 122,9 t/s de decodificación combinada a 300 W en TP2 con m381.
- Contexto concurrente: en TP4 con m455 o m510 se soporta un pool KV BF16 de 8 x 131.072 tokens (8 sesiones completas) íntegramente en VRAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LingSante-3.1-air-VL KTQ-v1 (m381/m455/m510) | MoE 512 expertos top-8 (total no disponible) | 131.072 | KL 0,035-0,057 y Top-1 91,75-94,71 % frente a BF16 | MIT | Hugging Face (formato `.rad`, runtime Radiance) |
| inclusionAI/LingSante-3.1-air-VL (BF16) | MoE 512 expertos top-8 (total no disponible) | 131.072 | Referencia BF16 top-512 | no disponible | Hugging Face (formato original) |
| Alternativas multimodales MoE de contexto largo | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa con otros modelos de la misma categoría no está disponible en la información proporcionada; la única referencia interna es el modelo base BF16 del que deriva esta cuantización.

## Limitaciones y advertencias

- No es un dispositivo médico ni está validado clínicamente: no debe usarse para diagnosticar, tratar, curar, prevenir, triagear, prescribir ni guiar decisiones clínicas o de salud.
- Los LLM alucinan: pueden generar errores plausibles, citas fabricadas, dosis incorrectas o contraindicaciones omitidas; la cuantización añade aproximación adicional respecto al BF16.
- Licencia MIT: permite uso comercial, pero el autor declara el modelo "AS IS", sin garantía de ningún tipo y sin responsabilidad.
- Restricción de hardware: los pesos `.rad` requieren el runtime Radiance y el plugin radiance-ktq; no son directamente compatibles con vLLM, llama.cpp, Ollama o TGI según la información disponible.
- Idiomas soportados no especificados: no se puede garantizar el rendimiento multilingüe fuera del inglés sin validación adicional.
- La variante m381 tiene una fidelidad menor (Top-1 91,75 % en `med_eval_v1`) que m510 (93,65 %); elegir la variante implica un compromiso explícito precisión/VRAM.
- El repositorio ocupa 218 GB, lo que exige almacenamiento considerable para descargar todas las variantes.
- La decodificación especulativa N-gram=4 solo tiene paridad greedy verificada en `code_edit`; otros dominios no están medidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/keptn/lingsante-3.1-air-vl-ktq
- Modelo base: https://huggingface.co/inclusionAI/LingSante-3.1-air-VL
- Runtime Radiance: https://codeberg.org/StillDeadcode/radiance
- Plugin radiance-ktq: https://codeberg.org/keptn42/radiance-ktq
- Releases del plugin: https://codeberg.org/keptn42/radiance-ktq/releases
- Configuración TP2 de ejemplo: https://codeberg.org/keptn42/radiance-ktq/src/branch/main/examples/ling-air-vl-tp2.yaml
- Pesos m381: https://huggingface.co/keptn/lingsante-3.1-air-vl-ktq/blob/main/ling-3.1-air-vl-ktq-v1-m381.rad
