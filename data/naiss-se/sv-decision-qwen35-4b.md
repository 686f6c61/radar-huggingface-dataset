# naiss-se/sv-decision-qwen35-4b

## Resumen

`sv-decision-qwen35-4b` es un adaptador LoRA en sueco desarrollado por NAISS (National Academic Infrastructure for Supercomputing in Sweden) sobre el modelo base `Qwen/Qwen3.5-4B`. No es un modelo generativo generalista, sino un clasificador de decisiones administrativas calibrado: dado un expediente y una pregunta de opción múltiple, devuelve la letra de la alternativa más probable junto con una probabilidad calibrada que permite abstenerse y escalar el caso a un nivel superior o a un humano.

Su relevancia radica en el enfoque de calibración: el adaptador reduce el Expected Calibration Error (ECE) de 0,0827 (zero-shot del modelo base) a 0,0104, y eleva la precisión held-out del 62,46 % al 95,16 % en `SwedishDecisionBench v1`. Está entrenado sobre 43.971 preguntas de decisión administrativa sueca de cinco agencias públicas, con filtrado de cumplimiento normativo (excluye `jo_tillsyn`, `COURTS` y datos personales).

Forma parte de una pila soberana sueca compuesta por un encoder de embeddings (`sv-embed-saga-v2`), una cascada conformal de tres niveles y modelos de lenguaje post-entrenados (*Hemma*), orientada a despliegue on-premise en el sector público sin exposición a API externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only `Qwen/Qwen3.5-4B`; rango r=32, alpha=64 |
| Parametros totales | No disponible (adaptador de 82 MB; el modelo base tiene 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; el ejemplo de inferencia trunca a 2048 tokens |
| Tipos de cuantizacion | No disponible (entrenamiento e inferencia de ejemplo en BF16) |
| Idiomas soportados | Sueco (sv) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); tamano del repo 0,1 GB |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 y alpha 64 entrenado en BF16 sobre el modelo base `Qwen/Qwen3.5-4B`, que actúa como backbone congelado. El entrenamiento se realizó en el supercomputador Berzelius de la Universidad de Linköping, financiado por la Knut and Alice Wallenberg Foundation (KAW) y operado por NAISS.

Los datos de entrenamiento consisten en 43.971 preguntas de decisión administrativa sueca de cinco agencias públicas, filtradas por cumplimiento normativo. La función de pérdida combina Cross-Entropy con una pérdida de calibración Brier. Tras el entrenamiento se aplica temperature scaling en el conjunto de desarrollo (T = 1,20) y se fija un umbral de abstención conformal por split-conformal (tau_97 = 0,61). La inferencia es de un solo forward pass: se extraen los logits de las letras A–J y se normalizan con la temperatura para obtener probabilidades calibradas.

## Capacidades

- Clasificación de decisiones administrativas en sueco con opción múltiple (letras A–J) y probabilidades calibradas.
- Abstención selectiva mediante umbral conformal precalculado (tau_97 = 0,61), que permite derivar casos ambiguos a un tier superior o a un humano.
- Razonamiento contrafactual (`WhatIf`), con un 93,0 % de acierto reportado.
- Integración en cascada conformal de tres niveles: Tier-0 (`SagaEmbed`, <10 ms), Tier-1 (este modelo, ~80 ms) y Tier-2 (`sv-decision-gemma4-31b`, ~650 ms).
- Fusión aumentada con precedentes mediante kNN de 512 dimensiones sobre el índice de `sv-embed-saga-v2` (<2 ms), que además expone casos de *praxis* citables para explicabilidad.
- Uso como juez de recompensa calibrado (`CascadeRLJudge`) en post-entrenamiento de LLM suecos, con puerta de calibración obligatoria (ECE <= 0,05).
- Enrutamiento determinista de flujos agénticos sustituyendo el enrutamiento JSON de herramientas por probabilidades calibradas de un solo forward pass.
- No se documentan capacidades de generación libre de texto, visión, audio ni tool calling genérico.

## Casos de uso

- Soporte a la decisión y triaje en el sector público: el modelo clasifica expedientes administrativos con una precisión held-out del 95,16 % y una latencia de ~80 ms, y puede desplegarse on-premise sin exposición a API externas, requisito habitual en administraciones públicas.
- Abstención conformal ante casos ambiguos: gracias al umbral tau_97 = 0,61, el 2,1 % de los casos más inciertos se derivan automáticamente a un funcionario humano, lo que permite mantener una precisión automatizada del 96,58 % con una cobertura del 97,88 %.
- Cascada de tres niveles para volumen alto: el 36,6 % del tráfico se resuelve en Tier-0 (<10 ms), el 55,3 % en Tier-1 con este modelo (~80 ms) y solo el 6,0 % escala a Tier-2 (~650 ms), con una latencia media global de 111,1 ms.
- Juez de recompensa calibrado en RLVR: el modelo puede evaluar respuestas durante el post-entrenamiento de LLM suecos, con una puerta de calibración ECE <= 0,05 que garantiza que las recompensas sean fiables antes de iniciar el entrenamiento.
- Enrutamiento determinista en flujos agénticos: en lugar de depender de salidas JSON frágiles para decidir la siguiente herramienta, el modelo devuelve una probabilidad calibrada por opción en un solo forward pass, lo que simplifica el control de flujo y facilita la auditoría.
- Explicabilidad mediante precedentes: combinado con el kNN de `sv-embed-saga-v2`, el modelo recupera casos de *praxis* sueca citables que acompañan a cada decisión, lo que permite justificar resoluciones ante revisión administrativa o judicial.
- Despliegue en portátil o edge: al ser un adaptador de 82 MB más un índice de precedentes de 43 MB, puede ejecutarse en equipos de sobremesa con GPU consumer, útil para pruebas y validación local por parte de las agencias.
- Evaluación contrafactual de normativa: la capacidad `WhatIf` (93,0 %) permite simular cómo cambiaría la decisión ante modificaciones de los hechos del expediente, útil para análisis de impacto regulatorio.

## Benchmarks y rendimiento

Resultados en `SwedishDecisionBench v1` (20 modelos evaluados):

| Metrica | Valor |
|---|---|
| SDB Score | 94,30 (#1 de 20) |
| Precision held-out | 95,16 % (vs. 62,46 % zero-shot del base) |
| ECE (menor es mejor) | 0,0104 (vs. 0,0827 zero-shot) |
| Macro-F1 | 85,66 % |
| Precision selectiva @ 90 % cobertura | 98,60 % |
| Contrafactuales `WhatIf` | 93,0 % |

Precision held-out por agencia (n = 5.949):

| Agencia | Precision |
|---|---|
| CSN Studiemedel | 98,0 % |
| Förvaltning Nästa Steg | 98,5 % |
| ÖKS Överklagande | 88,2 % |
| ÖNH Överklagande | 47,1 % |
| Skolinspektionen Tillsyn | 87,9 % |

Cascada conformal de tres niveles (Tier-0 + Tier-1 + Tier-2 + abstención humana):

| Metrica | Valor |
|---|---|
| Precision automatizada | 96,58 % |
| Cobertura automatizada | 97,88 % (36,59 % Tier-0, 55,27 % Tier-1, 6,02 % Tier-2, 2,12 % abstención) |
| Latencia media | 111,1 ms |

Fusión con precedentes (`sv-embed-saga-v2`): SDB 94,69, Macro-F1 86,11 %, ECE 0,0070, +9,8 pp en ÖNH.

## Requisitos de hardware

- VRAM estimada: el adaptador ocupa 82 MB; el modelo base `Qwen/Qwen3.5-4B` en BF16 requiere aproximadamente 8 GB de VRAM, y en cuantización de 4 bits alrededor de 2,5–3 GB (estimación orientativa, no publicada en la model card).
- GPU recomendadas: A100, H100 o L40S para servicio en producción; RTX 4090 o RTX 3090 para inferencia en BF16 con holgura.
- GPU consumer: cabe en GPUs de 8–12 GB en cuantización de 4 bits; en BF16 requiere al menos 8 GB.
- Opciones de despliegue: `transformers` + `peft` (ejemplo oficial en la model card), vLLM o TGI cargando el adaptador LoRA, y llama.cpp/Ollama si se fusiona el adaptador con el modelo base y se convierte a GGUF.
- Latencia y throughput: ~80 ms por decisión en Tier-1 según la model card; no se publica throughput ni el hardware exacto de medida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision / metrica | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sv-decision-qwen35-4b` (este) | 4B base + LoRA | No disponible | 95,16 % held-out, ECE 0,0104, SDB 94,30 | Apache 2.0 | Hugging Face (63 descargas) |
| `Qwen/Qwen3.5-4B` (base, zero-shot) | 4B | No disponible | 62,46 % held-out, ECE 0,0827 | Apache 2.0 | Hugging Face |
| `sv-decision-gemma4-31b` (Tier-2) | 31B base + adaptador | No disponible | Macro-F1 85,88 % standalone | No disponible | Hugging Face |
| Tier-0 `SagaEmbed` (embedding head) | No disponible | No disponible | Resuelve 36,6 % del trafico en <10 ms | No disponible | Hugging Face |

El modelo base zero-shot queda 32,7 puntos por debajo en precisión y con un ECE ocho veces mayor, lo que justifica el adaptador. El Tier-2 (`sv-decision-gemma4-31b`) gana en Macro-F1 standalone (85,88 % frente a 85,66 %) pero con una latencia ocho veces superior (~650 ms frente a ~80 ms), por lo que la cascada los combina en lugar de sustituir uno por otro.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente en sueco y para decisiones administrativas suecas; no debe usarse para otros dominios ni idiomas sin reentrenamiento.
- El rendimiento es muy desigual por agencia: 47,1 % en ÖNH Överklagande frente a 98,5 % en Förvaltning Nästa Steg, por lo que no es fiable en todas las áreas por igual.
- Es un clasificador de opción múltiple restringido a letras A–J; no genera explicaciones ni texto libre, y no sustituye la motivación jurídica de una resolución.
- Riesgo de alucinación estructural: aunque las probabilidades están calibradas, el modelo puede asignar alta confianza a una opción incorrecta en casos fuera de distribución; el umbral conformal tau_97 = 0,61 mitiga pero no elimina este riesgo.
- La licencia Apache 2.0 permite uso comercial, pero los datos de entrenamiento se filtraron por cumplimiento normativo (excluyendo `jo_tillsyn`, `COURTS` y PII); el usuario debe verificar que su uso cumple la normativa aplicable de protección de datos.
- El contexto de inferencia del ejemplo se trunca a 2048 tokens y a los primeros 5000 caracteres del expediente; expedientes más largos pueden perder información relevante.
- La model card no documenta sesgos demográficos ni evaluaciones de equidad; en un contexto de administración pública esto es un caveat importante antes de producción.
- El adaptador requiere cargar el modelo base `Qwen/Qwen3.5-4B`; no es un artefacto autónomo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/naiss-se/sv-decision-qwen35-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de benchmark: https://huggingface.co/datasets/naiss-se/swedish-decision-bench-v1
- Encoder de embeddings: https://huggingface.co/naiss-se/sv-embed-saga-v2
- Tier-2 de la cascada: https://huggingface.co/naiss-se/sv-decision-gemma4-31b
- Paper (PDF, incluido en el repo): `paper/paper.pdf` — *Calibrated Swedish Administrative Decision Models, Conformal Cascades, and Precedent-Augmented Retrieval*
- NAISS: https://www.naiss.se
