# na-dev-12/Qwen3-0.6B-MLX-4bit-Calibrated

## Resumen

Qwen3-0.6B-MLX-4bit-Calibrated es una cuantización de 4 bits en formato MLX del modelo Qwen/Qwen3-0.6B, desarrollada por el usuario na-dev-12. Se trata de un checkpoint derivado que mantiene exactamente el mismo tamaño de tensores que mlx-community/Qwen3-0.6B-4bit (335.372.288 bytes, 704 tensores), entregando una calibración en dos etapas: un refit ALS sin datos y una fase de intercambio de grupos guiada por Hessian con refinamiento de sesgos. El objetivo es reducir la degradación introducida por la cuantización estándar round-to-nearest en un modelo pequeño (0,6B parámetros) pensado para ejecutarse en Apple Silicon.

El modelo resuelve un problema recurrente en la cuantización agresiva de modelos pequeños: la pérdida de fidelidad en tareas de formato estricto, extracción de entidades y razonamiento aritmético elemental. Según los datos publicados, reduce la perplejidad en WikiText-2 respecto a la versión estándar de mlx-community (31,647 frente a 33,044), aunque la referencia en BF16 se sitúa en 28,236, lo que indica que la cuantización sigue introduciendo una brecha apreciable. Es relevante para desarrolladores que necesitan ejecutar LLM en local, sin GPU dedicada, con mayor fiabilidad en tareas estructuradas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) |
| Parámetros totales | 0,6B (modelo base Qwen/Qwen3-0.6B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 4-bit affine, group_size 64 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (335,4 MB de payload tensorial, 704 tensores) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde al modelo base Qwen3-0.6B, un transformer decoder-only de 0,6B parámetros. El proceso de cuantización seguido por na-dev-12 consta de dos etapas deterministas y reproducibles:

1. **Etapa 1 (refit ALS sin datos):** sobre las 197 matrices cuantizadas, incluyendo `model.embed_tokens` (con pesos atados, 155,6M parámetros, 26,1% del total lógico), cada grupo de 64 elementos affine de 4 bits se refina con 4 pasos de mínimos cuadrados alternos, probando orientaciones BF16 de `+scale` y `-scale`.
2. **Etapa 2 (intercambio de grupos por Hessian y refinamiento de sesgos):** sobre las 196 proyecciones lineales del transformer, se acumulan matrices Gram de activaciones durante un forward pass en BF16 sobre 128 ventanas de 512 tokens de wikitext-2-raw-v1 (revisión fijada, seed 123, damping 0,02·media(diag(H))). Cada grupo elige entre el refit ALS de la etapa 1 y la rejilla nativa MLX 4-bit, con actualizaciones incrementales de gradiente, seguidas de una resolución cerrada de sesgo BF16 por grupo aceptada solo si reduce estrictamente la función objetivo de la capa.

Los pesos atados `model.embed_tokens` retienen únicamente la etapa 1 (sin intercambios de Hessian ni offsets de sesgo). No se indica en la información disponible si el modelo base se entrenó con RLHF o DPO.

## Capacidades

- Generación de texto en conversación multi-turno (pipeline text-generation, tags conversational).
- Razonamiento de sentido común (evaluado en ARC-Easy con cuatro formatos de plantilla).
- Manejo de formato JSON estricto sin bloques markdown en algunos casos (prompt `fmt_01`).
- Extracción de entidades (por ejemplo, direcciones de correo como `qa-team@example.org` en `ext_03`).
- Traducción y capacidades multilingües limitadas: en el corpus de auditoría se evalúan frases en español y japonés, aunque el propio modelo base no declara idiomas en la información disponible.
- Modo de razonamiento opcional (etiquetas think, controlado mediante `enable_thinking`), desactivado en la auditoría.
- Capacidad de agentes y tool calling: no disponible en la información proporcionada.
- Visión y audio: no disponibles.

## Casos de uso

- **Asistente local en Apple Silicon:** despliegue en portátiles Mac con chip M1/M2/M3/M4 ejecutando MLX nativo, con 335 MB de pesos, adecuado para tareas de clasificación, resumen y respuesta breve sin depender de red.
- **Aplicaciones de escritorio con requisitos de privacidad:** el modelo se ejecuta íntegramente en local, sin enviar datos a la nube, útil para procesar textos confidenciales de usuarios finales con latencia suficiente para interacción básica.
- **Extracción de datos estructurados de textos cortos:** en la auditoría mantiene la validez de JSON sin fences en el prompt `fmt_01` y la integridad de correos en `ext_03`, por lo que puede usarse en pipelines de scraping o normalización de registros donde el esquema sea simple.
- **Prototipado rápido de chatbots de nicho:** su tamaño permite iteraciones rápidas en local, probando prompts y evaluando respuestas antes de escalar a modelos mayores.
- **Fine-tuning ligero de tareas acotadas:** la licencia Apache 2.0 y el formato MLX permiten adaptarlo a tareas específicas con LoRA en Mac o en entornos Linux compatibles con MLX.
- **Evaluación comparativa de técnicas de cuantización:** el checkpoint va acompañado de un dataset de auditoría público y de un script reproductible, siendo útil como referencia para investigadores que quieran contrastar métodos de cuantización 4-bit.
- **Generación de textos cortos en aplicaciones embebidas:** por el reducido tamaño de payload (335 MB), encaja en demos, cuadernos y aplicaciones de escritorio donde no cabe un modelo de varios GB.

## Benchmarks y rendimiento

Los datos publicados en la auditoría comparan Calibrated 4-bit con BF16 y con mlx-community/Qwen3-0.6B-4bit:

| Benchmark | BF16 | Calibrated 4-bit | Community 4-bit |
|---|---|---|---|
| WikiText-2 test perplexity | 28,236 | 31,647 | 33,044 |
| ARC-Easy (bare, n=2.376) | no disponible | 1.165 | 960 |
| ARC-Easy (spaced) | no disponible | 1.298 | 1.148 |
| ARC-Easy (bold) | no disponible | 1.489 | 1.378 |
| ARC-Easy (glued, sin espacio) | no disponible | 1.245 | 1.072 |
| Lookup 4-locker (prose extraction) | 168/192 | 157/192 (81,8%) | 2/192 (1,0%) |
| Auditoría de 40 prompts (greedy) | 29/40 | 24/40 | 28/40 |
| Coincidencia textual exacta (40 prompts) | no disponible | 13/40 | 13/40 |

Reducción de perplejidad de Calibrated frente a Community: -0,04319 nats/token, IC 95% [-0,04777, -0,03863], menor en 56 de 60 artículos de test.

En la auditoría de 40 prompts se documentan regresiones concretas de Calibrated frente a BF16: alucinación de nombre de autor (`fact_03`), error en 37·24 (`math_01`, 928 frente a 888), pérdida de espacios tras comas (`fmt_02`), error en aritmética de problema verbal (`log_05`, 5 frente a 4), deriva en traducción español-inglés (`ml_02`) y pérdida de vocabulario japonés (`ml_04`).

## Requisitos de hardware

- **VRAM estimada:** el payload tensorial ocupa 335,4 MB; el fichero en disco, 335,45 MB. En Mac con MLX la memoria unificada necesaria para inferencia ronda 0,4-1 GB contando overhead de runtime y caché KV.
- **GPUs recomendadas:** Apple Silicon (familias M1, M2, M3, M4 y sus variantes Pro/Max/Ultra) al ser un checkpoint MLX; GPUs NVIDIA o AMD no son compatibles sin reconversión a otro formato.
- **Consumer GPU:** no aplica en el sentido tradicional de VRAM dedicada; cualquier Mac con Apple Silicon y al menos 8 GB de memoria unificada puede ejecutarlo. GPUs consumer tipo RTX 4090 no soportan MLX de forma nativa, requiriendo conversión a GGUF o safetensors.
- **Opciones de despliegue:** MLX (librería `mlx`/`mlx-lm`). vLLM, llama.cpp, Ollama y TGI no están soportados para MLX sin conversión previa.
- **Latencia y throughput:** no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad WikiText-2 | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3-0.6B-MLX-4bit-Calibrated | 0,6B | No disponible | 31,647 | Apache 2.0 | MLX safetensors 4-bit |
| mlx-community/Qwen3-0.6B-4bit | 0,6B | No disponible | 33,044 | Apache 2.0 | MLX safetensors 4-bit |
| Qwen/Qwen3-0.6B (BF16) | 0,6B | No disponible | 28,236 | Apache 2.0 | safetensors BF16 |

Los tres checkpoints comparten el mismo modelo base y licencia. La diferencia principal es el método de construcción de los pesos 4-bit y la fidelidad frente a BF16: Calibrated reduce la brecha en perplejidad y en tareas de extracción estructurada, pero no supera a BF16.

## Limitaciones y advertencias

- La cuantización 4-bit sigue introduciendo degradación medible: perplejidad 31,647 frente a 28,236 en BF16 y caída en la tasa de aciertos de la auditoría de 40 prompts (24/40 frente a 29/40).
- Alucinaciones documentadas: nombres propios inventados en `fact_03` (`Emily Jelena Austen` en lugar de `Jane Austen`).
- Errores aritméticos: fallo en multiplicaciones de dos dígitos (`math_01`) y en problemas verbales simples (`log_05`).
- Deriva en traducción y multilingüismo: fallo en `ml_02` (español) y `ml_04` (japonés), lo que desaconseja su uso como traductor fiable.
- Formato: pierde los espacios tras comas en listas (`fmt_02`).
- Escalas BF16 con signo: la etapa 1 puede generar escalas negativas, por lo que cargadores de terceros que asuman escalas estrictamente positivas en kernels affine de MLX podrían no interpretar los pesos correctamente.
- Licencia Apache 2.0 sin restricciones documentadas para uso comercial, pero conviene revisar la licencia del modelo base Qwen3-0.6B para términos adicionales del proyecto Qwen.
- No se proporciona longitud de contexto ni lista de idiomas soportados.
- En el tag `behavioral-audit` y el dataset companion, la auditoría se realizó sobre una batería fija de 40 prompts y no sustituye a una evaluación exhaustiva en producción.

## Enlaces

- Hugging Face: https://huggingface.co/na-dev-12/Qwen3-0.6B-MLX-4bit-Calibrated
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Checkpoint comunitario comparado: https://huggingface.co/mlx-community/Qwen3-0.6B-4bit
- Dataset de auditoría: https://huggingface.co/datasets/na-dev-12/format-vs-perplexity-qwen3-0.6b
- Script de recalibración: `audit/calibrate_reference.py` dentro del repositorio del modelo
- Repositorio wikitext-2-raw-v1: https://huggingface.co/datasets/Salesforce/wikitext
