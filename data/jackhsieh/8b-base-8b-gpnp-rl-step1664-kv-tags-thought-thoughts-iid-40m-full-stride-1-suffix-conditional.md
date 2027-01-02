# JackHsieh/8B-base.8B-gpnp-rl-step1664-kv-tags-thought-thoughts.iid-40M-full.stride-1.suffix-conditional

## Resumen
Este checkpoint es el predictor final del ajuste experimental TRIP (Thoughtful Prediction for Data-Efficient Pretraining) sobre Qwen3-8B-Base, publicado por el usuario JackHsieh. Se trata de un modelo de 8.190.735.360 parámetros derivado de Qwen/Qwen3-8B-Base mediante entrenamiento continuo (CPT) sobre 40 millones de tokens de documentos de estadística y aprendizaje automático del dataset statML-arxiv, con una "reflexión" (thought) insertada en puntos de una ventana de 8 tokens mediante las etiquetas especiales `note` y `/note`, más un 25 % de datos de replay de dclm-replay.32B-tokens.

El modelo pertenece a la sección 5.2 del paper TRIP (arXiv:2612.05253) y su objetivo es un ritmo de entrenamiento mucho más eficiente en datos para el mismo presupuesto de tokens. En la validación NLL del split de test del dataset, alcanza 1.1907 nats/token frente a 1.1943 del modelo CPT estándar sin thoughts y 1.1925 de un modelo CPT sin thoughts entrenado con el doble de datos.

Su relevancia es principalmente experimental: es un checkpoint de investigación para analizar si la predicción condicionada por thoughts mejora la representación y los benchmarks de un LLM, no un modelo pensado para producción generalista.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de Qwen3-8B-Base (familia Qwen3, decoder-only) |
| Parámetros totales | 8.190.735.360 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (secuencia de entrenamiento); contexto nativo de Qwen3-8B-Base no disponible |
| Tipos de cuantización | no disponible (repo en safetensors en precisión de entrenamiento) |
| Idiomas soportados | inglés (etiqueta `en` en la model card; lenguajes soportados de Qwen3-8B-Base no disponibles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3-8B-Base y realiza un CPT de 2 épocas (812 pasos) sobre `train[:9728]` del dataset `JackHsieh/statML-arxiv.train-160M.test-20M`, con un 25 % de replay de `dclm-replay.32B-tokens`. La entrada tiene el formato `<|note|>\nKEY:{8 tokens previos al chunk}\nTHOUGHT:{thought}\n<|/note|>{documento hasta el chunk incluido}`, donde las thoughts provienen del dataset `JackHsieh/TRIP.round-1.thoughts.Qwen3-8B.40M.statML-arxiv`. Las etiquetas `<|note|>` y `<|/note|>` se añadieron como tokens especiales con IDs 151669 y 151670.

Hiperparámetros del CPT: AdamW (β = 0.9, 0.95; ε = 1e-8; weight decay 0.01), cosine schedule con 5 % de warmup, gradient clipping 1.0, batch de 32 documentos, longitud de secuencia 4.096, learning rate 3e-6 y seed 0. No se reporta uso de RLHF ni DPO. La finalidad técnica es reducir la NLL de validación por token mediante condicionamiento explícito en thoughts; el paper asocia este checkpoint a un entrenamiento con "stride 1" y "suffix-conditional" tal como aparece en el ID del repo.

## Capacidades
- Generación de texto en inglés y modelado de lenguaje autorregresivo sobre documentos técnicos (estadística y aprendizaje automático).
- Continuación de contexto condicionada por una anotación `note` con un campo `KEY` de 8 tokens y un campo `THOUGHT`, mediante los tokens especiales añadidos.
- Base para evaluación de metodologías de data-efficient pretraining y estudios de scaling en tokens de entrenamiento.
- Funcionalidades generales de Qwen3-8B-Base (razonamiento básico, código y matemáticas) heredadas del modelo base: no disponibles de forma verificada en esta ficha.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas a inglés según la etiqueta de la model card.
- Modo thinking nativo (etiquetas think de Qwen3): no disponible; las thoughts de este modelo son prefijos textuales en el contexto, no un modo de generación.

## Casos de uso
- Investigación en data-efficient pretraining: reproducir la comparación de NLL de validación (1.1907 frente a 1.1943 del CPT estándar y 1.1925 con 2x datos) para estudiar el efecto de las thoughts en la perplejidad.
- Evaluación de methodologies condicionales: cargar el modelo con `transformers` y construir prompts con el formato `<|note|>...<|/note|>...` para medir la ganancia del condicionamiento *suffix-conditional* en distintos dominios.
- Experimentos de destilación o generación de thoughts: usar el checkpoint como generador de anotaciones `THOUGHT` sobre nuevos chunks de 8 tokens para crear datasets de entrenamiento en dominios estadísticos.
- Modelado de lenguaje en dominios técnicos: fine-tuning posterior sobre corpora de estadística, ML o papers arXiv gracias a su base Qwen3-8B-Base y su licencia Apache 2.0.
- Ablación de datos de replay: reproducir el efecto del 25 % de replay con `dclm-replay.32B-tokens` comparando checkpoints de la misma serie.
- Reproducibilidad de artículos: servir el modelo con TGI o vLLM (tags `text-generation-inference` y `endpoints_compatible`) para validar los resultados del paper TRIP en entornos propios.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El único dato de rendimiento reportado es la NLL de validación.

| Modelo | Validation NLL (nats/token) |
|---|---|
| CPT estándar sin thoughts | 1.1943 |
| CPT sin thoughts con 2x datos | 1.1925 |
| Este modelo (TRIP, con thoughts) | 1.1907 |

## Requisitos de hardware
- VRAM estimada para inferencia en bf16/fp16: alrededor de 16,4 GB solo de pesos (8.190.735.360 × 2 bytes), más overhead de activaciones; con KV cache a 4.096 tokens el consumo adicional es modesto.
- GPU recomendadas: A100 40 GB, H100 80 GB o RTX 4090 24 GB para inferencia a bf16. VRAM estimada en el rango de 18-22 GB en bf16.
- Consumer GPU: cabe en una RTX 4090 24 GB a bf16; en GPUs de 8-12 GB será necesaria cuantización (no se publican pesos cuantizados en el repo, por lo que habría que generarlos).
- Opciones de despliegue: transformers, text-generation-inference (TGI), endpoints compatibles de Hugging Face, vLLM; llama.cpp y Ollama requieren conversión previa a GGUF, no disponible en el repo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este modelo (TRIP, Qwen3-8B-Base CPT) | 8.190.735.360 | 4.096 (entrenamiento) | Apache 2.0 | Hugging Face (safe tensors) |
| Qwen/Qwen3-8B-Base | 8B | no disponible en la información | Apache 2.0 | Hugging Face |
| standard-CPT.Qwen3-8B-Base.40M.statML-arxiv.best | 8B | no disponible | Apache 2.0 (mismo autor) | Hugging Face |
| standard-CPT con 2x datos (sin thoughts) | 8B | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks para comparar el rendimiento con otros modelos de 8B.

## Limitaciones y advertencias
- Es un checkpoint experimental de investigación, no ajustado para conversación ni instrucciones; el fine-tuning posterior y los prompts fuera del formato `note` degradarán el rendimiento esperado.
- El entrenamiento se limita a un subapartado de 9.728 documentos de estadística/ML y a inglés; sesgos de dominio y de idioma son probables.
- Riesgo de alucinación no evaluado y, en general, alto en un modelo base sin alineación.
- No dispone de herramientas de seguridad, filtros ni datos de RLHF/DPO documentados.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-8B-Base arrastra las condiciones de Qwen3 que deben verificarse.
- El repo ocupa 32,8 GB; conviene comprobar el formato y precisión de los archivos antes de descargar.
- Los tokens especiales 151669 y 151670 deben registrarse correctamente en el tokenizer para que el formato de entrada funcione.

## Enlaces
- Hugging Face: https://huggingface.co/JackHsieh/8B-base.8B-gpnp-rl-step1664-kv-tags-thought-thoughts.iid-40M-full.stride-1.suffix-conditional
- Paper TRIP: https://arxiv.org/abs/2612.05253
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Dataset de entrenamiento: https://huggingface.co/datasets/JackHsieh/statML-arxiv.train-160M.test-20M
- Dataset de thoughts: https://huggingface.co/datasets/JackHsieh/TRIP.round-1.thoughts.Qwen3-8B.40M.statML-arxiv
- Dataset de replay: https://huggingface.co/datasets/JackHsieh/dclm-replay.32B-tokens
- Contraparte CPT estándar: https://huggingface.co/JackHsieh/standard-CPT.Qwen3-8B-Base.40M.statML-arxiv.best
- W&B: https://wandb.ai/latent-thoughts/prestar/runs/ccni1oz6
