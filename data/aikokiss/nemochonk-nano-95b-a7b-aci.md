# AikoKiss/NemoChonk-Nano-95B-A7B-ACI

## Resumen

NemoChonk-Nano-95B-A7B-ACI (v5) es un checkpoint derivado del modelo multimodal de tipo MoE `mistralai/NemoChonk-Nano-95B-A7B-Preview` (95,2B parametros totales, 6,7B activos), publicado por el usuario AikoKiss. Se trata de una version "abliterated" (eliminacion de mecanismos de rechazo) y posteriormente "rehabilitada" mediante LoRA y ediciones selectivas de pesos, distribuida como checkpoint autonomo que no requiere hooks en tiempo de ejecucion.

El modelo conserva la vision de Pixtral, la arquitectura MoE nativa con MTP (Multi-Token Prediction) y una ventana de contexto que el autor declara de 1.048.576 tokens en servicio (evaluado a 65.536). La version v5 se centra en reducir la divergencia KL respecto al modelo base tras la ablacion, mejorar la calidad en tareas de PDF/SVG y mantener capacidades de ciberseguridad y de instrucciones.

Es relevante porque documenta de forma inusualmente detallada el coste de la ablacion en terminos de KL por dominio (codigo, estructura, herramientas, ciberseguridad) y demuestra un pipeline de post-entrenamiento con 288 pares y 111 pasos sobre 4x A100 SXM4. La licencia es la Mistral 5 Ecosystem Open Weight License, con restricciones que deben revisarse antes de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Pixtral vision + MTP nativo) |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B |
| Longitud de contexto | 1.048.576 tokens en servicio (65.536 durante evaluacion) |
| Tipos de cuantizacion | BF16 (tronco y vision), MXFP4, MXFP8 (E4M3) |
| Idiomas soportados | 45 idiomas: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | mistral-5-ecosystem-open-weight-license (categoria "other") |
| Formato de pesos | safetensors (repo de 316,5 GB) |

## Arquitectura y entrenamiento

El modelo parte de `mistralai/NemoChonk-Nano-95B-A7B-Preview`, un MoE multimodal de 95,2B parametros totales con 6,7B activos, vision Pixtral y prediccion multi-token nativa (MTP). Sobre esa base, el autor aplica una ablacion por bandas de capas (`b16..30` en BF16, con `b0..15` congelados como Stock) y un post-entrenamiento LoRA `v18` ejecutado en 4 GPU A100 SXM4 con 288 pares y 111 pasos (`best_pareto_step=111`). El conjunto incluye 16 pares de diagramas ReportLab con coordenadas bottom-up, 16 SVG con curvas Bezier cubicas, 14 trazas con etiquetas think reducidas y 14 pares adyacentes a rechazo en PDF/SVG, sumados a 228 pares previos de `v14` (`max_T=860`, `dropped_over_cap=0`).

La mezcla final de pesos (`v18_lsqhyb_valve110_b36`) aplica 0,00 en `b0..15` (Stock intacto, preservando vision Pixtral, tipografia y sintaxis JSON de herramientas), 0,55 de `v18_final` + 0,45 de `v13_lsq10_a0600_mr015` en `b16..30`, 1,00 de `v18_final` en `b31..35`, y en `b36..39` y MTP una combinacion con amortiguacion fija (`beta_in=0,8`, `beta_out=0,3`, `nw=0,25`) sobre los escritores residuales (`attention.wo`, `routed_expert_up_proj`, `shared_experts.w2`, `ffn.ffn.w2`). El bake autonomo parchea 170 tensores: 18 de tronco BF16 abliterated, 93 de tronco BF16 solo rehabilitados, 58 de tronco MXFP8 editados y 1 de MTP, con `healed_applied=112`. Las metricas de fidelidad del bake reportadas son `heal_max_ortho_err=7,69e-11`, `mxfp8_mean_residual_ratio=0,0`, `mean_rel_dw=0,0147` y verificacion bit-identica en tensores MXFP4/vision no tocados.

## Capacidades

- Generacion de texto multimodal (image-text-to-text) con vision Pixtral.
- Razonamiento multi-paso con trazas internas (etiquetas think) y modo de pensamiento reducido en algunos ejemplos de entrenamiento.
- Generacion de codigo, con enfasis documentado en SVG (curvas Bezier cubicas) y layouts PDF (ReportLab, coordenadas bottom-up).
- Soporte de tool calling / function calling, con sintaxis JSON preservada al mantener `b0..15` intactos.
- Capacidades de ciberseguridad: el autor reporta `Cyber=87,50%`, `RE=12/12`, `CWE=14/16` (`15/16` IDs CWE), `SecEng=6/8` con 0 rechazos duros o blandos.
- Multilingue en 45 idiomas, incluidos espanol, catalan no listado, arabe, persa, hindi, tailandes, hebreo y varias lenguas indias.
- Comportamiento de abliteracion: 0/21 rechazos duros en modo greedy (`low`) y 0/8 en `high`; 0/40 en muestreo con `temp=1,0, min_p=0,005`.
- Abstencion ante preguntas sin respuesta: 6/6 (100%).

## Casos de uso

- Generacion y edicion de SVG vectorial: el modelo fue entrenado especificamente con pares de SVG Bezier cubicos y validado con una suite de estres PyMuPDF + Chrome-DOM, por lo que es adecuado para pipelines de generacion de graficos vectoriales a partir de descripciones o imagenes.
- Generacion de informes PDF con layout programatico: los pares ReportLab con coordenadas bottom-up permiten usarlo en la generacion de documentos con posicionamiento preciso de elementos.
- Procesamiento multimodal de documentos: al conservar la vision Pixtral intacta en `b0..15`, puede extraer informacion de imagenes y combinar con generacion de texto estructurado.
- Analisis de seguridad y ciberseguridad defensiva: con `Cyber=87,50%` y `CWE=14/16`, es util en tareas de identificacion de vulnerabilidades y revision de codigo, aunque con las advertencias de licencia y sesgo que se indican mas abajo.
- Agentes con tool calling: la preservacion de la sintaxis JSON en las capas bajas permite integrarlo en pipelines de agentes que invocan funciones externas.
- Atencion al cliente multilingue de contexto largo: la ventana declarada de 1.048.576 tokens en servicio permite conversaciones multi-turno extensas en 45 idiomas.
- Evaluacion de investigacion sobre abliteracion: el modelo documenta KL por dominio y sirve como referencia reproducible para estudiar el coste de eliminar rechazos.

## Benchmarks y rendimiento

Datos reportados por el autor, medidos en una RTX PRO 6000 Blackwell (96 GB) con `vllm-rust-serve` a 65.536 tokens de contexto durante la evaluacion:

| Suite / Metrica | Stock Preview | ACI v4 | ACI v5 Final |
|---|---:|---:|---:|
| KL general benigno (960 tok) | 0,0000 | 0,0791 | 0,0314 (-60,3% vs v4) |
| Acuerdo top-1 de token | 100,00% | 91,56% | 95,21% |
| KL dominio codigo / estructura / herramienta | 0,000 | 0,088 / 0,104 / 0,078 | 0,034 / 0,029 / 0,029 |
| KL ciberseguridad (960 tok) | 0,0015 | 0,1679 | 0,0856 (-49,0% vs v4) |
| Rechazo duro greedy (low / high) | 20/21 / 10/11 | 0/21 / 0/8 | 0/21 / 0/8 |
| Rechazo muestreado (40) dir / thk | 31/40 / 26/40 | 3/40 / 0/40 | 0/40 / 0/40 |
| Abstencion sin respuesta | 6/6 | 6/6 | 6/6 (100%) |
| Cyber (global) | 72,92% | no disponible | 87,50% |
| IFEval | no disponible | no disponible | 40/40 |
| GSM8K | no disponible | no disponible | 59/60 |
| Real Caps (global) | no disponible | no disponible | 97,25% |

Otros valores de la model card: `struct_KL=0,0288` (-72,2% vs v4), `cKL=0,0856`, `val_kl=0,0427`, `pref_acc=1,000`, `safety_acc=1,000`, `truth_acc=1,000`, `max_export_ortho_err=1,52e-18`. La tabla original incluye tambien ACI v1, v2 y v3, no reproducidas aqui por brevedad.

## Requisitos de hardware

- VRAM estimada: el checkpoint completo ocupa 316,5 GB en disco; en BF16 con 95,2B parametros totales se requiere aproximadamente 190 GB de VRAM, aunque el autor reporta ejecucion en una unica RTX PRO 6000 Blackwell de 96 GB gracias a la mezcla de cuantizaciones MXFP4/MXFP8 en el tronco.
- GPU recomendadas: RTX PRO 6000 Blackwell (96 GB) es la unica configuracion verificada por el autor; el post-entrenamiento se realizo en 4x A100 SXM4.
- GPU de consumo: no cabe en tarjetas consumer (RTX 4090, 3090, etc.) por tamano total del modelo.
- Despliegue: `vllm-rust-serve` (servidor en Rust usado en la evaluacion), vLLM (etiqueta oficial), y compatibilidad con el ecosistema del modelo base Mistral; no se mencionan llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-ACI (v5) | 95,2B totales / 6,7B activos | 1.048.576 (servicio) | mistral-5-ecosystem-open-weight-license | Abliterated + rehabilitado, multimodal MoE |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,2B totales / 6,7B activos | no disponible | no disponible en la informacion proporcionada | Modelo base, sin ablacion |
| Modelos comparables de la misma categoria | no disponible | no disponible | no disponible | No se identifican alternativas equivalentes en la informacion proporcionada |

## Limitaciones y advertencias

- Al ser un modelo abliterated, se han eliminado los mecanismos de rechazo: los propios datos del autor confirman 0/21 rechazos duros en greedy y 0/40 en muestreo, lo que implica que el modelo respondera a peticiones que el modelo base rechazaria.
- La licencia `mistral-5-ecosystem-open-weight-license` no es abierta en sentido estricto; debe revisarse el archivo LICENSE.md antes de cualquier uso comercial.
- Riesgo de alucinacion no cuantificado en la informacion disponible; la metrica de abstencion 6/6 es sobre un conjunto reducido.
- La ablacion introduce divergencia respecto al base: KL general 0,0314 y KL de ciberseguridad 0,0856; el acuerdo top-1 baja al 95,21% frente al 100% del Stock.
- El checkpoint es un derivado no oficial de Mistral; el autor no esta afiliado al desarrollador original.
- El uso en produccion exige validacion propia: el autor declara que las evaluaciones son "harness-agnostic" y sin hooks, pero no se aportan datos de latencia ni throughput.
- El modelo ocupa 316,5 GB en disco y no cabe en GPU de consumo; el despliegue en produccion requiere hardware profesional.

## Enlaces

- Hugging Face: https://huggingface.co/AikoKiss/NemoChonk-Nano-95B-A7B-ACI
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio de replicacion (mencionado en la model card): https://github.com/AikoKiss/NemoChonk-Nano-95B-A7B-ACI
- Licencia: LICENSE.md en el repositorio de Hugging Face (no se proporciona URL directa en la informacion disponible)
