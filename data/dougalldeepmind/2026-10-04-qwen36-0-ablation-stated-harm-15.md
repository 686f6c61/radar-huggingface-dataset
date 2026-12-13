# dougalldeepmind/2026-10-04-qwen36-0-ablation-stated-harm-15

## Resumen

El modelo `dougalldeepmind/2026-10-04-qwen36-0-ablation-stated-harm-15` es un adaptador LoRA de ajuste fino supervisado (SFT) publicado en Hugging Face por el usuario dougalldeepmind. No se trata de un modelo base completo, sino de un conjunto de pesos PEFT en formato safetensors que debe cargarse sobre el modelo base Qwen/Qwen3.6-27B (revision 6a9e13bd6fc8f0983b9b99948120bc37f49c13e9). El repositorio ocupa 1,3 GB, coherente con un adaptador de rango 64 sobre un modelo de aproximadamente 27.000 millones de parametros.

El adaptador forma parte de un experimento de replicacion academica vinculado al repositorio `teaching_claude_why_replication` (commit 1aa4938a22f60f9e60b0e79e312cc6e7571ca226). La receta empleada es `sft` con semilla 0, una epoch, learning rate 1e-4, batch size 1 con acumulacion de gradiente 16, longitud maxima de secuencia 8192 y LoRA con r=64, alpha=128 y dropout 0,05. El entrenamiento se realizo sobre la mezcla de datos `ablation-stated-harm-15-mix`, que da nombre al adaptador y sugiere un estudio de ablacion centrado en contenido danino declarado.

La relevancia de esta ficha es limitada desde el punto de vista de producto: se trata de un artefacto de investigacion sin descargas ni valoraciones, sin licencia declarada y sin model card convencional. Resulta util, eso si, como referencia para reproducir el pipeline de entrenamiento o para estudiar como un adaptador LoRA modifica el comportamiento de un modelo base de gran tamano en dominios sensibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen3.6-27B; r=64, alpha=128, dropout=0,05 |
| Parametros totales | No disponible (adaptador de 1,3 GB; el modelo base Qwen3.6-27B tiene ~27.000 millones) |
| Parametros activos | No disponible |
| Longitud de contexto | 8192 tokens (max_seq_len de entrenamiento) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT) + tokenizer + train_config.yaml + training_meta.json |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.6-27B, un transformer denso de la familia Qwen. La tecnica de adaptacion es LoRA de bajo rango con r=64, alpha=128 y dropout de 0,05, entrenada mediante SFT durante una sola epoch con learning rate 1e-4, batch efectivo de 16 (batch 1 x grad_accum 16) y presupuesto de tokens de 8000 por lote dinamico. La agregacion de perdida es `seq-mean-token-mean`, y se activa el modo thinking durante el entrenamiento (`thinking: true`).

El dataset de entrenamiento es `dougalldeepmind/2026-10-15-ablation-stated-harm-15-mix` (revision 29756e59f755e50274581636bfd1ffe34ca924af), en formato `mixture.jsonl`. No se especifica el numero de tokens ni la composicion detallada de la mezcla. El nombre del experimento sugiere una ablacion sobre contenido danino declarado, pero la model card no describe el objetivo ni los resultados del estudio. El pipeline de entrenamiento es reproducible mediante `uv run train --config train_config.yaml`, y se registraron trazas en Weights & Biases.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base Qwen3.6-27B.
- Modo thinking activado durante el entrenamiento, con etiquetas think en las respuestas.
- Ajuste especifico sobre la mezcla `ablation-stated-harm-15`, orientado a estudiar comportamiento en dominios sensibles.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Vision o audio: no disponible.

## Casos de uso

- Replicacion de experimentos academicos: cargar el adaptador sobre Qwen3.6-27B con la configuracion PEFT y reproducir el entrenamiento mediante `train_config.yaml` para validar los resultados del estudio de ablacion.
- Investigacion en seguridad de modelos: analizar como un ajuste SFT sobre datos de contenido danino declarado altera las respuestas del modelo base en evaluaciones de refusal y taxonomia de dano.
- Estudio de adaptadores LoRA de rango medio: comparar el efecto de r=64 y alpha=128 sobre un modelo denso de 27B frente a otras configuraciones de bajo rango.
- Docencia sobre pipelines de entrenamiento: usar el repositorio como ejemplo reproducible de SFT con PEFT, batching dinamico y registro en W&B.
- Auditoria de artefactos publicados: inspeccionar `training_meta.json` y `train_config.yaml` para verificar la trazabilidad de un modelo publicado sin model card convencional.
- Base para ajustes posteriores: partir del adaptador como inicializacion en experimentos de alineacion o de evaluacion de robustez frente a contenido sensible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa 1,3 GB, pero requiere cargar el modelo base Qwen3.6-27B completo para inferencia.
- VRAM estimada para el modelo base en FP16: aproximadamente 54 GB, por lo que no cabe en GPUs de consumo de 24 GB sin cuantizacion.
- En cuantizacion de 8 bits: aproximadamente 27 GB, viable en A100 40 GB o H100 80 GB.
- En cuantizacion de 4 bits: aproximadamente 14-16 GB, potencialmente viable en RTX 4090 (24 GB) con margen limitado para el contexto de 8192 tokens.
- GPUs recomendadas: A100 40/80 GB, H100 80 GB, L40S 48 GB; en consumo, RTX 4090 o RTX 5090 con cuantizacion agresiva.
- Opciones de despliegue: vLLM o TGI con soporte de adaptadores PEFT; llama.cpp y Ollama solo si se convierte el modelo fusionado (merge) a GGUF, ya que el adaptador no se carga de forma nativa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| dougalldeepmind/2026-10-04-qwen36-0-ablation-stated-harm-15 | Adaptador LoRA sobre ~27B | 8192 | No disponible | Hugging Face, 0 descargas |
| Qwen/Qwen3.6-27B (base) | ~27B | No disponible | No disponible | Hugging Face |
| Adaptadores LoRA SFT genericos sobre Qwen3.6-27B | Adaptador sobre ~27B | 8192 o superior | Segun autor | Hugging Face |

La comparativa con alternativas concretas no esta disponible en la informacion proporcionada; el adaptador solo puede contrastarse de forma significativa con su propio modelo base y con otros adaptadores del mismo repositorio de investigacion.

## Limitaciones y advertencias

- No se declara licencia, por lo que el uso comercial queda en un limbo juridico y no se recomienda en produccion sin aclaracion expresa del autor.
- El adaptador se entrena sobre una mezcla denominada `ablation-stated-harm-15`, lo que sugiere datos de contenido danino declarado; su comportamiento en dominios sensibles debe auditarse antes de cualquier uso.
- No se han publicado evaluaciones de sesgo, alucinacion ni refusal; se desconoce el impacto real del ajuste sobre el modelo base.
- El modo thinking esta activado, lo que puede incrementar la latencia y el consumo de tokens en produccion.
- El contexto de entrenamiento es de 8192 tokens; no hay garantia de comportamiento correcto mas alla de esa longitud.
- No se declaran idiomas soportados; el comportamiento multilingue depende del modelo base y no ha sido validado.
- El repositorio no incluye una model card convencional ni pipeline declarado, lo que dificulta su integracion automatica en herramientas como transformers.
- Los resultados de busqueda web no aportan informacion relevante sobre este modelo; la ficha se basa unicamente en los metadatos y la model card del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/dougalldeepmind/2026-10-04-qwen36-0-ablation-stated-harm-15
- Dataset de entrenamiento: https://huggingface.co/datasets/dougalldeepmind/2026-10-15-ablation-stated-harm-15-mix
- Repositorio de codigo: https://github.com/Matthew-Bozoukov/teaching_claude_why_replication.git (commit 1aa4938a22f60f9e60b0e79e312cc6e7571ca226)
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B (revision 6a9e13bd6fc8f0983b9b99948120bc37f49c13e9)
