# LTM-Lab/Qwen4-35B-A3B-FP8-MemoryV20-v5-Uncensored-PHOTON-ZX-v4

## Resumen
Qwen4-35B-A3B-FP8-MemoryV20-v5-Uncensored-PHOTON-ZX-v4 es un checkpoint publicado por LTM-Lab que parte del modelo base Qwen/Qwen4-35B-A3B (un MoE híbrido multimodal de 35B parámetros totales y 3B activos, según la nomenclatura del identificador) cuantizado a FP8. Sobre ese backbone congelado, el autor injerta un sidecar de razonamiento latente y profundidad recurrente de 4 flujos denominado ZX-Looped-Core v4.1, con 40.193.593 parámetros adicionales (76,66 MiB en BF16, el 0,115 % del total), más una memoria paramétrica continua V20-v5 y compresión jerárquica PHOTON de 16x.

El objetivo declarado es mejorar el razonamiento multi-paso y el seguimiento de instrucciones largas sin reentrenar el modelo base, mediante un codificador de contexto de doble banco (48 slots: 32 globales y 16 dedicados a la cola de la consulta), profundidad adaptativa por dificultad (T entre 2 y 3), búsqueda riemanniana de 4 niveles y un banco de planes estructurado de 12 slots con reparación mid-generation. Se distribuye con licencia Apache 2.0, pipeline image-text-to-text y soporte declarado para SGLang con contexto de 1M tokens en una única GPU Blackwell de 96 GB.

Es relevante ahora porque propone un patrón de adaptación ligera (sidecar de ~0,1 % de parámetros sobre un MoE congelado) orientado a despliegue en producción con vLLM/SGLang, e incluye un paper de auditoría y una imagen Docker pública. No obstante, el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validación por parte de la comunidad es inexistente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrido multimodal (backbone Qwen4-35B-A3B) + sidecar ZX-Looped-Core v4.1 de profundidad recurrente y razonamiento latente; tags: looped-transformer, latent-reasoning, zx-looped-core |
| Parametros totales | 35B en el backbone (según identificador) + 40.193.593 en el sidecar (0,115 %) |
| Parametros activos | 3B (según identificador A3B); no disponible el desglose oficial |
| Longitud de contexto | 1M tokens (declarado en la model card y en el runtime SGLang; 1.491.008 tokens de KV compartida) |
| Tipos de cuantizacion | FP8 (fp8_e4m3) en pesos y KV cache; el sidecar se publica en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers, custom_code); sidecar en modelo-zx-looped-core.safetensors |

## Arquitectura y entrenamiento
El backbone es un MoE multimodal de tipo Qwen4 con 35B parámetros totales y 3B activos, cuantizado a FP8 y mantenido congelado. Sobre él se injerta el sidecar ZX-Looped-Core v4.1, que opera en la capa L27 del backbone y consta de: (1) un codificador de contexto de doble banco con 48 slots (32 globales sobre prompt completo y parches ViT, 16 dedicados a los últimos min(S, 96) tokens) con 7,115M parámetros; (2) una cabeza de dificultad aprendida que enruta a profundidad T=2 o T=3 (early_exit_diff_t1 = 0.0, early_exit_diff_t2 = 0.015); (3) un crítico de valor y de incertidumbre epistémica/aleatórica con 4 cabezas compartidas (6,533M parámetros, u_tot = clip(1.40·u_epi + 0.15·u_alea, 0, 1)); (4) una búsqueda riemanniana asimétrica de 4 niveles con 8 operadores por nivel y asignación de pares antitéticos (128, 64, 40, 24), retracción geodésica sphere_exp y repulsión geodésica localizada (sigma_rep = 0.85); y (5) un banco de planes de 12 slots con 13,665M parámetros, buffer de steering CUDA-Graph de 12 KiB/req y 190 KiB/req de estado persistente.

El entrenamiento del sidecar se realizó con optimización conjunta de las 4 cabezas de valor y supervisión de incertidumbre aleatória; la model card no detalla el número de tokens de entrenamiento ni la composición del dataset. Se menciona un detector de conflictos con ventana EMA (alpha = 0.15), doble hit consecutivo (u > 0.40 o Δv > 0.35, cooldown = 1.280, máximo 2) y reparación en el slot 11 con rampa coseno de 16 pasos, que se suprime automáticamente en peticiones multimodales (refresh_interval = -1). El runtime SGLang incluye Paged QSA Triton prefill (reducción del 93,9 % de VRAM temporal pico a 1M de contexto: de 2,21 GB a 134 MB), NEXTN 3/1/4 CUDA Graphs, offload fijado de PLE (38,74 GB de pesos) y parsers qwen4 de tool calling y razonamiento.

## Capacidades
- Generación de texto y razonamiento multi-paso con profundidad adaptativa (T=2 para consultas triviales, T=3 para tareas de razonamiento).
- Razonamiento latente mediante el sidecar ZX-Looped-Core, sin llamadas a lm_head adicionales (0 llamadas declaradas).
- Procesamiento multimodal image-text-to-text (pipeline declarado), con parches ViT integrados en el banco global del codificador de contexto.
- Contexto largo de hasta 1M tokens con KV cache FP8 compartida (1.491.008 tokens).
- Soporte de tool calling y function calling mediante --tool-call-parser qwen4 en SGLang.
- Soporte de modo de razonamiento mediante --reasoning-parser qwen4 (etiquetas think).
- Memoria paramétrica continua V20-v5 y compresión jerárquica PHOTON de 16x.
- Modo "uncensored" declarado en el nombre del modelo (sin detalle de qué filtros se han eliminado).
- Capacidades multilingües: no disponible (idiomas no especificados).

## Casos de uso
- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1M tokens, y el banco de 16 slots dedicados a la cola de la consulta evita que documentos largos previos diluyan la instrucción final del usuario.
- Generación de código en producción: el soporte de tool calling y reasoning parser en SGLang permite integrarlo en pipelines de CI/CD con llamadas a herramientas y trazas de razonamiento separadas.
- Análisis de documentos extensos con imágenes: el pipeline image-text-to-text y el contexto de 1M tokens permiten procesar informes con figuras y tablas en una sola pasada, con el codificador de doble banco manteniendo las instrucciones finales.
- Razonamiento matemático y procedural: la profundidad adaptativa T=3 y la búsqueda riemanniana de 4 niveles están diseñadas para tareas de varios pasos; los benchmarks reportados incluyen AIME 24+25 y suites procedurales.
- Agentes multi-paso con memoria persistente: el estado persistente de 190 KiB/req y la memoria paramétrica V20-v5 permiten mantener contexto de trabajo entre pasos dentro de una sesión.
- Despliegue en una única GPU Blackwell de 96 GB: el runtime SGLang con offload de PLE (38,74 GB de pesos) y KV FP8 permite servir 1M de contexto sin clúster multi-GPU.
- Evaluación de razonamiento con incertidumbre calibrada: el crítico de 4 cabezas expone u_epi y u_tot, útil para enrutar consultas dudosas a revisión humana.

## Benchmarks y rendimiento
Los datos provienen de la evaluación del autor en una única RTX PRO 6000 Blackwell de 96 GB. Se comparan el backbone stock (N=0) y las versiones ZX-v4.0 y ZX-v4.1.

| Suite (política / grading) | n | Stock N=0 | ZX-v4.0 | ZX-v4.1 | Δ (pp) | W / L | McNemar p | Tok Δ / Trunc |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MMLU-Pro (xhigh, Final, strict) | 200 | 74,00 % (148) | 79,50 % (159) | 85,50 % (171) | +11,50 | +33 / -10 | 0,00061 | -42,7 % / 3→0 |
| MMLU-Pro (bare-letter normalized) | 200 | 84,50 % (169) | 83,00 % (166) | 87,50 % (175) | +3,00 | +12 / -6 | 0,2379 | -52,3 % med |
| AIME 24+25 (xhigh, Final 60 T3) | 60 | 78,33 % (47) | 86,67 % (52) | 81,67 % (49) | +3,33 | +8 / -6 | 0,7905 | -0,2 % / 6→5 |
| Route C Procedural (high, Final) | 110 | 64,55 % (71) | 55,45 % (61) | 65,45 % (72) | +0,91 (+10,0 vs v4.0) | +8 / -7 | 1,0000 | -2,7 % |
| Route C Calendar (high, Final) | 128 | 48,44 % (62) | 50,00 % (64) | 49,22 % (63) | +0,78 | +2 / -1 | 1,0000 | +0,7 % |
| Locked 4-Suite Final (strict) | 498 | 65,86 % (328) | 67,47 % (336) | 71,29 % (355) | +5,42 | +51 / -24 | 0,00244 | — |
| Locked 4-Suite Final (MMLU Norm) | 498 | 70,08 % (349) | 68,88 % (343) | 72,09 % (359) | +2,01 | +30 / -20 | 0,2026 | — |

Notas: solo MMLU-Pro strict y el agregado estricto de las 4 suites alcanzan significación estadística (p < 0,05) y con corrección de múltiples comparaciones la evidencia es débil. En AIME la v4.1 rinde por debajo de la v4.0 (81,67 % frente a 86,67 %). La model card menciona además una suite Hard Multi-CSP cuyo resultado no aparece completo en la información disponible. No se han publicado resultados de benchmarks independientes.

## Requisitos de hardware
- VRAM estimada para inferencia: el repo ocupa 62,6 GB; el runtime declara 38,74 GB de pesos con offload de PLE y 1.491.008 tokens de KV compartida en FP8. La VRAM total necesaria depende de la longitud de contexto efectiva y no está cuantificada en la información disponible.
- GPU recomendadas: RTX PRO 6000 Blackwell de 96 GB (única configuración validada por el autor para 1M de contexto). Para contextos menores, el tamaño de pesos sugiere GPUs de 80 GB (A100/H100) como mínimo razonable, aunque no hay datos publicados.
- Cabe en consumer GPU: no disponible; con 62,6 GB de repo y pesos FP8 de ~35B no es esperable que quepa en GPUs de consumo de 24 GB sin cuantización adicional no publicada.
- Opciones de despliegue: SGLang (imagen Docker lovewin10/sglang-v17:v20-qwen4-photon-zx-v4, digest sha256:4a80f5fb...); transformers con custom_code; el tag sglang está declarado. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card reporta reducciones de VRAM temporal pico (de 2,21 GB a 134 MB en prefill a 1M) y reducciones de tokens generados (-42,7 % en MMLU-Pro strict), pero no cifras de latencia o tokens/s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-FP8-MemoryV20-v5-Uncensored-PHOTON-ZX-v4 | 35B totales / 3B activos + 40,2M sidecar | 1M | 71,29 % en 4 suites strict (n=498, evaluación del autor) | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | 65,86 % en las mismas 4 suites (evaluación del autor) | no disponible | Hugging Face (referenciado como base_model) |
| ZX-v4.0 (versión previa del mismo sidecar) | 35B + sidecar v4.0 | no disponible | 67,47 % en 4 suites strict | no disponible | no disponible |
| Alternativas de la misma categoría (otros MoE ~30-40B) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con modelos de terceros no está disponible en la información proporcionada; la única referencia cuantitativa es frente al backbone stock y a la versión previa del propio sidecar.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles; el modelo se etiqueta como "uncensored" sin detallar qué comportamientos o filtros se han relajado, lo que supone un riesgo para despliegues con requisitos de moderación.
- Riesgo de alucinación: no cuantificado; el crítico de incertidumbre (u_epi = 0,0826 in-dist frente a 0,4232 OOD sintético) sugiere calibración razonable en distribución, pero no hay evaluación de alucinación.
- Limitaciones de contexto o idioma: los idiomas soportados no están disponibles; el contexto de 1M solo está validado en la configuración SGLang de 96 GB descrita.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo deriva de Qwen/Qwen4-35B-A3B cuya licencia no se detalla en la información disponible; conviene verificar la licencia del backbone antes de producción.
- Caveats de producción: evaluación realizada únicamente por el autor, con n pequeño (200 por suite, 60 en AIME) y sin validación independiente; solo dos comparaciones alcanzan significación estadística sin corrección múltiple; la v4.1 empeora frente a la v4.0 en AIME; el repositorio tiene 0 descargas y 0 likes; requiere custom_code en transformers y el runtime SGLang específico; el estado persistente de 190 KiB/req implica gestión de memoria por petición.
- El recuento de parámetros del backbone no está verificado por el autor (la información de Hugging Face lo advierte explícitamente).

## Enlaces
- Hugging Face: https://huggingface.co/LTM-Lab/Qwen4-35B-A3B-FP8-MemoryV20-v5-Uncensored-PHOTON-ZX-v4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper técnico (incluido en el repo): ZX_Looped_Core_Paper.pdf
- Imagen Docker SGLang: https://hub.docker.com/r/lovewin10/sglang-v17/tags (tag v20-qwen4-photon-zx-v4, digest sha256:4a80f5fb404ce214dae16b866891bc769f686c1d8f20a2ef03a31920930cecc8)
- Sidecar: model-zx-looped-core.safetensors (SHA-256: 7e76562034d40a534f144ff3e9195588166a469385512c9b37182ae398449222)
