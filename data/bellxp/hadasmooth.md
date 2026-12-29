# BellXP/HadaSmooth

## Resumen

HadaSmooth es la variante principal de la familia de checkpoints publicados por BellXP bajo el nombre de Incoherent Feedback, un trabajo de investigacion de Peng Xu y Jiacheng Sun (arXiv:2612.31016) que estudia la aparicion de activaciones masivas en modelos transformer. El repositorio reune 20 checkpoints: cinco brazos de un modelo MoE de 8,02B parametros totales y 1,24B activos (arquitectura mHC + MLA, tokenizador de DeepSeek-V3) entrenados con 134,2B tokens, y quince brazos de un modelo MoE de unos 3B parametros totales y 0,49B activos (Pre-RMSNorm RoPE estandar, tokenizador de LLaMA-7B) entrenados con 10B tokens de FineWeb-Edu cada uno.

El problema que aborda es tecnico: las proyecciones lineales optimizadas con AdamW que leen estados ocultos con media distinta de cero antes de una frontera softmax reciben un gradiente de modo comun de rango 1 que acumula activaciones masivas en las capas finales, incluso cuando el tronco se entrena con Muon. HadaSmooth elimina esos picos aplicando una rotacion de Hadamard plegable offline (H_1280 = H_20 ⊗ H_64 en el brazo de 9B, H_1024 en los de 3B), sin coste de inferencia adicional. El mismo criterio de invariancia al desplazamiento se extrapola a RouterEMACentering en routers MoE con softmax.

Es relevante ahora porque el repositorio se plantea como material de replicacion reproducible y de analisis de mecanismos de entrenamiento, no como un modelo listo para produccion: la propia model card advierte de que ciertos subdirectorios son pruebas diagnosticas que degradan el rendimiento y no deben desplegarse. Licencia Apache-2.0 y soporte exclusivamente en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer. Brazo de 9B: mHC + MLA. Brazos de 3B: Pre-RMSNorm RoPE MoE estandar |
| Parametros totales | 8,02B (brazo de 9B) / 2,95B-3,00B (brazos de 3B-A0,5B) |
| Parametros activos | 1,24B (9B) / 0,49B (3B-A0,5B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | No se documentan checkpoints cuantizados; la model card menciona lineas de investigacion en cuantizacion post-entrenamiento (PTQ) y rotaciones Hadamard, pero sin artefactos publicados en el repo |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (4 shards por brazo en 9B, <= 4,5 GB/shard; 2 shards por brazo en 3B, <= 3,07 GB/shard) |

## Arquitectura y entrenamiento

El brazo de 9B emplea una arquitectura MoE de tipo mHC + MLA con 8,02B parametros totales y 1,24B activos, entrenado durante 134,2B tokens con el tokenizador de DeepSeek-V3 y semilla 1234. Los cinco brazos de esta suite aislan variables concretas: baseline, HadaSmooth en el LM head con rotacion Hadamard H_1280 = H_20 ⊗ H_64, RMSNorm final con gamma congelada y stop-grad de la media en el LM head. Los brazos de 3B-A0,5B (2,95B-3,00B totales, 0,49B activos) usan Pre-RMSNorm con RoPE, tokenizador de LLaMA-7B, semilla 42 y 10B tokens de FineWeb-Edu por brazo; cubren regimenes de enrutamiento No-Aux, 1-Shared + Top-7, Switch Softmax + Aux y DeepSeek Sigmoid + ALF.

La innovacion tecnica central es la caracterizacion del mecanismo de gradiente de modo comun: las proyecciones lineales con AdamW que leen estados ocultos de media no nula antes de un softmax acumulan un gradiente de rango 1 que produce activaciones masivas en capas tardias. HadaSmooth elimina esos picos mediante una rotacion de Hadamard plegable offline sobre los pesos (W_deploy ← W @ H_1280 en el brazo de 9B, ya preplegada como W @ H_1024 en los brazos de 3B), con coste cero en inferencia. RouterEMACentering aplica el mismo criterio de invariancia al desplazamiento en routers softmax; la model card indica que el operador predice colapso en routers Sigmoid+ALF no invariantes al desplazamiento (hasta 0,016 nats de perdida peor en los brazos diagnosticos) y autocancelacion en claves de atencion causal sin rotar. Los datasets declarados son allenai/dolma3_mix-6T, allenai/olmo-mix y HuggingFaceFW/fineweb-edu. No se documenta en la informacion disponible el uso de RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva en ingles mediante dos clases de modelo (MHCMoEForCausalLM para el brazo de 9B y StandardMoE3BForCausalLM para los de 3B).
- Carga autocontenida en PyTorch puro: scripts de carga de un solo archivo (`modeling_mhc_moe.py`, `modeling_3b_moe.py`) sin dependencias de Megatron-LM ni Transformer Engine.
- Plegado offline idempotente de rotaciones Hadamard y de RouterEMACentering mediante los flags `fold_hadamard` y `fold_router_ema`, seguro en los 20 checkpoints.
- Razonamiento y codigo: no se documentan capacidades especificas ni evaluaciones al respecto.
- Tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no; el modelo declara exclusivamente ingles.
- Capacidad especial: utilidad como referencia experimental para reproducir y analizar activaciones masivas y el efecto de rotaciones Hadamard en LM head y routers MoE.

## Casos de uso

- Investigacion sobre activaciones masivas: usar los cinco brazos de 9B (baseline, HadaSmooth, frozen-gamma, stop-grad-mean y su combinacion) para reproducir la curva de activaciones por capa y verificar el papel del gradiente de modo comun con 134,2B tokens de entrenamiento.
- Estudio comparativo de regimens de enrutamiento MoE: los quince brazos de 3B-A0,5B permiten comparar No-Aux, 1-Shared + Top-7, Switch Softmax + Aux y Sigmoid + ALF bajo un mismo presupuesto de 10B tokens de FineWeb-Edu y semilla 42.
- Validacion de tecnicas de plegado de rotaciones: emplear `fold_hadamard=True` y `fold_router_ema=True` para comprobar la idempotencia del plegado y medir el coste nulo en inferencia frente a los pesos sin rotar.
- Prueba de hipotesis sobre routers no invariantes: los subdirectorios `3B-moe/sigmoid-alf-*-pinned` sirven como test de frontera de la Proposicion 2(iii), midiendo la degradacion de 0,016 nats cuando se aplica RouterEMACentering a un router Sigmoid+ALF.
- Punto de partida para ajuste fino en ingles: los checkpoints de 3B-A0,5B con 0,49B parametros activos pueden servir como base de experimentos de fine-tuning con coste de inferencia reducido, siempre que se parta de brazos no diagnosticos.
- Integracion en pipelines de evaluacion propios: la instalacion `incoherent-feedback[hub]` con `transformers` y `safetensors` permite cargar checkpoints por `subfolder` en scripts de evaluacion automatizados sin infraestructura de entrenamiento.
- Referencia metodologica para PTQ: los resultados sobre rotaciones Hadamard en pesos plegables son aplicables al diseno de esquemas de cuantizacion post-entrenamiento que se beneficien de pesos rotados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la guia de benchmarks y replicacion en github.com/BellXP/IncoherentFeedback/blob/main/docs/EXPERIMENTS.md, pero no incluye cifras de MMLU, HumanEval, GSM8K ni similares en el contenido proporcionado. El unico dato cuantitativo de rendimiento es la degradacion de 0,016 nats de perdida en los brazos diagnosticos `sigmoid-alf-*-pinned`.

## Requisitos de hardware

- VRAM estimada para el brazo de 9B (8,02B parametros totales): en BF16 aproximadamente 16 GB solo de pesos, mas estado de activaciones y KV cache; el repo pesa 74,7 GiB (80,2 GB) por la suite completa de cinco brazos, no por un unico checkpoint.
- VRAM estimada para los brazos de 3B-A0,5B (2,95B-3,00B totales): en BF16 aproximadamente 6 GB de pesos; la suite completa de quince brazos ocupa 82,7 GiB (88,8 GB).
- GPU recomendadas: no se especifican en la informacion disponible; la carga de ejemplo usa `device="cuda"` con `dtype=torch.bfloat16`, lo que requiere una GPU con soporte BF16 (Ampere o posterior, como A100, H100 o RTX 3090/4090).
- Cabe en consumer GPU: los brazos de 3B-A0,5B son compatibles con GPUs consumer de 24 GB en BF16; el brazo de 9B requiere al menos 16 GB solo para pesos, por lo que en tarjetas de 24 GB deja poco margen para activaciones y cache.
- Opciones de despliegue: los modelos no son compatibles con `transformers` via AutocLass convencional; se cargan con el paquete `incoherent-feedback`, con los scripts standalone del repositorio o mediante `hf_hub_download`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI. La model card indica `inference: false` en el pipeline tag.
- Latencia y throughput: no disponibles.
- Nota de descarga: el repositorio completo suma 157,4 GiB (169,0 GB) en 20 checkpoints; la propia model card recomienda descarga selectiva mediante `subfolder` o `allow_patterns`.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| HadaSmooth / Incoherent Feedback (brazo 9B) | 8,02B / 1,24B | no disponible | Apache-2.0 | Hugging Face, repo BellXP | 134,2B tokens, tokenizador DeepSeek-V3, foco en mecanismos de activaciones masivas |
| Incoherent Feedback (brazo 3B-A0,5B) | 2,95B-3,00B / 0,49B | no disponible | Apache-2.0 | Hugging Face, subcarpeta 3B-moe | 10B tokens FineWeb-Edu, tokenizador LLaMA-7B, quince variantes de enrutamiento |
| Alternativas comparables de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de modelos de referencia en la informacion proporcionada |

## Limitaciones y advertencias

- Solo ingles: la model card declara exclusivamente el idioma en, sin datos de rendimiento en otros idiomas.
- Riesgo de alucinacion: no evaluado; no hay benchmarks ni evaluaciones de calidad publicadas en la informacion disponible.
- Brazos diagnosticos: los subdirectorios `3B-moe/sigmoid-alf-*-pinned` son pruebas de frontera de la Proposicion 2(iii) y degradan el rendimiento (0,016 nats peor); la model card indica explicitamente que no deben desplegarse.
- Contexto y ventana: la longitud de contexto no esta documentada, lo que impide planificar cargas de trabajo de contexto largo.
- Compatibilidad: no es un modelo `transformers` estandar; requiere el paquete `incoherent-feedback` o los scripts de carga del repositorio, y la model card marca `inference: false`.
- Tamanos: descargar el repositorio completo supone 157,4 GiB (169,0 GB); es obligatorio usar `subfolder` o `allow_patterns` para evitar descargas innecesarias.
- Licencia Apache-2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de cambios, pero no se documentan garantias ni soporte.
- Madurez: checkpoints de investigacion publicados el 21 de diciembre de 2026, con cero descargas y cero likes en Hugging Face en la fecha de la ficha; no hay evidencia de uso en produccion.
- Sesgos: no se dispone de analisis de sesgos en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/BellXP/HadaSmooth
- Coleccion en Hugging Face: https://huggingface.co/collections/BellXP/incoherentfeedback-6b28b1dff4db6fa5d5b2e4b5
- Paper (arXiv:2612.31016): https://arxiv.org/abs/2612.31016
- Codigo en GitHub: https://github.com/BellXP/IncoherentFeedback
- Guia de benchmarks y replicacion: https://github.com/BellXP/IncoherentFeedback/blob/main/docs/EXPERIMENTS.md
- Licencia: https://github.com/BellXP/IncoherentFeedback/blob/main/LICENSE
- Dataset allenai/dolma3_mix-6T: https://huggingface.co/datasets/allenai/dolma3_mix-6T
- Dataset allenai/olmo-mix: https://huggingface.co/datasets/allenai/olmo-mix
- Dataset HuggingFaceFW/fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
