# BellXP/IncoherentFeedback

## Resumen
IncoherentFeedback es un repositorio de checkpoints de investigación publicados por BellXP (autores: Peng Xu y Jiacheng Sun) que acompaña al artículo *Incoherent Feedback: Eliminating Massive Activations at Softmax Boundaries* (arXiv:2612.31016). No es un modelo único, sino una colección de 20 checkpoints de preentrenamiento (5 variantes de ~9B y 15 variantes de ~3B con 0,49B activos) que sirven para validar empíricamente una hipótesis sobre cómo se generan las "massive activations" en las capas finales de transformadores y cómo eliminarlas mediante rotaciones Hadamard plegables offline (HadaSmooth) y centrado por EMA en routers MoE (RouterEMACentering).

El problema que aborda es técnico y de infraestructura de entrenamiento: las proyecciones lineales entrenadas con AdamW sobre estados ocultos de media no nula antes de una frontera softmax reciben un gradiente de modo común de rango 1 que acumula picos de activación en capas tardías, incluso en troncos entrenados con Muon. La propuesta elimina esos picos a coste cero en inferencia mediante una rotación Hadamard que se pliega en los pesos de despliegue, y extiende el criterio de invariancia de desplazamiento puntual a los routers MoE con softmax.

Es relevante ahora porque ofrece artefactos reproducibles (código puro PyTorch sin dependencias de Megatron-LM ni Transformer Engine, cargadores de un solo archivo y guía de reproducción) para estudiar estabilidad numérica, cuantización PTQ y entrenamiento de MoE a gran escala. El repositorio ocupa 169,0 GB y está publicado con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only MoE; suite 9B con mHC + MLA, suite 3B con Pre-RMSNorm + RoPE estándar |
| Parametros totales | 8,02B (suite 9B); 2,95B–3,00B (suite 3B-A0.5B) |
| Parametros activos | 1,24B (suite 9B); 0,49B (suite 3B-A0.5B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No se detallan formatos concretos; el repositorio incluye etiquetas de quantizacion y PTQ y capas de proyección con arquitectura Hadamard (H_1280 = H_20 ⊗ H_64) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (4 shards por variante de 9B, ≤4,5 GB/shard; 2 shards por variante de 3B, ≤3,07 GB/shard), cargadores en PyTorch |

## Arquitectura y entrenamiento
La suite de 9B (5 brazos, 74,7 GiB / 80,2 GB) utiliza una arquitectura MoE con mHC (multi-head latent attention) y MLA, con 8,02B parámetros totales y 1,24B activos, entrenada durante 134,2B tokens con `seed=1234` y el tokenizador de `deepseek-ai/DeepSeek-V3`. Cada brazo aísla una variable: HadaSmooth en la LM-head (H_1280 = H_20 ⊗ H_64), congelación de la γ final de RMSNorm y stop-grad mean en la LM-head.

La suite de 3B-A0.5B (15 brazos bajo `3B-moe/`, 82,7 GiB / 88,8 GB) emplea 27 capas Pre-RMSNorm con RoPE y MoE estándar de 2,95B–3,00B parámetros totales con 0,49B activos, entrenada 10,0B tokens de FineWeb-Edu por brazo con `seed=42` y el tokenizador de `huggyllama/llama-7b`. Cubre regímenes de enrutamiento No-Aux, 1-Shared + Top-7, Switch Softmax + Aux y DeepSeek Sigmoid + ALF. Los datasets de referencia del repositorio son `allenai/dolma3_mix-6T`, `allenai/olmo-mix` y `HuggingFaceFW/fineweb-edu`.

La innovación central es la eliminación de activaciones masivas mediante HadaSmooth (y Dual-Hadamard para embeddings atados), aplicable como rotación plegada offline sobre `W_deploy ← W @ H_1280` sin coste en inferencia. El mismo criterio de invariancia de desplazamiento puntual da lugar a RouterEMACentering, plegable en routers softmax de MoE. El paper predice, y los checkpoints diagnostican, degradación en routers Sigmoid+ALF (no invariantes a desplazamiento) y autocancelación en claves de atención causal sin rotar. Los brazos `3B-moe/sigmoid-alf-*-pinned` están marcados explícitamente como tests de frontera de la Proposición 2(iii) y no deben desplegarse.

## Capacidades
- Generación de texto en inglés mediante pipeline `text-generation`.
- Investigación de estabilidad numérica y eliminación de massive activations replicable con checkpoints emparejados (baseline vs. tratado).
- Enrutamiento MoE en cuatro regímenes distintos (No-Aux, 1-Shared + Top-7, Switch Softmax+Aux, DeepSeek Sigmoid+ALF).
- Plegado offline de rotaciones Hadamard y de centrado EMA de router, con flags idempotentes (`fold_hadamard`, `fold_router_ema`).
- Carga sin dependencias de Megatron-LM ni Transformer Engine; alternativamente, cargador de un solo archivo (`modeling_mhc_moe.py`, `modeling_3b_moe.py`) con `hf_hub_download` e `importlib`.
- Compatibilidad con cuantización PTQ (etiquetada, sin detalles de formatos).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso
- Reproducción académica del mecanismo común de gradiente: cargar `9B-baseline` y `9B-hadasmooth` y comparar la magnitud de activaciones en capas finales sobre el mismo prompt para verificar la eliminación de picos.
- Estudio de regímenes de enrutamiento MoE: comparar los 15 brazos de `3B-moe/` para medir el impacto de No-Aux, 1-Shared+Top-7, Switch y Sigmoid+ALF en pérdida y estabilidad.
- Validación de plegado offline antes de producción: ejecutar `fold_hadamard=True` y `fold_router_ema=True` (idempotentes) y comprobar equivalencia numérica con la versión sin plegar.
- Integración como referencia de implementación limpia: usar los scripts standalone `modeling_mhc_moe.py` y `modeling_3b_moe.py` como plantilla para cargar MoE en PyTorch puro sin stack de entrenamiento.
- Investigación en cuantización PTQ: emplear los checkpoints con rotación Hadamard preplegada para estudiar la interacción entre cuantización y activaciones masivas.
- Auditoría de errores de diseño en routers: reproducir la degradación de los brazos `sigmoid-alf-*-pinned` (+0,016 nat de pérdida peor) como prueba de que RouterEMACentering no debe aplicarse a enrutadores no invariantes a desplazamiento.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La única cifra de rendimiento reportada en la model card es la diferencia de pérdida en los brazos diagnósticos `sigmoid-alf-*-pinned` (+0,016 nat peor) frente a la variante sin RouterEMACentering. El repositorio enlaza a una guía de reproducción y experimentos (`docs/EXPERIMENTS.md`), pero no se incluyen tablas MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita. Como referencia de tamaños almacenados, cada variante de 9B ocupa 4 shards de hasta 4,5 GB y la suite completa de 9B pesa 74,7 GiB (80,2 GB); cada variante de 3B ocupa 2 shards de hasta 3,07 GB, con la suite completa en 82,7 GiB (88,8 GB). La carga de ejemplo de la model card usa `dtype=torch.bfloat16` en GPU CUDA, pero no se especifica el pico de VRAM de inferencia.
- GPU recomendadas: no disponible.
- ¿Cabe en GPU consumer?: no disponible.
- Opciones de despliegue: el repositorio declara `inference: false` y recomienda carga selectiva mediante `subfolder` o `allow_patterns`; la carga soportada es a través del paquete `incoherent-feedback[hub]` instalado desde Git o mediante los cargadores standalone del propio repo con `transformers`, `safetensors` y `huggingface_hub`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| BellXP/IncoherentFeedback | 8,02B / 3B | 1,24B / 0,49B | No disponible | Apache-2.0 | Checkpoints de investigación, 20 variantes |
| DeepSeek-V3 (tokenizador de referencia) | No disponible en la informacion | No disponible | No disponible | No disponible | Solo se cita su tokenizador para la suite 9B |
| LLaMA-7B (tokenizador de referencia) | No disponible en la informacion | No disponible | No disponible | No disponible | Solo se cita su tokenizador para la suite 3B |

No hay modelos comparables de propósito general documentados en la información proporcionada; la comparación relevante es interna entre los 20 brazos del propio repositorio.

## Limitaciones y advertencias
- Son checkpoints de investigación diseñados para probar una hipótesis, no modelos listos para producto; el repositorio declara `inference: false`.
- Los brazos `3B-moe/sigmoid-alf-*-pinned` son tests diagnósticos y no deben desplegarse: degradan el enrutador no invariante a desplazamiento (+0,016 nat peor pérdida).
- Solo se soporta inglés; no hay cobertura multilingüe documentada.
- Longitud de contexto no documentada, lo que impide planificar casos de uso de contexto largo.
- No hay datos de benchmarks que permitan estimar calidad downstream; el riesgo de alucinación no está cuantificado.
- El repositorio total ocupa 169,0 GB; descargarlo completo bloquea disco y red, y requiere selección por `subfolder` o `allow_patterns`.
- Los flags de plegado (`fold_hadamard`, `fold_router_ema`) son idempotentes, pero las variantes de 3B HadaSmooth ya están preplegadas (`lm_head_hadamard_folded: true`), por lo que aplicar doble plegado manual en esos pesos introduciría errores.
- La licencia Apache-2.0 permite uso comercial con las obligaciones habituales de atribución y aviso de cambios, pero el estado experimental de los pesos hace recomendable validar cualquier uso en producción.

## Enlaces
- Hugging Face: https://huggingface.co/BellXP/IncoherentFeedback
- Colección en Hugging Face: https://huggingface.co/collections/BellXP/incoherentfeedback-6b28b1dff4db6fa5d5b2e4b5
- Paper: https://arxiv.org/abs/2612.31016
- Repositorio de código: https://github.com/BellXP/IncoherentFeedback
- Guía de experimentos y reproducción: https://github.com/BellXP/IncoherentFeedback/blob/main/docs/EXPERIMENTS.md
- Licencia: https://github.com/BellXP/IncoherentFeedback/blob/main/LICENSE
