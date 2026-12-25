# ml-intern-internal/pretrain-gpt-350m-fineweb-edu

## Resumen

`pretrain-gpt-350m-fineweb-edu` es un repositorio de Hugging Face publicado por `ml-intern-internal` que contiene el pipeline completo para preentrenar un GPT decoder de aproximadamente 350,4 millones de parámetros sobre 20.000 millones de tokens del corpus FineWeb-Edu. El repositorio no incluye pesos entrenados: su estado declarado es "pipeline only", es decir, scripts listos para lanzar el entrenamiento en un nodo con GPU, junto con la arquitectura definida en código y la receta de entrenamiento documentada.

El modelo propuesto sigue las elecciones arquitectónicas validadas a esta escala por SmolLM2-360M y los ablations de FineWeb-Edu: RMSNorm, SwiGLU, RoPE, atención con GQA (16 cabezas de consulta y 4 de clave/valor) y embeddings atados sobre un vocabulario GPT-2 de 50.257 tokens, con una longitud de contexto de 2.048 tokens.

Su relevancia es metodológica más que de producto: sirve como referencia reproducible de una receta de preentrenamiento a escala pequeña (4,2×10¹⁹ FLOPs, aproximadamente 19.073 pasos con un batch global de ~1,05 millones de tokens), con estimaciones explícitas de coste de cómputo y advertencias sobre el régimen de entrenamiento (20.000 millones de tokens es unas 3 veces el óptimo Chinchilla para 350 millones de parámetros, pero muy lejos del régimen sobrentrenado de los modelos pequeños modernos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT decoder tipo transformer con RMSNorm, SwiGLU, RoPE (θ=10k) y GQA |
| Parametros totales | ~350,4 millones |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (no hay pesos entrenados publicados) |
| Idiomas soportados | no disponible (entrenamiento previsto sobre FineWeb-Edu, corpus mayoritariamente en inglés) |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio contiene scripts; no hay safetensors ni GGUF publicados) |

Detalles arquitectónicos adicionales declarados en la model card: `d_model` 1024, 24 capas, 16 cabezas de consulta y 4 de clave/valor con `head_dim` 64, FFN SwiGLU de dimensión 3200, `RMSNorm` con epsilon 1e-5, embeddings atados sobre vocabulario GPT-2 de 50.257 tokens y dropout 0.

## Arquitectura y entrenamiento

El modelo es un transformer decoder denso de ~350,4 millones de parámetros. La configuración sigue las decisiones validadas a esta escala por SmolLM2-360M y los ablations de FineWeb-Edu: normalización RMSNorm, activación SwiGLU en la FFN, codificación posicional rotatoria RoPE con θ=10k, atención con query grouping (GQA) para reducir el coste de la caché KV y embeddings atados entre entrada y salida. El vocabulario es el BPE de GPT-2 (50.257 tokens), el mismo que usa la columna `token_count` del dataset FineWeb-Edu.

La receta de entrenamiento prevista se basa en SmolLM2 (arXiv 2502.02737) y FineWeb-Edu (arXiv 2406.17557): optimizador AdamW con betas (0,9, 0,95), epsilon 1e-8 y weight decay 0,1 solo sobre pesos 2-D; learning rate pico de 3e-3 con warmup del 1 % de los pasos, fase constante y decaimiento lineal hasta el 10 % del pico en el 20 % final (schedule WSD, arXiv 2405.18392); batch global de ~1,05 millones de tokens por paso, lo que da unos 19.073 pasos para 20.000 millones de tokens; gradient clipping de 1,0; autocast en bf16 con pesos maestros en fp32; sin z-loss. El script de entrenamiento usa DDP en un solo nodo, `torch.compile`, AdamW fusionado, acumulación de gradientes y atención SDPA (sin compilar flash-attn). El dataset se prepara transmitiendo `sample-100BT` de FineWeb-Edu, tokenizando con BPE de GPT-2, uniendo documentos con EOS y empaquetando shards en uint16 con un split de validación.

## Capacidades

- El repositorio no publica un modelo entrenado, por lo que no hay capacidades observadas ni evaluadas.
- La arquitectura está diseñada para generación de texto autoregresiva con contexto de 2.048 tokens.
- No se documenta soporte de tool calling, function calling ni uso como agente.
- No se documenta modo de razonamiento, visión, audio ni capacidades multimodales.
- No se documenta multilingüismo explícito; el corpus previsto (FineWeb-Edu) es principalmente en inglés.
- El código de entrenamiento incluye evaluación periódica, checkpoints reanudables y subida del modelo final al Hub.

## Casos de uso

- Reproducción de recetas de preentrenamiento a escala pequeña: el repositorio permite lanzar un entrenamiento completo de 350 millones de parámetros y 20.000 millones de tokens con `torchrun`, útil para validar infraestructura de entrenamiento distribuido antes de escalar.
- Estudio del schedule WSD y de hiperparámetros a escala 350M: los scripts permiten comparar configuraciones de learning rate y decaimiento con un coste de cómputo acotado (unas 3,5 a 4,5 horas en un nodo de 8×H100 según la tabla del autor).
- Benchmark de calidad de datos: al usar FineWeb-Edu como corpus, el pipeline sirve para medir el efecto de la calidad del dataset en un modelo de 350M con un presupuesto fijo de tokens.
- Base para experimentos de optimizadores alternativos: la model card cita Muon (arXiv 2502.16982) como mejora opcional con ~2× de eficiencia de cómputo, lo que convierte este pipeline en un punto de partida para comparativas de optimizador.
- Generación de texto de dominio general tras el entrenamiento: el script `generate.py` permite muestrear del checkpoint resultante una vez subido al Hub.
- Docencia y formación en entrenamiento de LLM: el repositorio separa claramente preparación de datos, bucle de entrenamiento y generación, con una comprobación inicial de pérdida de validación no entrenada (~10,8 = ln 50257) para detectar errores antes de gastar cómputo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no existe un ancla pública para exactamente 350M de parámetros con 20.000 millones de tokens, y cita como referencia las evaluaciones publicadas de SmolLM2-360M (HellaSwag 54,5; ARC 53,0) que corresponden a 4 billones de tokens, no a 20.000 millones. El autor advierte que a 20.000 millones de tokens se espera un modelo claramente funcional pero subentrenado.

## Requisitos de hardware

- Inferencia: no disponible, porque no hay pesos publicados que permitan estimar VRAM. Como referencia arquitectónica, un modelo denso de 350M en bf16 ocupa del orden de 0,7 GB de pesos, más la caché KV; no obstante, esta cifra no está confirmada en la información proporcionada.
- Entrenamiento según la tabla de coste del autor: una A100-80GB requiere ~90-120 horas para 20.000 millones de tokens; un nodo de 8×H100 requiere ~3,5-4,5 horas; coste alquilado aproximado de 150-300+ USD.
- Alternativa Chinchilla-escalada (7.000 millones de tokens): ~30 horas en una A100-80GB, ~1,2 horas en 8×H100, coste aproximado de 50-100 USD.
- Piloto del pipeline (0,5B tokens): ~2 horas en una A100-80GB, minutos en 8×H100, coste aproximado de 3-5 USD.
- Preparación de datos: descarga de ~60 GB de parquet y tokenización de 20.000 millones de tokens; se ejecuta una vez y los shards se reutilizan.
- Throughput estimado en entrenamiento: ~50-65k tokens/s en una A100 a este tamaño de modelo.
- Opciones de despliegue: no disponibles para inferencia (no hay pesos); para entrenamiento, el repositorio usa PyTorch con DDP y `torchrun`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tokens de entrenamiento | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|---|
| pretrain-gpt-350m-fineweb-edu | ~350,4M | 2.048 | 20B (previstos) | no disponible | no (solo pipeline) |
| SmolLM2-360M | ~360M | no disponible en la información | 4T | no disponible en la información | sí (referencia citada) |
| FineWeb-Edu 1.7B (ablations) | ~1,7B | no disponible en la información | no disponible en la información | no disponible en la información | no disponible en la información |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de licencia ni de contexto para SmolLM2-360M o los ablations de FineWeb-Edu en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos entrenados: es un pipeline listo para lanzar, no un modelo utilizable directamente.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- Idiomas no disponibles: el corpus previsto es FineWeb-Edu, mayoritariamente en inglés, por lo que el comportamiento multilingüe no está caracterizado.
- Régimen de entrenamiento subentrenado: 20.000 millones de tokens es ~3× el óptimo Chinchilla para 350M, pero muy inferior a los 4T tokens de SmolLM2-360M; el autor advierte de que el modelo resultante será funcional pero limitado.
- Riesgo de alucinación y sesgos: no evaluados ni documentados en la información disponible.
- El dataset FineWeb-Edu se distribuye con licencia ODC-BY según la model card; cualquier uso derivado debe respetar esa atribución.
- La comprobación de pérdida inicial (~10,8 = ln 50257) es una salvaguarda del script; si no se cumple, el autor recomienda detener el entrenamiento antes de consumir cómputo.
- No se documentan evaluaciones de seguridad, filtrado de contenido ni alineación (RLHF/DPO) en la receta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ml-intern-internal/pretrain-gpt-350m-fineweb-edu
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Paper FineWeb-Edu: https://arxiv.org/abs/2406.17557
- Paper SmolLM2: https://arxiv.org/abs/2502.02737
- Paper WSD schedule: https://arxiv.org/abs/2405.18392
- Paper Muon: https://arxiv.org/abs/2502.16982
