# naiss-se/ting-gemma4-31b-v1

## Resumen

`naiss-se/ting-gemma4-31b-v1` es un adaptador LoRA de tipo "decision model" entrenado sobre el modelo base `google/gemma-4-31B-it` por Birger Moëll para NAISS (National Academic Infrastructure for Supercomputing in Sweden), en el superordenador Berzelius con GPU H200. El modelo está especializado en la toma de decisiones administrativas suecas (clasificación de casos en múltiples opciones), con énfasis en calibración probabilística y abstención conforme (conformal prediction) para derivar casos ambiguos a revisión humana.

Se trata de un adaptador PEFT de aproximadamente 122,4 millones de parámetros entrenables (0,39 % del modelo base, repartidos en 410 capas `nn.Linear` de texto) que se carga sobre los pesos de Gemma 4 31B. El entrenamiento se realizó en BF16 con pérdida conjunta de entropía cruzada y Brier, seguido de escalado de temperatura en el conjunto de desarrollo (T = 1,35) y un umbral de abstención conforme (tau_97 = 0,82).

Su relevancia radica en que forma parte de una pila soberana sueca de tres niveles (cascada conforme) para administración pública: un cabezal de embeddings (Tier-0, <10 ms), un modelo pequeño Qwen3.5-4B (Tier-1, ~80 ms) y este modelo Gemma 4 31B (Tier-2, ~650 ms) para los casos de apelación más difíciles, con un 96,58 % de precisión automatizada y un 97,88 % de cobertura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4 31B) con adaptador LoRA PEFT |
| Parametros totales | No disponible (modelo base de 31B; adaptador de 122,4 M entrenables) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (entrenado en BF16) |
| Idiomas soportados | Sueco (sv) |
| Licencia | Gemma |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango bajo (cap = 8.000 por agencia, 20.632 filas de entrenamiento) montado sobre `google/gemma-4-31B-it`. El adaptador afecta a 410 capas `nn.Linear` de texto, con 122,4 millones de parámetros entrenables (0,39 % del total). El entrenamiento se realizó en BF16 en el clúster Berzelius (H200) con una pérdida conjunta de entropía cruzada y calibración Brier, diseñada para producir probabilidades bien calibradas además de una clasificación correcta.

Tras el entrenamiento se aplicó escalado de temperatura sobre el conjunto de desarrollo (T = 1,35) y se fijó un umbral de abstención conforme de split-conformal (tau_97 = 0,82). El conjunto de datos es `naiss-se/swedish-decision-bench-v1`, filtrado por cumplimiento y excluyendo las categorías `jo_tillsyn`, `COURTS` y datos personales (PII). El modelo está pensado como escalón Tier-2 de alta capacidad de razonamiento para casos de apelación difíciles (ÖKS, ÖNH, Skolinspektionen).

## Capacidades

- Clasificación de decisiones administrativas suecas en formato de opción múltiple (A-J) mediante un único pase forward.
- Calibración probabilística: probabilidades bien calibradas (ECE 0,0174 frente a 0,2136 en zero-shot).
- Abstención conforme: umbral tau_97 = 0,82 para derivar casos ambiguos a revisión humana.
- Razonamiento en casos de apelación complejos (ÖKS, ÖNH, Skolinspektionen).
- Contra-factuales "WhatIf" (91,0 % de acierto).
- Soporte de tool calling / function calling: no disponible explícitamente; el modelo está diseñado para inferencia de un solo pase con salida de letra.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo sueco (sv).
- Capacidades especiales: modo de decisión calibrada con abstención conforme; no se menciona modo de pensamiento ni visión.

## Casos de uso

- Soporte a la decisión pública y triaje: el modelo clasifica casos administrativos suecos con probabilidades calibradas y puede abstenerse (tau_97 = 0,82) para derivar casos ambiguos a un funcionario humano, cumpliendo con la exigencia de abstención conforme obligatoria en el sector público.
- Cascada conforme de tres niveles: como Tier-2 (~650 ms) para los casos de apelación más difíciles (6,0 % del tráfico), tras el Tier-0 de embeddings (<10 ms) y el Tier-1 Qwen3.5-4B (~80 ms), alcanzando un 96,58 % de precisión automatizada con un 97,88 % de cobertura.
- Evaluación de recompensas en RLVR (CascadeRLJudge): el modelo puede usarse como juez de recompensa calibrado para post-entrenamiento de LLM suecos, con una puerta de calibración de arranque (ECE <= 0,05).
- Enrutamiento determinista de flujos agénticos: sustituir el enrutamiento frágil basado en JSON por probabilidades calibradas de un solo pase forward.
- Análisis de contra-factuales regulatorios: evaluar escenarios "WhatIf" (91,0 % de acierto) para estudiar cómo cambiaría una decisión ante modificaciones del caso.
- Despliegue en infraestructura propia (on-premise): sin exposición a API externas, apto para administraciones públicas con requisitos de soberanía de datos.
- Fusión aumentada con precedentes: combinado con `naiss-se/sv-embed-saga-v2` (kNN de precedentes de 512 dimensiones, <2 ms) para surfacer casos de praxis sueca citables y mejorar la explicabilidad humana.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| SDB Score (SwedishDecisionBench v1) | 93,21 (#2 general, #1 Macro-F1) |
| Precisión held-out | 93,55 % (frente a 64,85 % zero-shot) |
| ECE (Expected Calibration Error) | 0,0174 (frente a 0,2136 zero-shot) |
| Macro-F1 | 85,88 % |
| Precisión selectiva @ 90 % cobertura | 97,29 % |
| WhatIf (contra-factuales) | 91,0 % |
| Precisión por agencia (n = 5.949) | CSN Studiemedel 95,2 %; Förvaltning Nästa Steg 96,7 %; ÖKS Överklagande 89,6 %; ÖNH Överklagande 61,8 %; Skolinspektionen Tillsyn 88,8 % |
| Cascada Tier-0/1/2 (con abstención) | 96,58 % precisión automatizada, 97,88 % cobertura, 111,1 ms latencia media |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al ser un adaptador sobre Gemma 4 31B en BF16, requiere aproximadamente 62 GB de VRAM para los pesos base, más el adaptador (0,5 GB de repo).
- GPU recomendadas: H200 (usada en entrenamiento en Berzelius); para inferencia en BF16 se necesita una GPU con >= 80 GB (A100 80GB, H100, H200).
- Cabe en GPU de consumo: no en BF16; sería necesario cuantizar el modelo base (no se documentan cuantizaciones del adaptador).
- Opciones de despliegue: PEFT + Transformers (código de ejemplo en la model card); vLLM, llama.cpp, Ollama o TGI no están documentados.
- Latencia y throughput estimados: ~650 ms como Tier-2 en la cascada; latencia media de la cascada completa 111,1 ms. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| naiss-se/ting-gemma4-31b-v1 | Adaptador 122,4 M sobre 31B | No disponible | SDB 93,21; Macro-F1 85,88 % | Gemma | Hugging Face |
| naiss-se/sv-decision-qwen35-4b | Adaptador 82 MB sobre Qwen3.5-4B | No disponible | 95,16 % standalone; ECE 0,0104 | No disponible | Hugging Face |
| google/gemma-4-31B-it (zero-shot) | 31B | No disponible | 64,85 % precisión; ECE 0,2136 | Gemma | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; el entrenamiento usa datos filtrados por cumplimiento (excluye `jo_tillsyn`, `COURTS` y PII), lo que puede limitar la cobertura en esas categorías.
- Riesgo de alucinación: el modelo está diseñado para clasificación de opción múltiple con probabilidades calibradas, no para generación libre; su uso fuera de ese formato no está validado.
- Limitaciones de contexto o idioma: solo sueco (sv); longitud de contexto no disponible.
- Restricciones de licencia: licencia Gemma, con las restricciones de uso comercial y de política de uso aceptable que impone dicha licencia; revisar los términos antes de uso en producción.
- Caveats para producción: el rendimiento en ÖNH Överklagande es notablemente inferior (61,8 %), por lo que esa categoría requiere especial cautela; el modelo depende del modelo base Gemma 4 31B y de su licencia; la abstención conforme (tau_97 = 0,82) debe respetarse para mantener las garantías de cobertura; el adaptador no incluye cuantizaciones documentadas.

## Enlaces

- Hugging Face: https://huggingface.co/naiss-se/ting-gemma4-31b-v1
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Dataset: https://huggingface.co/datasets/naiss-se/swedish-decision-bench-v1
- Embedding encoder: https://huggingface.co/naiss-se/sv-embed-saga-v2
- Tier-1: https://huggingface.co/naiss-se/sv-decision-qwen35-4b
- Paper (PDF): `paper/paper.pdf` en el repositorio del modelo
- NAISS: https://www.naiss.se
