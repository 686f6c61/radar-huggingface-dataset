# lixdj/pingshui-gpt

## Resumen

Pingshui-GPT es una familia de modelos GPT a nivel de carácter, entrenados desde cero en PyTorch puro para la generación de poesía clásica china (shi y song ci) con estricto cumplimiento de la prosodia Pingshui. Lo desarrolla el autor independiente lixdj (repositorio GitHub `saudademjj/pingshui-gpt`) y su versión principal, `v20_ultra_gspo_r1`, es un transformer con mezcla de expertos (MoE) de 185,14 M de parámetros totales y aproximadamente 102 M activos. No se apoya en ningún modelo base externo: el entrenamiento parte de 321.015 poemas y ci desduplicados, equivalentes a 22,35 M de caracteres.

El problema que aborda es muy específico: generar poemas que respeten las reglas de rima y tono del sistema Pingshui (8.079 entradas en su tabla de rimas), algo que los LLM generalistas fallan de forma sistemática. Para ello combina atención diferencial con GQA, MoE de grano fino inspirado en DeepSeek-V3, un módulo mHC de cuatro flujos, memoria Engram de bigramas clásicos y decodificación restringida por reglas.

Es relevante ahora porque demuestra que un modelo pequeño, entrenado desde cero y alineado con RL puramente por reglas (GKD, DPO, DAPO, GSPO), puede superar el 90 % de cumplimiento estricto de prosodia en shi y el 71,88 % en 16 cipai de song ci, con una huella de 715 MB en FP32. La familia incluye además variantes densas compactas (29,4 M y 132,5 M) aptas para CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con MoE de grano fino (2+8 expertos), Diff-Gated-GQA, mHC de 4 flujos y Engram de bigramas |
| Parametros totales | 185,14 M (checkpoint `v20_ultra_gspo_r1`); variantes de 29,39 M, 103,16 M, 132,52 M y 150,78 M |
| Parametros activos | ~102 M (solo en la variante MoE de 185,14 M) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en FP32 y BF16) |
| Idiomas soportados | chino clásico (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (sin pickle, con checksums SHA256SUMS.txt) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only a nivel de carácter con vocabulario de 11.137 caracteres (`tokenizer_v10.json`). La variante principal incorpora mezcla de expertos de grano fino con 2 expertos compartidos y 8 enrutados, atención diferencial con GQA, un módulo mHC (multi-head composition) de cuatro flujos inspirado en Birkhoff y una memoria Engram de bigramas clásicos con doble hash. Usa RoPE para posiciones, SwiGLU en las FFN y optimizador Muon con programación WSD.

El entrenamiento parte de 321.015 poemas y ci desduplicados (22,35 M de caracteres) sin modelo base externo. La alineación es un pipeline por etapas: destilación GKD desde un ensemble de 5 profesores, DPO con decodificación v3, DAPO quirúrgico y GSPO a nivel de secuencia con recompensa puramente por reglas (Qwen3 como referencia de formato). El resultado es un modelo que aprende la prosodia como restricción dura, no como estilo. La decodificación restringida con reranking (N=5) eleva el cumplimiento hasta el 100 % en 6 de 6 pruebas del conjunto de evaluación.

## Capacidades

- Generación de shi regulado (五绝, 七绝, 五律, 七律) y gushi con cumplimiento estricto de rima y tono Pingshui.
- Generación de song ci en 16 cipai distintos, con plantillas de patrón por cipai.
- Decodificación restringida por reglas prosódicas (`pingshui_table.json`, 8.079 entradas) y reranking con N=5.
- Alineación por RL con recompensa basada en reglas (sin RLHF humano).
- Modelo a nivel de carácter: no requiere tokenizador BPE y maneja directamente caracteres clásicos.
- No soporta tool calling, function calling, agentes, visión, audio ni modo thinking.
- Capacidades multilingües limitadas al chino clásico; no se declara soporte de chino moderno ni de otras lenguas.

## Casos de uso

- Generación asistida de poesía clásica: el modelo produce shi y ci que respetan la tabla Pingshui, útil para editores, docentes y creadores que necesitan borradores formalmente correctos antes de la revisión humana.
- Herramientas educativas de prosodia: integrado en un corrector o tutor que valida rima y tono de composiciones de estudiantes, usando la tabla Pingshui como referencia y el modelo como generador de contraejemplos.
- Aplicaciones lúdicas y de entretenimiento: generadores de pareados, juegos de composición poética o bots de temática clásica donde el cumplimiento formal es el principal criterio de calidad.
- Investigación en constrained decoding: banco de pruebas reproducible para comparar decodificación libre frente a decodificación restringida y reranking en un dominio con reglas verificables.
- Estudio de alineación por RL con recompensas simbólicas: el pipeline GKD → DPO → DAPO → GSPO sobre un dominio con recompensa determinista sirve como caso de estudio de RL verificable.
- Despliegue en CPU y entornos con recursos limitados: la variante `v11_sm_grpo` de 29,39 M (115 MB en FP32) permite generar shi con 93,5 % de cumplimiento estricto en hardware sin GPU.
- Filtrado y curación de corpus poéticos: usar el modelo como scorer de prosodia para detectar poemas mal etiquetados o corruptos en bases de datos de poesía clásica.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados de forma independiente). Conjunto: Pingshui Strict Prosody (200 shi + 64 song ci).

| Metrica | Modelo / configuracion | Valor |
|---|---|---|
| Strict Shi (%) | v20-Ultra | 90,0 |
| Out-of-Rhyme (%) | v20-Ultra | 1,5 |
| Inner Tone (%) | v20-Ultra | 98,94 |
| Song Ci 16-Cipai (%) | v20-Ultra | 71,88 |
| Song Ci 12-Consistent (%) | v20-Ultra | 95,83 |
| Cilin Zhengyun | v20-Ultra | 0,8181 |
| Decode v3 R_rule | v20-Ultra | 0,9995 |
| Holdout PPL | v20-Frontier | 33,44 |
| Strict Shi (%) | v11 29M CPU | 93,5 |
| Strict Shi (%) | v12 103M | 89,5 |

## Requisitos de hardware

- VRAM estimada: el checkpoint principal ocupa 715 MB en FP32, por lo que cabe holgadamente en cualquier GPU consumer con 2 GB o más; la variante BF16 de 132,52 M ocupa 274 MB.
- GPU recomendadas: no se requieren GPU de datacenter; una RTX 3060, RTX 4060 o superior es más que suficiente. En A100/H100 el modelo estaría infrautilizado.
- CPU: la variante `v11_sm_grpo` (29,39 M, 115 MB) está pensada para inferencia instantánea en CPU.
- Opciones de despliegue: PyTorch nativo (librería declarada); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pingshui-GPT v20 | 185,14 M (~102 M activos) | no disponible | Poesía clásica china con prosodia Pingshui | MIT | Hugging Face + GitHub |
| Pingshui-GPT v11 | 29,39 M | no disponible | Poesía clásica china, CPU | MIT | Hugging Face + GitHub |
| Modelos comparables de poesía clásica | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos de la misma categoría (generación de poesía clásica china con prosodia restringida) para establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Dominio muy restringido: solo chino clásico y solo poesía (shi y ci); no es un modelo de propósito general.
- Los benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false` en el model-index).
- Riesgo de alucinación léxica: puede introducir caracteres o combinaciones poco frecuentes en el corpus, aunque la decodificación restringida mitiga parte del problema.
- El cumplimiento del 71,88 % en 16 cipai deja margen de error notable; el 100 % solo se alcanza con decodificación restringida y reranking N=5.
- No se documenta la longitud de contexto máxima, lo que limita el uso en tareas de contexto largo.
- No soporta tool calling, agentes, visión ni otras modalidades.
- Licencia MIT: permite uso comercial, pero conviene revisar los derechos sobre el corpus de entrenamiento (poesía clásica en dominio público, aunque la procedencia exacta de la recopilación no se detalla).
- El tamaño del repo (3,5 GB) incluye múltiples checkpoints; no todos son necesarios para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lixdj/pingshui-gpt
- Repositorio GitHub: https://github.com/saudademjj/pingshui-gpt
- Última release: https://github.com/saudademjj/pingshui-gpt/releases/latest
- Informe v20 Frontier: benchmarks/V20_FRONTIER_REPORT.md (en el repositorio)
- Workflow CI: https://github.com/saudademjj/pingshui-gpt/actions/workflows/ci.yml
