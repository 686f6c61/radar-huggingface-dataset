# Corpus-Lab/Qwen4-35B-A3B-Korean-FP8

## Resumen

Qwen4-35B-A3B-Korean-FP8 (también denominado Corpus-v2) es un fine-tuning en coreano del modelo Qwen/Qwen4-35B-A3B-FP8, desarrollado por Corpus-Lab. Parte de la revisión oficial con actualización MTP del 7 de diciembre de 2026 (commit `aeea6b3`) y mantiene las capacidades originales de matemáticas, código y tool calling del modelo base mientras mejora la comprensión lectora en coreano, la extracción precisa de pasajes y la supresión de caracteres extranjeros no intencionados (hanzi simplificado, kana, cirílico).

El modelo es un MoE multimodal (image-text-to-text) con 56.823.261.843 parámetros totales según los metadatos del Hub y 35B de parámetros activos por nombre del checkpoint. El fine-tuning se realizó mediante LoRA de dos etapas (rank=32, alpha=64) sobre 190 módulos de proyección lineal BF16 en 40 capas del decodificador, que representan 22.609.920 parámetros entrenables (0,0404% del total), seguido de SFT + ORPO. Se distribuye en formato FP8 safetensors para servidores NVIDIA con vLLM o SGLang, y dispone de repositorios hermanos en GGUF, MXFP8/NVFP4 y MLX.

La relevancia actual radica en que las mejoras de comprensión y supresión de caracteres extranjeros se obtienen a nivel de pesos, sin necesidad de un harness de post-procesado, lo que permite streaming en tiempo real con latencia adicional nula.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (decodificador con atención completa y atención lineal, más codificador visual) |
| Parametros totales | 56.823.261.843 (metadatos del Hub) |
| Parametros activos | 35B (según denominación del checkpoint) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 (float8_e4m3fn con escalas de bloque 128x128 en float32); repositorios hermanos en GGUF Q4_K_M/Q2_K, MXFP8, NVFP4 y MLX 8-bit/4-bit |
| Idiomas soportados | Coreano (ko), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (33 shards, 64.361 tensores, 68,3 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE multimodal con 40 capas en el decodificador: 10 capas con atención completa y 30 capas con atención lineal. Incluye un codificador visual (`model.visual.*`) que se mantiene sin modificar respecto al modelo base, un predictor multi-token (`mtp.*`) de la revisión del 7 de diciembre de 2026, embeddings por capa (PLE) en FP8 y un vocabulario con `lm_head` de dimensiones [248320, 2048] en BF16.

El entrenamiento consistió en LoRA de dos etapas (rank=32, alpha=64) sobre 190 módulos BF16 de proyección lineal en las 40 capas: proyecciones de atención completa (`q_proj`, `k_proj`, `v_proj`, `o_proj`), proyección de salida de atención lineal (`linear_attn.out_proj`) y proyecciones del experto compartido (`gate_proj`, `up_proj`, `down_proj`). Se combinó con SFT y ORPO para ajustar la distribución de probabilidad hacia sintaxis coreana y límites de pasaje precisos. Los expertos enrutados (`mlp.experts.*`) conservan la cuantización FP8 original con escalas de bloque 128x128 sin recuantizar. De los 33 shards, 28 son idénticos byte a byte al upstream; en los 5 restantes solo cambian los 190 tensores BF16 mencionados, con cero NaN/Inf y sin cambios de forma o tipo de dato.

## Capacidades

- Generación de texto y razonamiento en coreano e inglés.
- Capacidades matemáticas y de programación heredadas del modelo base Qwen4.
- Tool calling y function calling.
- Razonamiento multi-paso y uso como agente.
- Procesamiento de imagen y texto (pipeline image-text-to-text).
- Comprensión lectora en coreano reforzada: KorQuAD 1.0 dev EM 70,09% frente a 67,44% del base; Belebele coreano en elección forzada de 4 opciones 89,69% frente a 78,55%.
- Conocimiento profesional en coreano (KMMLU) mejorado: 50,0-50,3% frente a 46,0%.
- Supresión de caracteres extranjeros no intencionados (hanzi simplificado, kana, cirílico) a nivel de pesos: reducción del 84% en fugas de hanzi fuera de paréntesis en 130 documentos de alto riesgo (de 6.120 a 968-985 caracteres).
- Harness opcional de post-corrección (`harness/`) para entornos que exigen ausencia total de caracteres extranjeros.
- Compatibilidad con decodificación especulativa mediante el predictor MTP incluido.

## Casos de uso

- Atención al cliente en coreano en streaming: el modelo gestiona conversaciones multi-turno sin latencia añadida de post-procesado, ya que la corrección de caracteres extranjeros está integrada en los pesos.
- Generación de código en producción: mantiene las capacidades de código y tool calling del base Qwen4, integrándose en pipelines de CI/CD y agentes de programación.
- RAG y extracción de pasajes documentales: el fine-tuning mejora la precisión de extracción (KorQuAD EM +2,65 puntos porcentuales, 153 respuestas adicionales exactas), adecuado para sistemas de preguntas sobre documentos coreanos.
- Procesamiento de documentos con imágenes: al conservar el codificador visual, se puede usar para extraer información de capturas, formularios o páginas escaneadas en coreano.
- Generación de contenido editorial en coreano: la reducción del 84% en fugas de caracteres extranjeros lo hace apto para publicación de artículos y traducciones sin revisión manual intensiva.
- Evaluación de conocimiento profesional en coreano: útil en aplicaciones de consulta técnica o legal donde KMMLU es un indicador relevante.
- Despliegue en entornos de streaming web o aplicaciones locales: la corrección integrada en pesos elimina la necesidad de un segundo paso de post-procesado que interrumpiría el streaming.
- Pipelines de construcción de datasets en coreano: combinado con el harness opcional, garantiza salidas sin un solo carácter extranjero en entornos batch no streaming.

## Benchmarks y rendimiento

| Benchmark | Base Qwen4-35B-A3B-FP8 | Qwen4-35B-A3B-Korean-FP8 | Diferencia |
|---|---|---|---|
| KorQuAD 1.0 dev EM (5.774 preguntas) | 67,44% | 70,09% | +2,65 pp |
| KorQuAD 1.0 dev F1 | 86,06 | 88,14 | +2,08 |
| Belebele coreano, elección forzada 4 opciones (359 preguntas) | 78,55% | 89,69% | +11,14 pp |
| Belebele coreano, salida libre greedy (300 preguntas) | 87,0% | 88,7-89,3% | +1,7-2,3 pp |
| KMMLU coreano (400 preguntas) | 46,0% | 50,0-50,3% | +4,0-4,3 pp |
| Fugas de hanzi fuera de paréntesis (130 documentos de alto riesgo) | 6.120 caracteres | 968-985 caracteres | -84% |
| Documentos largos en coreano con caracteres extranjeros (24 documentos) | 16/24 | 8-12/24 | Reducción |

No se han publicado resultados de benchmarks de visión ni de matemáticas/código específicos para este fine-tuning en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP8: aproximadamente 68,3 GB para los pesos, más overhead de activaciones y KV cache; se recomienda al menos 80 GB.
- GPU recomendadas: NVIDIA DGX Spark (128 GB), H100, H200, RTX PRO 6000 (80-96 GB), o dos RTX 5090 / L40S con tensor parallelism TP=2.
- No cabe en GPU de consumo individual de 24-32 GB en formato FP8; para RTX 3090/4090/5090 o configuraciones híbridas de 8-16 GB GPU + 32 GB RAM se recomienda el repositorio hermano GGUF Q4_K_M o Q2_K.
- Opciones de despliegue: vLLM y SGLang con soporte nativo de FP8 (formato principal); llama.cpp, Ollama y LM Studio mediante el repositorio GGUF; MXFP8/NVFP4 mediante el repositorio Basalt para Blackwell; MLX para Apple Silicon.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Korean-FP8 | 56,8B totales / 35B activos | No disponible | Apache 2.0 | Hugging Face, FP8 safetensors |
| Qwen/Qwen4-35B-A3B-FP8 (base) | 56,8B totales / 35B activos | No disponible | Apache 2.0 | Hugging Face, FP8 safetensors |
| Qwen4-35B-A3B-Korean-GGUF (hermano) | 56,8B totales / 35B activos | No disponible | Apache 2.0 | Hugging Face, GGUF Q4_K_M/Q2_K |
| Qwen4-35B-A3B-Korean-v2-Basalt (hermano) | 56,8B totales / 35B activos | No disponible | Apache 2.0 | Hugging Face, MXFP8/NVFP4 |

El modelo se diferencia del base por las mejoras en coreano (KorQuAD, Belebele, KMMLU y supresión de caracteres extranjeros) manteniendo el resto de capacidades. Los repositorios hermanos ofrecen el mismo modelo en otros formatos de cuantización para distintos hardware.

## Limitaciones y advertencias

- El fine-tuning solo modificó 190 tensores BF16 (0,0404% de los parámetros); las capacidades fuera del coreano y las mejoras de visión no se han reevaluado.
- El modelo está optimizado para coreano e inglés; el rendimiento en otros idiomas no está documentado.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado métricas específicas de fidelidad factual más allá de los benchmarks citados.
- La licencia Apache 2.0 permite uso comercial, pero requiere cumplir la cláusula 4(b) de notificación de modificaciones (documentada en `MODIFICATIONS.md`).
- El harness opcional de post-corrección no es compatible con streaming en tiempo real; para entornos que exigen ausencia total de caracteres extranjeros se debe usar en modo batch.
- La longitud de contexto no está documentada en la información disponible.
- No se han publicado benchmarks de visión, matemáticas ni código específicos para este checkpoint.
- El modelo base tiene fecha de revisión de diciembre de 2026; la información sobre versiones posteriores del base no está disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Corpus-Lab/Qwen4-35B-A3B-Korean-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Repositorio GGUF: https://huggingface.co/Corpus-Lab/Qwen4-35B-A3B-Korean-GGUF
- Repositorio v2 GGUF: https://huggingface.co/Corpus-Lab/Qwen4-35B-A3B-Korean-v2-GGUF
- Repositorio v2 Basalt (MXFP8/NVFP4): https://huggingface.co/Corpus-Lab/Qwen4-35B-A3B-Korean-v2-Basalt
- Repositorio v2 Splash MLX 8-bit: https://huggingface.co/Corpus-Lab/Qwen4-35B-A3B-Korean-v2-Splash-8bit
- Repositorio v2 Splash MLX 4-bit: https://huggingface.co/Corpus-Lab/Qwen4-35B-A3B-Korean-v2-Splash-4bit
