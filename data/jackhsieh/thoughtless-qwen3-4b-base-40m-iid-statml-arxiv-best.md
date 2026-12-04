# JackHsieh/Thoughtless.Qwen3-4B-Base.40M-iid.statML-arxiv.best

## Resumen

Thoughtless.Qwen3-4B-Base.40M-iid.statML-arxiv.best es un modelo de lenguaje derivado de Qwen/Qwen3-4B-Base mediante un proceso de continued pretraining (CPT) con predicción simple del siguiente token, sin fases de razonamiento explícito ni datos de instrucciones. Lo desarrolla el usuario JackHsieh dentro de un proyecto denominado "prestar" y se publica bajo licencia Apache 2.0 en Hugging Face. El modelo conserva la arquitectura transformer de Qwen3-4B-Base con 4.022.468.096 parámetros totales y se distribuye en formato safetensors con pesos en fp32.

El interés del modelo es experimental: forma parte de un barrido de hiperparámetros (learning rate x replay) sobre un corpus específico de estadística y machine learning extraído de arXiv, y la celda publicada es la que obtuvo mejor pérdida de validación final (1,24312 nats/token sobre un split de test de 20 millones de tokens). No es un modelo de propósito general ni un modelo afinado para instrucciones: es una pieza de investigación sobre cómo el continued pretraining con datos i.i.d. y una pequeña fracción de replay afecta a la pérdida de validación en un dominio concreto.

Por su naturaleza "thoughtless" (sin etiquetas think ni datos de cadena de pensamiento), el modelo no incorpora modos de razonamiento explícito. Su relevancia actual es acotada: sirve como referencia reproducible de un experimento de CPT con hiperparámetros documentados, pesos en fp32 y un run de wandb público, más que como modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-4B-Base) |
| Parámetros totales | 4.022.468.096 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el entrenamiento usó documentos de 4096 tokens; la ventana nativa de Qwen3-4B-Base no se especifica en la información proporcionada) |
| Tipos de cuantización | No disponible (pesos publicados en fp32; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (copia maestra fp32 exportada sin casting) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Base, un transformer decoder-only de 4.022 millones de parámetros, y se somete a continued pretraining con predicción simple del siguiente token, sin datos de pensamiento ni etiquetas de razonamiento. El corpus principal es la ventana i.i.d. de 40 millones de tokens de `JackHsieh/statML-arxiv-iid-160M-20M` (concretamente `train[:9728]`, documentos de 4096 tokens), complementado con un 0,1 de replay procedente de `JackHsieh/dclm-replay.seq-4096.tokens-32B`. El orden principal se baraja de nuevo en cada época.

La optimización usa AdamW con learning rate 3e-06 (betas 0,9/0,95, eps 1e-08, weight decay 0,01), schedule coseno con 5% de warmup hasta 0, grad clip 1.0, batch de 32 documentos, 2 épocas (676 pasos) y semilla 0. El entrenamiento se ejecutó con FSDP2 full-shard, pesos maestros en fp32, cómputo en bf16, flash-attention-2 y 4 GPUs H100. La pérdida de validación final sobre el split de test de 20 millones de tokens fue de 1,24312 nats/token (la celda del barrido marcó 1,24316). No se documentan fases de RLHF, DPO ni SFT.

## Capacidades

- Generación de texto autoregresiva estándar, heredada de la base Qwen3-4B-Base.
- Modelado de lenguaje en dominio estadística y machine learning (arXiv), que es el corpus de entrenamiento.
- No incorpora modo de razonamiento explícito ni etiquetas think: el entrenamiento es "thoughtless" por diseño.
- Soporte de tool calling / function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas.
- Capacidades de visión o audio: no disponibles (modelo solo texto).
- No es un modelo de instrucciones: no se ha afinado para seguir instrucciones ni para diálogo.

## Casos de uso

- Investigación sobre continued pretraining: reproducir el experimento de CPT con los hiperparámetros documentados y comparar la pérdida de validación (1,24312 nats/token) con otras celdas del barrido.
- Estudio de mezcla de datos y replay: analizar el efecto de un 0,1 de replay de DCLM sobre un corpus i.i.d. de arXiv, usando este checkpoint como referencia "best".
- Modelado de lenguaje en dominio científico: evaluar perplejidad sobre textos de estadística y machine learning de arXiv, donde el modelo ha sido expuesto de forma específica.
- Punto de partida para futuros CPT o SFT: al ser un checkpoint intermedio con pesos fp32, puede servir como inicialización para experimentos posteriores de afinado en dominio.
- Análisis de olvido catastrófico: comparar el rendimiento del modelo frente a Qwen3-4B-Base en tareas generales para medir cuánto se ha desplazado la distribución tras el CPT.
- Reproducibilidad de pipelines FSDP2: el run de wandb y la configuración de 4x H100 con FSDP2 full-shard sirven como plantilla para entrenamientos similares a pequeña escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento documentado es la pérdida de validación final sobre el split de test de 20 millones de tokens: 1,24312 nats/token.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 16 GB solo para pesos, más memoria para activaciones y KV cache; en la práctica se recomienda al menos 24 GB.
- En bf16 (si se convierte): unos 8 GB para pesos, más overhead; cabe en GPUs consumer de 16-24 GB (RTX 4090, RTX 4080, A6000).
- En cuantización de 8 bits: alrededor de 4-5 GB; en 4 bits, unos 2,5-3 GB, aunque no se publican cuantizaciones oficiales.
- GPUs recomendadas para entrenamiento (según la model card): 4x H100 con FSDP2 full-shard.
- Opciones de despliegue: al ser un checkpoint de CPT sin pipeline declarado, es apto para vLLM, TGI, llama.cpp u Ollama solo tras conversión a los formatos correspondientes (GGUF para llama.cpp/Ollama); no se documentan recetas oficiales.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Thoughtless.Qwen3-4B-Base.40M-iid.statML-arxiv.best | 4.022 M | No disponible | Apache 2.0 | CPT en dominio statML/arXiv, sin razonamiento |
| Qwen/Qwen3-4B-Base | 4.022 M | No disponible en la información proporcionada | Apache 2.0 | Base generalista de Qwen3 |
| Otras celdas del barrido prestar (no publicadas en detalle) | 4.022 M | No disponible | Apache 2.0 | Variantes de learning rate y replay |

La comparación con alternativas de la misma categoría (modelos CPT de 4B en dominio científico) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de instrucciones: no se ha afinado con SFT, RLHF ni DPO, por lo que no sigue instrucciones de forma fiable.
- Entrenado sobre un corpus muy específico (estadística y machine learning de arXiv) con solo 40 millones de tokens; el riesgo de olvido catastrófico de capacidades generales es alto y no se ha medido.
- Riesgo de alucinación elevado en dominios fuera de la distribución de entrenamiento.
- Idiomas soportados no documentados; el corpus es presumiblemente en inglés, lo que puede degradar el rendimiento en castellano.
- Longitud de contexto nativa no especificada; el entrenamiento usó documentos de 4096 tokens, por lo que el rendimiento más allá de esa longitud no está validado.
- Pesos en fp32: el repositorio ocupa 16,1 GB, lo que encarece el almacenamiento y la inferencia frente a versiones en bf16.
- Aunque la licencia es Apache 2.0, se heredan las condiciones de Qwen3-4B-Base; conviene revisar la licencia del modelo base para uso comercial.
- El modelo tiene 0 likes y 718 descargas, sin validación externa de la comunidad; no hay benchmarks publicados que respalden su calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JackHsieh/Thoughtless.Qwen3-4B-Base.40M-iid.statML-arxiv.best
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Dataset principal: https://huggingface.co/datasets/JackHsieh/statML-arxiv-iid-160M-20M
- Dataset de replay: https://huggingface.co/datasets/JackHsieh/dclm-replay.seq-4096.tokens-32B
- Run de wandb: https://wandb.ai/latent-thoughts/prestar/runs/qmnvlea6
