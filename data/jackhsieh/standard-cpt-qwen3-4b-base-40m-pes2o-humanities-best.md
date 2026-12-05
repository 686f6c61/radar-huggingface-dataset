# JackHsieh/standard-CPT.Qwen3-4B-Base.40M.peS2o-humanities.best

## Resumen

standard-CPT.Qwen3-4B-Base.40M.peS2o-humanities.best es un modelo derivado de Qwen/Qwen3-4B-Base, publicado por el usuario JackHsieh en Hugging Face. Se trata de un experimento de preentrenamiento continuado (continued pretraining, CPT) sobre el checkpoint base de Qwen3 de 4.000 millones de parametros, sin ninguna fase de ajuste fino supervisado ni de alineacion posterior. El autor lo etiqueta como "thoughtless", es decir, entrenado con prediccion simple del siguiente token, sin etiquetas de razonamiento.

El objetivo del experimento no es producir un asistente, sino medir el efecto de un preentrenamiento continuado controlado sobre un corpus academico de humanidades (peS2o-humanities) combinado con una fraccion de replay de un corpus web (dclm-replay). El modelo resultante es la mejor celda de un barrido de hiperparametros de tasa de aprendizaje y proporcion de replay, seleccionada por la perdida de validacion final sobre un split de test de 20 millones de tokens.

Por su naturaleza, es un artefacto de investigacion: no es un modelo conversacional, no tiene plantilla de chat declarada, no documenta idiomas soportados y no publica resultados de benchmarks estandar. Su interes practico es acotado y esta orientado a quien investigue dinamicas de CPT, olvido catastrofico o mezclas de datos academicos y web sobre la familia Qwen3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3, segun tags del repo) |
| Parametros totales | 4.022.468.096 (4,02 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el entrenamiento uso documentos de 4096 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32, sin casting) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (copia maestra fp32) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Base, un transformer decoder-only denso de 4.022 millones de parametros. El autor no detalla la arquitectura interna mas alla de la herencia del modelo base, pero el entrenamiento se realizo con FSDP2 con sharding completo, pesos maestros en fp32, computo en bf16 y atencion FlashAttention-2 sobre 4 GPU H100.

El regimen de entrenamiento es un CPT puro con prediccion del siguiente token. Los datos principales son el split `train[:9728]` del dataset JackHsieh/peS2o-humanities-160M-20M-iid (documentos de 4096 tokens), con una proporcion de replay de 0,25 procedente de JackHsieh/dclm-replay.seq-4096.tokens-32B y reordenacion aleatoria del orden principal en cada epoch. La optimizacion uso AdamW con tasa de aprendizaje 3e-06, betas 0,9/0,95, epsilon 1e-08, weight decay 0,01, schedule coseno con 5 % de warmup hasta cero, clipping de gradiente 1,0, tamano de batch de 32 documentos, 2 epochs (812 pasos) y semilla 0. La perdida de validacion final sobre el split de test de 20 millones de tokens fue de 2,39189 nats/token, practicamente identica a la de la celda del barrido (2,39188). No se aplico RLHF, DPO ni ningun tipo de alineacion.

## Capacidades

- Generacion de texto por prediccion del siguiente token, sin modo conversacional ni plantilla de chat declarada.
- Continuacion de texto academico y tecnico en el dominio de humanidades, que es el corpus de entrenamiento principal.
- Capacidad de modelado de lenguaje general heredada de Qwen3-4B-Base, aunque potencialmente alterada por el CPT.
- Soporte de tool calling: no disponible; no se ha entrenado ni documentado.
- Soporte de agentes y razonamiento multi-paso: no disponible; el autor lo etiqueta explicitamente como "thoughtless".
- Capacidades multilingues: no documentadas; el corpus peS2o es predominantemente en ingles.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Investigacion sobre olvido catastrofico: comparar este checkpoint con Qwen3-4B-Base en tareas fuera del dominio de humanidades para medir cuanto conocimiento general se degrada tras el CPT.
- Estudio de mezclas de datos: reproducir el barrido de tasa de aprendizaje y proporcion de replay usando la perdida de validacion publicada (2,39189 nats/token) como referencia.
- Punto de partida para ajuste fino supervisado en dominios academicos: al ser un base model sin alineacion, es un checkpoint razonable para SFT posterior sobre tareas de humanidades.
- Evaluacion de perplexidad en corpus academicos: usar el modelo como referencia de modelado de lenguaje sobre peS2o y comparar con el base original.
- Reproducibilidad de pipelines CPT: el autor documenta hiperparametros completos, sistema (FSDP2, 4x H100) y enlace a wandb, lo que permite replicar el experimento.
- Analisis de la etiqueta "thoughtless": estudiar como afecta el CPT sin datos de razonamiento a la capacidad de generar cadenas de pensamiento, comparando con variantes de Qwen3 que si las incluyen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado es la perdida de validacion final:

| Metrica | Valor |
|---|---|
| Val loss final (split test 20M tokens) | 2,39189 nats/token |
| Val loss celda del barrido | 2,39188 nats/token |
| Pasos de entrenamiento | 812 (2 epochs) |

## Requisitos de hardware

- VRAM estimada para inferencia en fp32 (pesos publicados): en torno a 16 GB solo para pesos, mas activaciones y cache KV; en la practica requiere GPU de 24 GB o superior.
- VRAM estimada en bf16/fp16 (tras conversion): aproximadamente 8 GB para pesos, viable en GPU consumer de 12-16 GB con contexto moderado.
- VRAM estimada en cuantizacion de 8 bits: en torno a 4-5 GB; en 4 bits, en torno a 2,5-3 GB.
- GPU recomendadas: H100 o A100 para reproducir el entrenamiento (el autor uso 4x H100); RTX 4090, RTX 3090 o similares para inferencia en precision reducida.
- Cabe en GPU consumer: si, en cuantizaciones de 8 o 4 bits, o en bf16 en tarjetas de 16 GB o mas.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama previa conversion a GGUF; al ser un base model sin plantilla de chat, la integracion como asistente requiere trabajo adicional.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Naturaleza |
|---|---|---|---|---|
| standard-CPT.Qwen3-4B-Base.40M.peS2o-humanities.best | 4,02 B | no disponible (entreno a 4096) | Apache 2.0 | Base con CPT, sin alineacion |
| Qwen/Qwen3-4B-Base | 4,02 B | no disponible en esta ficha | Apache 2.0 | Base original de referencia |
| Qwen3-4B (instruct) | 4,02 B | no disponible en esta ficha | Apache 2.0 | Ajustado para instrucciones y chat |

La comparacion relevante es contra el propio modelo base: este checkpoint solo se diferencia por el CPT sobre peS2o-humanities con replay de dclm. No hay datos publicados que permitan afirmar mejoras o degradaciones frente al base en tareas estandar.

## Limitaciones y advertencias

- No es un modelo conversacional: carece de plantilla de chat y de alineacion; usarlo como asistente produce respuestas sin formato ni seguridad.
- Riesgo elevado de alucinacion y de continuaciones incoherentes fuera del dominio de humanidades, dado el CPT corto (812 pasos) y el corpus especializado.
- Sesgos conocidos: no documentados por el autor; el corpus peS2o y dclm introducen los sesgos propios de datos academicos y web en ingles.
- Limitaciones de idioma: el corpus de entrenamiento es predominantemente en ingles; el rendimiento en castellano no esta evaluado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo no esta pensado para produccion y no ofrece garantias de calidad.
- Caveat de produccion: es un artefacto de investigacion con 43 descargas y sin validacion externa; no deberia desplegarse en sistemas reales sin una evaluacion exhaustiva y, probablemente, un ajuste fino posterior.
- El contexto de entrenamiento fue de 4096 tokens; no se documenta si el modelo conserva la ventana nativa de Qwen3-4B-Base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JackHsieh/standard-CPT.Qwen3-4B-Base.40M.peS2o-humanities.best
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Dataset principal: https://huggingface.co/datasets/JackHsieh/peS2o-humanities-160M-20M-iid
- Dataset de replay: https://huggingface.co/datasets/JackHsieh/dclm-replay.seq-4096.tokens-32B
- Run de wandb: https://wandb.ai/latent-thoughts/prestar/runs/n0qumxfq
