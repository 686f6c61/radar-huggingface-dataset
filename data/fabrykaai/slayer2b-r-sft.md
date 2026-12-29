# FabrykaAI/Slayer2B-R-SFT

## Resumen

Slayer 2B (1.12-R) SFT es un lanzamiento experimental de investigación de FabrykaAI, derivado de Slayer 1.12 (20 capas, 948M parámetros) mediante *depth up-scaling*: se insertan 18 copias de bloques existentes con las proyecciones de salida a cero, dando un modelo de 38 capas y 1.740.959.269 parámetros con embeddings atados. Sobre esa base se aplica un *continued pre-training* (CPT) de 485,5M tokens y un *supervised fine-tuning* (SFT) con 274 conversaciones.

El objetivo del experimento es una única pregunta: si la ampliación barata de profundidad seguida de un CPT corto de "sanación" mejora el modelo en el panel de agentes e instrucciones del autor. La respuesta publicada es que no: las diferencias frente al control de 20 capas con el mismo SFT están dentro del ruido estadístico, y el modelo falla de forma sistemática reproduciendo el prompt del usuario y entrando en bucles de repetición. La model card advierte explícitamente de que no se despliegue.

Es relevante ahora como caso de estudio metodológico (upscaling de profundidad preservador de función, receta Muon + AdamW con WSD, coste de ~101 USD en GPU de nube para todo el ciclo), más que como modelo utilizable en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, 38 capas, d=2048, 16 cabezas / 4 cabezas KV, SwiGLU (x2.667), RMSNorm, RoPE theta=4e6, QK-norm, value residual |
| Parametros totales | 1.740.959.269 (embeddings atados) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | no disponible (el export publicado es float32) |
| Idiomas soportados | pl, en |
| Licencia | Apache-2.0 |
| Formato de pesos | `model.safetensors` (export float32, `head.weight` atado a `tok.weight`) |

Datos adicionales: tokenizador Slayer v6 de 32.768 tokens (SHA-256 `0640d3bd...`); plantilla ChatML con formato `<tool_call>` estilo Hermes; no es una arquitectura de Hugging Face `transformers`, la carga requiere el código incluido con los pesos (`train_gpt_ref_r23.py`, `load_slayer.py`).

## Arquitectura y entrenamiento

El modelo parte de Slayer 1.12 `step-04630` (20 capas) y aplica *depth up-scaling* preservador de función (método LLaMA Pro, Wu et al. 2024, arXiv:2401.02415): tras cada uno de los bloques originales 1–18 (indexados desde 0) se inserta una copia del bloque con las proyecciones de salida (`attn.proj`, `mlp.down`) inicializadas a cero, de modo que cada bloque nuevo suma exactamente 0 al *residual stream* y el modelo de 38 capas computa inicialmente la misma función que el de 20. Los bloques nuevos ocupan los índices pares 2, 4, ..., 36.

El CPT usa un paquete de 517,8M tokens (`cpt112b`, semilla 20261225), una pasada de los primeros 485,5M, con la mezcla: FinePDFs PL 18,3%, Project Gutenberg 16,5%, arXiv math 14,4%, FineWeb-2 PL 12,3%, DOAB 11,2%, Stack-Edu Python 10,1%, FineMath 7,4%, FineWeb-Edu 7,4% y tareas de lógica en polaco 2,4%. Higiene: lista blanca de licencias por fuente, PII enmascarada con etiquetas y descontaminación de 13-gramas frente a los conjuntos de evaluación. Entrenamiento: 463 pasos x 1.048.576 tokens (batch 32 x 32.768, acumulación 4), optimizador Muon (lr 0,02) para matrices más AdamW (lr 6e-4 -> 6e-5), esquema WSD con 46 pasos de calentamiento y 20% de decaimiento, weight decay 0,1, clip 1,0, checkpointing de activaciones. Hardware: 8x NVIDIA H200 en spot, ~3,3 h de reloj incluyendo una preemción y una reanudación desde el paso 368. Pérdida de validación: 1,9583 (paso 46) a 1,9407 (paso 460). Las normas de Frobenius de los bloques insertados pasaron de 0 a valores como 38,5 (bloque 2 `attn.proj`, paso 138), lo que confirma que la profundidad añadida se entrenó.

El SFT replica la receta del control de 20 capas `K0`: 274 conversaciones de entrenamiento y 7 de validación (trazas de agente en polaco y chat general generados con `meta-models/Muse-Glimmer-1.5-30B`, licencia Apache-2.0, y limpiados; mediana de 15,3k tokens por conversación), 3 épocas / 75 pasos, batch 2 con acumulación 2, multiplicador de lr 0,1 (AdamW 6e-5, Muon 2e-3), coseno hasta 0, 1x H200 durante ~72 min. Pérdida de validación: 1,254 -> 0,528. El export se verificó con logits idénticos al checkpoint de entrenamiento (max |Δ| = 0).

## Capacidades

- Generación de texto autoregresiva con ventana de contexto de 32.768 tokens, el doble que el control de 20 capas.
- Instrucciones en formato ChatML y *tool calling* en formato `<tool_call>` estilo Hermes.
- Trazas de agente en polaco: el SFT está construido sobre conversaciones de agente (panel OMP-VAL) y de chat general.
- Capacidad multilingüe limitada a polaco e inglés.
- Razonamiento matemático y de código expuesto durante el CPT (arXiv math 14,4%, FineMath, Stack-Edu Python) aunque sin evaluación de esas capacidades publicada.
- No dispone de visión, audio, *thinking mode* ni razonamiento multi-paso fiable: la model card documenta bucles de repetición en la mayoría de respuestas IFEVAL-PL.

## Casos de uso

- Estudio metodológico de *depth up-scaling*: replicar el experimento y evaluar si la ampliación de profundidad preservadora de función más CPT de sanación mejora un modelo base pequeño; el modelo sirve como objeto de estudio con receta completa y coste (~101 USD) documentados.
- Base para investigadores que quieran partir de un checkpoint de 1,74B con contexto de 32k en polaco e inglés, optando por el checkpoint CPT (`SlayerLab/Slayer2B-R-CPT`) en lugar de este SFT, dado el fallo de repetición.
- Ampliación de contexto en características propias: el modelo ofrece 32k tokens frente a los 16k del inventario Slayer1B, útil para estudiar el impacto del contexto largo en tareas de agentes.
- Evaluación de recetas de optimización: sirve para reproducir el uso combinado de Muon + AdamW con WSD en modelos de ~2B con hardware H200, incluida la reproducibilidad tras preemción (pérdida del paso 380 reproducida a 4 dígitos).
- Generación de código en notebooks en polaco e inglés: dado el peso de Stack-Edu Python en el CPT, puede usarse para experimentos de autocompletado de scripts y validar la degradación del SFT frente al CPT (no es recomendable en producción).
- Analítica de textos polacos de corte académico o literario: la mezcla de CPT incluye Project Gutenberg, DOAB y FinePDFs PL; adecuado para tareas de continuación o resumen en dominios similares, siempre en ámbito experimental.
- Generación de datos sintéticos en polaco para pruebas de tuberías de agentes: el tokenizador y la plantilla ChatML permiten integrarlo en un harness propio y medir el impacto de las capas añadidas.

## Benchmarks y rendimiento

Panel Agent-Arena (SlayerLab/agent-arena) con la plantilla de chat Slayer, motor bf16 en PyTorch, decodificación voraz, batch 1 y los mismos ficheros de tareas fijados para todas las filas. Las respuestas IFEVAL-PL se cortan a 768 tokens.

| Test | n | Slayer 2B (1.12-R) SFT | Slayer 1.12 K0 SFT (20L, mismo SFT) | Slayer1B-1.10-Instruct-08.12 |
|---|---:|---:|---:|---:|
| OMP-VAL exactitud de acción | 69 | 26,1 (18/69) | 30,4 (21/69) | no disponible (ventana 16k: 56 de 69 caben) |
| NARZĘDZIA-PL macro | 160 | 26,3 | 22,5 | 18,8 |
| IFEVAL-PL prompt estricto | 60 | 13,3 | 8,3 | 10,0 |
| IFEVAL-PL instrucción estricta | 60 | 25,4 | 22,8 | 29,0 |
| IFEVAL-PL respuestas en el límite de 768 tokens (menor es mejor) | 60 | 58 | 40 | 16 |

Interpretación publicada por el autor: frente al control de 20 capas con el mismo SFT, la diferencia es de -4,3 pp en OMP-VAL (error estándar ~5,4 pp con n = 69), +3,8 pp en NARZĘDZIA-PL y +5,0 pp en IFEVAL-PL prompt (3 prompts); ninguna es distinguible del ruido. En 53 de 60 respuestas IFEVAL-PL se repite el prompt y entra en bucle, y 58 de 60 alcanzan el tope de 768 tokens. No hay resultados publicados de MMLU, HumanEval, GSM8K ni ningún otro benchmark en la información disponible.

## Requisitos de hardware

- VRAM estimada: 1.740.959.269 parámetros en float32 ocupan ~7,0 GB solo de pesos (tamaño del repo); el autor recomienda carga en bf16 con motor PyTorch, lo que equivale a ~3,5 GB de pesos más el estado de la ventana de 32k tokens.
- GPU recomendadas: H200 para entrenamiento (8x en CPT, 1x en SFT), según la model card; no se especifica configuración mínima de inferencia.
- GPU de consumo: no hay datos publicados; los pesos en bf16 caben en GPUs de 16–24 GB como RTX 4090 con margen para el contexto, pero no se ha validado ni se documenta que la arquitectura funcione con vLLM o llama.cpp.
- Despliegue: no es compatible con `transformers` estándar; requiere el código custom incluido (`train_gpt_ref_r23.py`, `load_slayer.py`) y un harness propio (el autor usa `eval_slayer.py`).
- Latencia y throughput: no disponibles; las evaluaciones se ejecutaron con batch 1 y decodificación voraz.

## Comparativa con modelos similares

| Modelo | Parámetros | Capas | Contexto | Licencia | Disponibilidad | Rendimiento en el panel |
|---|---:|---:|---:|---|---|---|
| Slayer 2B (1.12-R) SFT | 1,74B | 38 | 32k | Apache-2.0 | HF (código custom) | 26,1 / 26,3 / 13,3 / 25,4 / 58 |
| Slayer 1.12 K0 SFT | ~0,95B | 20 | 32k (mismo base) | Apache-2.0 | HF | 30,4 / 22,5 / 8,3 / 22,8 / 40 |
| Slayer1B-1.10-Instruct-08.12 | ~1B | no disponible | 16k | Apache-2.0 | HF | — / 18,8 / 10,0 / 29,0 / 16 |

La comparativa directa muestra que el modelo crecido no rinde mejor que el control de 20 capas con el mismo SFT y que su principal desventaja es el ratio de respuestas que alcanzan el límite de 768 tokens (58 frente a 40 y 16). Para comparar con modelos de 2B de propósito general no hay datos en la información disponible.

## Limitaciones y advertencias

- La model card indica explícitamente: "Do not deploy". Es un lanzamiento de investigación experimental, no un asistente.
- Modo de fallo dominante: en 53 de 60 respuestas IFEVAL-PL el modelo repite el prompt del usuario y entra en bucles de repetición; 58 de 60 respuestas alcanzan el límite de 768 tokens.
- Sin ajuste de seguridad (*not safety-tuned*); no hay filtros de contenido ni evaluación de sesgos.
- Idiomas limitados a polaco e inglés; el resto de idiomas no está cubierto por el entrenamiento documentado.
- Licencia Apache-2.0: permitiría uso comercial, pero el propio autor desaconseja producción por el comportamiento degenerativo observado.
- No compatible con `transformers`, vLLM, TGI, llama.cpp ni Ollama sin trabajo de adaptación; solo se documenta el motor de referencia en PyTorch.
- Export en float32 (7,0 GB en el repo), sin versiones cuantizadas publicadas.
- Las diferencias medidas frente al control de 20 capas están dentro del ruido estadístico (n pequeño), por lo que no debe inferirse ganancia alguna por la ampliación de profundidad.
- Riesgo de alucinación no medido; los datos del SFT son sintéticos (274 conversaciones generadas con Muse-Glimmer y limpiadas).
- El modelo carece de información sobre cuantización, latencia y throughput.

## Enlaces

- Hugging Face: https://huggingface.co/FabrykaAI/Slayer2B-R-SFT
- Checkpoint CPT base: https://huggingface.co/SlayerLab/Slayer2B-R-CPT
- Paper del método de depth up-scaling (LLaMA Pro, Wu et al. 2024): https://arxiv.org/abs/2401.02415
- Modelo generador de los datos SFT: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
