# naiss-se/sv-decision-qwen35-4b

## Resumen

`sv-decision-qwen35-4b` es un adaptador LoRA de tipo PEFT desarrollado por NAISS (National Academic Infrastructure for Supercomputing in Sweden) sobre el modelo base `Qwen/Qwen3.5-4B`. Su proposito no es la generacion de texto libre, sino la clasificacion y decision administrativa calibrada en sueco: dado un caso descrito en lenguaje natural y un conjunto de opciones, el modelo emite una unica pasada hacia delante que produce una distribucion de probabilidad calibrada sobre las opciones, con capacidad de abstenerse cuando la confianza es insuficiente.

El modelo forma parte de una pila soberana sueca compuesta por un encoder de embeddings (`sv-embed-saga-v2`), un benchmark abierto (`swedish-decision-bench-v1`), una cascada conformal de tres niveles y LLMs post-entrenados en sueco. En esa cascada, este adaptador ocupa el Tier-1: resuelve el 55,3% del trafico con una precision standalone del 95,16% y una latencia de aproximadamente 80 ms.

Su relevancia actual radica en que demuestra que un adaptador LoRA de apenas 82 MB sobre un modelo de 4B puede superar a modelos mucho mayores en una tarea vertical regulada, con calibracion explicita (ECE 0,0104) y garantias conformales de absteción. Es un caso practico de despliegue en entornos de administracion publica con requisitos de soberania de datos y sin exposicion a APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5-4B) con adaptador LoRA (PEFT) |
| Parametros totales | 4B (modelo base) + adaptador LoRA de 82 MB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base en BF16) |
| Idiomas soportados | sueco (sv) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); requiere el base Qwen3.5-4B en BF16 |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 64 en BF16, entrenado sobre el modelo base `Qwen/Qwen3.5-4B`. El entrenamiento se realizo sobre 43.971 preguntas de decision administrativa sueca, filtradas por cumplimiento, procedentes de cinco agencias publicas suecas. La perdida combina entropia cruzada con una perdida de calibracion de Brier, lo que fuerza al modelo a producir probabilidades bien calibradas y no solo predicciones correctas.

Tras el entrenamiento se aplico temperature scaling sobre el conjunto de desarrollo (T = 1,20) y se fijo un umbral de absteción conformal por split-conformal (tau_97 = 0,61). La inferencia es de una sola pasada: se extraen los logits de los tokens correspondientes a las letras de opcion (A-J) y se normalizan con la temperatura aprendida. El entrenamiento se ejecuto en Berzelius Hopper (H200) de NAISS, con apoyo de un MacBook Pro M5 para tareas auxiliares.

## Capacidades

- Clasificacion de casos administrativos suecos con salida de probabilidad calibrada sobre opciones discretas.
- Absteción conformal: el modelo puede rechazar decidir cuando la probabilidad maxima no supera el umbral, derivando a revision humana.
- Prediccion de contrafactuales (`WhatIf`) con un 93,0% de acierto en el benchmark.
- Decodificacion de una sola pasada (single-forward-pass), sin generacion autoregresiva de texto.
- Integracion como juez de recompensa calibrado (`CascadeRLJudge`) para post-entrenamiento de LLMs suecos, con puerta de calibracion al arranque (ECE <= 0,05).
- Enrutamiento determinista de flujos agenticos, sustituyendo el enrutamiento fragil basado en JSON por probabilidades calibradas.
- Capacidades multilingues: no disponibles; el modelo esta especializado exclusivamente en sueco.
- Capacidades de vision, audio o tool calling: no disponibles.

## Casos de uso

- Soporte a la decision en administracion publica: el modelo clasifica solicitudes y casos administrativos (estudios, supervision escolar, apelaciones) con probabilidad calibrada, permitiendo que el gestor priorice y audite las decisiones de mayor riesgo. Su ECE de 0,0104 hace que las probabilidades sean interpretables como confianza real.
- Triaje en cascada con absteción humana: desplegado como Tier-1 entre un encoder rapido y un modelo mayor, resuelve el 55,3% del trafico en unos 80 ms y deriva el 2,1% de casos ambiguos a funcionarios, alcanzando un 96,58% de precision automatizada con un 97,88% de cobertura.
- Despliegue en borde o portatil: al ser un adaptador de 82 MB sobre un base de 4B, puede ejecutarse en una maquina de sobremesa o portatil con GPU consumer, lo que permite escenarios de oficina sin conexion a la nube.
- Juez de recompensa para RLVR: se usa como evaluador calibrado en el post-entrenamiento de LLMs suecos, con una puerta de calibracion obligatoria al inicio (ECE <= 0,05) que evita que un juez mal calibrado contamine el entrenamiento.
- Enrutamiento agentico determinista: en lugar de pedir a un LLM que emita JSON para elegir una herramienta, este modelo devuelve directamente la probabilidad de cada ruta, lo que reduce errores de formato y hace el enrutamiento auditable.
- Recuperacion aumentada por precedentes: combinado con `sv-embed-saga-v2`, aporta casos de praxis citables que respaldan la decision y mejoran la explicabilidad ante el ciudadano.
- Evaluacion de conformidad normativa: con datos filtrados por cumplimiento y sin PII, puede usarse para verificar que resoluciones propuestas se ajustan a los criterios de la agencia correspondiente.

## Benchmarks y rendimiento

Resultados en `SwedishDecisionBench v1` (20 modelos evaluados), segun la model card:

| Metrica | Valor |
|---|---|
| SDB Score | 94,30 (#1 del ranking) |
| Precision held-out | 95,16% (frente a 62,46% zero-shot del base) |
| ECE | 0,0104 (frente a 0,0827 zero-shot) |
| Macro-F1 | 85,66% |
| Precision selectiva @ 90% cobertura | 98,60% |
| Contrafactuales `WhatIf` | 93,0% |

Precision por agencia (n = 5.949):

| Agencia | Precision |
|---|---|
| CSN Studiemedel | 98,0% |
| Förvaltning Nästa Steg | 98,5% |
| ÖKS Överklagande | 88,2% |
| ÖNH Överklagande | 47,1% |
| Skolinspektionen Tillsyn | 87,9% |

Rendimiento de la cascada completa: 96,58% de precision automatizada, 97,88% de cobertura, 111,1 ms de latencia media. Con fusion de precedentes (`sv-embed-saga-v2`): 94,69 SDB, 86,11% Macro-F1, 0,0070 ECE, +9,8 pp en ÖNH.

## Requisitos de hardware

- VRAM estimada para inferencia: el base Qwen3.5-4B en BF16 requiere aproximadamente 8 GB; el adaptador LoRA anade unos 82 MB. En cuantizacion de 4 bits el base cabria en torno a 3-4 GB, aunque la model card no documenta cuantizaciones probadas.
- GPU recomendadas: H200 (usada en entrenamiento), A100, H100 para produccion; RTX 4090 o superiores para desarrollo.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas de VRAM (RTX 3060 Ti, 4060 Ti, 4070, 4090) en BF16; en cuantizacion 4 bits cabria en 4 GB.
- Opciones de despliegue: transformers + PEFT (documentado en la model card), vLLM y TGI para servir el base con el adaptador; llama.cpp/Ollama requeririan conversion del adaptador a GGUF, no documentada.
- Latencia y throughput: aproximadamente 80 ms por decision en Tier-1; 111,1 ms de media en la cascada completa. El indice de precedentes de 512 dimensiones ocupa 43 MB y responde en menos de 2 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision SDB | ECE | Licencia |
|---|---|---|---|---|---|
| `sv-decision-qwen35-4b` (este) | 4B + LoRA | no disponible | 95,16% | 0,0104 | Apache 2.0 |
| `sv-decision-gemma4-31b` | 31B | no disponible | Macro-F1 85,88% (#1 standalone) | no disponible | no disponible |
| Qwen3.5-4B (base, zero-shot) | 4B | no disponible | 62,46% | 0,0827 | Apache 2.0 |
| Cascada completa (Tier-0/1/2 + absteción) | 4B + 31B + encoder | no disponible | 96,58% (97,88% cobertura) | no disponible | mixta |

El adaptador supera ampliamente a su base zero-shot y se aproxima al modelo de 31B en la tarea especifica, con un coste computacional muy inferior.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en sueco y en cinco agencias publicas suecas; no es un modelo de proposito general ni debe usarse para generacion de texto libre.
- La precision en ÖNH Överklagande es solo del 47,1%, muy por debajo del resto de agencias; en ese dominio la absteción o la escalada a Tier-2 es imprescindible.
- La auditoria de reproducibilidad del 7 de diciembre de 2026 senala que la inferencia standalone se reprodujo sustancialmente, pero la cascada historica usa una cabeza Tier-0 antigua y presenta solapamiento de entradas held-out, latencia asumida y garantias conformales no establecidas; los resultados originales se conservan solo por trazabilidad.
- Las garantias conformales dependen de que la distribucion de produccion coincida con la de calibracion; cambios en la agencia, el tipo de caso o el idioma invalidan el umbral tau_97 = 0,61.
- Riesgo de alucinacion: aunque la salida es una clasificacion sobre opciones, el modelo puede asignar probabilidad alta a opciones incorrectas en casos atipicos; la calibracion reduce pero no elimina este riesgo.
- Sesgos conocidos: no documentados explicitamente; al entrenarse sobre decisiones administrativas historicas, puede heredar sesgos de las resoluciones pasadas de las agencias.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el uso en administracion publica exige cumplimiento normativo adicional (proteccion de datos, transparencia algoritmica) no cubierto por la licencia.
- El modelo no sustituye la decision humana; la model card enfatiza la absteción conformal obligatoria y la revision por funcionarios en casos ambiguos.
- No se documentan la longitud de contexto, las cuantizaciones soportadas ni el rendimiento en idiomas distintos del sueco.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/naiss-se/sv-decision-qwen35-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Encoder de embeddings: https://huggingface.co/naiss-se/sv-embed-saga-v2
- Benchmark: https://huggingface.co/datasets/naiss-se/swedish-decision-bench-v1
- Modelo Tier-2: https://huggingface.co/naiss-se/sv-decision-gemma4-31b
- Cascada: https://huggingface.co/naiss-se/ting-cascade-v1
- Auditoria de reproducibilidad: https://huggingface.co/naiss-se/ting-cascade-v1/blob/7e6728a18492f6bea3f781032a6ada0849fe2e31/audits/2026-12-07-v1/REPORT.md
- Paper (PDF): https://huggingface.co/naiss-se/sv-decision-qwen35-4b/blob/main/paper/paper.pdf
