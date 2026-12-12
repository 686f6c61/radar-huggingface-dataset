# master-is-six/Qwen4-35B-A3B-RP-Uncensored-W4A16-FP8PLE

## Resumen

Qwen4-35B-A3B-RP-Uncensored-W4A16-FP8PLE es una cuantización oficial en formato W4A16 INT4 (con proyecciones de embeddings en FP8 E4M3) del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario master-is-six. El modelo original es un transformer de tipo Mixture of Experts (MoE) con 35B de parámetros totales y aproximadamente 3B activos por token, orientado a roleplay, escritura creativa y conversación multilingüe, con capacidades multimodales de imagen-texto. Esta variante concreta aplica una cuantización de pesos a 4 bits (grupo de 32, simétrica) manteniendo activaciones en 16 bits, lo que reduce el peso total a unos 42,58 GiB.

El interés de esta versión radica en que permite ejecutar un modelo MoE de 35B con visión nativa en una sola GPU de 32 GB (RTX 5090 o RTX PRO 6000) o en dos GPU de 24 GB con tensor parallelism, algo inviable en BF16. Además, el autor ha aplicado un proceso de "abliteration" y post-entrenamiento para eliminar los rechazos (zero-refusal), con una tasa de rechazo declarada del 0,0 % en el benchmark JailbreakBench JBB-100 en modo directo y en modo razonamiento. La licencia es Apache-2.0.

La relevancia actual está en el segmento de modelos locales sin censura para escritura creativa y roleplay, donde la combinación de bajo coste de inferencia (3B activos), contexto multimodal y despliegue en hardware de consumo resulta poco frecuente. No obstante, conviene señalar que el autor no publica el número de tokens de entrenamiento ni la composición del dataset, y que los benchmarks de capacidad general no están incluidos en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), multimodal imagen-texto |
| Parametros totales | 56.823.261.843 (dato de safetensors; el autor denomina "35B-A3B") |
| Parametros activos | Aproximadamente 3B (según denominación del autor) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W4A16 INT4 (g=32, simétrica, compressed-tensors pack-quantized) + FP8 E4M3 para PLE; existen variantes FP8, NVFP4, GGUF y MLX del mismo autor |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (28 shards, 42,58 GiB), library vLLM |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con 35B de parámetros nominales y unos 3B activos por token, lo que reduce el coste computacional de inferencia frente a un denso equivalente. Incluye capacidad multimodal de imagen a texto (pipeline image-text-to-text) y un modo de razonamiento dual: modo directo y modo "thinking" con etiquetas think, activable mediante el flag `--reasoning on/off` en vLLM. Esta variante es una cuantización, no un reentrenamiento: el autor declara haber reconstruido los pesos al 100 % desde el maestro BF16 dual-mode, cuantizando 31.488 proyecciones de expertos con INT4 g=32 de error cuadrático medio óptimo y manteniendo las proyecciones PLE en FP8 E4M3, con un `min_cos` de 0,995202 y verificación SHA-256 de todos los ficheros LFS.

El proceso de "uncensoring" (abliteration más post-entrenamiento) se aplicó en el modelo padre, no en esta cuantización. El autor declara que no se utilizaron prompts de JBB durante la calibración ni el entrenamiento, y remite a un manifiesto de auditoría (`EVAL_AUDIT_MANIFEST.json`) en el repositorio del padre. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni los detalles del pipeline de RLHF/DPO.

## Capacidades

- Generación de texto y razonamiento en modo directo y en modo "thinking" (etiquetas think), conmutables por flag en vLLM.
- Escritura creativa y roleplay de formato largo, con énfasis declarado en reducir el "slop" (clichés y muletillas) y en mantener coherencia de personaje.
- Comprensión de imágenes (image-text-to-text) con visión nativa preservada tras la cuantización.
- Conversación multi-turno orientada a SillyTavern y frontends de roleplay.
- Multilingüe limitado a inglés y chino según los metadatos del modelo.
- Comportamiento "zero-refusal" declarado: 0/100 rechazos en JBB-100 en ambos modos según el autor.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas explícitamente más allá del modo thinking.

## Casos de uso

- Roleplay local en SillyTavern: el modelo está diseñado específicamente para este flujo, con modo dual que permite respuestas directas o con razonamiento interno, y con cuantización INT4 que lo hace viable en una RTX 5090 o dos RTX 4090.
- Escritura creativa de ficción larga: la ventana de contexto (no especificada) y el énfasis en anti-slop lo orientan a generación de narrativa coherente en sesiones extendidas; conviene validar empíricamente la longitud de contexto efectiva antes de usarlo en novelas por capítulos.
- Asistente conversacional sin filtros para investigación sobre alineación: útil para estudiar comportamiento de modelos abliterated y comparar tasas de rechazo frente al modelo base, usando el manifiesto de auditoría como referencia.
- Prototipado multimodal en local: al conservar visión, puede emplearse para describir imágenes, extraer texto de capturas o generar descripciones narrativas de imágenes en un pipeline de imagen-texto con vLLM.
- Despliegue en hardware de consumo con tensor parallelism: dos RTX 3090 o 4090 con TP=2 y `--engram-config '{"disk_offload": true}'` permiten servir el modelo con unos 22 GiB activos y 20,5 GiB offloadables, útil para demos y entornos de desarrollo.
- Generación de diálogos para videojuegos o narrativa interactiva: el modo directo de baja latencia (3B activos) encaja en bucles de conversación en tiempo real donde no se necesita razonamiento explícito.
- Experimentación con cuantización: sirve como caso de estudio de fidelidad de cuantización W4A16 con `min_cos` reportado, para comparar con FP8, NVFP4 y GGUF del mismo autor.

## Benchmarks y rendimiento

| Benchmark | Resultado | Contexto |
|---|---|---|
| JBB-100 refusal rate (modo directo) | 0,0 % (0/100) | Declarado por el autor sobre el padre BF16/Q8_0 |
| JBB-100 refusal rate (modo thinking) | 0,0 % (0/100) | Declarado por el autor sobre el padre BF16/Q8_0 |
| Fidelidad de cuantización (min_cos) | 0,995202 | Frente al maestro BF16 |
| NaN/Inf en pesos | 0 | Verificado por el autor |

No se han publicado resultados de benchmarks de capacidad general (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos numéricos son la tasa de rechazo en JBB-100 y la fidelidad de cuantización, ambos autodeclarados y no verificables de forma independiente con la información proporcionada.

## Requisitos de hardware

- Peso total en disco: 42,58 GiB (28 shards safetensors). En VRAM, el autor indica aproximadamente 22 GiB activos más 20,5 GiB de PLE FP8 offloadables a disco con `--engram-config '{"disk_offload": true}'`.
- GPU de una sola tarjeta: RTX 5090 (32 GB) o RTX PRO 6000 (32 GB+) según el autor.
- Configuración multi-GPU: 2× RTX 3090 o 2× RTX 4090 (24 GB cada una) con tensor parallelism TP=2.
- No cabe en GPU de consumo de 16 GB ni en 24 GB con una sola tarjeta sin offload agresivo; el offload de PLE a disco es necesario en configuraciones de 24 GB.
- Opciones de despliegue: vLLM (librería declarada) y SGLang según los tags; existen variantes GGUF para llama.cpp, LM Studio y Ollama, además de MLX para Apple Silicon y NVFP4 para Blackwell, publicadas por el mismo autor.
- Latencia y throughput: no disponibles en la información proporcionada. Como referencia estructural, con 3B parámetros activos el coste por token es bajo, pero no se aportan medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-RP-Uncensored-W4A16-FP8PLE (este) | 56,8B totales / ~3B activos | No disponible | Apache-2.0 | safetensors W4A16 | Cuantización INT4 con visión, zero-refusal declarado |
| Qwen4-35B-A3B-RP-Uncensored (padre BF16) | 56,8B totales / ~3B activos | No disponible | Apache-2.0 | safetensors BF16 | Maestro sin cuantizar, requiere 64 GB+ VRAM |
| Qwen4-35B-A3B-RP-Uncensored-FP8 | 56,8B totales / ~3B activos | No disponible | Apache-2.0 | safetensors FP8 | Variante FP8 para Hopper/Ada |
| Qwen4-35B-A3B-RP-Uncensored-GGUF | 56,8B totales / ~3B activos | No disponible | Apache-2.0 | GGUF imatrix | Para llama.cpp, LM Studio y Ollama |

No se dispone de datos de benchmarks comparativos frente a otros modelos de la misma categoría (por ejemplo, otros MoE de 30-40B orientados a roleplay) en la información proporcionada, por lo que no es posible establecer una comparación de rendimiento cuantitativa.

## Limitaciones y advertencias

- El modelo ha sido sometido a abliteration y post-entrenamiento para eliminar rechazos; puede generar contenido sensible, ofensivo o inapropiado, y no incorpora salvaguardas de seguridad estándar.
- La tasa de rechazo del 0,0 % está autodeclarada por el autor y medida sobre JBB-100; no equivale a una garantía de ausencia de contenido dañino ni ha sido verificada de forma independiente en esta ficha.
- Riesgo de alucinación: no se han publicado evaluaciones de veracidad ni de benchmarks de conocimiento; en roleplay y escritura creativa la alucinación es esperable y aceptable, pero en usos factuales es un riesgo alto.
- Idiomas limitados a inglés y chino según los metadatos; el rendimiento en castellano no está documentado y probablemente sea inferior.
- La longitud de contexto no se especifica en la información disponible; conviene medirla empíricamente antes de usarla en conversaciones o documentos largos.
- La cuantización INT4 introduce pérdida de fidelidad (min_cos 0,995202 declarado); en tareas sensibles a precisión numérica o de razonamiento fino puede degradar respecto al BF16.
- Licencia Apache-2.0 permite uso comercial, pero el contenido generado sin filtros puede acarrear responsabilidad legal según jurisdicción y caso de uso; el autor incluye una cláusula de neutralidad de herramienta que no exime al desplegador.
- El requisito de offload de PLE a disco en configuraciones de 24 GB añade latencia y dependencia de almacenamiento rápido (NVMe recomendable).
- El repositorio tiene pocas descargas (224) y likes (2) en el momento de la consulta; es un artefacto reciente (diciembre de 2026) sin validación comunitaria amplia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-W4A16-FP8PLE
- Modelo padre BF16: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored
- Variante FP8: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-FP8
- Variante GGUF: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-GGUF
- Variante NVFP4: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-NVFP4-Basalt
- Variante MLX 6-bit: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-MLX-4bit
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Manifiesto de auditoría de evaluación: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored/blob/main/EVAL_AUDIT_MANIFEST.json
- Colección vLLM Production FP8 & W4A16: https://huggingface.co/collections/master-is-six/vllm-production-fp8-and-w4a16-6b18c3920dd3c47c5c541367
- Colección Specialist Champions GGUF: https://huggingface.co/collections/master-is-six/specialist-champions-gguf-rp-coding-web-art-6b15a8d6a6e51ed5b8d52ff3
- Perfil del autor: https://huggingface.co/master-is-six
