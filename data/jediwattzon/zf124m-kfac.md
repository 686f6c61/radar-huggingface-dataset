# jediwattzon/zf124m-kfac

## Resumen

zf124m-kfac es un modelo de lenguaje de tipo GPT-2 Small entrenado desde cero por el autor independiente jediwattzon (proyecto de investigación zeta-fisher). Su particularidad no es la arquitectura, sino el optimizador: todo el preentrenamiento y el ajuste supervisado (SFT) se han realizado con K-FAC temperado con geometría de Fisher espectral-zeta, sin utilizar Adam en ninguna fase. El modelo tiene 123,59 millones de parámetros y una arquitectura transformer decoder-only de 12 capas con d_model 768.

El preentrenamiento consumió 2,5 mil millones de tokens de FineWeb-Edu (muestra sample-10BT) en 19.100 pasos sobre un Cloud TPU v5e-4, con una pérdida de evaluación final de 3,0749 (perplejidad 21,65), aproximadamente la calidad de GPT-2 Small según el autor. El SFT se ejecutó sobre smoltalk/everyday-conversations y alpaca-cleaned en un portátil Apple M5 en unos 9 minutos, alcanzando una pérdida de validación de asistente de 1,8583, mejor que la línea base con AdamW (1,8796).

Es relevante como artefacto de investigación sobre optimización de segundo orden a escala de preentrenamiento: demuestra que un método K-FAC con amortiguamiento relativo y temperado espectral puede entrenar un LLM sin picos de pérdida (norma de gradiente estable en 0,4-0,5). No es un modelo para producción: es un experimento reproducible con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-2 Small class) |
| Parametros totales | 123,59 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en fp16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | NumPy `.npz` en fp16 (no safetensors ni GGUF) |

Especificaciones adicionales: 12 capas, d_model 768, 12 cabezas de atención (d_head 64), MLP GELU de 3072, pre-RMSNorm, RoPE (theta 10000), QK-Norm, sin sesgos, embeddings GPT-2 BPE de 50.304 tokens con pesos atados, cómputo en bf16.

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only estándar de la familia GPT-2 Small: 12 bloques con atención multi-cabeza de 12 cabezas, normalización RMS previa, rotación posicional RoPE con theta 10.000, QK-Norm y MLP con activación GELU de dimensión 3072. Los embeddings de tokens (vocabulario GPT-2 BPE de 50.304 entradas) están atados a la cabeza de salida y no hay términos de sesgo en ninguna capa.

El entrenamiento es el elemento diferencial. El preentrenamiento usó K-FAC con temperado espectral-zeta (`s=0,5`), amortiguamiento relativo escalado (`damping=0,05 × autovalor medio` por factor), covarianza de entrada compartida para q/k/v, injerto de Adam y decaimiento de pesos desacoplado solo en 2D. La eigendescomposición en fp32 se repartió entre los 4 chips del TPU v5e-4. El SFT usó una variante con precondicionamiento de momento (`P_g @ m_hat @ P_a`) ejecutada en MLX sobre Apple Silicon. El conjunto de datos de preentrenamiento fue FineWeb-Edu sample-10BT (2,5 B tokens); el de SFT, smoltalk/everyday-conversations más alpaca-cleaned. No se menciona RLHF ni DPO.

## Capacidades

- Generación de texto autoregresiva en inglés, con formato de chat multi-turno `User: ...\nAssistant: ...`.
- Conversación cotidiana tras el SFT sobre smoltalk/everyday-conversations.
- Conocimiento factual de ciencia, historia y geografía de nivel de manual (temas presentes en FineWeb-Edu).
- Continuación de prosa libre con el checkpoint base (sin SFT).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso con agentes ni modo thinking.
- No tiene capacidades de visión, audio ni multimodalidad.
- Capacidades multilingües: no disponibles (entrenado predominantemente en inglés según el corpus FineWeb-Edu).

## Casos de uso

- Investigación sobre optimizadores de segundo orden: reproducir el pipeline K-FAC espectral-zeta con el código de zeta-fisher para comparar curvas de pérdida frente a AdamW en un presupuesto de cómputo pequeño (TPU v5e-4, ~4,5 horas).
- Estudio de estabilidad de entrenamiento: analizar la ausencia de picos de pérdida (norma de gradiente plana en 0,4-0,5) como caso de control frente a entrenamientos con Adam.
- Prototipado de chat ligero en local: el checkpoint SFT corre en un Apple M5 vía MLX con caché KV a ~300 tok/s, útil para demos de conversación sin GPU dedicada.
- Docencia y divulgación: ejemplo ejecutable de un LLM de 124 M parámetros con pesos en `.npz` legibles y logs de entrenamiento completos (`pretrain_log.txt`, `pretrain_metrics.jsonl`).
- Generación de texto de dominio general en inglés para pruebas de pipelines de inferencia (formato de parada en `\nUser:` y `<|endoftext|>`).
- Baseline de comparación en experimentos de SFT: el checkpoint AdamW incluido (`zf124m_kfac_sft_adamw_fp16.npz`) sirve como referencia controlada para medir el efecto del precondicionamiento de momento.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Perdida de evaluacion final (preentrenamiento) | 3,0749 |
| Perplejidad (preentrenamiento) | 21,65 |
| Perdida de validacion de asistente (SFT K-FAC) | 1,8583 |
| Perdida de validacion de asistente (SFT AdamW) | 1,8796 |
| Throughput de inferencia (MLX, M5) | ~300 tok/s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp16 (123,59 M parámetros ≈ 0,25 GB de pesos más caché KV y activaciones).
- GPU recomendadas: cualquier GPU consumer reciente es suficiente; el autor valida Apple Silicon (M5) con MLX. Para entrenamiento, TPU v5e-4 o GPU con memoria suficiente para estados K-FAC.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2 GB de memoria (GTX 1650, RTX 3060, etc.), aunque no hay backend CUDA oficial documentado.
- Opciones de despliegue: el stack de referencia es MLX en Apple Silicon (`src/zgng/jax_fsz/infer_mlx.py`) y un cargador JAX genérico (`jax_fsz`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, y los pesos en `.npz` requerirían conversión.
- Latencia y throughput: ~300 tok/s en Apple M5 con caché KV; no hay datos para otras plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| zf124m-kfac | 123,59 M | no disponible | Apache 2.0 | `.npz` fp16 | Entrenado con K-FAC, sin Adam |
| GPT-2 Small | 124 M | 1.024 tokens | MIT | safetensors, GGUF | Referencia de calidad según el autor; ecosistema amplio |
| SmolLM-135M | 135 M | 2.048 tokens | Apache 2.0 | safetensors, GGUF | Alternativa pequeña con soporte en llama.cpp y transformers |

La comparación con GPT-2 Small se basa en la afirmación del autor de calidad "roughly GPT-2 Small"; no hay benchmarks propios publicados. SmolLM-135M se incluye como referencia de la misma categoría de tamaño, pero sus cifras de rendimiento no se han verificado en esta ficha.

## Limitaciones y advertencias

- Alucinación factual: el autor la reconoce explícitamente; el modelo tiene conocimiento de manual pero inventa hechos.
- Conocimiento de programación y desarrollo web muy limitado: FineWeb-Edu filtra ese contenido.
- Puede entrar en bucles sobre temas estrechos.
- No está ajustado para seguridad; es un artefacto de investigación, no un asistente de producción.
- Ventana de contexto no documentada; el formato de chat asume conversaciones cortas.
- Idiomas: sin datos; el corpus es mayoritariamente inglés.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluación de sesgos y seguridad desaconseja su despliegue en aplicaciones de cara al usuario.
- Los pesos en `.npz` no son compatibles directamente con los runners habituales (transformers, llama.cpp); requieren el stack del repositorio o una conversión manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jediwattzon/zf124m-kfac
- Repositorio del proyecto: https://github.com/JediWattson/zeta-fisher
- Dataset de preentrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset de SFT: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
- Dataset de SFT: https://huggingface.co/datasets/yahma/alpaca-cleaned
