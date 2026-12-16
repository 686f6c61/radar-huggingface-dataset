# naiss-se/sv-decision-qwen35-4b

## Resumen

`sv-decision-qwen35-4b` es un adaptador LoRA de PEFT sobre el modelo base `Qwen/Qwen3.5-4B`, desarrollado por NAISS (National Academic Infrastructure for Supercomputing in Sweden) y entrenado por Birger Moëll en Berzelius (H200). No es un modelo generativo de propósito general: es un clasificador de decisiones administrativas suecas calibrado, diseñado para elegir una opción correcta entre varias (formato de letras A-J) en una sola pasada hacia delante (*single-forward-pass*), con probabilidades calibradas y capacidad de abstención conformal.

El problema que resuelve es la toma de decisiones administrativas en el sector público sueco con garantías de calibración: el adaptador reduce el error de calibración esperado (ECE) de 0,0827 (zero-shot sobre el base) a 0,0104, y eleva la precisión held-out del 62,46 % al 95,16 %. Forma parte de un stack soberano sueco junto al encoder `naiss-se/sv-embed-saga-v2`, el benchmark `naiss-se/swedish-decision-bench-v1` y la cascada conformal de tres niveles (Tier-0 embedding, Tier-1 este modelo, Tier-2 `sv-decision-gemma4-31b`, más abstención humana).

Su relevancia actual radica en que demuestra que un adaptador LoRA de 82 MB puede sustituir enrutamiento de herramientas basado en JSON por probabilidades calibradas en una sola pasada, con despliegue en portátil o en infraestructura on-premise sin exposición a APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5-4B) con adaptador LoRA (`r=32`, `alpha=64`) |
| Parametros totales | No disponible para el adaptador; el modelo base es Qwen3.5-4B (4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens en la inferencia de referencia (truncado explícito en el ejemplo); contexto máximo del base no disponible |
| Tipos de cuantizacion | No disponible (entrenado en BF16; no se documentan cuantizaciones del adaptador) |
| Idiomas soportados | Sueco (`sv`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); repo de 0,1 GB |

## Arquitectura y entrenamiento

El adaptador se monta sobre `Qwen/Qwen3.5-4B` mediante PEFT, con rango `r=32` y `alpha=64` en BF16. El entrenamiento se realizó sobre 43 971 preguntas de decisiones administrativas suecas, filtradas por cumplimiento y procedentes de cinco agencias públicas suecas, excluyendo `jo_tillsyn`, `COURTS` y datos personales (PII). La pérdida combina entropía cruzada con una pérdida de calibración Brier, de modo que el modelo no solo acierta sino que produce distribuciones de probabilidad bien calibradas sobre las opciones.

Tras el entrenamiento se aplicó escalado de temperatura en el conjunto de desarrollo (`T = 1.20`) y se fijó un umbral de abstención conformal por *split-conformal* (`tau_97 = 0.61`). La inferencia es de una sola pasada: se construye un prompt en sueco con el estado del caso (truncado a 5000 caracteres), la pregunta y las opciones etiquetadas con letras, y se leen los logits de los tokens correspondientes a las letras A-J. El artefacto completo incluye el adaptador (82 MB) y un índice de precedentes de 512 dimensiones (43 MB).

## Capacidades

- Clasificación de decisiones administrativas suecas en formato de opción múltiple (letras A-J) con probabilidades calibradas.
- Calibración explícita: ECE de 0,0104, con temperatura y umbral de abstención publicados (`calibration.json`).
- Abstención selectiva conformal: puede rechazar casos ambiguos y derivarlos a revisión humana.
- Razonamiento contrafactual: 93,0 % en pruebas `WhatIf`.
- Precisión selectiva: 98,60 % con cobertura del 90 %.
- Fusión aumentada con precedentes mediante kNN de 512 dimensiones sobre `sv-embed-saga-v2` (<2 ms), con recuperación de casos *praxis* citables.
- Enrutamiento determinista de flujos agénticos mediante probabilidades calibradas en una sola pasada.
- No dispone de tool calling, visión, audio ni modo de razonamiento extendido documentados; su función es clasificatoria, no generativa abierta.

## Casos de uso

- Soporte a la decisión y triaje en el sector público: el modelo evalúa solicitudes administrativas (por ejemplo, CSN Studiemedel o Förvaltning Nästa Steg, donde alcanza 98,0 % y 98,5 %) y devuelve una opción con probabilidad calibrada, desplegado on-premise sin exposición a APIs externas.
- Abstención conformal con revisión humana: con `tau_97 = 0.61`, los casos por debajo del umbral se derivan a funcionarios; en la cascada de tres niveles esto cubre el 2,12 % del tráfico y eleva la precisión automatizada al 96,58 % con 97,88 % de cobertura.
- Juez de recompensa RLVR calibrado (`CascadeRLJudge`): se usa como evaluador en post-entrenamiento de LLM suecos, con una puerta de calibración de arranque (`ECE <= 0.05`) que garantiza fiabilidad de las recompensas.
- Enrutamiento agéntico determinista: sustituye el enrutamiento de herramientas basado en JSON frágil por una única pasada hacia delante que devuelve probabilidades calibradas sobre la acción a tomar.
- Despliegue en portátil o edge: el adaptador (82 MB) más el índice de precedentes (43 MB) cabe en un portátil, con latencia aproximada de 80 ms por decisión en Tier-1.
- Explicabilidad mediante precedentes: la fusión con `sv-embed-saga-v2` recupera casos *praxis* suecos citables que acompañan a la decisión, facilitando la justificación ante el ciudadano o en revisiones de apelación (ÖKS, ÖNH).
- Filtrado previo en pipelines de apelaciones: los casos de mayor dificultad (ÖNH, donde el modelo acierta un 47,1 %) se escalan al Tier-2 (`sv-decision-gemma4-31b`, ~650 ms) en lugar de resolverse en Tier-1.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| SDB Score (SwedishDecisionBench v1, 20 modelos) | 94,30 (#1) |
| Precision held-out | 95,16 % (vs. 62,46 % zero-shot en Qwen3.5-4B) |
| ECE | 0,0104 (vs. 0,0827 zero-shot) |
| Macro-F1 | 85,66 % |
| Precision selectiva @ 90 % cobertura | 98,60 % |
| WhatIf (contrafactuales) | 93,0 % |
| SDB con fusion de precedentes | 94,69 · Macro-F1 86,11 % · ECE 0,0070 · +9,8 pp en ÖNH |
| Cascada completa (3 niveles + abstención) | 96,58 % precision automatizada · 97,88 % cobertura · 111,1 ms latencia media |

Precisión held-out por agencia (`n = 5 949`):

| CSN Studiemedel | Förvaltning Nästa Steg | ÖKS Överklagande | ÖNH Överklagande | Skolinspektionen Tillsyn |
| :---: | :---: | :---: | :---: | :---: |
| 98,0 % | 98,5 % | 88,2 % | 47,1 % | 87,9 % |

## Requisitos de hardware

- El adaptador pesa 82 MB (repo total 0,1 GB); el modelo base Qwen3.5-4B en BF16 requiere aproximadamente 8 GB de VRAM, y en cuantización de 4 bits alrededor de 2,5-3 GB (estimación no publicada por el autor).
- GPU recomendadas: el entrenamiento se realizó en H200 (Berzelius); para inferencia basta una GPU consumer con 8 GB o más, como RTX 3060 Ti, RTX 4060 o RTX 4090, o incluso un portátil Apple Silicon M5 según el autor.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 8 GB de VRAM en BF16, o menos con cuantización del base.
- Opciones de despliegue: transformers + PEFT (ejemplo oficial), vLLM o TGI si se fusiona el adaptador en el base; llama.cpp/Ollama requieren convertir el adaptador a GGUF (no documentado por el autor).
- Latencia y throughput: ~80 ms por decisión en Tier-1 (referencia de la cascada); latencia media de la cascada completa 111,1 ms. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en SDB v1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `naiss-se/sv-decision-qwen35-4b` | Adaptador sobre 4B | 2048 tokens en inferencia de referencia | 94,30 SDB (#1) | Apache-2.0 | Hugging Face |
| `naiss-se/sv-decision-gemma4-31b` | 31B | No disponible | #1 standalone Macro-F1 85,88 % | No disponible | Hugging Face |
| `Qwen/Qwen3.5-4B` (zero-shot) | 4B | No disponible | 62,46 % precisión, ECE 0,0827 | No disponible | Hugging Face |
| `naiss-se/sv-embed-saga-v2` | Encoder de embeddings | No disponible | Tier-0 (36,6 % del tráfico, <10 ms) | No disponible | Hugging Face |

## Limitaciones y advertencias

- Ámbito restringido a decisiones administrativas suecas de cinco agencias públicas; el rendimiento en ÖNH Överklagande cae al 47,1 %, muy por debajo del resto, por lo que no debe usarse en ese dominio sin escalado al Tier-2 o revisión humana.
- Solo idioma sueco; no está validado en otros idiomas.
- Riesgo de alucinación reducido por el formato de clasificación, pero la elección de opción puede ser errónea en casos ambiguos si no se aplica el umbral de abstención.
- La abstención conformal (`tau_97 = 0.61`) y la temperatura (`T = 1.20`) son parte crítica del uso correcto; ignorarlas invalida las garantías de cobertura y calibración.
- Entrenado excluyendo `jo_tillsyn`, `COURTS` y PII; no debe asumirse cobertura en esos dominios.
- Licencia Apache-2.0 en el adaptador; la licencia del modelo base Qwen3.5-4B debe verificarse por separado antes de uso comercial.
- El prompt de referencia trunca el estado del caso a 5000 caracteres y la entrada a 2048 tokens; estados más largos pueden perder información relevante.
- No es un modelo generativo: no produce explicaciones ni texto libre, solo distribuciones sobre opciones.

## Enlaces

- Hugging Face: https://huggingface.co/naiss-se/sv-decision-qwen35-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Encoder de embeddings: https://huggingface.co/naiss-se/sv-embed-saga-v2
- Benchmark: https://huggingface.co/datasets/naiss-se/swedish-decision-bench-v1
- Modelo Tier-2: https://huggingface.co/naiss-se/sv-decision-gemma4-31b
- Paper (PDF en el repo): `paper/paper.pdf` — *Calibrated Swedish Administrative Decision Models, Conformal Cascades, and Precedent-Augmented Retrieval*
