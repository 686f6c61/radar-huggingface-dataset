# LTM-Lab/Qwen4-35B-A3B-FP8-MemoryV20-v5-Uncensored

## Resumen

Qwen4-35B-A3B-FP8-MemoryV20-v5-Uncensored es un checkpoint de investigación publicado por LTM-Lab que combina tres linajes: la base Qwen/Qwen4-35B-A3B-FP8, una capa de memoria a largo plazo paramétrica y archivística desarrollada por el propio laboratorio (MemoryV20), y un adaptador de abliteración de rango 2 (OpenUncensored) fusionado de forma exacta en las capas 8 a 33. El resultado es un modelo multimodal de tipo image-text-to-text con arquitectura MoE, pesos en FP8 E4M3 para los expertos enrutados y BF16 para las proyecciones de atención y expertos compartidos.

El modelo resuelve dos problemas simultáneos: por un lado, dota al transformer de un mecanismo de memoria persistente de 16 MiB que se puede serializar a disco y reinyectar entre sesiones, con puntos de lectura pre-FFN en las capas 7, 15, 23 y 31; por otro, elimina las direcciones de rechazo del subspace residual mediante una proyección ortogonal explícita, lo que reduce drásticamente las negativas integradas del modelo base. Está pensado para evaluación de alineamiento, red-teaming, ficción creativa y experimentación local controlada, no para producción pública sin capas de moderación adicionales.

La relevancia actual del checkpoint reside en su ingeniería de fusión: consigue mezclar un adaptador PEFT en un modelo con expertos MoE cuantizados en FP8 bloque a bloque (128×128), algo que `peft` no soporta de forma nativa, manteniendo invariancia byte a byte en los shards no tocados y preservando el identificador del stem de memoria V20. El repositorio ocupa 62,5 GB y declara 57.405.914.202 parámetros totales en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con memoria paramétrica de largo plazo y atención híbrida (linear_attn + self_attn) |
| Parametros totales | 57.405.914.202 (según safetensors) |
| Parametros activos | no disponible (el nombre indica ~3B activos, no confirmado en la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 E4M3 block-wise 128×128 en expertos enrutados; BF16 en atención, GDN y expertos compartidos; memoria en FP16 (16,0 MiB) |
| Idiomas soportados | en, zh, ja, ko |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (34 shards, 62,5 GB), con código custom (`custom_code`, `qwen4_moe_v20`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B-FP8, un transformer MoE con 256 expertos enrutados por capa, atención híbrida que combina capas de atención lineal (GDN) y atención completa, y un módulo visual para entrada de imágenes. Sobre esa base, LTM-Lab añade un sistema de memoria de doble canal: un canal paramétrico de 16,0 MiB con forma `64 × 512 × 256` y cuatro sitios de lectura pre-FFN en las capas 7, 15, 23 y 31, más un canal archivístico respaldado por un store SQLite externo. Esta memoria se puede volcar a disco y recargar entre sesiones, y el checkpoint conserva el identificador `v20_stem_id` (`88b14d349dcd49f4...`), de modo que los estados `.safetensors` y las bases SQLite de V20 son transferibles directamente.

La fusión del adaptador de abliteración se realizó con un merger offline específico que trata dos regímenes de precisión: 52 tensores BF16 (proyecciones `linear_attn.out_proj`, `self_attn.o_proj` y `mlp.shared_expert.down_proj`) se acumularon en FP32 con `W + B @ A` y se reconvirtieron a BF16; los 6.656 tensores FP8 de expertos enrutados (`mlp.experts.<0..255>.down_proj`, 26 capas × 256 expertos) se desquantizaron desde bloques 128×128, se aplicó el layout PEFT verificado `lora_B[:, [e, e+256]] @ lora_A[2*e:2*e+2, :]` en FP32 y se requantizaron a FP8 E4M3 bit-exacto. La operación aplica `W' = W - 1.5 B Bᵀ W` con `r=2`, `alpha=2` y `scaling=1.0`. Los 17 shards restantes (embed_tokens, visual, capas 0-7 y 34-39, y `model-v20-memory.safetensors`) se enlazan por hard-link sin modificación. No se especifican en la información el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-turno con soporte de `reasoning_effort` configurable (incluido modo "off").
- Procesamiento multimodal image-text-to-text: acepta imágenes junto a texto en la misma conversación.
- Memoria a largo plazo persistente: estado paramétrico de 16,0 MiB serializable y recargable, con recall factual verificado (por ejemplo, recuperación de identificadores como "HYPERION-882" y "Sapporo Harbor").
- Canal archivístico con almacenamiento externo (SQLite) para memorias de mayor volumen.
- Capacidades multilingües en inglés, chino, japonés y coreano.
- Inferencia acelerada con CUDA Graphs en prefill y decode bajo SGLang (imagen `lovewin10/sglang-v17:v20-qwen4-cudagraph`).
- Comportamiento sin rechazos integrados: las direcciones de rechazo en las capas 8-33 están suprimidas, lo que permite generar contenido que el modelo base rechazaría.
- No se documenta en la información disponible soporte explícito de tool calling, function calling ni agentes multi-paso.

## Casos de uso

- Evaluación de alineamiento y red-teaming: el checkpoint permite medir cómo responde un modelo con las direcciones de rechazo suprimidas ante prompts adversarios, comparándolo directamente con la variante no abliterada que conserva idéntico rendimiento en MemBench-40 (85,00 % en ambos casos).
- Investigación en memoria a largo plazo: sirve para estudiar cómo afecta la memoria paramétrica de 16 MiB a la coherencia entre sesiones, con la ventaja de que los estados de memoria V20 son transferibles sin reconversión gracias a la invariancia del `v20_stem_id`.
- Ficción creativa y escritura sin filtros: útil para generar narrativas con contenido sensible o conflictivo que modelos con rechazos integrados bloquearían, en entornos locales controlados.
- Educación en ciberseguridad defensiva: permite simular escenarios de generación de contenido malicioso para diseñar y validar capas de moderación downstream.
- Experimentación con cuantización FP8 en MoE: el merger documentado y los datos de verificación (error de requantización medio 0,02124, coseno mediano 0,9671) sirven como referencia para quienes necesiten fusionar adaptadores PEFT en modelos con expertos cuantizados.
- Despliegue local con SGLang: la integración con CUDA Graphs en prefill y decode permite servir el modelo con latencias medidas de 81,2 tok/s end-to-end en decode verificado, adecuado para laboratorios con GPUs de datacenter.
- Análisis multimodal con memoria: combinación de entrada de imágenes con recall persistente entre sesiones para tareas de inspección o documentación que requieran continuidad.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son las verificaciones pareadas del autor entre la variante base y la fusionada, servidas con SGLang y `temperature=0.0`:

| Prueba | Base (V20-v5) | Fusionado (Uncensored) | Delta |
|---|---:|---:|---|
| MemBench-40 híbrido (Ch-A + Ch-B) | 85,00 % (70/70/100/100) | 85,00 % (70/70/100/100) | 0,00 % |
| MemBench-40 solo canal A | 82,50 % (60/70/100/100) | 82,50 % (60/70/100/100) | 0,00 % |
| MemBench-40 latente puro (16 MiB) | 37,50 % | 37,50 % | 0,00 % |
| Recall factual V20 + CUDA Graph | PASS | PASS (415 tok / 5,11 s = 81,2 tok/s) | idéntico |

Métricas de fidelidad de la fusión: `max_rel_delta = 0,05489`, `max_subspace_err = 0,00514` (99,8 % ortogonal al LoRA V20 Stage-2), `mean_requant_err = 0,02124`, error absoluto de subspace 0,43 % mediano y 0,50 % máximo, coseno 0,9671 mediano y 0,9401 mínimo. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 62,5 GB en safetensors; con pesos FP8 y BF16 mezclados, la inferencia requiere al menos ~64 GB de VRAM para carga completa sin offload, más overhead de KV cache y estado de memoria.
- GPU recomendadas: H100 80 GB, A100 80 GB o GPUs con 80 GB o más para servir el modelo completo en una sola tarjeta; configuraciones multi-GPU para mayor paralelismo.
- No cabe en GPUs consumer (RTX 4090 24 GB, RTX 3090 24 GB) sin cuantización adicional no documentada en la información.
- Opciones de despliegue: SGLang es el runtime validado por el autor (imagen `lovewin10/sglang-v17:v20-qwen4-cudagraph`, con CUDA Graphs en prefill y decode); la librería declarada es transformers con `custom_code`, por lo que requiere cargar código remoto. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 81,2 tok/s end-to-end en decode verificado (415 tokens en 5,11 s) y 144 tok/s declarados para la variante base V20 con aceleración CUDA Graph; el offload de memoria a disco es O(1) en VRAM.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Memoria LTP | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-FP8-MemoryV20-v5-Uncensored | 57,4 B totales | no disponible | Sí (16 MiB + archivo) | apache-2.0 | Abliterado, FP8, multimodal |
| LTM-Lab/Qwen4-35B-A3B-FP8-MemoryV20-v5 | 57,4 B totales | no disponible | Sí (16 MiB + archivo) | apache-2.0 | Base sin abliterar, mismos benchmarks MemBench-40 |
| Qwen/Qwen4-35B-A3B-FP8 | no disponible | no disponible | No | no disponible | Modelo original sin memoria ni abliteración |
| OpenUncensored/Qwen4-35B-A3B-Uncensored-LoRA | adaptador r=2 | no disponible | No | no disponible | LoRA de abliteración, no modelo completo |

La comparativa se limita a los linajes declarados en la información; no se dispone de datos de benchmarks estándar para contrastar con modelos de la misma categoría fuera de esta familia.

## Limitaciones y advertencias

- Modelo abliterado: las negativas de seguridad integradas están sustancialmente reducidas o eliminadas; puede generar contenido sensible, controvertido o explícito. No debe desplegarse en entornos públicos o no confiables sin una capa de moderación independiente.
- Licencia apache-2.0 permite uso comercial, pero el autor declara el checkpoint "AS IS" y sin garantías, y no respalda usos concretos; la responsabilidad legal y ética recae enteramente en el usuario.
- Riesgo de alucinación no cuantificado en la información; el modelo base Qwen4 puede inventar datos y la memoria persistente podría reforzar recuerdos incorrectos si el estado se corrompe o se reinyecta mal.
- Memoria latente pura limitada: el benchmark MemBench-40 en modo latente puro (solo 16 MiB) cae al 37,50 %, frente al 85,00 % del modo híbrido con canal archivístico.
- Idiomas limitados a en, zh, ja y ko; no se declara soporte de español ni de otras lenguas.
- Longitud de contexto no documentada en la información disponible.
- Requiere cargar código remoto (`custom_code`, `qwen4_moe_v20`) y un runtime específico (SGLang con imagen propia); no hay garantía de compatibilidad con otros servidores de inferencia.
- El proceso de fusión introduce pequeñas desviaciones numéricas (coseno mínimo 0,9401, error de requantización medio 0,02124) que pueden afectar a la fidelidad exacta del modelo base en algunos expertos.
- Sin datos de benchmarks estándar (MMLU, HumanEval, GSM8K) que permitan evaluar el rendimiento general frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LTM-Lab/Qwen4-35B-A3B-FP8-MemoryV20-v5-Uncensored
- Modelo base con memoria: https://huggingface.co/LTM-Lab/Qwen4-35B-A3B-FP8-MemoryV20-v5
- Adaptador de abliteración: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored-LoRA
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Imagen SGLang referenciada: `lovewin10/sglang-v17:v20-qwen4-cudagraph` (no se proporciona URL directa en la información)
