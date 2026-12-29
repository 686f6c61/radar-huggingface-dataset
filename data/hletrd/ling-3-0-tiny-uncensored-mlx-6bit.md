# hletrd/Ling-3.0-tiny-Uncensored-MLX-6bit

## Resumen
Ling-3.0-tiny-Uncensored-MLX-6bit es una cuantización de 6 bits en formato MLX del modelo hletrd/Ling-3.0-tiny-Uncensored, una variante "abliterated" (sin censura) del modelo base inclusionAI/Ling-3.0-tiny. Lo publica el usuario hletrd en Hugging Face y está pensado para su uso con la librería mlx-lm en hardware Apple Silicon. La arquitectura declarada en las etiquetas es `bailing_hybrid` con mezcla de expertos (MoE), y el repositorio ocupa 6,7 GB.

El modelo resuelve el problema de ejecutar en local, con memoria limitada, una variante sin restricciones de contenido de un modelo MoE híbrido, manteniendo una fidelidad alta respecto al checkpoint BF16 del que parte. Es relevante porque la cuantización de 6 bits con `group_size=64` logra una divergencia KL media de 0,011992 frente al modelo sin cuantizar, muy inferior a la de las variantes de 4 y 3 bits, con un tamaño que cabe en equipos de consumo con memoria unificada.

La ficha se centra en la build MLX de 6 bits; los datos de entrenamiento, longitud de contexto y número de parámetros del modelo base no se detallan en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE híbrida (`bailing_hybrid`), según etiquetas del repositorio |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible (arquitectura MoE declarada) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 6 bits (`group_size=64`, afin de grupo) en expertos enrutados y atención; 8 bits (`group_size=64`) en expertos compartidos, capa 0, embeddings y `lm_head` |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX) |
| Librería | mlx-lm |
| Tamaño del repositorio | 6,7 GB (6,67 GB) |
| Pipeline | text-generation |
| Modelo base | hletrd/Ling-3.0-tiny-Uncensored |

## Arquitectura y entrenamiento
La model card identifica el modelo como una cuantización MLX de 6 bits del checkpoint hletrd/Ling-3.0-tiny-Uncensored, que a su vez deriva de inclusionAI/Ling-3.0-tiny. Las etiquetas indican una arquitectura `bailing_hybrid` con mezcla de expertos (MoE), aunque la información disponible no detalla la proporción de capas, el número de expertos ni la dimensión del modelo.

El esquema de cuantización aplica 6 bits con `group_size=64` en afin de grupo a los expertos enrutados y a las capas de atención, y 8 bits con `group_size=64` a los expertos compartidos, la capa 0, los embeddings y `lm_head`. Según la model card, el checkpoint derivado se evaluó frente al BF16 del modelo abliterated; no se especifican los datos de entrenamiento originales (tokens, composición del dataset ni si hubo RLHF o DPO) ni los detalles del proceso de abliteración.

## Capacidades
- Generación de texto y conversación multi-turno (`pipeline_tag: text-generation`, etiqueta `conversational`).
- Razonamiento y matemáticas evaluados en benchmarks: MMLU, GSM8K, ARC-Challenge, HellaSwag y IFEval (según la model card).
- Variante "uncensored/abliterated": reduce los rechazos del modelo base, con un impacto medido de -0,12 pp en MMLU y -4,78 pp en GSM8K estricto.
- Ejecución local con mlx-lm en Apple Silicon mediante `mlx_lm.generate`.
- Seguimiento de instrucciones evaluado con IFEval (prompt/inst strict 76,16 % / 83,09 % en el checkpoint uncensored BF16).
- Soporte de tool calling, agentes o visión: no disponible en la información proporcionada.

## Casos de uso
- Inferencia local en Mac con memoria unificada: el build de 6 bits ocupa 6,67 GB y se ejecuta con `mlx_lm.generate`, por lo que permite desplegar un MoE híbrido sin GPU dedicada.
- Prototipado de asistentes conversacionales sin filtros: el modelo uncensored evita rechazos en dominios sensibles (seguridad, análisis de contenido), útil para investigación interna.
- Evaluación de cuantización: sirve para comparar fidelidad frente al BF16 con las métricas de KL publicadas (WikiText-2, Chat y Held-out) y elegir entre builds de 3, 4, 6 y 8 bits.
- Clasificación y puntuación de texto con peticiones MMLU/ARC: el checkpoint uncensored mantiene e incluso mejora ligeramente ARC-Challenge (+0,94 pp) respecto al base.
- Generación y resumen de documentos en pipelines de investigación: se puede integrar en scripts locales de mlx-lm con prompts largos, aunque el contexto real no está documentado.
- Agentes de código en local: la model card incluye un "Slowstart for humans" y un prompt para agentes de programación que lanzan el modelo directamente en mlx-lm; útil para pruebas de tooling y automatización en macOS.

## Benchmarks y rendimiento
Fidelidad de cuantización frente al checkpoint BF16 abliterated (medida en `mlx-lm 0.32.2`, WikiText-2 80×512, Chat 37×512, Held-out 40×512):

| Build | Tamaño | WikiText-2 KL (top-1) | Chat KL (top-1) | Held-out KL (top-1) | Mean KL |
|---|---:|---:|---:|---:|---:|
| MLX 8-bit | 8,40 GB | 0,011413 (95,60 %) | 0,005645 (96,87 %) | 0,008291 (95,41 %) | 0,008450 |
| **MLX 6-bit** | 6,67 GB | 0,016500 (94,57 %) | 0,008454 (96,27 %) | 0,011021 (94,92 %) | 0,011992 |
| MLX 4-bit | 4,93 GB | 0,072991 (88,75 %) | 0,032449 (92,34 %) | 0,047182 (89,97 %) | 0,050874 |
| MLX 3-bit | 4,06 GB | 0,199801 (81,86 %) | 0,097943 (87,61 %) | 0,137134 (83,28 %) | 0,144959 |

Capacidad frente al modelo base `inclusionAI/Ling-3.0-tiny` (lm-evaluation-harness, vLLM, greedy, "thinking off", max_len=8192, checkpoints BF16):

| Tarea | Métrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 67,70 % | 67,58 % | -0,12 pp |
| GSM8K (5-shot) | Strict / Flex | 66,34 % / 81,65 % | 61,56 % / 80,06 % | -4,78 / -1,59 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 60,92 % | 61,86 % | +0,94 pp |
| HellaSwag (10-shot) | Acc (norm) | 67,51 % | 67,28 % | -0,23 pp |
| IFEval (0-shot) | Prompt / Inst strict | 75,05 % / 82,73 % | 76,16 % / 83,09 % | +1,11 / +0,36 pp |

## Requisitos de hardware
- VRAM/memoria unificada estimada: 6,67 GB de pesos en 6 bits, a los que hay que sumar la caché KV y el overhead de mlx-lm; el tamaño total depende del contexto, no disponible.
- Hardware recomendado: Apple Silicon con al menos 16 GB de memoria unificada para el build de 6 bits; las builds de 4 bits (4,93 GB) y 3 bits (4,06 GB) están pensadas para equipos con menos memoria, según la model card.
- GPU dedicadas (NVIDIA A100, H100, RTX 4090): no aplica directamente, el formato MLX está orientado a mlx-lm; para su uso en vLLM u otros servidores habría que partir del checkpoint BF16 del modelo base.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate`), con cuantizaciones alternativas del mismo autor en 3, 4 y 8 bits; Ollama/llama.cpp no ofrecen este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Cuantización | Tamaño | Fidelidad (Mean KL) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Ling-3.0-tiny-Uncensored-MLX-6bit | 6 bits g64 | 6,67 GB | 0,011992 | MIT | Hugging Face, mlx-lm |
| Ling-3.0-tiny-Uncensored-MLX-8bit | 8 bits g64 | 8,40 GB | 0,008450 | MIT | Hugging Face, mlx-lm |
| Ling-3.0-tiny-Uncensored-MLX-4bit | 4 bits g64 | 4,93 GB | 0,050874 | MIT | Hugging Face, mlx-lm |
| Ling-3.0-tiny-Uncensored (BF16) | BF16 | No disponible | Referencia | MIT | Hugging Face, vLLM |

No se han identificado en la información proporcionada modelos comparables de otros desarrolladores de la misma categoría.

## Limitaciones y advertencias
- Es una cuantización: introduce divergencia respecto al BF16 (Mean KL 0,011992 en 6 bits; 94,57 % de acierto top-1 en WikiText-2).
- Variante "abliterated/uncensored": elimina filtros de seguridad del modelo base, por lo que puede generar contenido sensible sin restricciones; requiere supervisión en producción.
- Pérdida de rendimiento en matemáticas frente al base: -4,78 pp en GSM8K estricto.
- Contexto, número de parámetros, idiomas y datos de entrenamiento no documentados en la información disponible.
- Formato y librería limitados a MLX/mlx-lm, orientado a Apple Silicon; no es directamente portable a servidores NVIDIA.
- Las builds de 4 y 3 bits están por debajo de 4,5 bpw y solo se recomiendan para entornos con memoria limitada.
- Licencia MIT: permite uso comercial con atribución, pero conviene revisar el archivo NOTICE del repositorio.
- Los recuentos de descargas (426) y likes (0) son bajos, lo que reduce la evidencia comunitaria sobre su estabilidad.

## Enlaces
- Hugging Face: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-6bit
- Modelo base: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored
- Variante 8 bits: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-8bit
- Variante 4 bits: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-4bit
- Variante 3 bits: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-3bit
- Benchmarks de cuantización: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-6bit/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-6bit/blob/main/LICENSE
- Aviso legal: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-6bit/blob/main/NOTICE
- Modelo original: https://huggingface.co/inclusionAI/Ling-3.0-tiny
