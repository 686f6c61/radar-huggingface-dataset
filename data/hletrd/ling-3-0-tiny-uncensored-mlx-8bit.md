# hletrd/Ling-3.0-tiny-Uncensored-MLX-8bit

## Resumen

Ling-3.0-tiny-Uncensored-MLX-8bit es una cuantizacion en 8 bits del modelo hletrd/Ling-3.0-tiny-Uncensored, una variante "abliterated" (sin los filtros de rechazo habituales) del modelo inclusionAI/Ling-3.0-tiny. El trabajo lo publica el usuario hletrd en Hugging Face y esta empaquetado especificamente para mlx-lm, la libreria de inferencia de Apple Silicon. El repositorio ocupa 8,40 GB y emplea cuantizacion afín de 8 bits con `group_size=64` sobre todos los pesos cuantizables.

El modelo base es un transformer hibrido de tipo MoE con arquitectura `bailing_hybrid`, segun las etiquetas del repositorio. La cuantizacion busca preservar la fidelidad del BF16 original: segun mediciones del autor en mlx-lm 0.32.2, la divergencia KL media frente al BF16 es de 0,008450, con una tasa de coincidencia top-1 del 95,41% en WikiText-2 y del 96,87% en datos de chat.

Es relevante para desarrolladores que trabajan en Mac con Apple Silicon y necesitan un modelo conversacional sin censura con un compromiso razonable entre calidad y huella de memoria. El modelo no esta pensado para entornos CUDA: la libreria y los formatos son exclusivos del ecosistema MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE (etiqueta `bailing_hybrid`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion proporcionada (en evaluaciones del autor se uso `max_len=8192`) |
| Tipos de cuantizacion | 8 bits afín, `group_size=64` (repo alternativo en 6, 4 y 3 bits) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX, libreria `mlx-lm`) |

## Arquitectura y entrenamiento

La arquitectura base declarada es `bailing_hybrid`, una variante de transformer hibrido con mezcla de expertos (MoE), segun las etiquetas del repositorio. El modelo original sobre el que se construye es inclusionAI/Ling-3.0-tiny. No se han publicado en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion (RLHF/DPO) del modelo original.

El paso "uncensored" o "abliterated" consiste en una modificacion de los pesos que elimina la direccion de rechazo aprendida durante el ajuste, de modo que el modelo deja de producir respuestas de negativa sistematicas ante peticiones sensibles. La cuantizacion a 8 bits es una conversion puramente de precision, sin reentrenamiento: el autor compara el resultado contra el checkpoint BF16 abliterated. Las metricas de calidad de la cuantizacion se midieron en mlx-lm 0.32.2 sobre WikiText-2 (80 secuencias de 512 tokens), un conjunto de chat (37x512) y un conjunto held-out (40x512).

## Capacidades

- Generacion de texto y conversacion multi-turno (`pipeline_tag: text-generation`, `conversational`).
- Razonamiento y resolucion de problemas matematicos basicos (GSM8K estricto 61,56% en BF16).
- Seguimiento de instrucciones en formato estricto (IFEval prompt strict 76,16% en BF16).
- Conocimiento general amplio (MMLU 5-shot 67,58% en BF16).
- Comportamiento sin filtros de rechazo ("uncensored"/"abliterated"), orientado a usos sin negativas sistematicas.
- Compatibilidad con `mlx-lm` y su CLI `mlx_lm.generate`.
- No hay informacion sobre tool calling, function calling, capacidades de agentes, vision ni audio en la informacion proporcionada.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el modelo esta cuantizado en 8 bits con MLX y corre directamente con `mlx_lm.generate --model hletrd/Ling-3.0-tiny-Uncensored-MLX-8bit`, lo que permite ejecutar un modelo conversacional de ~8,4 GB de pesos en ordenadores personales Apple sin dependencia de CUDA.
- Prototipado de chatbots sin restricciones tematicas: la variante abliterated no genera respuestas de negativa sistematicas, lo que resulta util para investigacion sobre seguridad, evaluacion de filtros o generacion de contenido en dominios donde los modelos alineados rechazan peticiones legítimas.
- Generacion de codigo en tareas de desarrollo asistido: el modelo conserva el rendimiento base en conocimiento e instrucciones (MMLU y IFEval sin degradacion apreciable respecto al base), por lo que sirve para completions y explicaciones de fragmentos de codigo en un entorno de escritorio.
- Evaluacion comparativa de cuantizaciones: el autor publica metricas KL y top-1 entre las versiones de 8, 6, 4 y 3 bits, lo que permite usar este repositorio como referencia para estudios acerca de hasta que punto baja la precision en modelos MoE hibridos.
- Investigacion sobre desalineacion: la tabla de "Capability vs base" (MMLU, GSM8K, ARC, HellaSwag, IFEval) permite comparar directamente el impacto del proceso de ablation sobre las capacidades del modelo inclusionAI/Ling-3.0-tiny, material util para articulos sobre tecnicas "abliterated".
- Generacion de texto en escenarios con poca memoria: al poder reducirse a variantes de 4 o 3 bits (4,93 GB y 4,06 GB respectivamente), el modelo puede adaptarse a limites de memoria mas estrictos, sacrificando precision KL segun los datos del autor.
- Razonamiento con ventana amplia: las evaluaciones del autor usan `max_len=8192`, lo que indica que el modelo soporta al menos esa longitud de contexto en practicas de evaluacion, util para conversaciones largas en local.

## Benchmarks y rendimiento

Calidad de la cuantizacion (divergencia KL y coincidencia top-1 frente al checkpoint BF16 abliterated; mlx-lm 0.32.2):

| Build | Tamano | WikiText-2 KL (top-1) | Chat KL (top-1) | Held-out KL (top-1) | Mean KL |
|---|---:|---:|---:|---:|---:|
| MLX 8-bit | 8,40 GB | 0,011413 (95,60%) | 0,005645 (96,87%) | 0,008291 (95,41%) | 0,008450 |
| MLX 6-bit | 6,67 GB | 0,016500 (94,57%) | 0,008454 (96,27%) | 0,011021 (94,92%) | 0,011992 |
| MLX 4-bit | 4,93 GB | 0,072991 (88,75%) | 0,032449 (92,34%) | 0,047182 (89,97%) | 0,050874 |
| MLX 3-bit | 4,06 GB | 0,199801 (81,86%) | 0,097943 (87,61%) | 0,137134 (83,28%) | 0,144959 |

Capacidad frente al modelo base (lm-evaluation-harness, vLLM, greedy, thinking off, `max_len=8192`, checkpoints BF16):

| Tarea | Metrica | Base (inclusionAI/Ling-3.0-tiny) | Uncensored (hletrd) | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 67,70% | 67,58% | -0,12 pp |
| GSM8K (5-shot) | Strict / Flex | 66,34% / 81,65% | 61,56% / 80,06% | -4,78 / -1,59 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 60,92% | 61,86% | +0,94 pp |
| HellaSwag (10-shot) | Acc (norm) | 67,51% | 67,28% | -0,23 pp |
| IFEval (0-shot) | Prompt / Inst strict | 75,05% / 82,73% | 76,16% / 83,09% | +1,11 / +0,36 pp |

No se publican benchmarks propios del repositorio MLX 8-bit (MMLU, HumanEval, GSM8K, etc.) sobre la version cuantizada. Las tablas anteriores provienen de mediciones del autor del repositorio.

## Requisitos de hardware

- Inferencia solo en Apple Silicon: el repositorio usa la libreria `mlx` y requiere macOS con chip Apple (M1, M2, M3, M4 o superiores) para ejecutarse con `mlx-lm`. No es compatible con CUDA ni con CPUs x86 sin adaptacion.
- Memoria: el repo ocupa 8,40 GB de pesos en safetensors; se necesita disponibilidad de memoria unificada suficiente para cargar los pesos mas la cache KV. Con 32 GB de memoria unificada hay margen comodo; con 16 GB la variante 8-bit puede ir justa, y conviene valorar las versiones 6, 4 o 3 bits del autor.
- Variantes con menor huella: 6,67 GB (6 bits), 4,93 GB (4 bits) y 4,06 GB (3 bits), segun la tabla publicada.
- Despliegue: `mlx-lm` (`pip install -U mlx-lm`, `mlx_lm.generate`). No se menciona soporte en vLLM, llama.cpp, Ollama ni TGI para este repositorio; las evaluaciones de capacidad del base se hicieron con vLLM sobre BF16, no sobre la version MLX 8-bit.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- El conteo de descargas actual es de 199, con 0 likes.

## Comparativa con modelos similares

| Modelo | Tamano aproximado | Formato | Lente/contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---|---|---|---|---|
| Ling-3.0-tiny-Uncensored-MLX-8bit (este repo) | 8,40 GB | MLX safetensors, 8 bits | MLX (Apple Silicon) | KL medio 0,008450 vs BF16 | MIT | Hugging Face |
| Ling-3.0-tiny-Uncensored-MLX-6bit | 6,67 GB | MLX safetensors, 6 bits | MLX | KL medio 0,011992 | MIT | Hugging Face |
| Ling-3.0-tiny-Uncensored-MLX-4bit | 4,93 GB | MLX safetensors, 4 bits | MLX | KL medio 0,050874 | MIT | Hugging Face |
| Ling-3.0-tiny-Uncensored-MLX-3bit | 4,06 GB | MLX safetensors, 3 bits | MLX | KL medio 0,144959 | MIT | Hugging Face |
| inclusionAI/Ling-3.0-tiny (base oficial) | no disponible | BF16 | Compatible con vLLM | MMLU 67,70%, GSM8K 66,34% strict | no disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- La variante "uncensored"/"abliterated" elimina los filtros de rechazo por diseño, lo que la hace inapropiada para productos expuestos a usuarios finales sin una capa adicional de moderacion.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el modelo procede de una base "tiny" con MMLU 67,58%, lo que implica conocimientos limitados en comparacion con modelos de parametros mayores.
- No se publican los idiomas soportados en la informacion proporcionada; no se puede asumir cobertura multilingue amplia.
- El proceso de cuantizacion 8-bit con `group_size=64` introduce divergencia KL de 0,008450 en media, con perdida minima (top-1 de 95,41% en held-out); en las variantes de 4 y 3 bits la perdida crece notablemente.
- La licencia MIT permite uso comercial, pero no hay informacion sobre las restricciones ni el origen de datos del modelo base inclusionAI/Ling-3.0-tiny.
- Ejecucion limitada a `mlx` y Apple Silicon; no existe soporte que se conozca en este repositorio para GPUs NVIDIA, AMD o entornos Linux con CUDA.
- No hay datos sobre tool calling, function calling ni soporte de agentes en la informacion proporcionada.
- La model card no detalla proveedor de datos, procedimiento de ablation ni evaluacion de seguridad residual.

## Enlaces

- Repositorio principal: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored
- Modelo oficial del que deriva el base: inclusionAI/Ling-3.0-tiny (referenciado en la model card)
- Variante 6-bit: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-6bit
- Variante 4-bit: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-4bit
- Variante 3-bit: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-3bit
- BENCHMARKS.md: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-8bit/blob/main/BENCHMARKS.md
- Grafica KL media: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-8bit/resolve/main/accuracy-mean-kl-dark.png
- Grafica top-1: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-8bit/resolve/main/accuracy-top1-dark.png
- Licencia: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-8bit/blob/main/LICENSE
- NOTICE: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-8bit/blob/main/NOTICE
