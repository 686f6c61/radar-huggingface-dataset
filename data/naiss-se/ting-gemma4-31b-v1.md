# naiss-se/ting-gemma4-31b-v1

## Resumen

Ting-gemma4-31b-v1 (publicado en la model card como `sv-decision-gemma4-31b`) es un adaptador LoRA sobre el modelo base `google/gemma-4-31B-it`, desarrollado por Birger Moëll para la infraestructura nacional de supercomputación sueca NAISS. No es un modelo de chat generalista: es un clasificador de decisiones administrativas calibrado, diseñado como nivel Tier-2 de una cascada de conformal prediction para resolver casos de apelación de la administración pública sueca.

El modelo parte de un transformer denso de 31.000 millones de parámetros (Gemma 4, Google) y añade 122,4 millones de parámetros entrenables (0,39 % del total) distribuidos en 410 capas `nn.Linear` de texto. Su función es emitir una letra de respuesta (A-J) con una probabilidad calibrada, de modo que el sistema pueda abstenerse y derivar a un humano cuando la confianza es insuficiente (umbral conformal `tau_97 = 0.82`).

Es relevante porque aborda un problema poco habitual en modelos open weight: la calibración probabilística para decisiones de alto riesgo en el sector público. Pasa de un ECE de 0,2136 en zero-shot a 0,0174 tras el ajuste, y de un 64,85 % a un 93,55 % de accuracy en el conjunto de evaluación retenido, manteniendo el entrenamiento y la evaluación sobre datos filtrados por cumplimiento normativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Gemma 4) con adaptador LoRA; inferencia de un solo paso forward |
| Parametros totales | 31.000 millones (modelo base) + 122,4 millones entrenables en el adaptador (0,39 %) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el prompt de ejemplo trunca el estado del caso a 5.000 caracteres) |
| Tipos de cuantizacion | no disponible (entrenamiento y evaluación en BF16) |
| Idiomas soportados | sueco (sv) |
| Licencia | Gemma (términos de licencia de Google Gemma) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base en BF16 |
| Libreria | peft |
| Tamano del repo | 0,5 GB |
| Dataset de entrenamiento | naiss-se/swedish-decision-bench-v1 |
| Modelo base | google/gemma-4-31B-it |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Gemma 4 31B, un transformer denso de tipo decoder-only. El entrenamiento es un LoRA BF16 con balanceo por agencia (`cap=8.000` por agencia, 20.632 filas en total), aplicado sobre 410 capas `nn.Linear` de texto. La pérdida combina entropía cruzada con una pérdida de calibración Brier, de modo que el modelo no solo aprende a acertar la etiqueta correcta, sino a producir probabilidades bien calibradas.

Tras el entrenamiento se aplican dos pasos de post-procesado estadístico: temperature scaling sobre el conjunto de desarrollo (`T = 1.35`) y un umbral de abstención por split-conformal (`tau_97 = 0.82`). El modelo está pensado para inferencia de un solo paso forward: se lee el logit de cada letra de respuesta (A-J) y se normaliza con la temperatura, sin generación autoregresiva libre. Los datos de entrenamiento y evaluación proceden de la administración pública sueca filtrados por cumplimiento, excluyendo los conjuntos `jo_tillsyn`, `COURTS` y cualquier dato personal identificable.

## Capacidades

- Clasificación de decisiones administrativas suecas en formato de elección múltiple (letras A-J) con probabilidad calibrada.
- Calibración probabilística explícita: ECE de 0,0174 y temperatura de escala publicada, apta para umbrales de decisión.
- Abstención conformal: puede derivar casos ambiguos a revisión humana mediante el umbral `tau_97`.
- Evaluación de contrafactuales (`WhatIf`) con un 91,0 % de acierto.
- Razonamiento jurídico-administrativo en sueco sobre casos de agencias como CSN, Förvaltning Nästa Steg, ÖKS, ÖNH y Skolinspektionen.
- Uso como juez de recompensa calibrado (`CascadeRLJudge`) en post-entrenamiento de modelos suecos, con puerta de calibración estricta (`ECE <= 0.05`).
- Enrutamiento determinista en flujos agénticos: sustituye el routing por JSON frágil con probabilidades calibradas de un solo paso.
- No soporta tool calling generalista, generación libre de texto, visión ni audio según la información disponible.

## Casos de uso

- Soporte a la decisión pública y triaje: el modelo actúa como Tier-2 de la cascada y solo recibe el 6,0 % de los casos más difíciles (apelaciones de ÖKS, ÖNH y Skolinspektionen), donde aporta el mejor Macro-F1 standalone (85,88 %).
- Abstención conformal en producción: con `tau_97 = 0.82`, el sistema deriva automáticamente el 2,1 % de casos ambiguos a funcionarios, lo que permite cumplir requisitos de supervisión humana en decisiones administrativas.
- Despliegue on-premise en el sector público: al ser un adaptador LoRA de 0,5 GB sobre un modelo open weight, puede ejecutarse sin exponer datos a APIs externas, requisito habitual en administraciones.
- Juez de recompensa para RLVR: se usa como `CascadeRLJudge` en el post-entrenamiento de modelos suecos, con una puerta de calibración al arranque (`ECE <= 0.05`) que garantiza recompensas fiables.
- Enrutamiento determinista de agentes: en lugar de depender de tool calling por JSON, el modelo emite una distribución calibrada sobre acciones posibles en un solo forward pass, lo que reduce fallos de parseo en pipelines agénticos.
- Evaluación de contrafactuales en expedientes: con un 91,0 % en `WhatIf`, permite simular cómo cambiaría la decisión al modificar hechos del caso, útil para formación de funcionarios y auditoría de resoluciones.
- Filtrado previo en grandes volúmenes de expedientes: combinado con el Tier-0 de embeddings (36,6 % de tráfico resuelto en menos de 10 ms) y el Tier-1 (55,3 % a ~80 ms), el Tier-2 solo se invoca en los casos que requieren razonamiento profundo.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre SwedishDecisionBench v1 (conjunto retenido, n = 5.949):

| Metrica | Zero-shot (Gemma 4 31B) | Ting-gemma4-31b-v1 |
|---|---|---|
| Accuracy retenida | 64,85 % | 93,55 % |
| ECE (menor es mejor) | 0,2136 | 0,0174 |
| Macro-F1 | no disponible | 85,88 % |
| SDB Score | no disponible | 93,21 |
| Selective Acc @ 90 % cobertura | no disponible | 97,29 % |
| WhatIf contrafactuales | no disponible | 91,0 % |

Ranking en SwedishDecisionBench v1 (20 modelos): posición 2 global, posición 1 en Macro-F1.

Accuracy retenida por agencia:

| CSN Studiemedel | Förvaltning Nästa Steg | ÖKS Överklagande | ÖNH Överklagande | Skolinspektionen Tillsyn |
|---|---|---|---|---|
| 95,2 % | 96,7 % | 89,6 % | 61,8 % | 88,8 % |

Rendimiento de la cascada completa (Tier-0 + Tier-1 + Tier-2 + abstención humana):

| Metrica | Valor |
|---|---|
| Accuracy automatizada | 96,58 % |
| Cobertura automatizada | 97,88 % |
| Reparto de tráfico | 36,59 % Tier-0 · 55,27 % Tier-1 · 6,02 % Tier-2 · 2,12 % humano |
| Latencia media | 111,1 ms |

## Requisitos de hardware

- El adaptador pesa 0,5 GB, pero requiere cargar el modelo base Gemma 4 31B en BF16, lo que implica aproximadamente 62 GB de VRAM solo para los pesos.
- GPU recomendadas: H200 (usada en el entrenamiento sobre Berzelius Hopper de NAISS), H100, A100 80 GB. Para BF16 se necesita al menos una GPU de 80 GB o sharding multi-GPU.
- No cabe en GPU de consumo en BF16. Con cuantización de 4 bits podría intentarse en una RTX 4090 de 24 GB, pero no se han publicado recetas de cuantización para este adaptador.
- Opciones de despliegue: transformers + PEFT (receta oficial de la model card), con posibilidad de servir mediante vLLM o TGI tras fusionar el adaptador; llama.cpp y Ollama no están documentados para este adaptador.
- Latencia: ~650 ms por caso en Tier-2 según la model card; la cascada completa promedia 111,1 ms por decisión.
- Throughput estimado: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy retenida | ECE | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Ting-gemma4-31b-v1 (Tier-2) | 31B + 122,4M LoRA | no disponible | 93,55 % | 0,0174 | Gemma | Hugging Face |
| sv-decision-qwen35-4b (Tier-1) | 4B + LoRA | no disponible | 95,16 % standalone | 0,0104 | no disponible | Hugging Face |
| SagaEmbed (Tier-0) | no disponible (encoder) | no disponible | resuelve 36,6 % del tráfico | no disponible | no disponible | Hugging Face |
| google/gemma-4-31B-it (base zero-shot) | 31B | no disponible | 64,85 % | 0,2136 | Gemma | Hugging Face |

El Tier-1 (Qwen3.5-4B) supera al Tier-2 en accuracy standalone y ECE, pero el Tier-2 lidera en Macro-F1 y se reserva para los casos de apelación más difíciles, donde el modelo pequeño falla. La cascada completa supera a cualquier modelo individual con un 96,58 % de accuracy automatizada.

## Limitaciones y advertencias

- Modelo especializado en un único dominio (decisiones administrativas suecas) y un único idioma (sueco); no es apto para uso generalista.
- El accuracy en ÖNH Överklagande es solo del 61,8 %, muy por debajo del resto de agencias; los casos de esa agencia requieren revisión humana adicional.
- Riesgo de alucinación en la justificación textual: el modelo está optimizado para emitir una letra calibrada, no para redactar motivaciones jurídicas fiables.
- La licencia Gemma impone restricciones de uso comercial y obligaciones de atribución; conviene revisar los términos antes de un despliegue productivo.
- La abstención conformal depende de umbrales (`T = 1.35`, `tau_97 = 0.82`) calibrados sobre un conjunto de desarrollo concreto; recalibrar si cambia la distribución de casos.
- El adaptador no incluye recetas de cuantización publicadas, lo que limita el despliegue en hardware de consumo.
- Sesgos potenciales derivados de los datos de la administración sueca, aunque se excluyeron PII y conjuntos sensibles (`jo_tillsyn`, `COURTS`).
- Sin datos públicos de benchmarks fuera de SwedishDecisionBench v1; no se puede comparar con modelos de decisión de otros países.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/naiss-se/ting-gemma4-31b-v1
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Dataset de evaluación: https://huggingface.co/datasets/naiss-se/swedish-decision-bench-v1
- Encoder sueco: https://huggingface.co/naiss-se/sv-embed-saga-v2
- Modelo Tier-1: https://huggingface.co/naiss-se/sv-decision-qwen35-4b
- Paper (PDF en el repo): `paper/paper.pdf` — "Calibrated Swedish Administrative Decision Models, Conformal Cascades, and Precedent-Augmented Retrieval"
- NAISS: infraestructura nacional de supercomputación de Suecia (Berzelius Hopper, H200)
