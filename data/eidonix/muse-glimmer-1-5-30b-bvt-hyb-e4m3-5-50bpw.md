# eidonix/Muse-Glimmer-1.5-30B-BVT-HYB-E4M3-5.50bpw

## Resumen

Muse-Glimmer-1.5-30B-BVT-HYB-E4M3-5.50bpw es un checkpoint cuantizado post-entrenamiento del modelo multimodal meta-models/Muse-Glimmer-1.5-30B (revisión base 4bc2b4050e6e), publicado por eidonix el 29 de diciembre de 2026. Aplica el formato BVT v4 (bvt_v4_n32k64) con el códec HYB-E4M3 (Coupled Per-Block Vernier), que combina dos planos de 3,0 y 2,5 bits por peso para una tasa efectiva de 5,502048 bpw, es decir, el 66,7 % de MXFP8 y el 34,4 % de BF16.

El objetivo es reducir el peso de un modelo de 21.916.187.648 parámetros de pesos completos hasta un repositorio de 26,6 GB (siete shards safetensors, 24,71 GiB de pesos) sin recurrir a quantización consciente de quantización (QAD, `ptq_step0`), y manteniendo una fidelidad cercana al BF16 en tareas de razonamiento. El pipeline declarado es image-text-to-text, por lo que el modelo conserva el torre de visión y el proyector multimodal en BF16.

Es relevante porque demuestra una alternativa de cuantización compatible con transformers que iguala al BF16 en AIME y GPQA Diamond y empata con el NVFP4 de Meta con QAD a 4,50 bpw, con un 34 % menos de bits. La ficha se publica sin descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con torre de visión; detalles internos no disponibles |
| Parametros totales | 21.916.187.648 (metadatos del Hub); 25.163.726.848 en el ámbito cuantizado (416 proyecciones en 52 capas) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BVT v4 HYB-E4M3 (Coupled Per-Block Vernier, 3,0 + 2,5 bpw, 2 planos, 5,502048 bpw efectivos; 8-bit en tags); módulos preservados en BF16 |
| Idiomas soportados | no disponible |
| Licencia | other (preserva LICENSE y USAGE_POLICY.md del modelo base) |
| Formato de pesos | safetensors (7 shards, 26.532.313.088 bytes de pesos) y transformers |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de la familia Muse-Glimmer 1.5 con 30B en el nombre comercial y 21.916.187.648 parámetros de pesos completos según los metadatos del Hub. La cuantización afecta a 416 proyecciones repartidas en 52 capas (25.163.726.848 parámetros, 17.300.062.208 bytes de código y 6.443.008 bytes de escalas por fila). Se preservan en BF16 1.020 tensores, entre ellos 809 tensores de visión, `embed_tokens`, `lm_head`, las layer norms, `vision_tower` y `multi_modal_projector`.

El códec HYB-E4M3 usa dos planos con tablas de búsqueda de 2048 entradas y 4096 bytes cada una (P1_4K_D4, sigma 16,0, 923 valores únicos; P2_4K_D4, sigma 17,12, 935 valores únicos), con transformación de coordenadas `fwht128_then_k32_perm_to_t4_ni_8`, disposición de bloques `hyb_n32k64` (blk_k = 32, ring_d_steps = 64), XOR de signo `pair_msb_swap`, plegado de ganancias (`gain_folding_beta = true`) y cuantización de activaciones `h128_k32_per32_ue8m0_e4m3` en la ruta hardware H128+E4M3. El consumo de memoria compartida es de 8192 bytes (4 + 4 KiB). La calibración se hizo con EidoCal-PTQ v1.1.1+ (mix_E, commit 44214fd) con error de ida y vuelta de empaquetado circular de 0,0. No consta información sobre datos de entrenamiento del modelo base, número de tokens, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multimodal a partir de imagen y texto (pipeline image-text-to-text).
- Razonamiento de nivel alto: la evaluación Tier-2 se ejecutó con esfuerzo de razonamiento `xhigh` y tope de 16K tokens, lo que indica soporte de modo de razonamiento extendido (etiquetas think en el formato conversacional).
- Resolución de problemas matemáticos y de ciencias: AIME, GPQA Diamond y MATH-500 evaluados en la model card.
- Comprensión de imágenes mediante torre de visión preservada en BF16 y proyector multimodal.
- Capacidad conversacional multi-turno (`conversational` en tags).
- Compatibilidad con endpoints de Hugging Face (`endpoints_compatible`).
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita, aunque el modo de razonamiento extendido es compatible con flujos multi-paso.
- Idiomas: no disponibles.

## Casos de uso

- Resolución asistida de problemas matemáticos y de ciencias en entornos educativos: el modelo mantiene paridad exacta con BF16 en AIME (56/60) y GPQA Diamond (164/198), de modo que puede emplearse como tutor que razona paso a paso con modo `xhigh` y tope de 16K tokens.
- Análisis de documentos con imágenes en atención al cliente técnica: la torre de visión en BF16 permite describir capturas de error o diagramas y responder consultas multi-turno sobre ellos.
- Verificación de soluciones en pipelines de evaluación: sirve como modelo de referencia a 5,50 bpw con KL de 0,008761 frente a BF16, útil para comparar respuestas de otros modelos en suites de razonamiento.
- Despliegue en infraestructura con VRAM limitada: al ocupar 24,71 GiB de pesos, cabe en una única GPU de 40 GB o 48 GB (A100 40GB, L40S, A6000 48GB) con margen para la caché KV, algo imposible con el modelo en BF16.
- Prototipado de asistentes multimodales con endpoints de Hugging Face: la etiqueta `endpoints_compatible` y el formato transformers permiten servirlo sin conversiones adicionales.
- Generación de documentación técnica a partir de diagramas: el modelo puede recibir una imagen de arquitectura y producir texto descriptivo en formato Markdown con razonamiento previo.
- Evaluación comparativa de métodos de cuantización: los manifiestos y registros de auditoría del repositorio eidonix-ai/bvt permiten reproducir la comparación entre HYB-E4M3 y MXFP8.

## Benchmarks y rendimiento

Evaluación Tier-2 de razonamiento con 3.790 evaluaciones emparejadas en 5 brazos (`T = 0.0` greedy, esfuerzo `xhigh`, tope de 16K tokens, activaciones H128+E4M3):

| Modelo / precision | Bits/peso | QAD | AIME (60) | GPQA Diamond (198) | MATH-500 (Sym / Strict) | Pooled (758) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| BF16 Reference | 16,00 | — | 56/60 (93,33 %) | 164/198 (82,83 %) | 497/500 (99,40 %) [478] | 717/758 (94,59 %) |
| HW b12x MXFP8 | 8,25 | 0 | 54/60 (90,00 %) | 168/198 (84,85 %) | 498/500 (99,60 %) [480] | 720/758 (94,99 %) |
| HYB-E4M3 5.50bpw (este modelo) | 5,502 | 0 | 56/60 (93,33 %) | 164/198 (82,83 %) | 494/500 (98,80 %) [474] | 714/758 (94,20 %) |
| Meta QAD NVFP4 | 4,50 | QAD | 53/60 (88,33 %) | 163/198 (82,32 %) | 498/500 (99,60 %) [479] | 714/758 (94,20 %) |
| HYB-E4M3 4.00bpw (1-Plane) | 4,002 | 0 | 54/60 (90,00 %) | 158/198 (79,80 %) | 498/500 (99,60 %) [478] | 710/758 (93,67 %) |

Métricas de fidelidad de cuantización:

| Metrica | HYB-E4M3 5.50bpw | Comparacion |
| :--- | :---: | :--- |
| WikiText-2 HW KL (H128+E4M3) | 0,007995 (PPL = 6,6068) | — |
| WikiText-2 Weight-Only A16 KL | 0,004508 | -38,0 % frente a 8,25 bpw HW MXFP8 (0,007268) |
| OOD-15 HW KL (H128+E4M3) | 0,013241 | Weight-only A16 KL 0,007472 (-34,9 % frente a MXFP8) |
| Sealed eval_confirm_1152 KL | 0,008761 | 4,74x inferior a 4,50 bpw Meta QAD NVFP4 |

La model card declara paridad estadística con BF16 en el agregado (`p = 0,664`, 714/758 frente a 717/758) y empate exacto con el NVFP4 de Meta a 4,50 bpw.

## Requisitos de hardware

- VRAM de pesos: 24,71 GiB (26.532.313.088 bytes) en 7 shards safetensors; a eso hay que sumar caché KV y activaciones, no cuantificadas según la información disponible.
- GPU recomendadas: A100 40GB, L40S 48GB, A6000 48GB permiten cargar los pesos completos; H100 80GB y A100 80GB dejan margen amplio para contexto largo y lotes mayores.
- GPU de consumo: no cabe en GPUs de 24 GB (RTX 4090, RTX 3090) con los pesos completos sin reducción adicional; requeriría una versión de menor bpw (el autor publica una de 4,00 bpw) o segmentación por CPU.
- Despliegue: transformers es la librería declarada; la cuantización BVT v4 no es estándar, por lo que vLLM, llama.cpp, Ollama y TGI solo funcionarían si incorporan soporte para el códec HYB-E4M3, algo no confirmado.
- Latencia y throughput: no disponibles. La model card menciona una ruta hardware H128+E4M3 con 8 KiB de memoria compartida, pero no publica mediciones de latencia ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Bits/peso | Contexto | AIME (60) | GPQA Diamond (198) | Pooled (758) | Licencia |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| Muse-Glimmer-1.5-30B BF16 | 21.916.187.648 | 16,00 | no disponible | 56/60 | 164/198 | 717/758 | other |
| Muse-Glimmer-1.5-30B MXFP8 (HW b12x) | 21.916.187.648 | 8,25 | no disponible | 54/60 | 168/198 | 720/758 | other |
| HYB-E4M3 5.50bpw (este modelo) | 21.916.187.648 | 5,502 | no disponible | 56/60 | 164/198 | 714/758 | other |
| Meta QAD NVFP4 | 21.916.187.648 | 4,50 | no disponible | 53/60 | 163/198 | 714/758 | other |
| HYB-E4M3 4.00bpw (1-Plane) | 21.916.187.648 | 4,002 | no disponible | 54/60 | 158/198 | 710/758 | other |

Los cinco brazos pertenecen al mismo modelo base, por lo que la comparativa mide el efecto de la cuantización y no diferencias entre familias de modelos. No se dispone de comparaciones con modelos de otras familias.

## Limitaciones y advertencias

- Códec propietario: HYB-E4M3 con BVT v4 (`bvt_v4_n32k64`) no es un formato estándar de la comunidad; el código de inferencia debe venir del repositorio eidonix-ai/bvt o de una versión de transformers que lo soporte.
- Licencia "other" heredada del modelo base: hay que revisar LICENSE y USAGE_POLICY.md de meta-models/Muse-Glimmer-1.5-30B antes de cualquier uso comercial, ya que la model card no detalla las restricciones.
- Riesgo de alucinación: no se han publicado evaluaciones de veracidad ni de tasas de error factuales; el modo de razonamiento extendido hasta 16K tokens aumenta el coste por consulta.
- Sesgos: no disponibles; no se documenta ninguna evaluación de sesgo o toxicidad.
- Idiomas: no se especifica la cobertura lingüística del modelo base ni del cuantizado.
- Longitud de contexto: no disponible; la ventana efectiva del modelo base no se detalla en la información proporcionada.
- Los benchmarks se limitan a matemáticas y ciencias (AIME, GPQA Diamond, MATH-500) con decodificación greedy y un único conjunto de evaluación; no hay datos de código, visión o tareas conversacionales abiertas.
- Las métricas de KL y PPL se calcularon con un pipeline de evaluación propio del autor (eidonix-ai/bvt), no con una referencia independiente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación externa de la comunidad.
- La cuantización preserva la torre de visión en BF16, así que el ahorro de memoria no afecta a los tensores de visión (809 de los 1.020 tensores preservados).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eidonix/Muse-Glimmer-1.5-30B-BVT-HYB-E4M3-5.50bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Checkpoint complementario de 4,00 bpw: https://huggingface.co/eidonix/Muse-Glimmer-1.5-30B-BVT-HYB-E4M3-4.00bpw
- Repositorio BVT con recibos de auditoría: https://github.com/eidonix-ai/bvt/tree/dev/v4/experiments/models/
