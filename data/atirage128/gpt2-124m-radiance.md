# AtiRage128/gpt2-124m-radiance

## Resumen

`AtiRage128/gpt2-124m-radiance` es un contenedor de pesos en formato `.rad` (bf16) del modelo GPT-2 124M de OpenAI, convertido mediante la herramienta `rad-convert` para el motor de inferencia radiance. No se trata de un modelo nuevo ni de un fine-tuning: es un reempaquetado del checkpoint original `openai-community/gpt2` en fp32 safetensors a un contenedor de 149 pesos en bf16 (~313 MiB) con una receta de conversión asociada.

El modelo subyacente es un transformer decoder-only de 124 millones de parámetros con 12 capas, dimensión oculta 768, 12 cabezas de atención (head_dim 64), FFN de 3072 y vocabulario de 50 257 tokens mediante BPE a nivel de byte. Su contexto máximo es de 1024 tokens con embeddings posicionales aprendidos (sin RoPE).

Su relevancia es limitada y muy específica: sirve como banco de pruebas para el motor radiance, no como modelo de producción. El propio autor advierte de que el contenedor no funciona en una build estándar de radiance, sino que requiere un plugin de arquitectura `gpt2_bf16` que solo existe en un fork no publicado. Con 0 descargas y 0 likes, debe considerarse un artefacto experimental.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-2), 12 capas, 768 hidden, 12 cabezas (head_dim 64), FFN 3072, activación `gelu_new`, embeddings posicionales aprendidos (sin RoPE) |
| Parámetros totales | 124M |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantización | bf16 (contenedor `.rad`); el checkpoint base original está en fp32 safetensors |
| Idiomas soportados | No disponible (GPT-2 se entrenó principalmente en inglés; la model card no declara idiomas) |
| Licencia | MIT |
| Formato de pesos | `.rad` (contenedor radiance, 149 pesos, ~313 MiB) + `config.json` y `tokenizer.json` de referencia |

## Arquitectura y entrenamiento

La arquitectura es la de GPT-2 124M: transformer decoder-only con atención causal multi-cabeza estándar, normalización tipo pre-LN, embeddings posicionales aprendidos y tokenizador BPE a nivel de byte con vocabulario de 50 257 tokens. No incorpora mecanismos modernos como RoPE, GQA, SwiGLU ni atención lineal. La conversión a radiance castea 51 de los pesos a bf16 según la receta `gpt2-bf16.recipe` incluida en el repositorio.

No hay entrenamiento adicional ni fine-tuning: el modelo es el checkpoint original de OpenAI. La model card no documenta datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF/DPO, y no se han publicado detalles al respecto en la información disponible.

## Capacidades

- Generación de texto autoregresiva en inglés, heredada del GPT-2 original.
- Razonamiento básico y coherencia a corto plazo, limitada por los 1024 tokens de contexto.
- Generación de código y matemáticas muy limitada, propia de un modelo de 2019 de 124M de parámetros.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso estructurado.
- Capacidades multilingües no disponibles (entrenamiento predominantemente en inglés).
- Sin modo de razonamiento explícito, sin visión, sin audio y sin etiquetas think.
- Capacidad operativa real condicionada a la disponibilidad del plugin `gpt2_bf16` en el fork de radiance.

## Casos de uso

- Validación de integración del motor radiance: usar el contenedor `.rad` como fixture para comprobar que el plugin `gpt2_bf16` carga pesos, tokenizador y configuración correctamente en el backend host.
- Pruebas de regresión de conversión de pesos: comparar las salidas del contenedor bf16 frente al checkpoint fp32 original para detectar divergencias introducidas por el casteo de los 51 pesos.
- Benchmarking de motores de inferencia: medir latencia y throughput de radiance con un modelo pequeño y bien conocido como referencia frente a llama.cpp, Ollama o vLLM.
- Prototipado de pipelines de generación de texto en entornos con recursos muy limitados (CPU o GPU de gama baja), siempre que se disponga del fork con el plugin.
- Educación y experimentación sobre formatos de contenedor de pesos y recetas de conversión, dado que el repositorio incluye la receta `gpt2-bf16.recipe` y el `config.json` original.
- Generación de texto de relleno o completado corto en demos internas donde la calidad no es crítica y se prioriza el tamaño reducido (~313 MiB).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~313 MiB de pesos en bf16, más overhead de activaciones y KV cache; en la práctica cabe en menos de 1 GB de memoria.
- GPU recomendadas: cualquier GPU con soporte bf16 (Ampere o superior, p. ej. RTX 3090, RTX 4090, A100, H100); también es viable en CPU.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna e incluso en GPUs de gama baja con bf16 o fp16.
- Opciones de despliegue: exclusivamente el servidor de radiance apuntando `model:` a `gpt2-124m.rad`, y solo con el fork `AtiRage128/radiance` (rama `gpt2`) que incluye el plugin `gpt2_bf16`. No es compatible con vLLM, llama.cpp, Ollama ni TGI en su formato `.rad`.
- Backend: en el fork, GPT-2 corre en el backend host porque la forma `attn_paged` h64/gqa1 no tiene fila de dispositivo en libr4d; el soporte en tarjeta gráfica está pendiente.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `AtiRage128/gpt2-124m-radiance` | 124M | 1024 | `.rad` (bf16) | MIT | Repo HF, requiere fork de radiance |
| `openai-community/gpt2` | 124M | 1024 | safetensors (fp32) | MIT | Estándar, compatible con transformers, vLLM, llama.cpp |
| GPT-2 355M (`openai-community/gpt2-medium`) | 355M | 1024 | safetensors | MIT | Estándar |
| Modelos pequeños actuales (p. ej. Qwen2.5-0.5B) | ~500M | 32 768 | safetensors/GGUF | Apache 2.0 | Estándar, con tool calling y multilingüe |

El contenedor radiance no aporta ventajas de rendimiento ni de capacidad frente al GPT-2 original; su única diferencia es el formato y el casteo a bf16. Frente a modelos pequeños actuales, GPT-2 124M queda muy por detrás en contexto, multilingüismo y capacidades.

## Limitaciones y advertencias

- El contenedor no funciona en una build estándar de radiance: requiere el plugin `gpt2_bf16` del fork `AtiRage128/radiance` (rama `gpt2`), que no está publicado.
- El soporte en GPU está pendiente (falta la fila de dispositivo para `attn_paged` h64/gqa1 en libr4d); actualmente solo corre en el backend host.
- Contexto máximo de 1024 tokens, insuficiente para la mayoría de aplicaciones modernas.
- Modelo entrenado principalmente en inglés; rendimiento multilingüe muy limitado.
- Riesgo alto de alucinación y de incoherencia en generaciones largas, propio de un modelo de 124M de 2019.
- Sin soporte de tool calling, agentes ni razonamiento estructurado.
- Licencia MIT heredada del GPT-2 original: permite uso comercial, pero el modelo base tiene sesgos conocidos de su dataset de entrenamiento (WebText), no documentados en esta ficha.
- Repositorio con 0 descargas y 0 likes; sin pipeline declarado ni idiomas declarados. No apto para producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AtiRage128/gpt2-124m-radiance
- Modelo base: https://huggingface.co/openai-community/gpt2
- Motor radiance: https://codeberg.org/StillDeadcode/radiance
- Fork con el plugin `gpt2_bf16`: https://codeberg.org/AtiRage128/radiance (rama `gpt2`)
