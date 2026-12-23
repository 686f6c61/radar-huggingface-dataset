# hletrd/Ling-3.0-tiny-Uncensored-MLX-8bit

## Resumen

Ling-3.0-tiny-Uncensored-MLX-8bit es una cuantizacion en 8 bits (formato MLX, `group_size=64`) del modelo hletrd/Ling-3.0-tiny-Uncensored, a su vez una variante "abliterated" del modelo base inclusionAI/Ling-3.0-tiny. El autor de la cuantizacion es hletrd y el resultado ocupa 8,40 GB en el repositorio de Hugging Face, pensado para ejecutarse con la libreria `mlx-lm` en hardware Apple Silicon.

El modelo hereda la arquitectura `bailing_hybrid` con mezcla de expertos (MoE) del modelo original, segun las etiquetas de la model card. La variante "uncensored" implica que se ha aplicado una tecnica de abliteration para reducir los rechazos del modelo ante peticiones sensibles, manteniendo el resto de capacidades lo mas cerca posible del modelo base.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE hibrido de la familia Ling en equipos con memoria unificada de Apple, con una perdida de fidelidad medida frente al checkpoint BF16 abliterated (KL media de 0,008450 y acuerdo top-1 del 95,41-96,87% segun el conjunto de evaluacion).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | bailing_hybrid con MoE (segun tags de la model card) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (en evaluacion se uso `max_len=8192`) |
| Tipos de cuantizacion | 8-bit MLX affine, `group_size=64` |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX, libreria `mlx-lm`) |

## Arquitectura y entrenamiento

La model card indica que el modelo sigue la arquitectura `bailing_hybrid` con capas MoE, aunque no detalla el numero de capas, el numero de expertos ni la dimension del modelo. El checkpoint es una cuantizacion de 8 bits en formato MLX con `group_size=64`, aplicada sobre todos los pesos cuantizables del checkpoint BF16 abliterated `hletrd/Ling-3.0-tiny-Uncensored`.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni sobre si hubo fases de RLHF o DPO. La unica informacion sobre el proceso de ajuste es que el modelo base es una variante "abliterated" y "uncensored", lo que sugiere una modificacion de los pesos para reducir la tasa de rechazos, pero no se documenta el metodo concreto.

La cuantizacion se evaluo con `mlx-lm 0.32.2` frente al checkpoint BF16 abliterated en tres conjuntos (WikiText-2 80x512, Chat 37x512 y Held-out 40x512). Los resultados de fidelidad se presentan en la seccion de benchmarks.

## Capacidades

- Generacion de texto conversacional en ingles (segun la model card, sin lista explicita de idiomas).
- Razonamiento y matematicas: el modelo base obtiene 66,34% en GSM8K (5-shot, strict) y 81,65% (flex); la variante uncensored mantiene 61,56% / 80,06%.
- Conocimiento general: 67,58% en MMLU (5-shot) en la variante uncensored.
- Seguimiento de instrucciones: 76,16% prompt strict y 83,09% instruction strict en IFEval (0-shot).
- Razonamiento de sentido comun: 61,86% en ARC-Challenge (25-shot) y 67,28% en HellaSwag (10-shot).
- Modo "thinking" desactivado en las evaluaciones publicadas (`thinking off`), lo que sugiere que el modelo base soporta un modo de razonamiento explicito.
- Comportamiento "uncensored": la abliteration reduce los rechazos ante peticiones sensibles.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Ejecucion local en Mac con Apple Silicon: el checkpoint MLX de 8 bits (8,40 GB) se carga con `mlx-lm` y permite generar texto en equipos con memoria unificada de 16 GB o superior, sin necesidad de GPU dedicada.
- Evaluacion de fidelidad de cuantizaciones: los datos de KL y acuerdo top-1 publicados permiten comparar 8-bit, 6-bit, 4-bit y 3-bit frente al BF16 y elegir el compromiso tamano/calidad adecuado para un despliegue concreto.
- Generacion de codigo y respuestas tecnicas en local: el modelo mantiene 67,58% en MMLU y 61,56% en GSM8K strict tras la abliteration, lo que lo hace util para asistentes de programacion o resolucion de problemas matematicos en entornos sin conexion.
- Aplicaciones de investigacion sobre alineacion y censura: al ser una variante abliterated con licencia MIT, es adecuada para estudiar el efecto de la abliteration sobre benchmarks (se observa una caida de 4,78 pp en GSM8K strict y una mejora de 0,94 pp en ARC-Challenge).
- Prototipado de chatbots conversacionales: el modelo esta etiquetado como `conversational` y `text-generation`, y la evaluacion en Chat (37x512) muestra un KL de 0,005645 y un acuerdo top-1 del 96,87% frente al BF16.
- Despliegue en pipelines de generacion de texto con requisitos de memoria estrictos: las variantes 4-bit (4,93 GB) y 3-bit (4,06 GB) del mismo autor permiten bajar el consumo a costa de una mayor divergencia (KL media de 0,050874 y 0,144959 respectivamente).
- Evaluacion comparativa de cuantizaciones en entornos de investigacion: el autor publica graficas de KL media y acuerdo top-1 por tamano de cuantizacion, utiles para reproducir experimentos con `mlx-lm 0.32.2`.

## Benchmarks y rendimiento

Fidelidad de la cuantizacion frente al checkpoint BF16 abliterated (medida con `mlx-lm 0.32.2`):

| Build | Tamano | WikiText-2 KL (top-1) | Chat KL (top-1) | Held-out KL (top-1) | KL media | Ans |
|---|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 8,40 GB | 0,011413 (95,60%) | 0,005645 (96,87%) | 0,008291 (95,41%) | 0,008450 | 6/7 |
| MLX 6-bit | 6,67 GB | 0,016500 (94,57%) | 0,008454 (96,27%) | 0,011021 (94,92%) | 0,011992 | 6/7 |
| MLX 4-bit | 4,93 GB | 0,072991 (88,75%) | 0,032449 (92,34%) | 0,047182 (89,97%) | 0,050874 | 6/7 |
| MLX 3-bit | 4,06 GB | 0,199801 (81,86%) | 0,097943 (87,61%) | 0,137134 (83,28%) | 0,144959 | 6/7 |

Capacidad frente al modelo base (evaluado con `lm-evaluation-harness` sobre vLLM, greedy, thinking off, `max_len=8192`, checkpoints BF16):

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 67,70% | 67,58% | -0,12 pp |
| GSM8K (5-shot) | Strict / Flex | 66,34% / 81,65% | 61,56% / 80,06% | -4,78 / -1,59 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 60,92% | 61,86% | +0,94 pp |
| HellaSwag (10-shot) | Acc (norm) | 67,51% | 67,28% | -0,23 pp |
| IFEval (0-shot) | Prompt / Inst strict | 75,05% / 82,73% | 76,16% / 83,09% | +1,11 / +0,36 pp |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 8,40 GB de pesos en 8 bits; se recomienda al menos 12-16 GB de memoria unificada en Apple Silicon para cargar el modelo con margen para el contexto.
- GPU recomendadas: hardware Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con memoria unificada suficiente. La libreria `mlx-lm` no esta pensada para GPU NVIDIA.
- Cabe en GPU consumer: si, en equipos Apple Silicon con 16 GB o mas de memoria unificada. No es ejecutable en GPUs NVIDIA mediante MLX.
- Opciones de despliegue: `mlx-lm` (unica libreria documentada). Ejemplo: `mlx_lm.generate --model hletrd/Ling-3.0-tiny-Uncensored-MLX-8bit --prompt "..."`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| hletrd/Ling-3.0-tiny-Uncensored-MLX-8bit | no disponible | no disponible | MIT | MLX safetensors 8-bit | Ficha actual; 8,40 GB |
| hletrd/Ling-3.0-tiny-Uncensored-MLX-6bit | no disponible | no disponible | MIT | MLX safetensors 6-bit | 6,67 GB; KL media 0,011992 |
| hletrd/Ling-3.0-tiny-Uncensored-MLX-4bit | no disponible | no disponible | MIT | MLX safetensors 4-bit | 4,93 GB; KL media 0,050874 |
| hletrd/Ling-3.0-tiny-Uncensored | no disponible | no disponible | MIT | BF16 (safetensors) | Checkpoint de referencia abliterated |
| inclusionAI/Ling-3.0-tiny | no disponible | no disponible | no disponible | no disponible | Modelo base original |

## Limitaciones y advertencias

- La abliteration reduce los rechazos ante peticiones sensibles, lo que puede aumentar el riesgo de generar contenido inapropiado o danino; no se documenta ninguna salvaguarda adicional.
- Caida de rendimiento en matematicas: GSM8K strict baja 4,78 pp respecto al modelo base (66,34% a 61,56%).
- La cuantizacion 8-bit introduce una divergencia media de KL de 0,008450 frente al BF16, con acuerdo top-1 entre 95,41% y 96,87% segun el conjunto.
- La model card no documenta los idiomas soportados; las evaluaciones publicadas estan en ingles.
- No se documenta la longitud de contexto del modelo; las evaluaciones usan `max_len=8192`, pero no se confirma que sea el maximo.
- El modelo esta empaquetado exclusivamente para `mlx-lm` en Apple Silicon; no se proporcionan pesos GGUF ni safetensors estandar para vLLM, llama.cpp o TGI.
- La licencia MIT permite uso comercial, pero el modelo base inclusionAI/Ling-3.0-tiny no documenta su licencia en la informacion disponible, por lo que conviene verificar la cadena de licencias antes de un uso comercial.
- No hay informacion sobre sesgos conocidos ni sobre el metodo exacto de abliteration aplicado.
- El recuento de parametros no esta verificado y no debe inferirse el tamano del modelo a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-8bit
- Modelo base abliterated: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored
- Modelo base original: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Variante MLX 6-bit: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-4bit
- Variante MLX 3-bit: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-3bit
- Benchmarks detallados: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-8bit/blob/main/BENCHMARKS.md
- Grafica KL media: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-8bit/resolve/main/accuracy-mean-kl-dark.png
- Grafica acuerdo top-1: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-8bit/resolve/main/accuracy-top1-dark.png
