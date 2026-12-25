# hletrd/Ling-3.0-tiny-Uncensored-MLX-3bit

## Resumen

Ling-3.0-tiny-Uncensored-MLX-3bit es una cuantización a 3 bits en formato MLX del modelo hletrd/Ling-3.0-tiny-Uncensored, una variante "abliterated" (sin los mecanismos de rechazo habituales) del modelo Ling-3.0-tiny de inclusionAI. Está pensado para ejecutarse en Apple Silicon mediante la librería `mlx-lm`, y reduce el peso del checkpoint a 4,06 GB frente a los 8,40 GB de la versión MLX de 8 bits, lo que permite cargarlo en equipos con memoria unificada limitada.

El modelo base emplea una arquitectura híbrida `bailing_hybrid` con mezcla de expertos (MoE), según las etiquetas del repositorio. La cuantización aplica 3 bits con `group_size=64` (affine) a los expertos enrutados, la atención y los expertos compartidos, mientras que la capa 0, los embeddings y `lm_head` se mantienen en 8 bits también con `group_size=64`.

Su relevancia actual radica en que permite probar un modelo MoE de tipo híbrido sin censura en portátiles Apple con recursos moderados, a costa de una pérdida notable de fidelidad frente al BF16 de referencia (KL medio de 0,145 frente a 0,0084 en 8 bits).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE (`bailing_hybrid`, `custom_code`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (evaluaciones con `max_len=8192`) |
| Tipos de cuantizacion | 3-bit affine `group_size=64` en expertos enrutados, atención y expertos compartidos; 8-bit affine `group_size=64` en capa 0, embeddings y `lm_head` |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors en formato MLX (`mlx-lm`) |

## Arquitectura y entrenamiento

El checkpoint deriva de inclusionAI/Ling-3.0-tiny mediante una variante abliterated (hletrd/Ling-3.0-tiny-Uncensored) y posteriormente cuantizada en MLX. Las etiquetas indican una arquitectura `bailing_hybrid` con capas de mezcla de expertos: los expertos enrutados se cuantizan a 3 bits, mientras que los expertos compartidos, la atención, los embeddings, la capa 0 y la cabeza de salida reciben mayor precisión (8 bits en el caso de embeddings y `lm_head`).

La model card documenta la evaluación de la variante uncensored frente al modelo base en BF16 con `lm-evaluation-harness` (vLLM, greedy, modo thinking desactivado, `max_len=8192`). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se empleó RLHF o DPO en el modelo original.

## Capacidades

- Generación de texto conversacional (`pipeline_tag: text-generation`, etiqueta `conversational`).
- Razonamiento y matemáticas de nivel medio: GSM8K flex del 80,06 % en la variante uncensored BF16.
- Conocimiento general: MMLU 5-shot del 67,58 % en la variante uncensored.
- Seguimiento de instrucciones: IFEval inst strict del 83,09 % en la variante uncensored.
- Comportamiento sin censura ("abliterated"): el modelo no incorpora los rechazos estándar del modelo original.
- Cuantización optimizada para Apple Silicon (Metal/MLX).

## Casos de uso

- Generación de texto en local en Mac: uso interactivo con `mlx_lm.generate` sobre equipos Apple con memoria unificada limitada, aprovechando el tamaño de 4,06 GB.
- Prototipado de aplicaciones conversacionales sin censura: pruebas de red teaming, análisis de contenido sensible y evaluación de sesgos que requieren respuestas sin rechazos automáticos.
- Evaluación comparativa de cuantizaciones: referencia para medir la degradación KL de 3 bits frente a 4, 6 y 8 bits sobre WikiText-2, chat y held-out.
- Investigación en mecánica interpretativa: estudio de los efectos de la abliteration sobre las respuestas del modelo, comparando base e uncensored en MMLU, GSM8K y ARC.
- Inferencia offline en portátiles: despliegue sin GPU dedicada ni conexión a red usando `mlx-lm`.
- Banco de pruebas de MoE híbridos: experimentación con arquitecturas `bailing_hybrid` y enrutado de expertos en entornos de desarrollo con recursos acotados.

## Benchmarks y rendimiento

Comparativa de cuantizaciones del mismo modelo (mlx-lm 0.32.2 frente a BF16 abliterated):

| Build | Tamano | KL WikiText-2 (top-1) | KL Chat (top-1) | KL Held-out (top-1) | KL medio | Ans |
|---|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 8,40 GB | 0,011413 (95,60 %) | 0,005645 (96,87 %) | 0,008291 (95,41 %) | 0,008450 | 6/7 |
| MLX 6-bit | 6,67 GB | 0,016500 (94,57 %) | 0,008454 (96,27 %) | 0,011021 (94,92 %) | 0,011992 | 6/7 |
| MLX 4-bit | 4,93 GB | 0,072991 (88,75 %) | 0,032449 (92,34 %) | 0,047182 (89,97 %) | 0,050874 | 6/7 |
| MLX 3-bit | 4,06 GB | 0,199801 (81,86 %) | 0,097943 (87,61 %) | 0,137134 (83,28 %) | 0,144959 | 6/7 |

Capacidad frente al modelo base (BF16, vLLM, greedy, thinking desactivado, `max_len=8192`):

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 67,70 % | 67,58 % | -0,12 pp |
| GSM8K (5-shot) | Strict / Flex | 66,34 % / 81,65 % | 61,56 % / 80,06 % | -4,78 / -1,59 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 60,92 % | 61,86 % | +0,94 pp |
| HellaSwag (10-shot) | Acc (norm) | 67,51 % | 67,28 % | -0,23 pp |
| IFEval (0-shot) | Prompt / Inst strict | 75,05 % / 82,73 % | 76,16 % / 83,09 % | +1,11 / +0,36 pp |

## Requisitos de hardware

- Peso del checkpoint: 4,06 GB en disco y en memoria al cargar el modelo.
- Requiere Apple Silicon con MLX; no es un formato portable a CUDA sin conversión previa.
- Con 4,06 GB de pesos, el modelo cabe en Mac con 8 GB de memoria unificada siempre que se limite el contexto y se cierre el resto de aplicaciones; 16 GB o más ofrecen un margen cómodo.
- Herramienta de despliegue: `mlx-lm` (probado con la versión 0.32.2).
- Latencia y throughput: no disponibles.
- No se ha verificado el recuento de parámetros del repositorio.

## Comparativa con modelos similares

| Modelo | Tamano | Formato | Precisión | KL medio vs BF16 | Licencia |
|---|---:|---|---|---:|---|
| Ling-3.0-tiny-Uncensored MLX 3-bit | 4,06 GB | MLX | 3-bit/8-bit mixta | 0,144959 | MIT |
| Ling-3.0-tiny-Uncensored MLX 4-bit | 4,93 GB | MLX | 4-bit | 0,050874 | MIT |
| Ling-3.0-tiny-Uncensored MLX 6-bit | 6,67 GB | MLX | 6-bit | 0,011992 | MIT |
| Ling-3.0-tiny-Uncensored MLX 8-bit | 8,40 GB | MLX | 8-bit | 0,008450 | MIT |

## Limitaciones y advertencias

- Pérdida de calidad notable: el KL medio de 0,145 frente a 0,0084 en 8 bits supone una degradación clara; la coincidencia top-1 en WikiText-2 cae al 81,86 %. El propio autor recomienda 4 bits o más si hay memoria suficiente.
- Modelo abliterated: se han eliminado los mecanismos de rechazo, por lo que puede generar contenido ofensivo, peligroso o inapropiado sin advertencia.
- Sesgos potenciales: al no haber pasado por un对齐 de seguridad estándar, los sesgos del modelo original permanecen sin mitigación documentada.
- Riesgo de alucinación: no se han publicado métricas específicas de factualidad.
- Idiomas soportados: no documentados.
- Contexto máximo: no se indica en la model card; las evaluaciones usan `max_len=8192`.
- Licencia MIT: permite uso comercial, pero el formato MLX limita el despliegue a Apple Silicon.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-3bit
- Modelo base (uncensored): https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored
- Modelo original: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Versiones MLX alternativas: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-8bit , https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-6bit , https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-4bit
- Benchmark detallado: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-3bit/blob/main/BENCHMARKS.md
- Repositorio `mlx-lm`: https://github.com/ml-explore/mlx-lm
