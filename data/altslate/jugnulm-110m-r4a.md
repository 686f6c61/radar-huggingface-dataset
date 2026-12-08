# altslate/JugnuLM-110M-R4a

## Resumen

JugnuLM-110M-R4a es un modelo de lenguaje de tipo tiny (109,7 millones de parametros) desarrollado por altslate (AltSlate Labs) como parte de una escalera de ablaciones de fase 2 dentro del proyecto JugnuLM. Se trata del primer intento de destilacion de conocimiento de la familia: parte del modelo R2 (value residuals + optimizador Muon) y le anade destilacion offline de logits top-16 desde el profesor SmolLM2-1.7B, manteniendo fijos datos, optimizador y schedule. El objetivo es aislar el efecto de la destilacion sobre el razonamiento en la franja sub-150M.

Arquitectonicamente es un transformer decoder-only con arquitectura Qwen3 modificada: 23 capas de 576 dimensiones, GQA con 9 cabezas de consulta y 3 de clave/valor, RoPE, SwiGLU, RMSNorm, QK-Norm y embeddings atados. La innovacion principal son las "value residuals", una via de atencion personalizada que obliga a cargar el modelo con `trust_remote_code`. Se entreno desde cero sobre unos 8.400 millones de tokens de FineWeb-Edu con Muon y AdamW.

Su relevancia es fundamentalmente metodologica: demuestra que la destilacion de logits mejora ARC-Easy hasta 56,99 (el mejor resultado de toda la familia JugnuLM, practicamente empatando con GPT-X2-125M), pero con una configuracion demasiado agresiva (alpha=0,5, tau=2) que degrada la perplejidad en WikiText-2 hasta 2,178. Por eso el autor no lo mantiene como base de la escalera y remite a la variante reequilibrada R4b. Es un modelo de investigacion, no apto para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Qwen3 con value residuals, GQA, RoPE, SwiGLU, RMSNorm, QK-Norm |
| Parametros totales | 109.737.302 (109,7M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bf16; repo de 0,2 GB) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, requiere `trust_remote_code`) |

## Arquitectura y entrenamiento

El modelo replica la arquitectura de la rung R2: 23 capas de 576 dimensiones, atencion con grouped-query attention de 9 cabezas de consulta y 3 de clave/valor, RoPE, activacion SwiGLU, RMSNorm, QK-Norm y embeddings atados. El tokenizador es el de SmolLM2 con vocabulario de 49.152 entradas. La particularidad tecnica son las value residuals, una ruta de atencion personalizada implementada como codigo remoto; cargar el modelo como un Qwen3 estandar descarta silenciosamente esa via, de ahi la obligacion de usar `trust_remote_code=True`.

El entrenamiento parte de cero sobre aproximadamente 8.400 millones de tokens de FineWeb-Edu. Se usa Muon (pico 2e-2) junto con AdamW (1,5e-3) sobre un cosine schedule compartido, batch global de unos 0,5 millones de tokens, precision bf16 y DDP sobre 4 GPU RTX PRO 4500 Blackwell. La innovacion de esta rung es la destilacion offline de logits: el profesor congelado SmolLM2-1.7B (base) se ejecuta sobre unos 6.000 millones de tokens de FineWeb-Edu almacenando los top-16 logits de siguiente token por posicion. La funcion de perdida combina entropia cruzada, KL contra la distribucion top-16 del profesor y z-loss (1e-4): `loss = alpha*CE + (1-alpha)*tau^2*KL(student || teacher_top16) + z-loss`, con alpha=0,5 y tau=2.

## Capacidades

- Generacion de texto autoregresiva en ingles como modelo base (no instruction-tuned).
- Razonamiento de sentido comun y conocimiento factual a escala tiny: mejor ARC-Easy de la familia JugnuLM (56,99).
- Evaluacion de fluidez gramatical via BLiMP (80,39).
- No dispone de tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso de forma nativa.
- Capacidades multilingues limitadas al ingles.
- No tiene modo thinking, vision ni audio.
- Capacidad de continuacion de texto con posible repeticion ocasional, segun el autor.

## Casos de uso

- Investigacion sobre destilacion de conocimiento: sirve como punto de comparacion controlado frente a R2 (sin destilacion) y R4b (destilacion reequilibrada) para medir el impacto de alpha y tau en perplejidad y razonamiento.
- Ablaciones de arquitectura en el regimen sub-150M: util para estudiar el efecto de las value residuals y del optimizador Muon en modelos pequenos, dado que comparte configuracion con toda la escalera JugnuLM.
- Experimentos de eficiencia en hardware de consumo: con 109,7M de parametros y pesos en bf16 (repo de 0,2 GB), cabe holgadamente en cualquier GPU consumer moderna para pruebas rapidas de inferencia.
- Generacion de texto de bajo coste en ingles para prototipos: continuacion de texto y tareas simples de completado donde no se requiera alta fidelidad.
- Benchmarking de arneses de evaluacion: permite reproducir las metricas BLiMP, ARC-Easy y WikiText-2 byte-ppl con EleutherAI lm-evaluation-harness sobre un modelo pequeno y de licencia permisiva.
- Docencia y divulgacion: ejemplo didactico de pipeline completo de destilacion de logits (profesor grande, estudiante tiny, top-k offline) con codigo y datos publicados.

## Benchmarks y rendimiento

Resultados publicados por el autor, evaluados con EleutherAI lm-evaluation-harness:

| Modelo (110M) | BLiMP ↑ | ARC-Easy ↑ | WikiText-2 byte-ppl ↓ |
|---|---|---|---|
| R2 (value residuals + Muon) | 80,78 | 56,10 | 1,932 |
| R4a (+ logit KD, alpha=0,5, tau=2) | 80,39 | 56,99 | 2,178 |
| Referencia GPT-X2-125M | no disponible | 57,07 | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en bf16 (109,7M de parametros, unos 0,22 GB de pesos) mas overhead de activaciones y cache KV.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; el entrenamiento se realizo sobre 4x RTX PRO 4500 Blackwell.
- Cabe sin problema en GPU consumer e incluso en CPU para inferencia de baja latencia.
- Opciones de despliegue: transformers con `trust_remote_code=True` (unica via documentada); no se confirma soporte en vLLM, llama.cpp, Ollama ni TGI, y las value residuals como codigo remoto complican su conversion a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ARC-Easy | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JugnuLM-110M-R4a | 109,7M | no disponible | 56,99 | Apache 2.0 | Hugging Face |
| JugnuLM-110M-R2 | 109,7M | no disponible | 56,10 | Apache 2.0 | Hugging Face |
| SmolLM2-1.7B (profesor) | 1.700M | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| GPT-X2-125M | 125M | no disponible | 57,07 | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo base de investigacion, no instruction-tuned: no sigue instrucciones ni mantiene dialogos de forma fiable.
- Configuracion de destilacion desequilibrada (alpha=0,5, tau=2): el termino KD pesa unas cuatro veces mas que la perdida de etiquetas duras, lo que eleva la perplejidad en WikiText-2 a 2,178 frente a 1,932 de R2. El propio autor no lo recomienda como base de la escalera.
- Solo ingles; sin capacidades multilingues.
- Repeticion ocasional en la generacion, segun la model card.
- Riesgo de alucinacion propio de un modelo de 110M entrenado sobre FineWeb-Edu, sin RLHF ni DPO.
- Requiere `trust_remote_code=True`: cargarlo como Qwen3 estandar descarta las value residuals y altera el comportamiento del modelo.
- No apto para produccion segun el autor.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de alineacion y el bajo rendimiento desaconsejan ese escenario.
- Sesgos conocidos: no documentados en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/altslate/JugnuLM-110M-R4a
- Rung base R2: https://huggingface.co/altslate/JugnuLM-110M-R2
- Profesor SmolLM2-1.7B: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B
- Codigo de entrenamiento y escalera de ablaciones: https://github.com/AltSlate-Labs/jugnu
- Paper (arXiv:2609.14715): https://arxiv.org/abs/2609.14715
- Paper en HF Papers: https://huggingface.co/papers/2609.14715
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
