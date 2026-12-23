# naiss-se/ting-qwen35-4b-v1

## Resumen

`naiss-se/ting-qwen35-4b-v1` es un adaptador LoRA de 82 MB (repo de 0,1 GB) entrenado sobre el modelo base `Qwen/Qwen3.5-4B` para toma de decisiones administrativas en sueco. Lo desarrolla NAISS (National Academic Infrastructure for Supercomputing in Sweden), con entrenamiento en el superordenador Berzelius de la Universidad de Linköping y financiación de la Knut and Alice Wallenberg Foundation (KAW).

El modelo resuelve un problema muy concreto: clasificar y decidir casos de administración pública sueca con probabilidades bien calibradas, de modo que pueda usarse en cascadas con abstención conforme (conformal prediction) y derivar a un humano los casos ambiguos. Se presenta como "Tier-1" dentro de una arquitectura de cascada de tres niveles junto a un cabezal de embeddings (`SagaEmbed`) y un modelo mayor (`ting-gemma4-31b-v1`).

Su relevancia radica en que combina licencia Apache-2.0, un tamaño de despliegue mínimo (adaptador LoRA de 82 MB sobre un base de 4B) y métricas de calibración explícitas (ECE 0.0104, umbral de abstención `tau_97 = 0.61`), lo que lo hace apto para despliegue on-premise en entornos públicos sin exposición a APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen/Qwen3.5-4B) con adaptador LoRA (r=32, alpha=64) |
| Parametros totales | No disponible (modelo base de 4B; adaptador LoRA de 82 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (entrenado en BF16; el adaptador se distribuye en safetensors) |
| Idiomas soportados | Sueco (sv) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 y alpha 64 en BF16 montado sobre `Qwen/Qwen3.5-4B`. Se entrenó sobre 43.971 preguntas de decisión administrativa sueca filtradas por cumplimiento, procedentes de cinco agencias públicas suecas, con una función de pérdida conjunta de entropía cruzada y calibración Brier. Posteriormente se aplicó temperature scaling sobre el conjunto de desarrollo (T = 1.20) y se fijó un umbral de abstención por conformal prediction de partición (`tau_97 = 0.61`).

La innovación técnica principal no está en la arquitectura sino en el procedimiento de calibración: el modelo produce en un único forward pass probabilidades calibradas sobre opciones de respuesta (etiquetas A-J), lo que permite sustituir el enrutado de herramientas basado en JSON por decisiones con probabilidad calibrada y abstención estadísticamente garantizada. El conjunto de entrenamiento excluye explícitamente `jo_tillsyn`, `COURTS` y datos personales (PII).

## Capacidades

- Clasificación y decisión administrativa en sueco sobre preguntas de opción múltiple (etiquetas A-J) en un único forward pass.
- Probabilidades calibradas (ECE 0.0104) aptas para umbrales de abstención conforme.
- Razonamiento contrafactual: 93.0% de acierto en el conjunto `WhatIf`.
- Decisión selectiva: 98.60% de precisión con cobertura del 90%.
- Enrutado determinista de flujos agénticos mediante probabilidades calibradas en lugar de tool calling con JSON.
- Evaluación como juez de recompensa calibrado (RLVR) para post-entrenamiento de LLMs en sueco, con puerta de calibración obligatoria (ECE <= 0.05).
- Capacidades multilingües: no disponibles; el modelo está orientado exclusivamente al sueco.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Soporte a la decisión pública y triaje on-premise: el modelo clasifica casos administrativos con probabilidades calibradas y un umbral de abstención (`tau_97 = 0.61`) que deriva automáticamente los casos ambiguos a un gestor humano, sin exposición a APIs externas.
- Cascada de tres niveles con abstención conforme: como Tier-1 (~80 ms), resuelve el 55,3% del tráfico con 95,16% de precisión standalone, escalando el 6,0% más difícil a un modelo Tier-2 de 31B y el 2,1% restante a revisión humana, para una precisión automatizada del 96,58% con 97,88% de cobertura.
- Enrutado de flujos agénticos deterministas: sustituye el enrutado frágil basado en JSON por una única pasada forward con probabilidades calibradas, lo que simplifica la lógica de orquestación y hace el comportamiento auditable.
- Juez de recompensa calibrado (CascadeRLJudge): se emplea para puntuar salidas durante el post-entrenamiento de LLMs suecos, con una puerta de calibración que exige ECE <= 0,05 antes de aceptar el juez.
- Fusión aumentada por precedentes: combinado con el encoder `sv-embed-saga-v2` (kNN de precedentes de 512 dimensiones en menos de 2 ms) alcanza 94,69 SDB, 86,11% Macro-F1 y 0,0070 ECE, y además muestra casos de praxis sueca citables para explicabilidad.
- Despliegue en portátil o edge: al ser un adaptador LoRA de 82 MB más un índice de precedentes de 43 MB, cabe en equipos de desarrollo modestos y permite pruebas locales de flujos de decisión.
- Evaluación de contrafactuales normativos: el 93,0% en `WhatIf` permite simular cómo cambia una decisión al modificar un hecho del expediente, útil para formación de gestores y revisión de criterios.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| SDB Score (SwedishDecisionBench v1) | 94,30 |
| Posicion standalone | #2 de 23 modelos |
| Precision held-out | 95,16% (vs. 62,46% zero-shot en Qwen3.5-4B) |
| ECE | 0,0104 (vs. 0,0827 zero-shot) |
| Macro-F1 | 85,66% |
| Precision selectiva @ 90% cobertura | 98,60% |
| WhatIf (contrafactuales) | 93,0% |

Precisión held-out por agencia (n = 5.949):

| CSN Studiemedel | Förvaltning Nästa Steg | ÖKS Överklagande | ÖNH Överklagande | Skolinspektionen Tillsyn |
|---|---|---|---|---|
| 98,0% | 98,5% | 88,2% | 47,1% | 87,9% |

Cascada de tres niveles: precisión automatizada del 96,58% con cobertura del 97,88% (36,59% Tier-0, 55,27% Tier-1, 6,02% Tier-2, 2,12% abstención humana) y latencia media de 111,1 ms.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El adaptador LoRA ocupa 82 MB; el modelo base Qwen3.5-4B en BF16 requiere aproximadamente 8 GB de VRAM, y en cuantización de 4 bits alrededor de 2,5-3 GB (estimación orientativa, no publicada por el autor).
- GPU recomendadas: no especificadas por el autor. Por tamaño del base, cabría en RTX 4090, A100 y H100; también en GPUs consumer de 8 GB o más en BF16 y de 4 GB en cuantización.
- Cabe en GPU consumer: sí, al tratarse de un base de 4B con adaptador de 82 MB.
- Opciones de despliegue: PEFT + Transformers (código de ejemplo en la model card); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: latencia media de ~80 ms como Tier-1 en la cascada (111,1 ms de media para la cascada completa). Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `naiss-se/ting-qwen35-4b-v1` | Base 4B + LoRA 82 MB | No disponible | SDB 94,30; 95,16% acc; ECE 0,0104 | Apache-2.0 | Hugging Face |
| `naiss-se/ting-nemotron35-8b-v1` | Base 8,49B | No disponible | SDB 96,31; 96,96% acc; Macro-F1 90,57%; ECE 0,0088 | No disponible | Hugging Face |
| `naiss-se/ting-gemma4-31b-v1` | Base 31B | No disponible | #1 standalone Macro-F1 85,88% | No disponible | Hugging Face |
| `Qwen/Qwen3.5-4B` (zero-shot) | 4B | No disponible | 62,46% acc; ECE 0,0827 | No disponible | Hugging Face |

## Limitaciones y advertencias

- Ámbito lingüístico restringido: solo sueco; no hay evidencia de rendimiento en otros idiomas.
- Rendimiento desigual por agencia: 47,1% de precisión en ÖNH Överklagande frente a 98,5% en Förvaltning Nästa Steg, lo que desaconseja su uso sin revisión en dominios de apelación.
- Riesgo de alucinación: el modelo está diseñado para clasificación de opciones (A-J), no para generación libre; usarlo fuera de ese formato invalida la calibración.
- Dependencia del umbral de calibración: el temperature scaling (T = 1,20) y el umbral `tau_97 = 0,61` están ajustados a la distribución del benchmark; cambios de dominio pueden degradar el ECE y, con ello, la garantía de abstención.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base Qwen3.5-4B tiene su propia licencia que debe verificarse.
- Datos de entrenamiento filtrados: excluye `jo_tillsyn`, `COURTS` y PII, por lo que no cubre esos ámbitos.
- Repositorio con muy poca tracción (89 descargas, 0 likes) y sin pipeline declarado; la integración con servidores de inferencia estándar no está documentada.
- Inconsistencia en la model card: el código de ejemplo referencia el adaptador `naiss-se/sv-decision-qwen35-4b`, distinto del ID del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/naiss-se/ting-qwen35-4b-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de benchmark: https://huggingface.co/datasets/naiss-se/swedish-decision-bench-v1
- Modelo flagship (8,49B): https://huggingface.co/naiss-se/ting-nemotron35-8b-v1
- Modelo Tier-2 (31B): https://huggingface.co/naiss-se/ting-gemma4-31b-v1
- Encoder de embeddings: https://huggingface.co/naiss-se/sv-embed-saga-v2
- Paper (PDF en el repo): `paper/paper.pdf` — *Calibrated Swedish Administrative Decision Models, Conformal Cascades, and Precedent-Augmented Retrieval*
