# hoangp111/dlm

## Resumen

`hoangp111/dlm` es un repositorio de Hugging Face que contiene los pesos y checkpoints de una familia de modelos de lenguaje entrenados desde cero por el usuario `hoangp111` (cuenta de Weights & Biases asociada: `marksmans`). No es un modelo único, sino una colección de "arms" (ramas experimentales) que difieren en el presupuesto de cómputo de entrenamiento, medido en FLOPs (`f` = 1e18 FLOPs), y en el número de parámetros. Los checkpoints publicados cubren dos escalas: aproximadamente 155,4 millones de parámetros (etiquetados como 113M) y aproximadamente 1.271 millones de parámetros (etiquetados como 1233M).

El interés del repositorio es fundamentalmente de investigación: se trata de un estudio de scaling que compara el mismo modelo entrenado con distintos presupuestos de cómputo (desde 6f hasta 100f) y evalúa el efecto del post-entrenamiento en distintos pasos (200, 400, 600, 800, 1000, 1200 y 1250). La información pública disponible es muy limitada: no hay model card descriptiva, ni pipeline declarado, ni licencia, ni idiomas especificados, ni resultados de benchmarks. El repositorio ocupa 564 GB, lo que sugiere que incluye múltiples checkpoints completos en formato safetensors.

Por tanto, esta ficha debe leerse como una descripción de un artefacto de investigación reproducible más que de un modelo listo para producción. Cualquier evaluación de capacidades, licencia o uso comercial requiere contactar con el autor, ya que esos datos no están publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (los tags solo indican safetensors; no se especifica transformer, MoE ni SSM) |
| Parametros totales | Dos escalas: 155.437.824 (~155M) y 1.271.060.224 (~1,27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no hay GGUF ni cuantizaciones declaradas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 564,0 GB |
| Presupuestos de computo entrenados | 6f, 10f, 30f, 60f, 100f (f = 1e18 FLOPs) |
| Checkpoints de post-entrenamiento | steps 200, 400, 600, 800, 1000, 1200, 1250 |
| Fecha de creacion | 2026-10-18 |
| Ultima actualizacion | 2026-11-30 |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo. Los tags del repositorio unicamente declaran `safetensors` y `region:us`, sin indicar si se trata de un transformer denso, un modelo MoE o una arquitectura hibrida. Tampoco se publica el numero de capas, dimensiones ocultas, cabezas de atencion ni el tipo de tokenizador.

Lo que si se puede inferir de la model card es la metodologia de entrenamiento. El autor organiza los experimentos en "arms" con un presupuesto fijo de computo expresado en FLOPs (6f, 10f, 30f, 60f y 100f), y para cada arm registra un paso de pre-entrenamiento (con steps que van de 6.248 a 104.137 segun el presupuesto) seguido de una fase de post-entrenamiento con checkpoints intermedios en los steps 200, 400, 600, 800, 1000, 1200 y 1250. Cada arm tiene su propio run de Weights & Biases, lo que sugiere que el autor esta realizando un estudio sistematico de scaling y de la evolucion del post-entrenamiento. No se especifican el volumen de tokens, la composicion del dataset, ni si se emplearon tecnicas como RLHF, DPO o SFT.

## Capacidades

- No se han documentado capacidades especificas en la informacion disponible.
- No hay evidencia publicada de soporte de tool calling ni function calling.
- No hay evidencia publicada de capacidades de agente o razonamiento multi-paso.
- No se especifican capacidades multilingues ni idiomas cubiertos.
- No se declaran modos especiales (thinking, vision, audio).
- El unico dato objetivo es que existen checkpoints de pre-entrenamiento y de post-entrenamiento en dos escalas de parametros, lo que sugiere que el autor esta evaluando la evolucion de capacidades a lo largo del entrenamiento, pero los resultados no estan publicados en el repositorio.

## Casos de uso

- Investigacion de scaling laws: los checkpoints con presupuestos de 6f a 100f permiten reproducir curvas de perdida frente a computo y comparar el ajuste de leyes de escala en dos ordenes de magnitud de parametros.
- Estudio del post-entrenamiento: los checkpoints intermedios (steps 200 a 1250) permiten analizar como evoluciona la calidad del modelo durante la fase de post-entrenamiento y detectar saturacion o degradacion.
- Baseline academico: el modelo de ~155M puede servir como referencia de bajo coste en experimentos de interpretabilidad o de evaluacion de tecnicas de alineamiento.
- Reproducibilidad de experimentos: al estar los runs de Weights & Biases enlazados, un investigador puede cruzar los pesos con las metricas de entrenamiento registradas.
- Fine-tuning controlado: los checkpoints de ~1,27B permiten experimentar con tecnicas de ajuste fino sobre un modelo cuyo historial de entrenamiento esta documentado paso a paso.
- Docencia y formacion: el modelo de ~155M es lo bastante pequeno para ejecutarse en hardware modesto y explicar el ciclo completo de pre-entrenamiento y post-entrenamiento con artefactos reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye enlaces a los runs de Weights & Biases de entrenamiento, no metricas de evaluacion (MMLU, HumanEval, GSM8K u otras).

## Requisitos de hardware

- VRAM estimada para el modelo de ~155M: aproximadamente 0,62 GB en fp32, ~0,31 GB en fp16/bf16 y ~0,16 GB en int8, sin contar overhead de activaciones ni cache KV.
- VRAM estimada para el modelo de ~1,27B: aproximadamente 5,1 GB en fp32, ~2,5 GB en fp16/bf16 y ~1,3 GB en int8, sin overhead.
- GPU recomendadas: el modelo de ~155M cabe en cualquier GPU consumer moderna (RTX 3060, RTX 4060, etc.) e incluso en CPU para inferencia por lotes pequenos. El modelo de ~1,27B cabe en GPU consumer con 8 GB o mas en fp16.
- Despliegue: al publicarse solo en safetensors, las opciones naturales son PyTorch/Hugging Face Transformers, vLLM o TGI. No hay conversiones GGUF publicadas, por lo que llama.cpp u Ollama requeririan una conversion manual previa.
- Latencia y throughput: no disponibles. No se han publicado mediciones.
- Nota importante: el repositorio completo ocupa 564 GB, por lo que descargar todos los checkpoints requiere un volumen de almacenamiento considerable; conviene descargar solo el checkpoint de interes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| hoangp111/dlm (113M) | ~155M | no disponible | no disponible | Hugging Face | Estudio de scaling, sin benchmarks publicados |
| hoangp111/dlm (1233M) | ~1,27B | no disponible | no disponible | Hugging Face | Estudio de scaling, sin benchmarks publicados |
| Modelos de referencia de ~125M (p. ej. GPT-Neo-125M, Pythia-160M) | ~125-160M | 2.048 tokens (tipico) | MIT / Apache-2.0 (segun modelo) | Hugging Face | Referencias habituales para experimentos de scaling |
| Modelos de referencia de ~1,3B (p. ej. Pythia-1.4B, OPT-1.3B) | ~1,3-1,4B | 2.048 tokens (tipico) | Apache-2.0 (segun modelo) | Hugging Face | Referencias habituales para experimentos de scaling |

La comparativa se limita a la categoria y al tamano, ya que no hay datos de rendimiento del modelo descrito. No se dispone de informacion suficiente para comparar calidad, contexto o licencia con alternativas concretas.

## Limitaciones y advertencias

- Ausencia total de model card descriptiva: no se documentan sesgos, datos de entrenamiento, idiomas ni comportamiento esperado.
- Licencia no especificada: no se puede asumir uso comercial permitido; es imprescindible contactar con el autor antes de cualquier despliegue en produccion.
- Sin benchmarks publicados: no hay evidencia objetiva de calidad, por lo que no debe asumirse un rendimiento comparable a modelos de referencia del mismo tamano.
- Riesgo de alucinacion desconocido: al no haber evaluaciones, no se puede caracterizar la fiabilidad factual del modelo.
- Idiomas no declarados: no se puede garantizar un comportamiento correcto en castellano ni en ningun otro idioma.
- Repositorio de 564 GB con multiples checkpoints: riesgo de descargar el checkpoint equivocado o de consumir almacenamiento excesivo; conviene revisar la estructura de ficheros antes de descargar.
- Naturaleza experimental: los nombres de los arms (6f, 10f, 30f, 60f, 100f) indican presupuestos de computo deliberadamente limitados; los modelos de menor presupuesto probablemente esten infraentrenados respecto a sus parametros.
- Fechas de creacion y actualizacion en 2026: verificar la vigencia y el estado del repositorio antes de basar trabajo en el.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hoangp111/dlm
- Run W&B arm/113M-100f pre-train: https://wandb.ai/marksmans/dlm/runs/05e8f627
- Run W&B arm/113M-100f post-train: https://wandb.ai/marksmans/dlm/runs/6c319ab7
- Run W&B arm/113M-10f pre-train: https://wandb.ai/marksmans/dlm/runs/6267ec3a
- Run W&B arm/113M-10f post-train: https://wandb.ai/marksmans/dlm/runs/f520ad89
- Run W&B arm/113M-30f pre-train: https://wandb.ai/marksmans/dlm/runs/2815a9c5
- Run W&B arm/113M-30f post-train: https://wandb.ai/marksmans/dlm/runs/0cbcdda1
- Run W&B arm/113M-60f pre-train: https://wandb.ai/marksmans/dlm/runs/19004b12
- Run W&B arm/113M-60f post-train: https://wandb.ai/marksmans/dlm/runs/6b3107a9
- Run W&B arm/113M-6f pre-train: https://wandb.ai/marksmans/dlm/runs/7e3c6d2b
- Run W&B arm/113M-6f post-train: https://wandb.ai/marksmans/dlm/runs/123b45cc
- Run W&B arm/1233M-100f pre-train: https://wandb.ai/marksmans/dlm/runs/4e99db0b
- Run W&B arm/1233M-100f post-train: https://wandb.ai/marksmans/dlm/runs/97a18db0
- Run W&B arm/1233M-10f post-train: https://wandb.ai/marksmans/dlm/runs/5cec5c48
