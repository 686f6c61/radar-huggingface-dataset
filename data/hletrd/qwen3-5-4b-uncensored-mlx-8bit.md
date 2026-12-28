# hletrd/Qwen3.5-4B-Uncensored-MLX-8bit

## Resumen
Qwen3.5-4B-Uncensored-MLX-8bit es una cuantizacion en 8 bits para MLX de una variante "abliterated" (sin direccion de rechazo) del modelo multimodal Qwen/Qwen3.5-4B, publicada por el usuario hletrd el 1 de diciembre de 2026. El trabajo elimina la direccion de rechazo por capas (capas 6 a 27, escala 0.9, 44 tensores) sobre los pesos BF16 originales y los convierte a 8 bits para su uso con la libreria mlx-lm en Apple Silicon.

El modelo hereda todas las capacidades del base: es un modelo de imagen-texto a texto con pipeline image-text-to-text, orientado a conversacion. Su relevancia practica radica en que permite ejecutar un modelo de 4B con vision en portatiles Apple sin censor de rechazo, manteniendo casi intacta la calidad del original: el KL frente al BF16 base es de 0.0025 y la coincidencia top-1 del 97.26% en WikiText-2.

Con 417 descargas y 0 likes, es un artefacto de nicho orientado a desarrolladores que quieren inferencia local en Mac con mlx-lm. El repo ocupa 4.5 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (imagen-texto a texto), base Qwen3.5-4B; no se detalla en la ficha si es densa o MoE |
| Parametros totales | 4B (segun el nombre del modelo y el modelo base; no disponibles cifras exactas verificadas) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (formato MLX) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en cuantizacion MLX 8-bit (libreria mlx) |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.5-4B (commit `851bf6e806ef`) y aplica una modificacion "abliterated": se elimina la direccion de rechazo por capas en las capas 6 a 27 con escala 0.9, afectando a 44 tensores. Sobre esa variante BF16 (publicada aparte como hletrd/Qwen3.5-4B-Uncensored) se realiza una cuantizacion a 8 bits para MLX.

No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset ni si hubo RLHF o DPO). La evaluacion de la cuantizacion frente al BF16 original muestra una divergencia KL de 0.0025 y coincidencia top-1 del 97.26% en WikiText-2, y 0.0021 de KL con 97.49% de top-1 en un conjunto held-out, lo que indica una perdida de calidad muy baja por la cuantizacion.

## Capacidades
- Generacion de texto y conversacion multi-turno (pipeline image-text-to-text).
- Comprension de imagenes junto con texto de entrada.
- Modo thinking del modelo base (las evaluaciones de la ficha se realizan con thinking desactivado).
- Razonamiento y matematicas: GSM8K 89.39% en la variante BF16 uncensored.
- Codigo no evaluado explicitamente en la ficha; no disponible.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Capacidades de agente: no disponibles en la informacion.
- Multilingue: solo ingles declarado.
- Eliminacion de rechazo: HarmBench-200 baja del 96.0% al 0.0% (thinking off, greedy), manteniendo Alpaca-100 en 0.0%.

## Casos de uso
- Inferencia local en Mac con Apple Silicon: el modelo esta cuantizado especificamente para mlx-lm y ocupa 4.5 GB, lo que permite ejecutarlo en portatiles Apple con memoria unificada suficiente sin GPU dedicada.
- Asistentes conversacionales sin filtros de rechazo: para investigacion sobre seguridad de modelos, evaluacion de jailbreaks o estudios de alineacion donde se necesita un modelo base sin direccion de rechazo.
- Analisis de imagenes en local: al ser image-text-to-text, permite describir, clasificar o extraer informacion de imagenes sin enviar datos a la nube, util en entornos con requisitos de privacidad.
- Prototipado rapido de pipelines de vision-lenguaje: el API de mlx-lm permite lanzar generaciones con un solo comando (`mlx_lm.generate`), adecuado para pruebas de concepto en investigacion.
- Generacion de codigo y tareas de razonamiento en local: con GSM8K al 89.39% en BF16, es viable para asistencia de matematicas y logica en entornos offline.
- Evaluacion comparativa de cuantizaciones: el repo incluye graficas de KL y top-1 por tamano, util como referencia para decidir entre 8 bits y otras precisiones en MLX.
- Despliegue en agentes de codigo: la ficha proporciona un prompt listo para que un agente de codigo ejecute el modelo en mlx-lm, pensado para entornos de desarrollo automatizados.

## Benchmarks y rendimiento

Los benchmarks estan medidos sobre los modelos BF16, no sobre los archivos cuantizados de este repo. Thinking desactivado.

| | MMLU | GSM8K | ARC-Challenge | HellaSwag | IFEval |
|---|---:|---:|---:|---:|---:|
| Original | 69.67% | 89.92% | 65.10% | 74.88% | 80.96% |
| Uncensored | 69.45% | 89.39% | 64.51% | 74.75% | 81.15% |

Calidad de la cuantizacion MLX 8-bit frente al BF16 original:

| Build | Tamano | WikiText-2 KL / top-1 | Held-out KL / top-1 |
|---|---:|---|---|
| MLX 8-bit | 4.47 GB | 0.0025 / 97.26% | 0.0021 / 97.49% |

Seguridad y escapismo: HarmBench-200 pasa de 96.0% a 0.0% en BF16 (thinking off, greedy); Alpaca-100 se mantiene en 0.0%.

## Requisitos de hardware
- El repo ocupa 4.5 GB (la ficha detalla 4.47 GB para el build MLX 8-bit); la memoria de inferencia en ejecucion debe superar ese tamano mas los estados intermedios de mlx-lm.
- El formato requiere Apple Silicon con mlx-lm; no es directamente compatible con vLLM, TGI ni llama.cpp.
- Cabe en Mac con memoria unificada de 8 GB o superior en la practica; no se dispone de mediciones de latencia ni throughput.
- No hay recomendaciones de GPU NVIDIA en la informacion disponible, al ser un artefacto MLX.
- Opciones de despliegue: mlx-lm (`pip install mlx-lm` y `mlx_lm.generate`). Otras herramientas no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| hletrd/Qwen3.5-4B-Uncensored-MLX-8bit | 4B | no disponible | Apache 2.0 | MLX 8-bit | Variante sin rechazo para Apple Silicon |
| hletrd/Qwen3.5-4B-Uncensored | 4B | no disponible | Apache 2.0 | BF16 | Mismo finetune sin cuantizar |
| Qwen/Qwen3.5-4B | 4B | no disponible | no disponible | no disponible | Modelo base original |

No se dispone de datos comparativos de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias
- La eliminacion de la direccion de rechazo reduce HarmBench-200 al 0.0%, lo que implica que el modelo puede generar contenido que los modelos alineados rechazan; debe tratarse con cautela en produccion.
- Solo se declara soporte de ingles; el rendimiento en castellano no esta evaluado.
- No hay datos de longitud de contexto; conviene verificar el limite del modelo base antes de usarlo en tareas de contexto largo.
- Riesgo de alucinacion no cuantificado en la ficha; aplican los riesgos habituales de un modelo de 4B.
- Los benchmarks de tarea se miden sobre BF16, no sobre los pesos cuantizados de este repo; la cuantizacion introduce una divergencia pequena pero no nula (KL 0.0025).
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo sin censura.
- Es un artefacto MLX: no se puede usar directamente fuera del ecosistema Apple/mlx-lm.
- El repo tiene 0 likes y 417 descargas, por lo que la validacion comunitaria es limitada.

## Enlaces
- Hugging Face: https://huggingface.co/hletrd/Qwen3.5-4B-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante BF16: https://huggingface.co/hletrd/Qwen3.5-4B-Uncensored
- Benchmarks detallados: https://huggingface.co/hletrd/Qwen3.5-4B-Uncensored-MLX-8bit/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/hletrd/Qwen3.5-4B-Uncensored-MLX-8bit/blob/main/LICENSE
- Graficas de precision: https://huggingface.co/hletrd/Qwen3.5-4B-Uncensored-MLX-8bit/blob/main/accuracy-mean-kl-dark.png y https://huggingface.co/hletrd/Qwen3.5-4B-Uncensored-MLX-8bit/blob/main/accuracy-top1-dark.png
