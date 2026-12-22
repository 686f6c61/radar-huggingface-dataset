# legeriergeek/trime-3.00

## Resumen

trime-3.00 es un modelo de lenguaje de 99,6 millones de parametros (78,7M sin contar los embeddings) entrenado desde cero por un agente de codificacion autonomo (Nexus Auto sobre OpenCode) bajo la direccion de legeriergeek. Su proposito explicito no es competir en capacidad, sino documentar el suelo de coste de un preentrenamiento completo y reproducible: 3,2 mil millones de tokens procesados en una unica RTX 3080 de 20 GB alquilada a 0,127 USD/hora durante unas 19 horas, con una factura total de 3,00 USD (aproximadamente 1 USD por cada mil millones de tokens).

Arquitectura transformer estilo LLaMA con mejoras propias de la linea modded-nanogpt: pre-RMSNorm, RoPE, QK-RMSNorm, MLP ReLU al cuadrado, embeddings de entrada y salida atados, soft-capping de logits con tanh a 30 y 16 capas de 640 dimensiones con 10 cabezas de 64 dimensiones. El vocabulario BPE es de 32.768 tokens y la longitud maxima de secuencia es de 2.048 tokens. El modelo esta marcado en la model card como reemplazado por trime-3.00-v2.

Su relevancia es metodologica: todos los componentes son practicas publicadas (SmolLM2, modded-nanogpt, Gemma 2, Muon/AdamW, WSD) y la aportacion es la medicion del coste y la ingenieria de bajo presupuesto (flujo de datos reanudable byte-determinista, perdida troceada de la cabeza atada que bajo el pico de memoria de 17 GB a 9,7 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo LLaMA (pre-RMSNorm, RoPE, QK-RMSNorm, MLP ReLU², sin biases) |
| Parametros totales | 99.637.888 (78,7M sin embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 2.048 tokens (entrenado con curriculum: 90% de pasos a 1.024 y 10% final a 2.048) |
| Tipos de cuantizacion | No disponible (el repo solo publica safetensors; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (etiqueta `english` en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, `custom_code`) |

Otros datos de configuracion: 16 capas, dimension 640, 10 cabezas de 64 dimensiones, vocabulario BPE de 32.768, embeddings atados, soft-capping de logits con tanh a 30.

## Arquitectura y entrenamiento

Backbone denso de 16 capas x 640 dimensiones con atencion multi-cabeza (10 cabezas de 64), pre-RMSNorm, RoPE y ausencia de biases. Sobre esa base aplica QK-RMSNorm (normalizacion RMS por cabeza de queries y keys antes de RoPE, como en ViT-22B, Chameleon y los records de modded-nanogpt), MLP con activacion ReLU al cuadrado de dimension 4x y dos matmuls, inicializacion a cero de las proyecciones residuales de salida, soft-capping de logits con tanh a 30 para estabilidad en fp16 y embeddings de entrada/salida atados para invertir el presupuesto de parametros en profundidad en lugar de en la cabeza de 21M.

El entrenamiento uso 3,2 mil millones de tokens (unas 32 veces los parametros, aproximadamente 1,6x Chinchilla) con la mezcla de datos de SmolLM2 (arXiv:2502.02737): FineWeb-Edu sample-10BT al 72%, Cosmopedia-v2 al 15%, OpenWebMath al 8% y code-search-net (Python) al 5%. Optimizacion con Muon (momentum 0,95, Nesterov, 5 iteraciones Newton-Schulz, lr 0,03) en las matrices ocultas y AdamW (beta 0,9/0,95, lr 1,5e-3) en embeddings y normas; schedule WSD con 250 pasos de warmup, fase estable larga y decaimiento lineal a 0,1x en el ultimo 10% de pasos. Batch de 262.144 tokens por paso (128 ventanas), bf16, `torch.compile`, sin gradient checkpointing, pico de 9,7 GB, 12.207 pasos de optimizador y 42,9k tokens/s. No se documenta RLHF, DPO ni ajuste por instrucciones.

## Capacidades

- Generacion de texto en ingles a nivel basico: la propia model card indica que "habla ingles, sabe cual es la capital de Francia y tiene opiniones sobre la luna (opiniones incorrectas, pero gramaticales)".
- Razonamiento y conocimiento factual muy limitados por el presupuesto de 3,2B tokens.
- Codigo y matematicas: solo exposicion superficial via el 5% de code-search-net y el 8% de OpenWebMath en el dataset; no hay evaluacion publicada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Reproduccion de experimentos de coste de preentrenamiento: el modelo sirve como referencia para validar pipelines de entrenamiento desde cero en una sola GPU consumer, gracias a que la receta (Muon/AdamW, WSD, curriculum de secuencia) esta documentada paso a paso.
- Docencia y formacion en LLM: permite mostrar de extremo a extremo como se entrena un transformer real (datos, optimizador, schedule, memoria) con un coste de 3 USD y trazabilidad completa de la factura.
- Experimentos de ingenieria de memoria: el truco de perdida troceada de la cabeza atada que reduce el pico de 17 GB a 9,7 GB se puede reutilizar en otros modelos con embeddings atados.
- Generacion de texto de relleno o prototipado de interfaces: suficiente para probar pipelines de `transformers` con `trust_remote_code` y validar integraciones de inferencia sin gastar en modelos grandes.
- Investigacion sobre flujos de datos deterministas: el stream reanudable byte-determinista verificado entre dos maquinas es util como base para experimentos reproducibles de mezcla de datos.
- Base para ablaciones de arquitectura a pequeña escala: al tener todos los componentes etiquetados con su origen (QK-RMSNorm, ReLU², softcap, embeddings atados), es facil activar o desactivar cada uno y medir su efecto con presupuesto minimo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento documentados son de entrenamiento: 42,9k tokens/s en una RTX 3080 de 20 GB, pico de 9,7 GB de memoria, 12.207 pasos de optimizador sin divergencias ni OOM, y un coste total de 3,00 USD para 3,2B tokens.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,2 GB en fp16 (99,6M parametros x 2 bytes) mas overhead de contexto; en fp32 unos 0,4 GB. Cabe con holgura en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; la propia RTX 3080 de 20 GB usada para entrenar es mas que suficiente. Tambien funciona en CPU.
- Cabe en consumer GPU: si, en practicamente todas (GTX 1060, RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (el repo usa `custom_code`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y no hay pesos GGUF publicados.
- Latencia y throughput estimados: no disponible para inferencia; en entrenamiento se midieron 42,9k tokens/s en RTX 3080 20 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tokens de entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| trime-3.00 | 99,6M (78,7M sin embeddings) | 2.048 | 3,2B | Apache 2.0 | Hugging Face (reemplazado por trime-3.00-v2) |
| SmolLM2-135M | 135M | 2.048 (ampliable) | 2T | Apache 2.0 | Hugging Face |
| GPT-2 small | 124M | 1.024 | ~40B (estimado, no confirmado en la informacion) | MIT | Hugging Face |

La comparacion relevante es de coste y escala de entrenamiento: SmolLM2-135M uso 2T tokens sobre 64 H100, mientras que trime-3.00 uso el 0,16% de ese computo (3,2B tokens en una RTX 3080). En capacidad esperada, trime-3.00 queda muy por debajo de SmolLM2-135M por la diferencia de tres ordenes de magnitud en tokens de entrenamiento. No hay benchmarks publicados para trime-3.00 que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Modelo marcado como reemplazado por trime-3.00-v2 en la propia model card; no se recomienda su uso en nuevos proyectos.
- Entrenado con solo 3,2B tokens, muy por debajo de lo necesario para un modelo util en produccion; el conocimiento factual es minimo y las alucinaciones son previsibles (la model card admite opiniones incorrectas sobre la luna).
- Solo ingles; sin soporte multilingue.
- Contexto maximo de 2.048 tokens, insuficiente para tareas de contexto largo.
- Sin ajuste por instrucciones (no se documenta RLHF, DPO ni SFT), por lo que no es un modelo de chat.
- Sin soporte documentado de tool calling ni de agentes.
- Requiere `trust_remote_code=True` en `transformers` por el codigo personalizado del repo, lo que implica ejecutar codigo del autor.
- Aunque la licencia es Apache 2.0 (permite uso comercial), la calidad del modelo hace inviable su uso en produccion.
- No hay benchmarks publicados que permitan verificar afirmaciones de calidad.
- El modelo fue entrenado por un agente autonomo; la model card distribuye la responsabilidad de los ejemplos generados de forma proporcional entre agente y productor.

## Enlaces

- Hugging Face: https://huggingface.co/legeriergeek/trime-3.00
- Version sucesora: https://huggingface.co/legeriergeek/trime-3.00-v2
- Perfil del autor: https://huggingface.co/legeriergeek
- Paper de la receta de datos (SmolLM2): https://arxiv.org/abs/2502.02737
- Nexus Auto (Fireworks): https://fireworks.ai
- OpenCode: https://opencode.ai
