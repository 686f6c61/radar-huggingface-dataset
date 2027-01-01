# FabrykaAI/Slayer2B-R-SFT

## Resumen

Slayer2B-R-SFT es un modelo de lenguaje de 1.740.959.269 parámetros (embeddings atados) publicado por FabrykaAI como release experimental de investigación. Parte de Slayer 1.12 (20 capas, 948M de parámetros) y aplica un *depth up-scaling* de 20 a 38 capas insertando 18 copias con proyecciones de salida a cero, seguido de un *continued pre-training* (CPT) de 485,5M de tokens y un SFT pequeño de 274 conversaciones. El objetivo del experimento era comprobar si ese crecimiento barato de profundidad, con un CPT de "reparación" corto, mejoraba al modelo en el panel de agentes e instruction-following del autor; según sus propias métricas, no lo hace.

El modelo usa una arquitectura tipo transformer decoder con 38 capas, dimensión 2048, 16 cabezas de atención y 4 cabezas KV (GQA), SwiGLU con factor ×2.667, RMSNorm, RoPE con θ=4e6, QK-norm y *value residual*. Su ventana de contexto es de 32.768 tokens y emplea el tokenizador Slayer v6 (32.768 tokens). Está entrenado principalmente en polaco e inglés (pl, en), con licencia Apache-2.0.

Es relevante ahora únicamente como referencia metodológica y negativa: documenta con detalle y coste real (unos 101 USD de GPU en la nube) un caso de *depth up-scaling* que no supera a su control de 20 capas más allá del ruido estadístico, y advierte explícitamente de un fallo grave de generación (repetición en bucle y eco del prompt en 53 de 60 respuestas de IFEVAL-PL). El propio autor pide no desplegarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder con depth up-scaling (20 → 38 capas), d=2048, 16 heads / 4 KV heads (GQA), SwiGLU (×2.667), RMSNorm, RoPE θ=4e6, QK-norm, value residual |
| Parametros totales | 1.740.959.269 (embeddings atados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | no disponible (export publicado en float32; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | polaco (pl), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, export en float32, `head.weight` atado a `tok.weight`); tamaño del repo 7,0 GB |

Aclaración adicional del modelo: el formato de chat es ChatML con *tool calls* al estilo Hermes (formateador Slayer). No es una arquitectura de Hugging Face `transformers`: la carga requiere el código de modelo distribuido junto con los pesos (`train_gpt_ref_r23.py`, `load_slayer.py`). El export verificado produce logits idénticos (máx. |Δ| = 0) al checkpoint de entrenamiento.

## Arquitectura y entrenamiento

El punto de partida es Slayer 1.12 `step-04630`, de 20 capas y 948M de parámetros. Se aplica un *depth up-scaling* que preserva la función: tras cada uno de los bloques originales 1–18 (indexados desde 0; los bloques 0 y 19 quedan sin duplicar) se inserta una copia del bloque con sus proyecciones de salida (`attn.proj`, `mlp.down`) inicializadas a cero, de modo que cada bloque nuevo suma exactamente 0 al *residual stream* y el modelo de 38 capas computa la misma función que el de 20. Los bloques nuevos ocupan índices pares (2, 4, …, 36). El método sigue LLaMA Pro (Wu et al., 2024, arXiv:2401.02415).

El CPT emplea un paquete de 517,8M tokens (`cpt112b`, semilla 20261225) del que se pasa una vez por los primeros 485,5M. Mezcla de tokens de entrenamiento: FinePDFs PL 18,3%, Project Gutenberg 16,5%, arXiv math 14,4%, FineWeb-2 PL 12,3%, DOAB 11,2%, Stack-Edu Python 10,1%, FineMath 7,4%, FineWeb-Edu 7,4% y tareas de lógica en polaco 2,4%. Higiene de datos: *allow-list* de licencias por fuente, PII enmascarada con etiquetas y descontaminación de 13-gramas contra los conjuntos de evaluación. Entrenamiento: 463 pasos de 1.048.576 tokens (32 × 32.768, acumulación de gradiente 4), optimizador Muon (lr 0,02) para matrices más AdamW (lr 6e-4 → 6e-5), *schedule* WSD con 46 pasos de calentamiento y 20% de decaimiento, *weight decay* 0,1, *clip* 1,0 y *activation checkpointing*. Hardware: 8× NVIDIA H200 en *spot*, aproximadamente 3,3 h de reloj, con una preempción y reanudación desde el paso 368 (la reanudación reprodujo la pérdida del paso 380 a 4 dígitos). La *validation loss* bajó de 1,9583 (paso 46) a 1,9407 (paso 460), casi toda la caída en la fase de decaimiento de LR. Los pesos de los bloques insertados se alejaron del cero durante el CPT (por ejemplo, la norma de Frobenius de `attn.proj` del bloque 2 pasó de 0 a 38,5 en el paso 138), lo que confirma que la profundidad nueva se entrenó.

El SFT usa la misma receta y datos que el control de 20 capas `K0`: 274 conversaciones de entrenamiento y 7 de validación (trazas de agente en polaco y chat general generados con Muse-Glimmer, un modelo Apache-2.0, y posteriormente limpiados; mediana de 15,3k tokens por conversación), con pérdida sobre 215k tokens de asistente en entrenamiento y 219k incluyendo validación. Se hicieron 3 épocas / 75 pasos, batch 2 × acumulación 2, multiplicador de lr 0,1 (AdamW 6e-5, Muon 2e-3), coseno hasta 0, con 1× H200 en unos 72 minutos. *Validation loss* de 1,254 a 0,528. La pasarela de licencias y PII aceptó 281/281 conversaciones. El coste total del ciclo (CPT + SFT + evaluación) fue de unos 101 USD de GPU en la nube.

## Capacidades

- Generación de texto en polaco e inglés con *chat template* estilo ChatML.
- Formato de *tool calling* al estilo Hermes (`<tool_call>`), documentado en el formateador Slayer.
- SFT sobre trazas de agente en polaco (pensadas para acciones de agente multi-paso), aunque con rendimiento medido bajo: 26,1% de exactitud de acción en OMP-VAL (18/69).
- Capacidad de instrucciones evaluada con IFEVAL-PL: 13,3% de cumplimiento estricto de prompt y 25,4% de instrucción.
- Evaluación de *tool use* en polaco con NARZĘDZIA-PL: macro 26,3.
- Atención RoPE con θ=4e6 y ventana de 32.768 tokens, que permite entradas largas (por ejemplo, instrucciones extensas o documentos), si bien el fallo de repetición se manifiesta a partir de los 768 tokens generados.
- *Value residual* y QK-norm como técnicas de estabilidad heredadas de la línea Slayer.
- No dispone de visión, audio ni modalidad multimodal; no se declara *thinking mode* nativo ni RLHF/DPO.

## Casos de uso

- Investigación sobre depth up-scaling: el caso de uso principal y real es reproducir y auditar el experimento de LLaMA Pro sobre un modelo pequeño, midiendo cuánto de la mejora es ruido estadístico. Su configuración (38 capas derivadas de 20, CPT de 485,5M tokens) es directamente replicable por laboratorios con presupuesto de una GPU H200 clamp.
- Estudio de fallos de repetición y eco de prompt en SFT: 58 de 60 respuestas de IFEVAL-PL alcanzan el límite de 768 tokens y 53 de 60 entran en bucle, lo que lo convierte en un banco de pruebas controlado para estudiar rutinas de detección de bucles y penalizaciones de repetición (fast/slow, *n-gram blocking*).
- Evaluación de *tool calling* en polaco: su plantilla ChatML+Hermes permite ejercitar arneses de agentes con herramientas en polaco, con la precaución de que la exactitud de acción es baja (26,1% en OMP-VAL).
- Comparación de arquitecturas no-`transformers`: para equipos que desarrollan cargadores propios (`train_gpt_ref_r23.py`, `load_slayer.py`), sirve como referencia de cómo exportar pesos a safetensors con embeddings atados y verificar identidad de logits (máx. |Δ| = 0).
- Experimentos de cuantización sobre modelos pequeños con embeddings atados: 1,74B parámetros y ventana de 32k ofrecen un objetivo modesto para probar técnicas de cuantización en GPUs de 16–24 GB, aunque el autor no publica variantes cuantizadas.
- Benchmarking de longitud de contexto: con 32.768 tokens nativos y un fallo declarado de degeneración a partir de 768 tokens generados, es útil para medir hasta qué longitud de salida se mantiene la coherencia en una arquitectura up-scaled.

## Benchmarks y rendimiento

Los datos proceden del panel Agent-Arena (FabrykaAI/agent-arena), con arnés Slayer: plantilla Slayer, motor PyTorch bf16, decodificación codiciosa, batch 1 y ficheros de tarea fijados idénticos entre filas. Las respuestas de IFEVAL-PL se cortan a 768 tokens.

| Test | n | Slayer 2B (1.12-R) SFT | Slayer 1.12 K0 SFT (20L, mismo SFT) | Slayer1B-1.10-Instruct-08.12 |
|---|---:|---:|---:|---:|
| OMP-VAL exactitud de acción | 69 | 26,1 (18/69) | 30,4 (21/69) | no disponible (ventana de 16k: 56 de 69 encajan) |
| NARZĘDZIA-PL macro | 160 | 26,3 | 22,5 | 18,8 |
| IFEVAL-PL prompt estricto | 60 | 13,3 | 8,3 | 10,0 |
| IFEVAL-PL instrucción estricta | 60 | 25,4 | 22,8 | 29,0 |
| IFEVAL-PL respuestas al límite de 768 tokens (↓) | 60 | 58 | 40 | 16 |

Lectura según el autor (sin afirmaciones más allá del ruido): frente al control de 20 capas con el mismo SFT, OMP-VAL cae 4,3 pp (3 turnos; error estándar ≈ 5,4 pp con n=69), NARZĘDZIA-PL sube 3,8 pp e IFEVAL-PL sube 5,0 pp (3 prompts). Ninguna de estas diferencias es distinguible del ruido a esos tamaños. El modo de fallo principal aparece en 53 de 60 respuestas de IFEVAL-PL, donde el modelo entra en bucle y repite el prompt del usuario.

## Requisitos de hardware

- VRAM estimada: no hay cifras publicadas de inferencia. El export se distribuye en float32 y ocupa 7,0 GB en el repo, lo que implica más de 7 GB de VRAM solo para pesos en ese formato. Los embeddings están atados y no hay cálculo en la ficha del autor de presumir un tamaño reducido; a 16 bits serían del orden de 3,5 GB, pero ese valor es una estimación derivada, no un dato publicado.
- GPU recomendadas: la ficha no especifica ninguna GPU de inferencia. El entrenamiento del CPT se hizo en 8× NVIDIA H200 en *spot* (≈3,3 h) y el SFT en 1× H200 (≈72 min).
- GPU de consumo: no disponible; el autor no documenta pruebas en GPU domésticas ni en tarjetas tipo RTX 4090, y el formato publicado (float32) complica los despliegues de gama doméstica de 8 GB.
- Opciones de despliegue: no es una arquitectura de `transformers`, por lo que no hay integración directa con vLLM, TGI, llama.cpp u Ollama documentada; la carga pasa por el código del repositorio (`train_gpt_ref_r23.py`, `load_slayer.py`).
- Latencia y throughput: no disponibles. Solo se documenta la evaluación con motor PyTorch bf16, greedy y batch 1.

## Comparativa con modelos similares

| Modelo | Parámetros | Capas | Contexto | Idiomas | Licencia | Rendimiento clave |
|---|---:|---:|---:|---|---|---|
| Slayer2B-R-SFT | 1,74B | 38 (up-scaled de 20) | 32.768 | pl, en | Apache-2.0 | IFEVAL-PL prompt 13,3 / instrucción 25,4; NARZĘDZIA-PL 26,3; OMP-VAL 26,1 |
| Slayer 1.12 K0 SFT | 948M | 20 | 32.768 (no confirmado en la ficha) | pl, en | no disponible en la información | IFEVAL-PL 8,3 / 22,8; NARZĘDZIA-PL 22,5; OMP-VAL 30,4 |
| Slayer1B-1.10-Instruct-08.12 | no disponible | no disponible | 16k (ventana de 16.384, inferido de "56 de 69 encajan") | pl | no disponible en la información | IFEVAL-PL 10,0 / 29,0; NARZĘDZIA-PL 18,8 |
| FabrykaAI/Slayer2B-R-CPT | 1,74B | 38 | 32.768 | pl, en | Apache-2.0 | Checkpoint previo al SFT; export `2dc97458…` |

La serie Wróbel-Ćwir se menciona en la *model card* como la línea recomendada para modelos de agente en polaco, pero no se aportan especificaciones que permitan tabularla. No hay comparación con modelos de referencia externos en la información disponible.

## Limitaciones y advertencias

- Release experimental de investigación, no es un asistente: el autor pide explícitamente no desplegarlo.
- Fallo grave de generación: el modelo SFT repite el prompt del usuario y entra en bucles de repetición; 58 de 60 respuestas de IFEVAL-PL alcanzan el límite de 768 tokens y en 53 de 60 se observa bucle.
- Sin ajuste de seguridad (*not safety-tuned*): no se documenta alineamiento, filtrado de salida ni mitigación de contenidos dañinos.
- El *depth up-scaling* no mejora al control de 20 capas más allá del ruido en el panel medido (diferencias de 3,8–5,0 pp con errores estándar de ~5,4 pp a n=69).
- Sesgos: no se documentan análisis de sesgo en la ficha; la mezcla de datos está dominada por fuentes de polaco y de habla inglesa (FinePDFs PL, FineWeb-2 PL, Gutenberg, DOAB, arXiv math, Stack-Edu Python, FineMath, FineWeb-Edu), lo que sesga el modelo hacia esos dominios y registros.
- Riesgo de alucinación y de degradación por ventana larga: se supone de un modelo pequeño; la única evidencia cuantitativa del autor es el modo de fallo de repetición descrito.
- Idiomas: solo se declaran pl y en; no se ha evaluado en castellano ni en otras lenguas.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución y conservación del aviso de licencia, pero el aviso "Do not deploy" del autor es una recomendación explícita de no ponerlo en producción.
- Portable de arnés: no es una arquitectura de `transformers`, por lo que la integración requiere el código propio del autor; la exportación en float32 sube el requisito de memoria.
- Caveat de producción adicional: el tokenizador Slayer v6 (32.768 tokens, SHA-256 `0640d3bd…`) y las copias insertadas con proyecciones a cero son particularidades de esta probabilidad de peso; sustituir el tokenizador o recargar pesos sin controles identidad de logits (máx. |Δ| = 0) puede invalidar el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/FabrykaAI/Slayer2B-R-SFT
- Checkpoint base CPT: https://huggingface.co/FabrykaAI/Slayer2B-R-CPT
- Panel de evaluación Agent-Arena: FabrykaAI/agent-arena (referenciado en la *model card*, sin URL directa en la información disponible)
- Paper del método (LLaMA Pro): arXiv:2401.02415 — https://arxiv.org/abs/2401.02415
- Modelo generador de datos sintéticos SFT: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Código de carga y entrenamiento referenciado en la ficha: `train_gpt_ref_r23.py`, `load_slayer.py`, `eval_slayer.py` (commit `e1645845`), sin URL directa en la información disponible.
