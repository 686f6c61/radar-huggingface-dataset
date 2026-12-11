# kim23123425/Qwen4-35B-A3B-FP8-Corpus-v2

## Resumen

Qwen4-35B-A3B-FP8-Corpus-v2 es un ajuste fino del modelo Qwen/Qwen4-35B-A3B-FP8 publicado por el usuario kim23123425 (autodenominado Corpus-Lab) en Hugging Face. Se trata de un checkpoint derivado del modelo base de Qwen, orientado a mejorar el rendimiento en coreano (comprensión lectora, extracción precisa de pasajes y supresión de caracteres de otros alfabetos como hanzi simplificado, kana o cirílico) sin degradar las capacidades originales de matemáticas, código y llamada a herramientas. El modelo base es un MoE (mezcla de expertos) multimodal con capacidades de imagen-texto, cuantizado en FP8.

El ajuste se realizó mediante LoRA de dos etapas (rank=32, alpha=64) sobre un subconjunto muy reducido de parámetros: 190 módulos de proyección lineal BF16 en 40 capas del decodificador, lo que supone 22,6 millones de parámetros entrenables sobre un total de 56.823 millones (un 0,0404%). El resto de pesos, incluidos los expertos enrutados en FP8, las tablas PLE y el codificador visual, se mantienen bit a bit idénticos al original. El resultado es un checkpoint que conserva la arquitectura y el comportamiento del modelo base pero con una distribución de probabilidad corregida hacia sintaxis coreana y límites de frase precisos.

La relevancia del modelo radica en que aborda un problema práctico: los modelos multilingües de origen chino tienden a filtrar caracteres de otros alfabetos y a producir estructuras sintácticas con interferencias del chino o el japonés al generar coreano. Este ajuste reduce la fuga de caracteres foráneos en textos largos de alto riesgo en un 84% según el autor, y mejora métricas oficiales como KorQuAD 1.0 EM (+2,65 puntos) y Belebele coreano (+11,14 puntos en selección forzada de 4 opciones).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con atención lineal en parte de las capas y decodificador con expertos enrutados |
| Parametros totales | 56.823.261.843 (56,82 B) |
| Parametros activos | 35 B (según nomenclatura A3B del modelo base; no verificado en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (float8_e4m3fn con escalas de bloque 128x128), BF16 en módulos seleccionados; GGUF Q4_K_M y Q2_K en repositorio hermano |
| Idiomas soportados | Coreano (ko), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 shards), FP8 y BF16 mezclados |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B-FP8: un transformer MoE multimodal con 40 capas de decodificador, donde 10 capas usan atención completa y 30 capas usan atención lineal con proyección de salida (`linear_attn.out_proj`). Incluye un codificador visual (`model.visual.*`) para entrada de imágenes, expertos enrutados cuantizados en FP8 con escalas de bloque 128x128, tablas de Per-Layer Embedding (PLE) en FP8, y un predictor de múltiples tokens (MTP) incorporado en la revisión oficial del 7 de diciembre de 2026 (commit `aeea6b313e3ce2b4df043194bcb0aa3a5a25ec9c`).

El ajuste fino se aplicó exclusivamente sobre 190 tensores BF16: las proyecciones de atención completa (`q_proj`, `k_proj`, `v_proj`, `o_proj`) en 10 capas, la proyección de salida de atención lineal (`out_proj`) en 30 capas, y las proyecciones del experto compartido (`gate_proj`, `up_proj`, `down_proj`) en las 40 capas. Se usó LoRA de dos etapas con rank=32 y alpha=64, fusionado en float32 y redondeado a bfloat16. Los expertos enrutados, las tablas PLE, el codificador visual, el tokenizador y el cabezal de lenguaje (`lm_head`) se mantuvieron bit a bit idénticos al original. El autor menciona entrenamiento con SFT y ORPO (Odds Ratio Preference Optimization) para corregir la distribución generativa hacia sintaxis coreana y límites de frase precisos, aunque no se detalla la composición exacta del dataset ni el número de tokens de entrenamiento.

## Capacidades

- Generación de texto y razonamiento en coreano e inglés, con especial énfasis en comprensión lectora coreana y extracción precisa de pasajes.
- Capacidades matemáticas y de código heredadas del modelo base, preservadas según el autor tras el ajuste.
- Llamada a herramientas y function calling, mantenida del modelo original.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con codificador visual intacto.
- Razonamiento multi-paso y uso en agentes, heredado del modelo base.
- Supresión mejorada de caracteres foráneos (hanzi simplificado, kana, cirílico) en la generación en coreano.
- Soporte de etiquetas think para modo de razonamiento (heredado del modelo base; no confirmado explícitamente en la información disponible).
- Compatibilidad con vLLM y SGLang en formato FP8 nativo para GPUs NVIDIA.

## Casos de uso

- Extracción de respuestas en sistemas de pregunta-respuesta sobre documentos coreanos: el modelo mejora el EM oficial en KorQuAD 1.0 de 67,44% a 70,09% sobre las 5.774 preguntas del conjunto de desarrollo, lo que lo hace adecuado para pipelines de búsqueda de respuestas extractivas en atención al cliente o bases de conocimiento internas.
- Generación de contenido editorial en coreano de alta calidad: la reducción del 84% en fuga de caracteres hanzi fuera de paréntesis en textos largos de alto riesgo (de 6.120 a 968-985 caracteres) lo hace útil para redacción de artículos, traducciones y documentación donde la pureza del alfabeto es crítica.
- Comprensión lectora automatizada en evaluación educativa: la mejora de +11,14 puntos en Belebele coreano (selección forzada de 4 opciones) permite usar el modelo para corregir y generar preguntas de comprensión lectora en plataformas de aprendizaje.
- Asistentes conversacionales en tiempo real con streaming: al corregir la distribución en los pesos y no depender de un postprocesado, el modelo es apto para aplicaciones de chat con `stream=true` donde no se puede insertar un paso de corrección posterior.
- Procesamiento de documentos con imágenes: al conservar el codificador visual y el pipeline image-text-to-text, puede usarse para extraer información de formularios, capturas o documentos escaneados en coreano.
- Agentes autónomos con llamada a herramientas en entornos coreano-inglés: la preservación de tool calling y razonamiento multi-paso permite integrarlo en flujos de automatización que consultan APIs y generan respuestas en coreano.
- Construcción de datasets y corpus en coreano: el autor recomienda usar el modelo junto con el arnés de corrección opcional (`harness/`) como última barrera de seguridad en pipelines por lotes donde no se tolera ni un solo carácter foráneo.

## Benchmarks y rendimiento

Los datos provienen de mediciones del propio autor en NVIDIA DGX Spark GB10 con el contenedor vLLM `vllm/vllm-openai:qwen4`. No se han verificado de forma independiente.

| Evaluación (muestras) | Qwen4-35B-A3B-FP8 original | Corpus-v2 (solo pesos) | Corpus-v2 + harness |
|---|---|---|---|
| KorQuAD 1.0 dev EM / F1 (5.774 preguntas) | 67,44% / 86,06 | 70,09% / 88,14 | 70,09% / 88,14 |
| KorQuAD 1.0 dev EM / F1 (255 preguntas) | 68,63% / 87,49 | 70,59-70,98% / 89,30-89,55 | 70,59-70,98% / 89,30-89,55 |
| Belebele coreano, 4 opciones (359 preguntas) | 78,55% (282/359) | 89,69% (322/359) | 89,69% (322/359) |
| KMMLU coreano (400 preguntas) | 46,0% | 50,0-50,3% | no disponible |
| Fuga de caracteres foráneos en 24 textos largos (menor es mejor) | 16/24 | 8-12/24 | no disponible |
| Caracteres hanzi fuera de paréntesis en 130 textos de alto riesgo | 6.120 caracteres | 968-985 caracteres (-84%) | no disponible |

No se han publicado resultados de benchmarks de visión, matemáticas o código en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP8: el repositorio ocupa 68,3 GB, por lo que se necesita al menos esa cantidad de memoria para cargar los pesos completos. Con cuantización GGUF Q4_K_M el requisito baja a aproximadamente 20-24 GB, y con Q2_K a unos 12-16 GB.
- GPUs recomendadas para FP8 nativo: NVIDIA DGX Spark (128 GB), H100, H200, RTX PRO 6000 (80-96 GB), o 2x RTX 5090 / L40S con tensor parallelism (TP=2).
- GPU de consumo: no cabe en una RTX 3090/4090/5090 (24-32 GB) en FP8; para estas tarjetas el autor remite al repositorio GGUF hermano (`Corpus-Lab/Qwen4-35B-A3B-Korean-GGUF`).
- Opciones de despliegue: vLLM y SGLang para FP8 safetensors; llama.cpp, Ollama y LM Studio para GGUF. El autor menciona contenedor `vllm/vllm-openai:qwen4`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-FP8 (base) | 56,82 B totales / 35 B activos | no disponible | Apache 2.0 | safetensors FP8 | Modelo original de Qwen; referencia de comparación |
| Qwen4-35B-A3B-FP8-Corpus-v2 | 56,82 B totales / 35 B activos | no disponible | Apache 2.0 | safetensors FP8 + GGUF | Ajuste coreano; mejora KorQuAD y Belebele, reduce fuga de caracteres |
| Qwen4-35B-A3B-Korean-GGUF | 56,82 B totales / 35 B activos | no disponible | Apache 2.0 | GGUF Q4_K_M / Q2_K | Mismo ajuste en formato GGUF para GPUs de consumo y Mac |

No se dispone de datos de benchmarks de modelos alternativos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El ajuste está orientado exclusivamente a coreano e inglés; el rendimiento en otros idiomas no se ha evaluado y puede haberse degradado.
- El autor no reporta mediciones de sesgo, toxicidad ni alucinación; se desconoce el comportamiento en dominios sensibles.
- Los benchmarks son autoinformados por el autor y no han sido verificados de forma independiente; además, se midieron en un único hardware (DGX Spark GB10) y contenedor concreto.
- La fuga de caracteres foráneos se reduce pero no se elimina por completo: en 24 textos largos la fuga persiste en 8-12 casos (frente a 16 del original), y en 130 textos de alto riesgo quedan 968-985 caracteres hanzi fuera de paréntesis.
- El modelo conserva el codificador visual original sin reentrenar; no se han publicado benchmarks de visión para este checkpoint.
- El repositorio incluye un arnés de corrección opcional (`harness/`) que añade latencia y no es compatible con streaming en tiempo real.
- Aunque la licencia es Apache 2.0, el uso comercial debe respetar las condiciones del modelo base Qwen y las obligaciones de atribución de la sección 4(b) de Apache 2.0, documentadas en `MODIFICATIONS.md`.
- El modelo tiene 56,82 B de parámetros totales y requiere hardware de gama alta para FP8; en GPUs de consumo solo es viable mediante GGUF con pérdida de calidad asociada a la cuantización.
- La fecha de creación del repositorio (2026-12-07) y la revisión del modelo base son posteriores al conocimiento disponible; no se han podido contrastar detalles de la arquitectura más allá de lo que declara el autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kim23123425/Qwen4-35B-A3B-FP8-Corpus-v2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Repositorio GGUF hermano: https://huggingface.co/Corpus-Lab/Qwen4-35B-A3B-Korean-GGUF
- Revisión del modelo base citada: commit `aeea6b313e3ce2b4df043194bcb0aa3a5a25ec9c`
- Script de fusión LoRA: `training/merge_lora_to_fp8.py` (incluido en el repositorio)
- Script de reproducción de benchmarks: `eval/reproduce_benchmarks.py` (incluido en el repositorio)
- Documento de modificaciones: `MODIFICATIONS.md` (incluido en el repositorio)
