# aadeshdev/Qwen4-35B-A3B-HOPE

## Resumen

Qwen4-35B-A3B-HOPE es una variante podada y cuantizada del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario aadeshdev. Aplica una técnica denominada Higher-Order Pruning of Experts (HOPE) sobre la arquitectura mixture-of-experts (MoE) del modelo original, combinándola con el backbone de texto GSQ-RCO de 3,25 BPW publicado por ISTA-DASLab. El objetivo es reducir el peso en disco del modelo para permitir inferencia local en equipos con memoria limitada sin renunciar a la calidad de predicción del modelo sin podar.

La versión V2 incluye tres máscaras de poda resueltas de forma independiente que retienen 160, 128 o 96 expertos enrutados por capa (variantes P37,5, P50 y P62,5), manteniendo siempre ocho expertos activos por token. Los tres backbones empaquetados ocupan 9,76, 8,34 y 6,92 GiB respectivamente, y comparten una tabla PLE Q8 externa de 20,27 GiB. Según la model card, la variante P37,5 V2 incrementa la perplejidad frente a la referencia BF16 sin podar en un +3,9% en código, +4,9% en razonamiento técnico y +6,5% en trazas agénticas.

El modelo está pensado para programación local, ingeniería de software e inferencia agéntica en máquinas con poca memoria. La model card reporta velocidades de decodificación de 44,1 a 52,2 tokens/s con caché de expertos nativa en una RTX 3060 Laptop de 6 GB con 16 GB de RAM del sistema, en pruebas de prompt de 4K y 256 tokens greedy. La licencia es Apache 2.0 y el modelo base es Qwen/Qwen4-35B-A3B.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) derivada de Qwen4-35B-A3B, podada con HOPE y cuantizada con GSQ-RCO |
| Parámetros totales | 22.950.147.200 (safetensors); 34.529.047.680 parámetros elegibles sin podar según la model card |
| Parámetros activos | 8 expertos enrutados activos por token (el número de parámetros activos no se detalla) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GSQ-RCO a 3,25 BPW de base; backbones V2 con BPW efectivo de 3,369 / 3,444 / 3,561; tabla PLE en Q8; GGUF y safetensors |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer con arquitectura mixture-of-experts, y le aplica Higher-Order Pruning of Experts (HOPE), una técnica que elimina expertos enrutados por capa según tres máscaras resueltas de forma independiente. Cada variante retiene 160, 128 o 96 expertos por capa, pero en todos los casos se mantienen ocho expertos activos por token durante la inferencia. Sobre esta base podada se aplica la cuantización GSQ-RCO de ISTA-DASLab a 3,25 BPW, y se conserva una tabla PLE (probablemente positional/lookup embedding) externa en Q8 de 20,27 GiB compartida por las tres variantes.

El proceso de calibración de HOPE V2 utilizó 2.395.815 tokens de calibración distribuidos en 994 secuencias. La model card indica que, en las tres ratios de poda, la V2 produce un backbone más pequeño que la V1 a 4,0 BPW y logra menor perplejidad global del asistente y menor KL forward sobre las mismas 24 secuencias de validación. No se detalla la composición del dataset de entrenamiento original de Qwen4-35B-A3B ni si hubo RLHF o DPO en esta variante; la información disponible se centra en el proceso de poda y cuantización, no en el preentrenamiento.

## Capacidades

- Generación de texto y razonamiento técnico, con foco declarado en código e ingeniería de software.
- Inferencia agéntica y trazas de múltiples pasos (la model card menciona "agentic traces" y "agentic inference").
- Programación local y tareas de software engineering en máquinas con memoria limitada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según el campo `language: en`.
- Modo thinking explícito: no disponible en la información proporcionada.
- Visión: los tensores de visión se excluyen del cómputo de BPW, pero no se confirma si la variante conserva capacidades multimodales.
- Caché de expertos nativa para decodificación eficiente en llama.cpp.

## Casos de uso

- Programación asistida en local: el modelo puede generar y completar código en un portátil con GPU de 6 GB y 16 GB de RAM, gracias a los backbones de 6,92 a 9,76 GiB y la caché de expertos nativa, lo que lo hace adecuado para entornos sin acceso a la nube.
- Autocompletado y revisión de código en IDE: la variante P50 (8,34 GiB) se presenta como punto de partida recomendado por su equilibrio entre fidelidad de predicción y tamaño, adecuada para integraciones en editores con presupuesto de memoria ajustado.
- Inferencia agéntica de múltiples pasos: la model card reporta un incremento de perplejidad del +6,5% en trazas agénticas para P37,5, lo que sugiere su uso en pipelines de agentes donde se prioriza la fidelidad sobre el tamaño.
- Despliegue en servidores con múltiples instancias: al compartir la tabla PLE Q8 de 20,27 GiB entre variantes, es posible servir varias copias del backbone en la misma máquina reutilizando la tabla, reduciendo el coste agregado de memoria.
- Prototipado de asistentes de ingeniería de software: la variante P62,5 (6,92 GiB) es la más pequeña y rápida en las pruebas del autor, útil para iteración rápida y entornos de desarrollo con recursos muy limitados.
- Evaluación comparativa de técnicas de poda: las tres variantes permiten a investigadores medir el impacto de distintos ratios de poda (P37,5, P50, P62,5) sobre perplejidad, KL forward y rendimiento en tareas de código sobre el mismo backbone cuantizado.
- Ejecución con llama.cpp en hardware consumer: la model card incluye un comando de lanzamiento probado, lo que facilita el despliegue en estaciones de trabajo con GPU de gama media.

## Benchmarks y rendimiento

La model card proporciona métricas de perplejidad y KL forward frente a la referencia BF16 sin podar, así como comparaciones con la versión V1 a 4,0 BPW. No se reportan resultados de benchmarks estándar como MMLU, HumanEval o GSM8K.

| Variante | Fichero V1 4,0 | Fichero V2 | Ahorro V2 | PPL V2 vs BF16 | KL forward V2 vs BF16 | Reducción KL V2 vs V1 |
|---|---:|---:|---:|---:|---:|---:|
| P37,5 | 10,70 GiB | 9,76 GiB | 8,77% | 2,269 (+6,6%) | 0,191 | 10,88% |
| P50 | 8,82 GiB | 8,34 GiB | 5,46% | 2,428 (+14,1%) | 0,294 | 8,77% |
| P62,5 | 6,94 GiB | 6,92 GiB | 0,35% | 2,805 (+31,8%) | 0,466 | 8,27% |

| Variante | PPL en dominio de código vs BF16 |
|---|---:|
| V1 P50 4,0 | +3,3% |
| V2 P50 | +5,5% |

| Backbone | Payload de tensores (con embedding) | BPW efectivo | BPW equivalente sin podar | Ahorro vs DASLab 3,25 |
|---|---:|---:|---:|---:|
| DASLab 2,75 | 12,0034 GiB | 2,750 | 2,750 | 14,3% |
| DASLab 3,25 | 14,0072 GiB | 3,249 | 3,249 | 0,0% |
| V2 P37,5 | 9,7489 GiB | 3,369 | 2,190 | 30,4% |
| V2 P50 | 8,3295 GiB | 3,444 | 1,837 | 40,5% |
| V2 P62,5 | 6,9100 GiB | 3,561 | 1,483 | 50,7% |

Rendimiento de decodificación reportado: 44,1–52,2 tokens/s con caché de expertos nativa en una RTX 3060 Laptop de 6 GB y 16 GB de RAM del sistema (prompt de 4K, 256 tokens greedy).

## Requisitos de hardware

- VRAM estimada para inferencia: el backbone V2 más pequeño ocupa 6,92 GiB y el mayor 9,76 GiB; a ello se suma la tabla PLE Q8 externa de 20,27 GiB, por lo que el requisito total de memoria es de aproximadamente 27,19 a 30,03 GiB según la variante.
- GPU recomendadas: no se especifican modelos de gama alta; la model card valida el funcionamiento en una RTX 3060 Laptop de 6 GB con 16 GB de RAM del sistema, lo que indica que el backbone puede residir en GPU consumer mientras la tabla PLE se gestiona en RAM del sistema.
- ¿Cabe en GPU consumer? Sí, el backbone cabe en GPUs consumer de 8 GB o más; la tabla PLE compartida requiere RAM del sistema adicional.
- Opciones de despliegue: llama.cpp (comando de lanzamiento probado en la model card), GGUF compatible con llama.cpp; el repo incluye también safetensors. No se confirma soporte de vLLM, Ollama o TGI.
- Latencia y throughput: 44,1–52,2 tokens/s en RTX 3060 Laptop (6 GB) con 16 GB de RAM, prompt de 4K y 256 tokens greedy.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-HOPE (este) | 22,95B en safetensors; 34,53B elegibles sin podar | no disponible | apache-2.0 | safetensors, GGUF | Podado con HOPE y cuantizado GSQ-RCO; foco en código local |
| Qwen/Qwen4-35B-A3B (base) | no disponible | no disponible | no disponible | no disponible | Modelo original sin podar; referencia BF16 para las métricas |
| ISTA-DASLab Qwen4-35B-A3B-GSQ-RCO-GGUF | no disponible | no disponible | no disponible | GGUF | Backbone cuantizado sin podar a 2,75–3,50 BPW; referencia de tamaño |

No se dispone de datos de benchmarks estándar para comparar el rendimiento en tareas con alternativas de la misma categoría.

## Limitaciones y advertencias

- La poda de expertos introduce pérdida de fidelidad medible: +6,6% de perplejidad en P37,5, +14,1% en P50 y +31,8% en P62,5 frente a la referencia BF16 sin podar.
- En dominio de código, la variante P50 V2 presenta un +5,5% de perplejidad frente a BF16, superior al +3,3% de la V1 P50 4,0, por lo que la mejora de tamaño no siempre se traduce en mejor calidad en todas las tareas.
- El modelo solo declara soporte de inglés (`language: en`); no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K), por lo que la evaluación de capacidades se limita a métricas de perplejidad y KL.
- La model card no detalla sesgos conocidos ni riesgos de alucinación específicos; al ser una variante podada de un modelo base, hereda los sesgos del modelo original, que no se documentan aquí.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B puede tener condiciones adicionales que no se detallan en la información disponible.
- El repositorio ocupa 271,5 GB, lo que exige espacio de almacenamiento considerable aunque solo se descargue una variante.
- La fecha de creación (2026-12-07) y los identificadores arXiv citados (2609.18916, 2604.18556, 2605.00649) no se han podido verificar en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/aadeshdev/Qwen4-35B-A3B-HOPE
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Backbone cuantizado de referencia (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF/tree/44ffdcf79f095f919c39039aec829d7591813fe9
- Paper HOPE (arXiv): https://arxiv.org/abs/2609.18916
- Paper GSQ-RCO (arXiv): https://arxiv.org/abs/2604.18556
- Paper adicional citado (arXiv): https://arxiv.org/abs/2605.00649
