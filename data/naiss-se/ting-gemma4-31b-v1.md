# naiss-se/ting-gemma4-31b-v1

## Resumen

`sv-decision-gemma4-31b` es un adaptador LoRA sobre el modelo base `google/gemma-4-31B-it`, desarrollado por Birger Moëll para la infraestructura nacional de supercomputación sueca (NAISS) sobre el clúster Berzelius con GPU H200. Su propósito no es la generación de texto general, sino la clasificación de decisiones administrativas en el ámbito de la administración pública sueca: dado un caso descrito en texto, el modelo emite una etiqueta de decisión (entre opciones tipo A, B, C...) con una probabilidad calibrada. El problema que aborda es el de la incertidumbre mal calibrada en modelos generativos aplicados a decisiones administrativas: el modelo base sin ajustar alcanzaba un 64,85% de acierto con un ECE de 0,2136, mientras que tras el ajuste llega al 93,55% con un ECE de 0,0174.

El modelo se posiciona como el eslabón Tier-2 de una cascada conformal de tres niveles (Tier-0 con cabeza de embeddings, Tier-1 con un Qwen3.5-4B ajustado y Tier-2 con este Gemma-4-31B), diseñada para derivar los casos más difíciles de los tribunales de apelación (ÖKS, ÖNH, Skolinspektionen) a un modelo de mayor capacidad y, en última instancia, a abstención humana cuando la confianza es insuficiente. Es relevante porque demuestra un patrón de despliegue en producción para administraciones públicas: inferencia en una sola pasada, calibración explícita mediante temperature scaling y umbral conformal, y abstención obligatoria ante ambigüedad.

El adaptador ocupa 0,5 GB en el repositorio, con 122,4 millones de parámetros entrenables (0,39% del total) distribuidos en 410 capas `nn.Linear` de texto. Está entrenado exclusivamente con datos suecos de administración pública filtrados por cumplimiento normativo, y su licencia es la de Gemma, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma-4) con adaptador LoRA sobre capas `nn.Linear` de texto |
| Parametros totales | 31 000 M (modelo base); 122,4 M entrenables en el adaptador (0,39%) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (entrenado en BF16; el adaptador se distribuye en safetensors) |
| Idiomas soportados | sueco (sv) |
| Licencia | gemma |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); modelo base en safetensors |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google/gemma-4-31B-it`, un transformer decoder-only de 31 000 millones de parámetros. El ajuste LoRA se realizó en BF16 con rango y alpha no especificados en la información disponible, sobre 410 capas `nn.Linear` de texto, con un total de 122,4 millones de parámetros entrenables. El conjunto de entrenamiento es un dataset balanceado por agencia (`cap=8 000` por agencia, 20 632 filas en total) derivado de `naiss-se/swedish-decision-bench-v1`, con datos de administración pública sueca filtrados por cumplimiento (excluyendo `jo_tillsyn`, `COURTS` y datos personales).

La innovación técnica principal es la calibración explícita: la función de pérdida combina entropía cruzada con una pérdida de calibración Brier, seguida de temperature scaling sobre el conjunto de desarrollo (T = 1,35) y de un umbral de abstención conformal por split-conformal (tau_97 = 0,82). La inferencia es de una sola pasada forward: se calculan las probabilidades sobre los tokens correspondientes a las letras de opción (A, B, C...) y se aplica el umbral de abstención. El modelo está diseñado como escalador Tier-2 para casos de apelación difíciles, no como generador libre.

## Capacidades

- Clasificación de decisiones administrativas suecas con probabilidades calibradas (ECE 0,0174).
- Emisión de una etiqueta de decisión entre opciones múltiples en una sola pasada forward.
- Abstención conformal: rechaza predecir cuando la confianza cae por debajo de tau_97 = 0,82.
- Contrafactuales `WhatIf` con un 91,0% de acierto (capacidad de responder a variaciones hipotéticas del caso).
- Razonamiento de alta capacidad para casos de apelación (ÖKS, ÖNH, Skolinspektionen).
- Soporte de tool calling / function calling: no disponible como capacidad del adaptador.
- Soporte de agentes y razonamiento multi-paso: no es su diseño; se usa como clasificador puntual dentro de una cascada.
- Capacidades multilingües: solo sueco.
- Capacidades especiales: calibración conformal, abstención selectiva, integración en cascada de tres niveles.

## Casos de uso

- **Soporte a la decisión en administración pública:** el modelo clasifica casos administrativos suecos con probabilidad calibrada y deriva a abstención humana los ambiguos, lo que permite un flujo de trabajo con supervisión obligatoria y trazabilidad. Es adecuado porque su ECE de 0,0174 hace que la probabilidad emitida sea interpretable como confianza real.
- **Triaje de apelaciones ante tribunales administrativos:** como Tier-2 de la cascada, recibe el 6,0% de casos más difíciles (ÖKS, ÖNH, Skolinspektionen) y aporta el mejor Macro-F1 individual (85,88%), lo que reduce el volumen de casos que llegan a revisión humana.
- **Evaluación de recompensas en RLVR (`CascadeRLJudge`):** se usa como juez calibrado para el post-entrenamiento de LLMs suecos, con una puerta de calibración al arranque (ECE <= 0,05) que garantiza que las recompensas no estén sesgadas.
- **Enrutamiento determinista de flujos agénticos:** sustituye el enrutamiento frágil basado en JSON por una pasada forward que devuelve probabilidades calibradas sobre la acción a tomar, lo que simplifica la lógica de orquestación y reduce errores de parseo.
- **Despliegue en infraestructura soberana on-premise:** al ser un adaptador LoRA sobre un modelo abierto, puede ejecutarse sin exposición a APIs externas, requisito habitual en administraciones públicas europeas.
- **Auditoría y reproducibilidad de decisiones:** el par (probabilidad calibrada, umbral de abstención) permite reconstruir por qué el sistema decidió clasificar o abstenerse, lo que facilita auditorías internas y explicabilidad ante el ciudadano.

## Benchmarks y rendimiento

Resultados sobre `SwedishDecisionBench v1` (20 modelos evaluados), según la model card:

| Metrica | Zero-shot (Gemma-4-31B-it) | Adaptador sv-decision-gemma4-31b |
|---|---|---|
| Accuracy held-out | 64,85% | 93,55% |
| ECE (menor es mejor) | 0,2136 | 0,0174 |
| Macro-F1 | no disponible | 85,88% |
| Selective accuracy @ 90% cobertura | no disponible | 97,29% |
| WhatIf (contrafactuales) | no disponible | 91,0% |
| SDB Score | no disponible | 93,21 (#2 global, #1 Macro-F1) |

Precisión por agencia (n = 5 949):

| Agencia | Accuracy |
|---|---|
| CSN Studiemedel | 95,2% |
| Förvaltning Nästa Steg | 96,7% |
| ÖKS Överklagande | 89,6% |
| ÖNH Överklagande | 61,8% |
| Skolinspektionen Tillsyn | 88,8% |

Rendimiento de la cascada completa (Tier-0 + Tier-1 + Tier-2 + abstención humana): 96,58% de accuracy automatizada con 97,88% de cobertura y 111,1 ms de latencia media. El Tier-2 por sí solo tiene una latencia de ~650 ms. La fusión con `sv-embed-saga-v2` (Precedent-kNN) alcanza 94,69 SDB, 86,11% Macro-F1 y 0,0070 ECE.

## Requisitos de hardware

- **VRAM estimada para inferencia:** el modelo base de 31 000 M en BF16 requiere aproximadamente 62 GB de VRAM; en cuantización de 8 bits, unos 31 GB; en 4 bits, unos 16-18 GB. El adaptador LoRA añade 0,5 GB. Estas cifras son estimaciones a partir del tamaño del modelo base, no datos publicados en la model card.
- **GPU recomendadas:** el entrenamiento se realizó en H200 (clúster Berzelius de NAISS). Para inferencia en BF16 se recomienda A100 80 GB, H100 80 GB o H200. Para cuantización 4/8 bits, una RTX 4090 (24 GB) o RTX A6000 (48 GB) pueden ser suficientes.
- **Cabe en GPU consumer:** sí, en cuantización de 4 bits cabe en RTX 4090 (24 GB) y en GPUs de 16 GB con cuantización agresiva; en BF16 no cabe en ninguna GPU consumer actual.
- **Opciones de despliegue:** vLLM, TGI, llama.cpp (con conversión a GGUF), Ollama y transformers + PEFT para carga del adaptador. La model card proporciona un ejemplo con `transformers` y `peft`.
- **Latencia y throughput:** ~650 ms por inferencia en el Tier-2 según la model card (hardware no especificado); el throughput no está publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy SDB v1 | ECE | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| sv-decision-gemma4-31b (Tier-2) | 31 000 M (122,4 M adaptador) | no disponible | 93,55% | 0,0174 | gemma | Hugging Face (adaptador) |
| sv-decision-qwen35-4b (Tier-1) | ~4 000 M | no disponible | 95,16% | 0,0104 | no disponible | Hugging Face |
| Gemma-4-31B-it (base, zero-shot) | 31 000 M | no disponible | 64,85% | 0,2136 | gemma | Hugging Face |
| Cascada completa (3 niveles + humano) | — | — | 96,58% (97,88% cobertura) | no disponible | — | — |

El Tier-1 (Qwen3.5-4B ajustado) supera en accuracy standalone al Tier-2, pero la cascada lo usa para el 55,3% del tráfico y reserva el Gemma-4-31B para el 6,0% de casos más difíciles, donde aporta el mejor Macro-F1. No se dispone de datos de otros modelos comparables de la misma categoría (clasificadores administrativos calibrados en sueco) en la información proporcionada.

## Limitaciones y advertencias

- **Idioma único:** solo sueco; no es utilizable en castellano ni en otros idiomas sin reentrenamiento.
- **Dominio restringido:** entrenado exclusivamente con datos de administración pública sueca; su rendimiento fuera de ese dominio no está caracterizado.
- **Rendimiento desigual por agencia:** el 61,8% en ÖNH Överklagande frente al 96,7% en Förvaltning Nästa Steg indica que ciertos tipos de caso siguen siendo problemáticos y requieren abstención o revisión humana.
- **Riesgo de alucinación:** aunque el diseño de una sola pasada con etiquetas restringidas reduce la generación libre, el modelo base subyacente puede producir salidas no válidas si no se restringe la decodificación a los tokens de opción.
- **Dependencia de la calibración:** el ECE de 0,0174 y el umbral tau_97 = 0,82 son específicos del conjunto de calibración; un cambio de distribución (nuevas agencias, nueva normativa) puede invalidar la garantía conformal. La auditoría de reproducibilidad del 7 de diciembre de 2026 señala que las garantías conformales de la cascada histórica no están plenamente establecidas.
- **Licencia Gemma:** el uso comercial está sujeto a los términos de la licencia Gemma del modelo base, que incluyen restricciones de uso aceptable; conviene revisarlos antes de un despliegue en producción.
- **Caveat de producción:** la model card advierte de que la cascada histórica usa una cabeza Tier-0 más antigua y de que la latencia asumida y el solapamiento de entradas held-out requieren cualificación; los resultados originales se conservan solo por trazabilidad.
- **Adaptador, no modelo completo:** requiere descargar el modelo base `google/gemma-4-31B-it` (31 000 M) además del adaptador de 0,5 GB, lo que condiciona los requisitos de hardware.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/naiss-se/ting-gemma4-31b-v1
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Dataset de evaluación: https://huggingface.co/datasets/naiss-se/swedish-decision-bench-v1
- Encoder de embeddings sueco: https://huggingface.co/naiss-se/sv-embed-saga-v2
- Modelo Tier-1 de la cascada: https://huggingface.co/naiss-se/sv-decision-qwen35-4b
- Auditoría de reproducibilidad (v1, 7 de diciembre de 2026): https://huggingface.co/naiss-se/ting-cascade-v1/blob/7e6728a18492f6bea3f781032a6ada0849fe2e31/audits/2026-12-07-v1/REPORT.md
- Paper completo (PDF, en el repositorio): `paper/paper.pdf` — *Calibrated Swedish Administrative Decision Models, Conformal Cascades, and Precedent-Augmented Retrieval*
