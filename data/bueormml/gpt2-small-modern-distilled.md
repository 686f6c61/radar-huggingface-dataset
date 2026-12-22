# BueormML/gpt2-small-modern-distilled

## Resumen

`gpt2-small-modern-distilled` es un modelo de lenguaje de 151,98 millones de parámetros publicado por BueormML que parte de GPT-2 Small (124M) de OpenAI y le aplica una "cirugía arquitectónica" para incorporar técnicas modernas sin reentrenar desde cero: sustituye los embeddings posicionales aprendidos por RoPE con theta de 1.000.000, cambia LayerNorm por RMSNorm y convierte el MLP GELU en un bloque GLU con inicialización específica. Después aplica destilación online por logits desde GPT-2 Medium (355M) sobre el dataset `HuggingFaceFW/fineweb-edu`.

El modelo mantiene el tokenizador BPE original de GPT-2 (50.257 tokens) con weight tying, usa atención SDPA nativa de PyTorch (compatible con FlashAttention) y se distribuye en formato safetensors con licencia MIT. Es relevante como experimento reproducible de modernización de arquitecturas legacy: permite estudiar cuánto se puede acercar un GPT-2 Small actualizado a un GPT-2 Medium mediante destilación, sin el coste de un preentrenamiento completo.

El rendimiento reportado por el autor en un subconjunto held-out de FineWeb-Edu es de 3,3088 de eval loss (perplejidad 27,35), ligeramente peor que el GPT-2 Small original (3,2451 / 25,66) y lejos del profesor GPT-2 Medium (2,9640 / 19,38).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-2) modernizado: RoPE, RMSNorm, MLP gated GLU, atención SDPA |
| Parametros totales | 151.982.592 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens en el GPT-2 original; RoPE con theta 1.000.000 permite extrapolación, pero no se especifica la longitud máxima efectiva validada |
| Tipos de cuantizacion | no disponible (solo pesos safetensors en fp16/fp32 según el código de ejemplo) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 0,3 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only derivado de GPT-2 Small con tres modificaciones principales. Primero, se reemplazan los embeddings posicionales absolutos aprendidos (`wpe`, limitados a 1.024 posiciones) por Rotary Position Embeddings (RoPE) con `theta = 1.000.000`, lo que en teoría facilita la extrapolación de contexto. Segundo, se sustituye LayerNorm por RMSNorm heredando los pesos de escala originales. Tercero, el MLP GELU se convierte en un bloque GLU con `gate_proj = 1.702 * c_fc` y `up_proj = c_fc`, inicializado a partir de la aproximación `GELU(x) ≈ x * sigmoid(1.702 * x)` para que los gradientes arranquen suaves. La atención usa SDPA nativa de PyTorch, compatible con FlashAttention. Se conserva el tokenizador BPE de GPT-2 (50.257 tokens) con weight tying.

El entrenamiento consiste en destilación online por logits desde GPT-2 Medium (355M) como profesor, sobre el dataset `HuggingFaceFW/fineweb-edu`. No se indica en la información disponible el número de tokens vistos, la composición exacta del dataset, la duración del entrenamiento ni si hubo fases de RLHF o DPO. Tampoco se detalla el hiperparámetro de temperatura de destilación ni la función de pérdida combinada.

## Capacidades

- Generación de texto autoregresiva en inglés con el tokenizador BPE original de GPT-2.
- Modelado de lenguaje y cálculo de perplejidad sobre corpus en inglés.
- Razonamiento básico y respuesta a prompts cortos, limitado por el tamaño (151,98M) y por el hecho de no haber recibido ajuste por instrucciones.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües limitadas al inglés (etiqueta `language: en`).
- No se documentan capacidades especiales como modo thinking, visión o audio.
- Extrapolación posicional teórica gracias a RoPE con theta 1.000.000, no validada explícitamente en la model card.

## Casos de uso

- Investigación sobre modernización de arquitecturas: el modelo sirve como banco de pruebas para medir el efecto aislado de RoPE, RMSNorm y GLU sobre un GPT-2 Small sin reentrenar desde cero, comparando curvas de pérdida frente al GPT-2 original.
- Destilación y compresión de modelos: útil para estudiar técnicas de destilación online por logits desde un profesor de 355M a un alumno de 152M sobre FineWeb-Edu, y para reproducir el pipeline con otros profesores.
- Experimentos académicos de perplejidad: evaluación controlada en subconjuntos held-out de FineWeb-Edu con métricas reproducibles (eval loss 3,3088, perplejidad 27,35).
- Prototipado educativo de LLMs: el código de ejemplo carga el modelo con `snapshot_download` y una clase `ModernGPT2` propia, adecuado para docencia sobre arquitecturas transformer y modificaciones internas.
- Generación de texto de bajo coste en CPU o GPU consumer: con 151,98M de parámetros y pesos en fp16/fp32, cabe en cualquier GPU moderna y permite demos locales de generación de texto en inglés.
- Base para fine-tuning ligero en tareas de dominio inglés: al mantener el tokenizador y la licencia MIT de GPT-2, puede adaptarse con LoRA o fine-tuning completo a tareas específicas de clasificación o generación en inglés.
- Benchmarking de atención eficiente: al usar SDPA nativa de PyTorch, sirve para comparar el rendimiento de FlashAttention frente a atención estándar en modelos pequeños.

## Benchmarks y rendimiento

Datos publicados por el autor en un subconjunto held-out de FineWeb-Edu:

| Modelo | Eval loss | Perplejidad |
|---|---|---|
| GPT-2 Small (original) | 3,2451 | 25,66 |
| GPT-2 Medium (profesor) | 2,9640 | 19,38 |
| ModernGPT2 (destilado) | 3,3088 | 27,35 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3 GB en fp16 (151,98M parámetros × 2 bytes) más overhead de activaciones y caché KV; en fp32 alrededor de 0,6 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; funciona en RTX 3060, RTX 4090, A100, H100 sin problema.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: el código de ejemplo usa PyTorch y `transformers` con una clase `ModernGPT2` propia cargada desde el repositorio; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que la arquitectura modificada requiere el código de modelado personalizado.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Eval loss (FineWeb-Edu) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpt2-small-modern-distilled | 151,98M | 1.024 (RoPE extrapolable) | 3,3088 | MIT | Hugging Face |
| GPT-2 Small (original) | 124M | 1.024 | 3,2451 | MIT | Hugging Face |
| GPT-2 Medium | 355M | 1.024 | 2,9640 | MIT | Hugging Face |

El modelo destilado queda entre GPT-2 Small y GPT-2 Medium en pérdida, más cerca del Small original que del profesor. No se dispone de comparativas con otros modelos modernizados o destilados de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- El eval loss (3,3088) es peor que el del GPT-2 Small original (3,2451) en el subconjunto evaluado, por lo que la modernización y destilación no han producido una mejora medible en perplejidad.
- Solo soporta inglés; no hay datos de rendimiento en otros idiomas.
- No ha recibido ajuste por instrucciones ni RLHF/DPO, por lo que no es adecuado como asistente conversacional sin fine-tuning adicional.
- Riesgo de alucinación alto por el tamaño reducido del modelo y por el entrenamiento únicamente como modelo de lenguaje.
- La extrapolación de contexto con RoPE theta 1.000.000 es teórica; no se ha validado en la model card más allá de la longitud original de 1.024 tokens.
- Requiere código de modelado personalizado (`modeling_modern_gpt2.py`) y no es compatible directamente con pipelines estándar de `transformers` sin ese archivo.
- Licencia MIT heredada de GPT-2: permite uso comercial, pero conviene revisar las condiciones originales de OpenAI para GPT-2.
- El modelo tiene muy poca tracción (8 descargas, 0 likes) y no hay validación externa de los resultados reportados.

## Enlaces

- Hugging Face: https://huggingface.co/BueormML/gpt2-small-modern-distilled
- Web del autor: https://bueorm.netlify.app
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
