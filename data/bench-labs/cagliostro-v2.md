# bench-labs/cagliostro-v2

## Resumen

cagliostro-v2 es un modelo de lenguaje causal de 150 millones de parametros entrenado desde cero por bench-labs sobre 50.000 millones de tokens. Se trata de un small language model (SLM) con arquitectura decoder-only transformer de 30 capas, hidden size 640 y ventana de contexto de 2048 tokens, disenado para tareas de generacion de texto en entornos con recursos limitados.

El modelo incorpora dos modificaciones tecnicas sobre un decoder estandar, ambas sin coste adicional de parametros: Exclusive Self Attention (arXiv:2603.09078) y logit soft-capping con cap 15. Su relevancia inmediata radica en que bench-labs publica un proceso de ablacion muy detallado (5B tokens por brazo, mismo seed y shards pre-tokenizados) y una comparativa honesta frente a su version anterior, cagliostro-v1, corrigiendo metricas de su propia model card.

Segun la model card, alcanza un Open SLM Intelligence Index de 19.99, 0.84 puntos por encima de v1 medido con el mismo harness. La actualizacion del leaderboard del 16 de diciembre de 2026, que sustituye ArithMark-3 por ArithMark-4, situa al modelo en 17.16 en la nueva escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal con Exclusive Self Attention y logit soft-capping |
| Parametros totales | 150.038.400 (129.066.880 sin embeddings) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0.3 GB, requiere `trust_remote_code`) |

Detalles arquitectonicos adicionales: 30 capas, hidden size 640, 10 cabezas de atencion con 5 KV heads (grouped-query attention), MLP SwiGLU con hidden 1600, vocabulario de 32768 tokens, RoPE con theta 100000, RMSNorm con q/k norm por cabeza y embeddings atados (tied).

## Arquitectura y entrenamiento

El modelo sigue el esquema de un transformer decoder-only estandar con dos anadidos que no incrementan el numero de parametros. Exclusive Self Attention (XSA) elimina, tras la atencion, la componente del output de cada cabeza que yace a lo largo de su propio vector value, evitando que el bloque re-codifique informacion ya presente en el residual stream; en ablacion de 5B tokens reporta -0.0785 nats sobre un baseline identico. El logit soft-capping aplica `cap * tanh(logits / cap)` con cap 15 y reporta -0.027 nats, estable en los cuatro cuartiles de la ablacion. Como ninguna de las dos anade tensores al state dict, un checkpoint cargado sin ellas puntua a nivel de azar aunque todas las comprobaciones de forma pasen; por eso el autor exige `trust_remote_code`.

El entrenamiento cubre 50.000 millones de tokens en 508.625 pasos, con 98.304 tokens por paso, optimizador AdamW (betas 0.9/0.95, weight decay 0.1), LR pico 1.5e-3 y schedule warmup-stable-decay (200 pasos de warmup, ultimo 15 por ciento decaido), en bfloat16 sobre 4x RTX 5090 durante unas 40 horas a 348k tokens/s. La perdida final es 2.8489. Los datasets citados son HuggingFaceFW/fineweb-edu, mlfoundations/dclm-baseline-1.0 y HuggingFaceTB/smollm-corpus. La model card no detalla composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva en contexto de 2048 tokens.
- Razonamiento basico y resolucion de tareas de conocimiento general evaluadas en HellaSwag, ARC y PIQA.
- Aritmetica basica medida por ArithMark-3 (35.20) y ArithMark-4 (24.98 segun el leaderboard actualizado).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo no declara capacidades de thinking mode.
- Capacidades multilingues: no disponible; la model card no especifica idiomas.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Prototipado rapido de pipelines de generacion de texto en local: con 150M de parametros y pesos en safetensors de 0.3 GB, el modelo se carga en una unica GPU consumer para experimentar con prompts y evaluar comportamiento antes de escalar a modelos mayores.
- Clasificacion y etiquetado ligero de texto: la ventana de 2048 tokens permite procesar parrafos completos y generar etiquetas o resumenes cortos en tareas de moderacion o enrutado.
- Investigacion en eficiencia de entrenamiento: el modelo sirve como referencia reproducible de un run from-scratch de 50B tokens con ablaciones documentadas, util para validar tecnicas como XSA o logit soft-capping en presupuestos pequenos.
- Educacion y docencia sobre LLMs: su tamano reducido y su codigo de modelado incluido en el repo permiten inspeccionar la implementacion completa de atencion GQA, RoPE y RMSNorm en un modelo entrenado de verdad.
- Generacion de texto en dispositivos con VRAM limitada: al no requerir cuantizacion agresiva para entrar en GPUs de gama media, puede desplegarse como asistente de autocompletado o generacion de borradores en entornos sin acceso a la nube.
- Evaluacion de harnesses de benchmarks: la model card documenta discrepancias entre su harness interno y lm-eval (3.9 puntos en ARC-Challenge), por lo que el modelo es util como caso de prueba para calibrar pipelines de evaluacion propios.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos con lm-eval a 0-shot acc_norm para HellaSwag, ARC y PIQA, y con bencharithmark-3 para ArithMark:

| Componente | cagliostro-v2 | cagliostro-v1 (re-scored) | run interno 70B |
|---|---|---|---|
| HellaSwag | 36.76 | 36.70 | 36.92 |
| ARC-Easy | 47.43 | 48.95 | 47.39 |
| ARC-Challenge | 28.58 | 26.19 | 25.43 |
| CombinedARC | 38.00 | 37.57 | 36.41 |
| PIQA | 65.67 | 65.34 | 65.29 |
| ArithMark-3 | 35.20 | 33.20 | 37.20 |
| Intelligence Index | 20.05 | 19.22 | 19.80 |

El Index reportado es 19.99, media de dos ejecuciones (20.05 y 19.93) realizadas en GPUs distintas y con batch sizes distintos, con una discrepancia de 0.12. La formula del Index es `(N(HellaSwag,25) + N(CombinedARC,25) + N(PIQA,50) + 0.65*N(ArithMark,25)) / 3.65` con `N(v,c) = 100(v-c)/(100-c)`. Con la actualizacion del leaderboard a ArithMark-4, la puntuacion baja a 17.16 (ArithMark-4 24.98).

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 0.3 GB de pesos mas overhead de activaciones y KV cache; cabe holgadamente en cualquier GPU con 4 GB o mas.
- GPU recomendadas: RTX 3060, RTX 4060, RTX 4090, A100, H100; el modelo no necesita GPUs de datacenter.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna, e incluso en CPU con llama.cpp si se convierte a GGUF (la model card no publica conversiones).
- Opciones de despliegue: transformers con `trust_remote_code=True` es la via documentada; no se mencionan recetas para vLLM, llama.cpp, Ollama ni TGI. Dado que la arquitectura requiere codigo custom para XSA y logit soft-capping, la portabilidad a otros runtimes no esta garantizada sin adaptar el modelado.
- Latencia y throughput: no disponibles para inferencia; en entrenamiento se reportan 348k tokens/s sobre 4x RTX 5090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Index / rendimiento | Disponibilidad |
|---|---|---|---|---|---|
| cagliostro-v2 | 150M | 2048 | Apache 2.0 | 19.99 (Index propio) | Hugging Face, 73 descargas |
| cagliostro-v1 | 150M (aprox.) | no disponible | Apache 2.0 | 19.22 (re-scored) | Hugging Face |
| Run interno 70B de bench-labs | 150M | no disponible | no disponible | 19.80 (Index propio) | No publicado |
| SmolLM2-135M | 135M | no disponible en la informacion | no disponible en la informacion | no disponible | Hugging Face (dataset smollm-corpus citado) |

La comparativa con modelos de terceros no esta disponible en la informacion proporcionada. El unico contraste cuantitativo publicado es frente a cagliostro-v1 y al checkpoint interno de 70B tokens de la misma familia.

## Limitaciones y advertencias

- Riesgo de alucinacion alto: con 150M de parametros y 50B tokens de entrenamiento, el conocimiento factual es muy limitado; los scores de HellaSwag (36.76) y ARC-Challenge (28.58) estan cerca de los niveles de azar en tareas de conocimiento.
- Idiomas soportados no declarados: la model card no especifica cobertura multilingue, por lo que no debe asumirse soporte fuera del ingles.
- Contexto corto (2048 tokens): insuficiente para documentos largos, conversaciones multi-turno extensas o tareas de retrieval con muchos pasajes.
- Carga obligatoria con `trust_remote_code`: sin el codigo de modelado incluido, el checkpoint puntua a nivel de azar porque XSA y logit soft-capping no dejan rastro en el state dict. Cualquier runtime que no ejecute ese codigo produce resultados invalidos silenciosamente.
- Licencia Apache 2.0: permite uso comercial, pero el modelo no ofrece garantias de calidad para produccion en tareas sensibles.
- Metricas en revision: la model card advierte de que el Index cambio de formula el 16 de diciembre de 2026 (ArithMark-3 a ArithMark-4) y que las cifras de v1 en su propia card estaban infladas por un harness retirado; conviene citar siempre la version del Index.
- Sin datos de cuantizacion ni de despliegue en runtimes alternativos, la portabilidad a llama.cpp o vLLM no esta verificada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bench-labs/cagliostro-v2
- Paper de Exclusive Self Attention: https://arxiv.org/abs/2603.09078
- Dataset HuggingFaceFW/fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset mlfoundations/dclm-baseline-1.0: https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0
- Dataset HuggingFaceTB/smollm-corpus: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
