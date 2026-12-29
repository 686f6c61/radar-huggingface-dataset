# hletrd/Ling-3.0-tiny-Uncensored-MLX-3bit

## Resumen

Ling-3.0-tiny-Uncensored-MLX-3bit es una cuantización de 3 bits en formato MLX del modelo hletrd/Ling-3.0-tiny-Uncensored, una variante "abliterated" (sin los mecanismos de rechazo típicos de los modelos alineados) de inclusionAI/Ling-3.0-tiny. El repositorio lo publica el usuario hletrd y está pensado para ejecutarse con la librería `mlx-lm` de Apple en hardware Apple Silicon, con un tamaño de pesos de 4,06 GB para los archivos cuantizados y un tamaño total de repositorio de 4,1 GB.

La arquitectura es `bailing_hybrid` con capas MoE (mixture of experts), según las etiquetas del autor, e incorpora un proceso de "abliteración" que elimina las direcciones de rechazo del modelo base. El interés principal es que permite desplegar un modelo de tipo MoE híbrido con 3 bits de cuantización (grupo de 64) en equipos con memoria unificada limitada, a costa de una degradación medible de la fidelidad respecto al modelo en BF16 (KL medio de 0,145 frente a 0,008 del MLX 8-bit).

La relevancia ahora viene de su uso en entornos macOS/Apple Silicon con memoria restringida: el paquete sigue una escalera de cuantización completa (8, 6, 4 y 3 bits) con métricas de divergencia KL públicas, lo que permite elegir el equilibrio memoria/calidad con datos objetivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | bailing_hybrid con MoE (según etiquetas del autor) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3-bit MLX con group_size 64 (expertos ruteados y atención en 3-bit g64 affine; expertos compartidos, layer 0, embeddings y `lm_head` en 8-bit g64 affine) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), `custom_code`, compatible con `mlx-lm` |
| Tamano de pesos cuantizados | 4,06 GB |
| Tamano del repositorio | 4,1 GB |
| Modelo base | hletrd/Ling-3.0-tiny-Uncensored (relación: quantized) |
| Biblioteca | mlx (`mlx-lm`) |
| Descargas / likes | 449 / 0 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `bailing_hybrid` de attire/capa híbrida indicada en las etiquetas del autor, con mezcla de expertos (MoE) y capas de atención. No se dispone de información sobre el número exacto de capas, dimensión oculta, número de expertos ruteados/compartidos ni sobre el número de tokens de entrenamiento, composición del dataset, ni si se aplicó RLHF o DPO. El autor tampoco documenta el método exacto de abliteración empleado más allá de la etiqueta "abliterated".

Sí se documenta la receta de cuantización: los expertos ruteados y la atención se cuantizan a 3 bits con `group_size=64` en formato affine, mientras que los expertos compartidos, la capa 0, los embeddings y el `lm_head` se mantienen en 8 bits g64 affine. Esta separación busca preservar la calidad en las partes más sensibles del modelo (embeddings y proyección de salida) mientras se reduce agresivamente el resto. El paquete viene acompañado de una familia completa de cuantizaciones (8, 6, 4 y 3 bits) con métricas de divergencia KL medidas en `mlx-lm 0.32.2`.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`).
- Razonamiento y matemáticas con "thinking off" en las evaluaciones publicadas (GSM8K strict/flex 61,56 %/80,06 % en BF16).
- Seguimiento de instrucciones: IFEval prompt strict 76,16 % e inst strict 83,09 % en el modelo uncensored BF16.
- Conocimiento general: MMLU 5-shot 67,58 %, ARC-Challenge 25-shot 61,86 %, HellaSwag 10-shot 67,28 % (modelo BF16).
- Ausencia de mecanismos de rechazo (abliterated/uncensored), lo que amplía el rango de respuestas no filtradas.
- Capacidades multilingües: no disponible.
- Tool calling, uso de agentes, visión o audio: no disponible en la información proporcionada.
- Nota: estas capacidades están medidas sobre el checkpoint BF16 uncensored, no sobre la cuantización de 3 bits.

## Casos de uso

- **Inferencia local en Mac con memoria limitada**: con 4,06 GB de pesos en 3-bit, el modelo cabe en equipos Apple Silicon de 8-16 GB de memoria unificada, permitiendo generación de texto sin GPU dedicada y sin salida a la nube.
- **Prototipado de aplicaciones conversacionales con `mlx-lm`**: el quickstart de una línea (`mlx_lm.generate`) permite validar prompts y flujos de chat en local antes de llevar la lógica a producción o a un modelo mayor.
- **Evaluación de calidad frente a cuantización**: el repositorio publica KL y top-1 agreement por nivel de cuantización, por lo que es útil como caso de estudio para decidir cuánta pérdida de fidelidad se tolera en un despliegue concreto.
- **Investigación sobre efectos de la abliteración**: al incluir comparativas del modelo base frente a la variante uncensored (MMLU -0,12 pp, GSM8K -4,78 pp en strict, ARC-Challenge +0,94 pp), sirve para estudios de re-alineación y sus costes de rendimiento.
- **Generación de contenidos sin filtros de moderación**: en entornos controlados (por ejemplo, investigación de seguridad o redacción creativa con temáticas sensibles), la variante u ncensored permite explorar respuestas que los modelos alineados rechazarían.
- **Pipelines de CI para validación de cuantizaciones**: los scripts de medición de KL/top-1 sobre WikiText-2, Chat y Held-out permiten integrar chequeos automáticos de regresión de cuantización en un flujo de publicación de modelos.
- **Despliegue como backend de texto para experimentos de agentes en local**: el paquete está orientado a ejecutarse vía `mlx-lm`, que puede invocarse desde scripts y agentes locales de código, aunque no se documenta soporte formal de tool calling.

## Benchmarks y rendimiento

El autor publica dos bloques de resultados. El primero compara niveles de cuantización MLX frente al BF16 abliterado, medido en `mlx-lm 0.32.2` sobre WikiText-2 (80x512), Chat (37x512) y Held-out (40x512):

| Build | Tamano | WikiText-2 KL (top-1) | Chat KL (top-1) | Held-out KL (top-1) | KL medio |
|---|---:|---:|---:|---:|---:|
| MLX 8-bit | 8,40 GB | 0,011413 (95,60 %) | 0,005645 (96,87 %) | 0,008291 (95,41 %) | 0,008450 |
| MLX 6-bit | 6,67 GB | 0,016500 (94,57 %) | 0,008454 (96,27 %) | 0,011021 (94,92 %) | 0,011992 |
| MLX 4-bit | 4,93 GB | 0,072991 (88,75 %) | 0,032449 (92,34 %) | 0,047182 (89,97 %) | 0,050874 |
| **MLX 3-bit** | **4,06 GB** | **0,199801 (81,86 %)** | **0,097943 (87,61 %)** | **0,137134 (83,28 %)** | **0,144959** |

El segundo compara el modelo BF16 base (`inclusionAI/Ling-3.0-tiny`) con la variante uncensored (`hletrd/Ling-3.0-tiny-Uncensored`), evaluado con `lm-evaluation-harness` sobre vLLM, greedy, thinking off y `max_len=8192`:

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 67,70 % | 67,58 % | -0,12 pp |
| GSM8K (5-shot) | Strict / Flex | 66,34 % / 81,65 % | 61,56 % / 80,06 % | -4,78 / -1,59 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 60,92 % | 61,86 % | +0,94 pp |
| HellaSwag (10-shot) | Acc (norm) | 67,51 % | 67,28 % | -0,23 pp |
| IFEval (0-shot) | Prompt / Inst strict | 75,05 % / 82,73 % | 76,16 % / 83,09 % | +1,11 / +0,36 pp |

No hay benchmarks de tareas específicas (HumanEval, por ejemplo) ni resultados medidos directamente sobre la cuantización de 3 bits, salvo las métricas de divergencia KL anteriores.

## Requisitos de hardware

- **Memoria**: los pesos de la cuantización de 3 bits ocupan 4,06 GB; con cache KV y overhead de ejecución se recomienda al menos 8 GB de memoria unificada en Apple Silicon, y 16 GB para margen con contextos largos.
- **Hardware objetivo**: Apple Silicon (M1/M2/M3/M4 y variantes Pro/Max/Ultra), por el uso de `mlx`. No está pensado para GPU NVIDIA ni AMD.
- **Consumer GPU**: no aplica en el sentido habitual; cabe en Mac de gama entrada con 8 GB de memoria unificada. En GPUs NVIDIA no hay soporte nativo de MLX.
- **Opciones de despliegue**: `mlx-lm` (release 0.32.2 fue el usado en las mediciones), con ejecución local vía CLI (`mlx_lm.generate`) o API Python. No se documenta vLLM, llama.cpp, Ollama ni TGI para este formato.
- **Latencia y throughput**: no disponibles; el autor no publica medidas de tokens por segundo.
- **Requisitos de software**: Python con `mlx-lm` actualizado (`pip install -U mlx-lm`), y `custom_code` activado en caso de carga con bibliotecas de Hugging Face.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.0-tiny-Uncensored-MLX-3bit (este) | no disponible (MoE híbrido) | no disponible | KL medio 0,145 frente a BF16 (top-1 81-88 %) | MIT | Hugging Face, formato MLX |
| hletrd/Ling-3.0-tiny-Uncensored-MLX-4bit | no disponible | no disponible | KL medio 0,051 (top-1 89-92 %) | MIT | Hugging Face |
| hletrd/Ling-3.0-tiny-Uncensored-MLX-8bit | no disponible | no disponible | KL medio 0,0085 (top-1 95-97 %) | MIT | Hugging Face |
| hletrd/Ling-3.0-tiny-Uncensored (BF16) | no disponible | no disponible | MMLU 67,58 %; GSM8K 61,56 % strict | MIT | Hugging Face |
| inclusionAI/Ling-3.0-tiny (base BF16) | no disponible | no disponible | MMLU 67,70 %; GSM8K 66,34 % strict | no disponible | Hugging Face |

La comparativa más directa es dentro de la propia familia de cuantizaciones: la versión 3-bit sacrifica en torno a 10-14 puntos porcentuales de acuerdo top-1 frente a la de 8-bit en intercambio por la mitad de tamaño (4,06 GB frente a 8,40 GB). El modelo uncensored apenas pierde en MMLU (-0,12 pp) respecto al base, pero cae 4,78 pp en GSM8K strict.

## Limitaciones y advertencias

- **Pérdida de calidad notable en 3-bit**: el KL medio de 0,144959 y un acuerdo top-1 de 81,86 % en WikiText-2 suponen una degradación sustancial; el propio autor marca los builds de 4-bit y 3-bit como "below 4.5 bpw; intended for memory-limited setups".
- **Efectos de la abliteración**: eliminar los mecanismos de rechazo puede aumentar la probabilidad de respuestas dañinas, sesgadas o no seguras; el modelo no tiene salvaguardas estándar.
- **Pérdida en razonamiento matemático**: GSM8K strict cae 4,78 pp frente al base, lo que indica un impacto concreto de la abliteración en tareas de razonamiento aritmético.
- **Riesgo de alucinación**: no hay evaluación específica de veracidad o factualidad; al tratarse de una cuantización agresiva, el riesgo es mayor que en BF16.
- **Sesgos**: no se documenta ningún análisis de sesgo ni composición del dataset de entrenamiento.
- **Idiomas**: no se especifican idiomas soportados; la evaluación pública es en inglés (WikiText-2, MMLU, HellaSwag, ARC, GSM8K, IFEval).
- **Contexto**: no se documenta la longitud máxima; las evaluaciones de capacidad usan `max_len=8192`, pero no se confirma como contexto nativo del modelo.
- **Restricción de plataforma**: el formato MLX solo se ejecuta en Apple Silicon; no es portable a CUDA sin reconversión.
- **Código personalizado**: el repositorio necesita `custom_code` (arquitectura `bailing_hybrid`), lo que implica revisar el código antes de usarlo en producción.
- **Licencia MIT**: permite uso comercial sin restricciones, con la obligación estándar de mantener el aviso de copyright; no hay restricciones adicionales documentadas para uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-3bit
- Modelo base (uncensored): https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored
- Modelo original: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Cuantización MLX 8-bit: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-8bit
- Cuantización MLX 6-bit: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-6bit
- Cuantización MLX 4-bit: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-4bit
- Informe de benchmarks: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-3bit/blob/main/BENCHMARKS.md
- Gráfico de KL medio: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-3bit/resolve/main/accuracy-mean-kl-dark.png
- Gráfico de acuerdo top-1: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-3bit/resolve/main/accuracy-top1-dark.png
- Licencia: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-3bit/blob/main/LICENSE
- Aviso: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-3bit/blob/main/NOTICE
