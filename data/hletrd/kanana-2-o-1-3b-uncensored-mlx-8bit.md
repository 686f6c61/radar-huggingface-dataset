# hletrd/kanana-2-o-1.3b-Uncensored-MLX-8bit

## Resumen

`hletrd/kanana-2-o-1.3b-Uncensored-MLX-8bit` es una cuantizacion en 8 bits del modelo `hletrd/kanana-2-o-1.3b-Uncensored`, una variante sin censura de `kakaocorp/kanana-2-o-1.3b`, un modelo de generacion de texto de 1.3 mil millones de parametros con soporte bilingue coreano-ingles. La cuantizacion esta realizada especificamente para MLX, el framework de Apple Silicon, con un tamano de grupo de 64 y pesos de 8 bits tanto en el cuerpo del transformer como en `embed_tokens` y `lm_head`.

El modelo resuelve el problema de ejecutar un LLM de 1.3B en hardware Apple con un equilibrio entre calidad y huella de memoria: el checkpoint ocupa 1.55 GB y mantiene una divergencia KL media de 0.001771 frente al modelo en BF16, con una tasa de acuerdo top-1 superior al 97% en los conjuntos de evaluacion WikiText-2, Chat y un conjunto bilingue de held-out.

Es relevante porque demuestra que la cuantizacion 8-bit en MLX para modelos pequenos puede preservar practicamente la calidad del original, mientras que las variantes de 4 bits o menos degradan notablemente el rendimiento (KL media de 0.044819 en 4-bit y 0.250833 en 3-bit). La variante "Uncensored" elimina las restricciones de rechazo del modelo base, manteniendo un impacto minimo en benchmarks estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (etiqueta `step3p5` en los tags del repositorio) |
| Parametros totales | 1.3B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la evaluacion de capability usa `max_len=8192`) |
| Tipos de cuantizacion | MLX 8-bit, group_size=64; `embed_tokens` y `lm_head` a 8-bit |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | kanana-open-license (Kanana Open License Agreement) |
| Formato de pesos | safetensors (formato MLX) |
| Tamano del repositorio | 1.5 GB (checkpoint de 1.55 GB) |
| Libreria | mlx, mlx-lm >= 0.31.3 |
| Modelo base | hletrd/kanana-2-o-1.3b-Uncensored |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de 1.3B parametros, derivado de `kakaocorp/kanana-2-o-1.3b` y posteriormente ajustado por el autor `hletrd` para eliminar los mecanismos de rechazo (variante "Uncensored"). Los tags del repositorio incluyen `step3p5`, que sugiere una arquitectura tipo Step-3.5, aunque la model card no detalla la arquitectura interna ni el proceso de entrenamiento.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, la presencia de RLHF/DPO ni innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.). La unica informacion sobre el proceso de ajuste es la comparativa de capacidad frente al modelo base, que muestra cambios minimos en MMLU (-0.06 pp), ARC-Challenge (-1.02 pp), HellaSwag (+0.02 pp) e IFEval (-1.80 pp en instrucciones estrictas), con una mejora notable en GSM8K (+5.38 pp en modo estricto, +3.87 pp en flexible). Esto sugiere que el ajuste "uncensored" no degrada de forma significativa las capacidades generales del modelo base.

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Razonamiento y matematicas: GSM8K 5-shot con 14.40% estricto y 55.34% flexible en la variante "Uncensored" (frente a 9.02% / 51.48% del base).
- Conocimiento general: MMLU 5-shot con 54.03% de precision.
- Razonamiento comun: HellaSwag 10-shot con 54.38% y ARC-Challenge 25-shot con 47.27%.
- Seguimiento de instrucciones: IFEval 0-shot con 73.75% en prompt estricto y 81.29% en instrucciones estrictas.
- Modo "sin censura": elimina los rechazos del modelo base, lo que permite generar contenido que el modelo original bloquearia.
- No se menciona soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Asistente conversacional local en Mac con Apple Silicon: el checkpoint de 1.55 GB cabe en memoria unificada y se ejecuta con `mlx-lm`, permitiendo conversaciones multi-turno sin conexion a la nube.
- Generacion de texto bilingue coreano-ingles en aplicaciones de escritorio: el modelo esta entrenado para ambos idiomas y puede usarse en interfaces de chat o generacion de contenido en coreano e ingles.
- Prototipado rapido de aplicaciones de IA generativa en entornos de desarrollo con macOS: al ser una cuantizacion MLX, se integra directamente con `mlx-lm` y permite iterar sin depender de GPUs dedicadas.
- Investigacion sobre cuantizacion y evaluacion de calidad: el repositorio incluye datos detallados de KL divergence y top-1 agreement por tamano de cuantizacion (8, 6, 4 y 3 bits) utiles para estudiar el impacto de la cuantizacion en modelos pequenos.
- Generacion de contenido sin restricciones de rechazo: la variante "Uncensored" es adecuada para casos donde se requiere que el modelo no aplique filtros de contenido, como investigacion sobre sesgos o generacion creativa sin censura.
- Evaluacion comparativa de modelos base: el modelo sirve como referencia para comparar el efecto del ajuste "uncensored" frente al base `kakaocorp/kanana-2-o-1.3b` en tareas estandar (MMLU, GSM8K, ARC, HellaSwag, IFEval).
- Despliegue en entornos con memoria limitada: la cuantizacion 8-bit reduce la huella a 1.55 GB, lo que permite ejecutar el modelo en dispositivos con poca memoria unificada.

## Benchmarks y rendimiento

### Calidad de cuantizacion (frente a MLX BF16)

| Build | Tamano | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | Mean KL | Ans |
|---|---:|---|---|---|---:|---:|
| **MLX 8-bit** | 1.55 GB | 0.002152 / 97.51% | 0.001334 / 98.17% | 0.001827 / 97.69% | 0.001771 | 6/7 |
| MLX 6-bit | 1.27 GB | 0.005247 / 95.83% | 0.004215 / 96.86% | 0.005333 / 96.11% | 0.004932 | 6/7 |
| MLX 4-bit | 0.98 GB | 0.042427 / 88.96% | 0.039666 / 90.67% | 0.052364 / 88.43% | 0.044819 | 6/7 |
| MLX 3-bit | 0.84 GB | 0.229463 / 75.38% | 0.226546 / 77.77% | 0.296489 / 74.37% | 0.250833 | 7/7 |

### Capacidad frente al modelo base (BF16, transformers, greedy, max_len=8192)

| Task | Metric | Base | Uncensored | Delta |
|---|---|---:|---:|---|
| MMLU (5-shot) | Accuracy | 54.09% | 54.03% | -0.06 pp |
| GSM8K (5-shot) | Strict / Flex | 9.02% / 51.48% | 14.40% / 55.34% | +5.38 / +3.87 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 48.29% | 47.27% | -1.02 pp |
| HellaSwag (10-shot) | Acc (norm) | 54.36% | 54.38% | +0.02 pp |
| IFEval (0-shot) | Prompt / Inst strict | 77.08% / 83.09% | 73.75% / 81.29% | -3.33 / -1.80 pp |

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: 1.55 GB para el checkpoint 8-bit, mas overhead de ejecucion (la model card indica un tamano de 1.55 GB para el build 8-bit).
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra), ya que el modelo usa MLX, el framework de Apple para Apple Silicon.
- Cabe en GPU consumer: si, en cualquier Mac con Apple Silicon con al menos 4 GB de memoria unificada disponible; tambien en GPUs dedicadas si se convierte a otro formato, aunque el repositorio solo distribuye pesos MLX.
- Opciones de despliegue: `mlx-lm >= 0.31.3` (comando `python -m mlx_lm generate --model hletrd/kanana-2-o-1.3b-Uncensored-MLX-8bit --prompt "..."`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este checkpoint concreto.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | GSM8K | Licencia | Formato |
|---|---|---:|---:|---:|---|---|
| hletrd/kanana-2-o-1.3b-Uncensored-MLX-8bit | 1.3B | no disponible | 54.03% (5-shot) | 14.40% / 55.34% (5-shot) | kanana-open-license | MLX safetensors |
| kakaocorp/kanana-2-o-1.3b (base) | 1.3B | no disponible | 54.09% (5-shot) | 9.02% / 51.48% (5-shot) | no disponible en la informacion | no disponible en la informacion |
| hletrd/kanana-2-o-1.3b-Uncensored-MLX-6bit | 1.3B | no disponible | no disponible | no disponible | kanana-open-license | MLX safetensors (1.27 GB) |
| hletrd/kanana-2-o-1.3b-Uncensored-MLX-4bit | 1.3B | no disponible | no disponible | no disponible | kanana-open-license | MLX safetensors (0.98 GB) |

## Limitaciones y advertencias

- La variante "Uncensored" elimina los mecanismos de rechazo del modelo base, lo que puede generar contenido inapropiado, ofensivo o peligroso sin filtros; no es adecuada para aplicaciones de cara al publico sin moderacion adicional.
- El modelo solo soporta coreano e ingles; no se garantiza un rendimiento correcto en otros idiomas.
- La longitud de contexto no esta documentada en la model card; la evaluacion usa `max_len=8192`, pero no se confirma que ese sea el limite real del modelo.
- La licencia `kanana-open-license` es una licencia personalizada ("other"); es necesario revisar el acuerdo completo (LICENSE, AIHUB_DATASETS.md, NOTICE) antes de usar el modelo en produccion o con fines comerciales.
- La cuantizacion 8-bit introduce una degradacion minima pero medible frente a BF16 (KL media 0.001771, top-1 agreement 97.51%-98.17%); las variantes de 4-bit o menos degradan notablemente la calidad y no se recomiendan salvo en entornos con memoria muy limitada.
- El modelo esta distribuido exclusivamente en formato MLX, por lo que no se puede ejecutar directamente en GPUs NVIDIA o entornos Linux sin conversion previa.
- El recuento de parametros (1.3B) proviene del nombre del modelo y no ha sido verificado; no se debe inferir el tamano de los pesos ni la VRAM a partir de el.
- Riesgo de alucinacion inherente a modelos de 1.3B parametros; el rendimiento en tareas de conocimiento (MMLU 54%) y matematicas (GSM8K estricto 14.40%) es limitado en comparacion con modelos de mayor tamano.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-8bit
- Modelo base (Uncensored): https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored
- Modelo original: https://huggingface.co/kakaocorp/kanana-2-o-1.3b
- Variante MLX 6-bit: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-4bit
- Variante MLX 3-bit: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-3bit
- BENCHMARKS.md: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-8bit/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-8bit/blob/main/accuracy-by-size.csv
- LICENSE: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-8bit/blob/main/LICENSE
- AIHUB_DATASETS.md: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-8bit/blob/main/AIHUB_DATASETS.md
- NOTICE: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-8bit/blob/main/NOTICE
