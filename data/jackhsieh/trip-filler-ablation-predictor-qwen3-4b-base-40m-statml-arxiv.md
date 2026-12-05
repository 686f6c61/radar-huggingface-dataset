# JackHsieh/TRIP.filler-ablation.predictor.Qwen3-4B-Base.40M.statML-arxiv

## Resumen

TRIP.filler-ablation.predictor.Qwen3-4B-Base.40M.statML-arxiv es un modelo de investigación desarrollado por el usuario JackHsieh, derivado del modelo base Qwen/Qwen3-4B-Base mediante continued-pretraining sobre texto LaTeX de arXiv del área stat.ML. No se trata de un modelo de propósito general, sino de un artefacto experimental diseñado como control negativo dentro de una ablación sobre "pensamientos" (thoughts) prependidos a cada documento durante el entrenamiento.

El experimento forma parte de la línea TRIP/prestar, que estudia si un prefijo de control insertado antes del documento puede aportar información útil al modelo más allá de los tokens inmediatamente anteriores al corte. En esta variante concreta, el "pensamiento" es un relleno (filler): repite 32 veces los 8 tokens del documento previos al corte, envueltos en las etiquetas note, de modo que no contiene información predictiva adicional. El resultado final es que el modelo rinde exactamente igual con y sin ese prefijo, lo que valida el diseño del control.

Arquitectónicamente es un transformer denso de 4.022.468.096 parámetros (Qwen3-4B-Base), con pesos exportados en fp32 sin casting desde el checkpoint maestro del entrenamiento. La relevancia es metodológica: sirve como referencia para comparar contra las variantes "thoughtful" del mismo estudio y para reproducir el pipeline de continued-pretraining con thoughts condicionales por sufijo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-4B-Base) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la model card (entrenado con chunks de 4096 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32, exportado sin casting) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Base, un transformer denso de aproximadamente 4.000 millones de parámetros, y se somete a continued-pretraining sobre el dataset JackHsieh/statML-arxiv-iid-160M-20M, restringido a `train[:9728]` (9.728 documentos de 4.096 tokens cada uno). Se añade un 10% de replay desde JackHsieh/dclm-replay.seq-4096.tokens-32B, con reordenación del orden principal en cada época. El entrenamiento se ejecuta con AdamW (lr 3e-6, β 0.9/0.95, ε 1e-8, weight decay 0.01), schedule coseno con 5% de warmup, grad clip 1.0, batch de 32 documentos y 2 épocas (676 pasos) con semilla 0.

La innovación técnica central es el mecanismo de "thoughts" prependidos: cada chunk de documento lleva delante un prefijo de control de 258 tokens con la forma note seguido de una clave repetida 32 veces. En esta variante de ablación, la clave son los 8 tokens del documento inmediatamente anteriores al corte, repetidos 32 veces; es decir, un relleno sin información predictiva. La condicionalidad es por sufijo: cada chunk de 8 tokens no inicial de cada documento de entrenamiento es "thoughtful" (stride=1, k=8), y la evaluación se hace sobre una rejilla de test iid con stride 32 (r_val = 15/512). Se añaden dos tokens especiales al tokenizer: el token de apertura note (id 151669) y el de cierre (id 151670), con inicialización gaussiana diagonal. El sistema de entrenamiento usa FSDP2 full-shard con pesos maestros en fp32, cómputo en bf16, flash-attention-2 y 8 GPUs H200.

## Capacidades

- Modelado de lenguaje causal sobre texto científico en LaTeX (stat.ML de arXiv), su dominio de entrenamiento.
- Evaluación de NLL por token en rejillas de test iid con condicionalidad por sufijo.
- Soporte del esquema de prefijos de control con etiquetas note para experimentos de thoughts.
- No se documentan capacidades de tool calling, function calling ni razonamiento multi-paso.
- No se documentan capacidades multilingües específicas; el corpus es fundamentalmente inglés científico.
- No se documentan modos de pensamiento explícitos, visión ni audio.
- El modelo está pensado como control negativo de ablación, no como asistente desplegable.

## Casos de uso

- Reproducción de experimentos de ablación: sirve para replicar el resultado de que un prefijo de relleno no aporta ganancia predictiva, comparando la NLL thoughtful frente a la thoughtless en la misma rejilla de test.
- Referencia baseline en estudios de continued-pretraining: se puede usar como punto de comparación frente a las variantes "thoughtful" del mismo autor para aislar el efecto del contenido del pensamiento.
- Investigación sobre condicionalidad por sufijo: permite estudiar cómo un prefijo de control afecta a la predicción de chunks de 8 tokens con stride 1 en documentos largos.
- Análisis de la dinámica de tokens especiales: útil para examinar el comportamiento de los tokens note añadidos y su inicialización en un transformer de 4B.
- Validación de pipelines de exportación DCP a Hugging Face: el repo documenta el proceso de conversión desde el checkpoint final, útil para ingeniería de infraestructura de entrenamiento.
- Estudio de eficiencia de entrenamiento con FSDP2 y flash-attention-2: la configuración concreta (8×H200, bf16, 676 pasos) sirve como caso de referencia para réplicas a menor escala.

## Benchmarks y rendimiento

Los únicos datos publicados son de evaluación interna del propio experimento, no benchmarks estándar:

| Metrica | Valor |
|---|---|
| NLL/token thoughtful (step 676, rejilla test iid stride-32) | 1.2230 |
| NLL/token thoughtless en chunks thoughtful | 1.2230 (1.22297 vs 1.22295) |
| Win rate thoughtful vs thoughtless | 50.1% |
| NLL híbrida all-chunk | 1.2439 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 16 GB solo para pesos, más overhead de activaciones y KV cache; el repo ocupa 16,1 GB.
- En bf16 (si se convierte): aproximadamente 8 GB para pesos, más overhead.
- GPU recomendadas para entrenamiento: 8×H200, según la configuración del autor.
- GPU de consumo: en fp32 no cabe con holgura en GPUs de 16 GB; en bf16 podría caber en una RTX 4090 (24 GB) o similar, aunque no se documenta.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; al ser un checkpoint de investigación en fp32, requeriría conversión previa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| TRIP.filler-ablation.predictor.Qwen3-4B-Base.40M.statML-arxiv | 4.022.468.096 | no disponible | Apache 2.0 | Hugging Face (52 descargas) |
| Qwen/Qwen3-4B-Base | ~4B | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| Otras variantes TRIP/prestar del mismo autor | no disponible | no disponible | Apache 2.0 | Hugging Face |

La comparación con modelos de propósito general no es significativa: este checkpoint es un artefacto de ablación, no un modelo instructivo ni un asistente. Frente a Qwen3-4B-Base, la diferencia es el continued-pretraining sobre stat.ML arXiv y el esquema de thoughts; no se dispone de métricas comparativas estándar.

## Limitaciones y advertencias

- Modelo de investigación: no está ajustado para instrucciones, diálogo ni tareas de asistente.
- El prefijo de control es un relleno sin información; su uso en producción no aporta valor predictivo.
- Sesgos desconocidos: no se documenta análisis de sesgos; el corpus es arXiv stat.ML en inglés, con el sesgo de dominio que ello implica.
- Riesgo de alucinación: no evaluado; al ser un modelo base, la generación libre puede producir texto plausible pero incorrecto.
- Cobertura lingüística limitada al inglés científico del corpus de entrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no está diseñado ni validado para producción.
- Pesos en fp32 sin casting: el repositorio es pesado (16,1 GB) y requiere conversión para despliegue eficiente.
- No se documentan resultados en benchmarks estándar, por lo que no se puede afirmar su calidad fuera del dominio stat.ML.
- El tokenizer incluye tokens especiales note adicionales que deben respetarse al usar el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/JackHsieh/TRIP.filler-ablation.predictor.Qwen3-4B-Base.40M.statML-arxiv
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Dataset de entrenamiento: https://huggingface.co/datasets/JackHsieh/statML-arxiv-iid-160M-20M
- Dataset de thoughts: https://huggingface.co/datasets/JackHsieh/TRIP.filler-ablation.thoughts.key-repeat.40M.statML-arxiv
- Dataset de replay: https://huggingface.co/datasets/JackHsieh/dclm-replay.seq-4096.tokens-32B
- Run de wandb: https://wandb.ai/latent-thoughts/prestar/runs/b9a3p5uy
