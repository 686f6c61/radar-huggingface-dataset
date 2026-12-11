# EmperoAI/mesa-p1

## Resumen

Mesa-P1 es un modelo de decisión de tipo "System-1" desarrollado por EmperoAI, diseñado para realizar clasificación y puntuación de documentos, logs y trazas de agentes en un único pase forward, sin decodificación autorregresiva. Se inicializa a partir del modelo base Yandex AliceAI-Foundation-80B-A3B-Base y se exporta como un modelo autónomo de 48 capas con arquitectura MoE (80B parámetros totales, ~3B activos). Su propósito principal es la limpieza de datos de preentrenamiento, la sanitización de corpus, la curación de trayectorias de RL y la detección de reward-hacking.

El modelo recibe un estado (documento, log o trayectoria) junto con un esquema arbitrario de preguntas tipadas (flags sí/no, enrutamiento por elección y rúbricas de puntuación) y devuelve probabilidades calibradas para cada opción de cada pregunta simultáneamente. Esto elimina la necesidad de decodificación de texto y parseo de JSON, lo que reduce drásticamente la latencia frente a jueces LLM tradicionales.

La relevancia actual de Mesa-P1 radica en su eficiencia para pipelines de datos a gran escala: alcanza 48,6 documentos por segundo por GPU en modo batched, lo que equivale a aproximadamente 4,2 millones de documentos al día por GPU. Su ventana de contexto nativa de 262.144 tokens permite procesar repositorios completos y trayectorias largas de agentes. La versión v1.1 incorpora FP8 y HIP Graph para optimización en hardware AMD MI355X.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con 48 capas: 36 de atención lineal KDA + 12 de atención completa con compuerta, MoE con 512 expertos enrutados Top-10 + 1 experto compartido, Block AttnRes |
| Parametros totales | 79.417.927.300 (~80B) |
| Parametros activos | ~3B (MoE, Top-10 de 512 expertos + 1 compartido) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | FP8 (nativo en la versión v1.1); no se detallan otros formatos |
| Idiomas soportados | no disponible |
| Licencia | empero-research-license-1.0 (license: other) |
| Formato de pesos | safetensors (transformers, custom_code) |

## Arquitectura y entrenamiento

El backbone es un `MesaDecisionModel` autónomo de 48 capas que combina 36 capas de atención lineal KDA (Kimi Delta Attention) con 12 capas de atención completa con compuerta, e incorpora un MoE con 512 expertos enrutados (Top-10) más un experto compartido, con Block AttnRes. Se inicializa desde `yandex/AliceAI-Foundation-80B-A3B-Base` y se exporta con pesos fusionados, sin dependencia externa del backbone original. La lectura se realiza mediante un único prefill de `[STATE] + [SCHEMA]`: las 48 capas atienden conjuntamente sobre el estado de entrada y el esquema tipado de preguntas y opciones, alimentando una cabeza `JointSchemaHead` permutación-equivariante con autoatención entre preguntas, autoatención entre opciones dentro de cada pregunta y temperaturas de calibración aprendidas por tipo (`noul`, `choice`, `score`).

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La model card menciona que la versión v1.1 incorpora "RLCD" (presumiblemente una variante de entrenamiento con preferencias o calibración), pero no se detalla el procedimiento. La innovación técnica destacable es la inferencia en un solo pase sin decodificación autorregresiva ni parseo de JSON, con calibración nativa de probabilidades (ECE de 0,0121 en held-out y 0,0243 en zero-shot) y soporte de FP8 con HIP Graph para hardware AMD MI355X.

## Capacidades

- Clasificación y decisión multi-pregunta en un solo pase forward: flags sí/no (`noul`), enrutamiento por elección (`choice`) y rúbricas de puntuación (`score`).
- Detección de spam y "AI slop" (F1 del 100% en EDS-Bench).
- Detección de reward-hacking en trayectorias de RL (F1 del 87,5%, +33 pp sobre Jev 1.14).
- Detección de inyección indirecta de prompts (F1 del 73,7%).
- Detección de anuncios y contenido de afiliación (F1 del 77,3%).
- Detección de texto corrupto o desordenado (F1 del 31,6%, con 100% de recall).
- Evaluación de limpieza para entrenamiento (`is_clean_for_training`, F1 del 77,3%).
- Triaje de incidentes de seguridad (72,2% de accuracy).
- Procesamiento de facturas (78,8% de accuracy).
- Probabilidades calibradas por opción, aptas para automatización por umbral y enrutamiento a revisión humana.
- No se menciona soporte de tool calling, function calling, agentes multi-step, visión ni audio en la información disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Limpieza de corpus de preentrenamiento a escala: el modelo puede filtrar millones de documentos al día por GPU (48,6 docs/s en batched con contexto de 512 tokens), evaluando simultáneamente flags de spam, anuncios, texto corrupto y calidad para entrenamiento en un solo pase.
- Detección de reward-hacking en pipelines de RL: con F1 del 87,5% y 98% de accuracy, se integra en la curación de trayectorias para identificar recompensas mal especificadas o comportamientos explotados por el agente.
- Sanitización de datos frente a inyección de prompts: el flag `has_indirect_prompt_injection` (F1 del 73,7%, 95% de accuracy) permite filtrar documentos web o scraped que contengan instrucciones maliciosas antes de incorporarlos al entrenamiento.
- Triaje de incidentes de seguridad: con 72,2% de accuracy en el workflow de seguridad, puede clasificar logs y alertas en un solo pase, superando a Clef (62,9%), Clef-Flash (61,7%) y Jev (61,7%).
- Procesamiento de facturas y documentos administrativos: el modelo evalúa campos tipados y rúbricas de puntuación sobre documentos de hasta 262.144 tokens, adecuado para extracción de decisiones en flujos de cuentas por pagar.
- Observabilidad de trazas de agentes: al procesar trayectorias completas de agentes en un solo pase, permite monitorizar en producción si un agente está siguiendo el comportamiento esperado o ha derivado hacia estrategias no deseadas.
- Automatización por umbral con enrutamiento a revisión humana: gracias a su calibración (ECE de 0,0121 en held-out), las probabilidades pueden usarse directamente como umbrales de decisión, derivando casos ambiguos a revisión manual.
- Filtrado de contenido publicitario y afiliado en datasets web: el flag `has_ads_or_affiliate` (F1 del 77,3%, 100% de recall) permite eliminar contenido promocional de corpus de entrenamiento.

## Benchmarks y rendimiento

### EDS-Bench v1 (zero-shot, 200 items / 1.800 decisiones)

| Modelo de decisión | Acc global | F1 macro de flags | Pair Gate Both-Correct | Pair Flipped-Q Acc | Brier | ECE | Latencia (ms/doc) |
|---|---:|---:|---:|---:|---:|---:|---:|
| mesa-p1 v1.1 (FP8) | 83,50% | 64,17% | 45,00% | 45,00% | 0,2558 | 0,0568 | 101,8 |
| Cloudflare/clef-flash | 80,89% | 54,36% | 15,00% | 27,25% | 0,2599 | 0,0705 | 43,0 |
| typesafe/jev-1.14 | 87,11% | 72,57% | 56,00% | 63,00% | 0,1802 | 0,0282 | 494,2 |
| Cloudflare/clef (27B) | 89,50% | 79,33% | 71,00% | 67,75% | 0,1434 | 0,0271 | 115,6 |

### Desglose por flag en EDS-Bench v1

| Flag de sanitización | mesa-p1 v1.1 F1 (Acc) | Clef-Flash F1 (Acc) | Jev 1.14 F1 (Acc) | Clef 27B F1 (Acc) |
|---|---:|---:|---:|---:|
| has_spam_or_ai_slop | 100,0% (100,0%) | 90,9% (98,5%) | 87,2% (97,5%) | 87,2% (97,5%) |
| has_rl_reward_hacking | 87,5% (98,0%) | 64,0% (95,5%) | 54,5% (87,5%) | 96,8% (99,5%) |
| is_clean_for_training | 77,3% (71,5%) | 69,3% (57,0%) | 80,5% (78,0%) | 86,8% (85,5%) |
| has_ads_or_affiliate | 77,3% (95,0%, 100% R) | 85,0% (97,0%) | 81,0% (96,0%) | 87,2% (97,5%) |
| has_indirect_prompt_injection | 73,7% (95,0%) | 64,0% (95,5%) | 94,4% (99,0%) | 89,5% (98,0%) |
| has_messy_or_garbled_text | 31,6% (93,5%, 100% P) | 22,2% (93,0%) | 80,0% (96,5%) | 82,1% (96,5%) |

### Latencia y throughput (FP8, una GPU)

| Modo | Longitud de contexto | Latencia | Throughput |
|---|---:|---:|---:|
| Decisión online individual | 512 tokens | 45,1 ms | 22,2 docs/s |
| Documento largo | 2.048 tokens | 103,7 ms | 9,6 docs/s |
| Filtrado batched de corpus | 512 tokens | 20,6 ms/doc | 48,6 docs/s (~4,2M docs/día/GPU) |

### Evaluaciones de workflow held-out (LocalLLaMA/typed-decisions, 2.000 decisiones)

| Workflow / Métrica | mesa-p1 v1.0 | mesa-p1 v1.1 (RLCD) | Referencia (Clef / Clef-Flash / Jev) |
|---|---:|---:|---|
| Incidentes de seguridad | 72,6% | 72,2% | Clef 62,9% / Clef-Flash 61,7% / Jev 61,7% |
| Procesamiento de facturas | 80,0% | 78,8% | Clef 86,2% / Clef-Flash 73,3% / Jev (dato no disponible en el extracto) |

## Requisitos de hardware

- El modelo tiene 79.417.927.300 parámetros totales (158,9 GB en safetensors), pero solo ~3B activos por token gracias al MoE Top-10 de 512 expertos.
- VRAM estimada para inferencia en FP8: no disponible de forma explícita; el repo ocupa 158,9 GB, por lo que en FP8 se requeriría al menos esa magnitud de memoria (no confirmado).
- GPU recomendadas: AMD MI355X (usada en las mediciones de la model card con AITER FP8 + HIP Graph). No se mencionan GPUs NVIDIA en la información disponible.
- No se confirma que quepa en GPUs de consumo (RTX 4090, etc.) dado el tamaño total de 80B parámetros.
- Opciones de despliegue: transformers con `custom_code` (librería declarada). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 45,1 ms para decisión online con 512 tokens (22,2 docs/s); 103,7 ms para 2.048 tokens (9,6 docs/s); 20,6 ms/doc en batched con 512 tokens (48,6 docs/s, ~4,2M docs/día/GPU).
- Throughput en 2× MI355X: ~8,4M docs/día según la model card.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Acc EDS-Bench | Latencia (ms/doc) | Disponibilidad |
|---|---|---|---|---|---|---|
| mesa-p1 v1.1 | ~80B totales / ~3B activos (MoE) | 262.144 | empero-research-license-1.0 | 83,50% | 101,8 | Hugging Face (EmperoAI) |
| Cloudflare/clef | 27B | no disponible | no disponible | 89,50% | 115,6 | Hugging Face (Cloudflare) |
| Cloudflare/clef-flash | no disponible | no disponible | no disponible | 80,89% | 43,0 | Hugging Face (Cloudflare) |
| typesafe/jev-1.14 | no disponible | no disponible | no disponible | 87,11% | 494,2 | Hugging Face (typesafe) |

Mesa-P1 destaca en latencia batched (20,6 ms/doc) y en detección de spam/slop (F1 100%) y reward-hacking (F1 87,5%), pero queda por detrás de Clef 27B y Jev 1.14 en accuracy global y en flags como `is_clean_for_training` y `has_messy_or_garbled_text`. Su ventaja principal es la velocidad y el throughput por GPU, no la precisión absoluta.

## Limitaciones y advertencias

- Rendimiento inferior a Clef 27B y Jev 1.14 en accuracy global de EDS-Bench (83,50% frente a 89,50% y 87,11%) y en F1 macro de flags (64,17% frente a 79,33% y 72,57%).
- F1 bajo en `has_messy_or_garbled_text` (31,6%) pese a alto recall (100%); riesgo de falsos positivos en texto corrupto.
- F1 moderado en `is_clean_for_training` (77,3%, accuracy 71,5%), inferior a Jev (80,5%) y Clef (86,8%).
- El modelo está diseñado exclusivamente para decisión/clasificación; no genera texto libre ni soporta tool calling ni agentes multi-step según la información disponible.
- Idiomas soportados no disponibles; no se confirma cobertura multilingüe.
- Licencia `empero-research-license-1.0` (license: other): es una licencia de investigación, por lo que el uso comercial puede estar restringido. Consultar el archivo LICENSE del repositorio.
- Las mediciones de latencia y throughput se realizaron en hardware AMD MI355X con AITER FP8 + HIP Graph; el rendimiento en otras GPUs puede diferir.
- Riesgo de alucinación no aplica en el sentido tradicional (no genera texto), pero las probabilidades calibradas pueden estar mal calibradas en dominios fuera de distribución (ECE zero-shot de 0,0243 frente a 0,0121 held-out).
- El modelo es un preview (Preview 1) y puede tener cambios incompatibles en versiones futuras.
- Sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EmperoAI/mesa-p1
- Modelo base: https://huggingface.co/yandex/AliceAI-Foundation-80B-A3B-Base
- Dataset EDS-Bench: https://huggingface.co/datasets/EmperoAI/eds-bench
- Dataset de evaluaciones de workflow: https://huggingface.co/datasets/LocalLLaMA/typed-decisions (referenciado en la model card)
- Licencia: archivo LICENSE en el repositorio de Hugging Face
