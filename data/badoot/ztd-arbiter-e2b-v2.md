# badoot/ztd-arbiter-e2b-v2

## Resumen

`ztd-arbiter-e2b-v2` es un modelo de decisión de tipo "System One" (una única pasada hacia delante con `logits_to_keep=1`) desarrollado por el usuario badoot sobre `google/gemma-4-E2B-it`, afinado con LoRA en BF16 (rango 32) y publicado como GGUF `Q4_K_M` de 3,2 GB. Su función no es generar texto libre, sino actuar como plano de control para agentes: clasifica enrutamiento de intención y complejidad, decide escalado previo al turno, emite votos binarios calibrados para un tribunal de consenso y sirve como juez de criterios de evaluación.

El modelo es relevante porque unifica en un único artefacto de ~2B parámetros cuatro roles que habitualmente exigen modelos separados (router, verificador de seguridad, juez de evaluación y votante de consenso), con un coste declarado de ~2,4–2,6 GiB de VRAM y 16,0 ms de latencia p50 por celda. Sus cabeceras desacopladas (`Choice` y `Noul`) permiten ejecutar decisiones con umbrales calibrados y reutilizar el mismo checkpoint en despliegues locales de gobernanza de agentes, con validación end-to-end incluida en la model card.

La arquitectura subyacente hereda la del modelo base Gemma 4 E2B (transformer denso, no MoE según los metadatos disponibles, con 4.647.450.147 parámetros en pesos completos), con un contexto operativo autocapado a 8K tokens en el motor ZTD. El idioma declarado es únicamente inglés y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso derivado de `google/gemma-4-E2B-it` con cabeceras de decisión desacopladas (`Choice` y `Noul`) y ejecución de una sola pasada (`logits_to_keep=1`) |
| Parametros totales | 4.647.450.147 (metadatos del Hub); ~2B nominales del modelo base |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 8K tokens (autocapado en el motor ZTD); no se detalla la ventana nativa del modelo base |
| Tipos de cuantizacion | `Q4_K_M` (GGUF publicado); checkpoint BF16 de origen |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`ztd-arbiter-e2b-v2-Q4_K_M.gguf`, 3,2 GB); LoRA BF16 fusionada antes de cuantizar |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E2B-it` (commit `4adf15748de9e1a0097b6274cee9c15836c41c37`) y se afina con LoRA pura en BF16 con rango 32, `alpha=64`, tasa de aprendizaje `1e-4`, `label_smoothing=0.05`, `vocab_anchor_weight=0.05` y 336 pasos, alcanzando `best_val=95.08%` con `NLL=0.1835` según la model card. El adaptador se fusiona y se cuantiza a `Q4_K_M` (3,2 GB). El dataset de entrenamiento es `badoot/ztd-datasets`, con 5.375 trazas de entrenamiento y 793 de validación, sin truncamientos y con 931 solapamientos eliminados del conjunto retenido.

La innovación técnica principal es la separación de cabeceras: la escalada previa al turno se resuelve con una cabeza `Choice(stay, escalate)` de dos opciones permutadas, lo que elimina la transferencia negativa multitarea que el autor reporta en la versión v1 con `Noul` compartida. Además, el GGUF incrusta la plantilla de chat `tokenizer.chat_template.systemone` para la ejecución nativa de `EngineBackend.Decide`. El autor también reporta la eliminación del sesgo de estrictitud observado en modelos frontera: `Δ_bias = +0,11 pp [-2,92, +3,18]` frente a Perplexity 27B y `+0,55 pp [-3,26, +4,16]` frente a TypeSafe Jev 1.16 sobre `n = 725` criterios de producción auditados. No se documenta en la información disponible el uso de RLHF, DPO ni la composición detallada del dataset.

## Capacidades

- Clasificación de intención, complejidad y postura (routing inicial de tres ejes con salida `Choice` y decisión por `argmax`).
- Decisión binaria de escalada previa al turno (`stay` frente a `escalate`) con umbral recomendado de 0,60.
- Votación calibrada para tribunales de consenso (5 asientos ML-DSA-65 L2) con umbral recomendado de 0,70 y `Brier 0.0019` en la validación en vivo.
- Evaluación de criterios y juez de calidad, incluido `factual_reporting`, con umbral recomendado de 0,50.
- Ejecución en una sola pasada con `logits_to_keep=1` y plantilla de chat `systemone` incrustada en el GGUF.
- Integración declarada con el motor ZTD (`EngineBackend.Decide`, `ztd >= v1.19.2`) como operador de decisión en GPU.
- Generación de texto conversacional (tag `conversational`), aunque la finalidad principal es la clasificación; no hay datos sobre tool calling, agentes de múltiples pasos ni capacidad de visión en la información disponible.
- Capacidad multilingüe limitada al inglés declarado.

## Casos de uso

- Enrutamiento de agentes en producción: el modelo clasifica cada petición en intención, complejidad y postura en una sola pasada y `argmax`, lo que permite despachar tráfico local o hacia modelos mayores con 97,44% de acierto en validación retenida.
- Control de escalado previo al turno: con la cabeza `Choice(stay, escalate)` al 91,07% (`Q4_K_M`) y umbral 0,60, se reducen las llamadas a modelos frontera; en las validaciones end-to-end reportadas con `hybrid-muse-ember-arbiter-v2` se ahorraron un 33% de escalados frente a v1.
- Tribunal de consenso para gobernanza criptográfica: cinco asientos ML-DSA-65 se apoyan en los votos binarios calibrados del modelo (100% en 24/24 consultas en vivo) para fijar quórum 3-de-5 en decisiones críticas de agentes.
- Juez de evaluación automatizada: con umbral 0,50 y 90,0% en el juez estratificado, se emplea para puntuar respuestas y criterios de calidad en pipelines de evaluación continua sin depender de APIs externas.
- Verificación de informes factuales: la tarea `factual_reporting` alcanza 87,5% en retenido, útil para filtrar afirmaciones no respaldadas en flujos de generación aumentada con recuperación.
- Despliegue local en un único operador: con ~2,4–2,6 GiB de VRAM y 16 ms p50 por celda, cabe en GPU de consumo y permite operar router, tribunal y juez simultáneamente desde un solo GGUF de 3,2 GB.
- Auditoría y trazabilidad de decisiones: la combinación de umbrales calibrados y firmas ML-DSA-65 en el tribunal del motor ZTD facilita registrar y verificar cada decisión en entornos regulados.

## Benchmarks y rendimiento

Resultados declarados en la model card (conjunto retenido de 1.077 consultas):

| Modelo | Params | Val 4 tareas (n=793) | Escalada (n=168) | Tribunal en vivo (n=24) | Juez estratificado (n=160) | Juez factual (n=40) |
|---|---|---|---|---|---|---|
| `ztd-arbiter-e2b-v2` (BF16) | 2B | 95,08% | 92,3% | 100,0% | 88,1% | 87,5% |
| `ztd-arbiter-e2b-v2` (`Q4_K_M`, 16 ms) | 2B | 94,83% | 91,1% | 100,0% | 90,0% | 87,5% |
| Perplexity `Decider V1.3` | 27B | 83,98% | 44,0% | 95,8% | 80,6% | 77,5% |
| NVIDIA `Nemotron-3.5-Decision-8B` (BF16) | 8B | 83,61% | 64,3% | 95,8% | 83,1% | 80,0% |
| TypeSafe `Jev 1.16` | Alojado | 79,70% | 26,8% | 95,8% | 81,9% | 90,0% |

Detalle por rol en la versión `Q4_K_M`: router inicial 97,44% (`AUROC 1.000`, `Brier 0.001`); escalada 91,07% (`BF16 92,26%`, `AUROC 0.957`); tribunal 97,15% en validación (`AUROC 0.981`); juez de criterios 91,93% en validación (`AUROC 0.963`).

Validación end-to-end (`default-suite@1.49.0`, `--posture consensus`): `hybrid-muse-ember-arbiter-v2` obtiene 98/104 (94,2%) con 42,3% de tráfico solo local a coste 0; `hybrid-mistral5-flash-arbiter-v2` obtiene 93/104 (89,4%) con 0 inválidos. No se han publicado resultados de MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~2,4–2,6 GiB en `Q4_K_M` con contexto autocapado a 8K tokens, según la model card.
- GPU recomendadas: cualquier GPU con al menos 3 GiB de VRAM utilizable; en la documentación del proyecto no se especifican modelos concretos.
- Cabe en GPU de consumo: sí, el GGUF `Q4_K_M` de 3,2 GB está pensado para ejecución local con `llama.cpp`; no hay datos específicos sobre RTX 4090 o GPUs integradas.
- Opciones de despliegue: `llama.cpp` (vía `ztd operator start` con `--inference-llamacpp-gpu-layers=all`), motor ZTD (`v1.19.2+`) y compatibilidad declarada con endpoints del Hub. No se mencionan vLLM, TGI ni Ollama.
- Latencia y rendimiento: 16,0 ms p50 por celda en el rol de router con `Q4_K_M`; no se detalla throughput.
- Requisito de software: `ztd >= v1.19.2` para la cabeza `Choice(stay, escalate)` recortada (sinónimo del router `SystemOneEscalationDecisionRequest`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento declarado |
|---|---|---|---|---|---|
| `badoot/ztd-arbiter-e2b-v2` | 4,65B en pesos (2B nominal) | 8K autocapado | Apache 2.0 | GGUF en Hugging Face | 94,83% val 4 tareas; 100% tribunal |
| Perplexity `Decider V1.3` | 27B | No disponible | No disponible | No disponible | 83,98% val; 44,0% escalada |
| NVIDIA `Nemotron-3.5-Decision-8B` | 8B | No disponible | No disponible | No disponible | 83,61% val; 64,3% escalada |
| TypeSafe `Jev 1.16` | Alojado (no disponible) | No disponible | No disponible | Servicio alojado | 79,70% val; 90,0% juez factual |

Los tres comparables se toman de la tabla de la propia model card; no hay datos independientes sobre sus especificaciones en la información disponible. El diferencial declarado está en tamaño (2B frente a 8B y 27B), especialización por cabecera y despliegue local, no en un catálogo generalista de benchmarks.

## Limitaciones y advertencias

- Modelo específico de decisión: no está orientado a generación abierta ni a tareas generales fuera de las cuatro cabeceras entrenadas; su uso fuera de ese dominio carece de validación.
- Idioma: solo inglés declarado; el rendimiento en castellano u otros idiomas no está documentado.
- Contexto: 8K tokens autocapados; puede ser insuficiente para trazas o documentos largos.
- Riesgo de alucinación y calibración: los umbrales recomendados (0,60, 0,70, 0,50) son específicos de cada rol y no deben mezclarse; reutilizarlos en otra tarea invalida la calibración declarada.
- Dependencia de software: la cabeza de escalada desacoplada exige `ztd >= v1.19.2`; fuera del motor ZTD habrá que gestionar la plantilla `systemone` manualmente.
- Datos de entrenamiento: 5.375 trazas de un dataset propio del autor; sesgos heredados de `gemma-4-E2B-it` y del dominio de trazas de gobernanza ZTD.
- Madurez: repositorio con 0 descargas y 0 likes en el momento de la consulta, y benchmarks reportados por el propio autor; no hay validación externa independiente.
- Licencia: Apache 2.0 en el modelo, pero conviene revisar las condiciones del modelo base `google/gemma-4-E2B-it` antes de uso comercial.
- Integridad: el archivo GGUF debe verificarse con el SHA-256 publicado (`80f0926f4470a329d67f9f21775a1122758d3b04a3a39fde369df5fa130952e2`); cualquier discrepancia impide su uso seguro.
- Publicación reciente (31 de diciembre de 2026): el ecosistema de integraciones y la documentación pueden cambiar.

## Enlaces

- Hugging Face: https://huggingface.co/badoot/ztd-arbiter-e2b-v2
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Dataset: `badoot/ztd-datasets` (referenciado en los metadatos del Hub)
- Paper (Zenodo): https://doi.org/10.5281/zenodo.25817871
- Código: https://github.com/zerotrustdata/ztd
- Configuración de entrenamiento: https://github.com/zerotrustdata/ztd/blob/main/posttrain-kit/configs/train/ztd-arbiter-gemma4-e2b-v2.yaml
- Leaderboard: https://opendevops.ai/
