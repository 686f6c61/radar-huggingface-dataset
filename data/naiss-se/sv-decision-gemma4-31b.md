# naiss-se/sv-decision-gemma4-31b

## Resumen

`naiss-se/sv-decision-gemma4-31b` es un adaptador LoRA (PEFT) sobre el modelo base `google/gemma-4-31B-it`, desarrollado por NAISS (National Academic Infrastructure for Supercomputing in Sweden) y entrenado en el supercomputador Berzelius de la Universidad de Linköping con financiación de la Knut and Alice Wallenberg Foundation. No es un modelo generativo de propósito general, sino un clasificador de decisiones administrativas suecas calibrado, diseñado como escalón Tier-2 de una cascada conformal de tres niveles.

El adaptador resuelve un problema concreto: la evaluación automática de casos administrativos de la administración pública sueca (CSN, Förvaltning Nästa Steg, ÖKS, ÖNH, Skolinspektionen) con probabilidades calibradas y capacidad de abstención derivada a un caso humano. Frente al modelo base sin ajustar, mejora la precisión en held-out del 64,85 % al 93,55 % y reduce el Expected Calibration Error de 0,2136 a 0,0174, lo que permite usar sus salidas como probabilidades fiables en lugar de texto libre.

Es relevante ahora porque demuestra un patrón de despliegue soberano: adaptadores LoRA pequeños (122,4 M de parámetros entrenables, 0,39 % del total) sobre modelos abiertos de gran tamaño, con calibración explícita (temperature scaling y umbral conformal) y abstención obligatoria, todo ejecutable on-premise sin exposición a APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base `google/gemma-4-31B-it`) con adaptador LoRA PEFT sobre 410 capas `nn.Linear` de texto |
| Parametros totales | 31B (modelo base); adaptador LoRA: 122,4 M entrenables (0,39 %) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No especificados en la informacion disponible; el adaptador se distribuye en safetensors BF16 y el base admite cuantizacion estándar (no verificada aquí) |
| Idiomas soportados | Sueco (`sv`) |
| Licencia | Gemma (licencia del modelo base) |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); tamaño del repo 0,5 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google/gemma-4-31B-it`, un transformer decoder-only de 31B parámetros. El LoRA se entrenó en BF16 con balanceo por agencia (`cap=8,000/agency`, 20.632 filas) sobre 410 capas `nn.Linear` de texto, alcanzando 122,4 M de parámetros entrenables. La función de pérdida combina entropía cruzada con una pérdida de calibración Brier, de modo que el modelo no solo acierta la clase sino que produce probabilidades bien calibradas.

Tras el entrenamiento se aplicó temperature scaling sobre el conjunto de desarrollo (`T = 1.35`) y se fijó un umbral de abstención conformal por split-conformal (`tau_97 = 0.82`). El dataset de entrenamiento y evaluación es `naiss-se/swedish-decision-bench-v1`, filtrado por cumplimiento y excluyendo `jo_tillsyn`, `COURTS` y datos personales (PII). El modelo está pensado como escalón de alto razonamiento para los casos de apelación más difíciles (ÖKS, ÖNH, Skolinspektionen) dentro de una cascada junto a un cabezal de embeddings Tier-0 (`SagaEmbed`) y un Tier-1 (`ting-qwen35-4b-v1`).

## Capacidades

- Clasificación de decisiones administrativas suecas con salida de probabilidades calibradas (ECE 0,0174).
- Abstención conformal: el modelo puede derivar casos ambiguos a revisión humana cuando la confianza cae por debajo de `tau_97 = 0.82`.
- Inferencia en un único forward pass con etiquetas de opción (`A`–`J`), sin generación autoregresiva de texto.
- Evaluación de contrafactuales `WhatIf` (91,0 % de acierto).
- Precisión selectiva del 97,29 % con cobertura del 90 %.
- Capacidad de actuar como juez de recompensa calibrado (`CascadeRLJudge`) para post-entrenamiento de LLM suecos, con puerta de calibración (`ECE <= 0.05`).
- Enrutamiento determinista de flujos agénticos sustituyendo el routing JSON por probabilidades calibradas.
- Soporte de tool calling, agentes multi-paso, visión o audio: no disponible en la información proporcionada (el modelo es un clasificador de decisión, no un asistente conversacional).

## Casos de uso

- Soporte a la decisión pública y triaje en administraciones suecas: el modelo evalúa expedientes de CSN, ÖKS, ÖNH y Skolinspektionen y devuelve una clase con probabilidad calibrada; al operar on-premise evita exponer datos personales a APIs externas.
- Cascada conformal de tres niveles: como Tier-2 (~650 ms) solo recibe el 6,02 % del tráfico (los casos de apelación más difíciles), mientras Tier-0 y Tier-1 resuelven el 91,86 % restante; el conjunto alcanza 96,58 % de precisión automatizada con 97,88 % de cobertura.
- Abstención y derivación a humano: con el umbral `tau_97 = 0.82`, el 2,12 % de casos ambiguos se enrutan a un gestor humano, lo que permite cumplir requisitos de supervisión administrativa.
- Juez de recompensa calibrado en post-entrenamiento (RLVR): sus probabilidades calibradas sirven como señal de recompensa para afinar LLM suecos, con una puerta de calibración que exige ECE ≤ 0,05 antes de arrancar.
- Enrutamiento agéntico determinista: sustituye el routing basado en JSON generado por texto por una clasificación de un solo forward pass con probabilidades, reduciendo latencia y errores de parseo en flujos automatizados.
- Análisis de contrafactuales regulatorios: la capacidad `WhatIf` (91,0 %) permite simular cómo cambiaría la decisión ante variaciones en los hechos del expediente, útil para formación de gestores y auditoría de criterios.
- Auditoría de precedentes: combinado con el encoder `sv-embed-saga-v2` y su índice kNN de precedentes (512 dimensiones), el sistema puede devolver casos *praxis* citables que respaldan la decisión.

## Benchmarks y rendimiento

Resultados en `SwedishDecisionBench v1` (n = 5.949 en held-out):

| Metrica | Adaptador (sv-decision-gemma4-31b) | Base zero-shot (gemma-4-31B-it) |
|---|---|---|
| SDB Score | 93,21 | No disponible |
| Precision held-out | 93,55 % | 64,85 % |
| Macro-F1 | 85,88 % | No disponible |
| ECE (↓) | 0,0174 | 0,2136 |
| Precision selectiva @ 90 % cobertura | 97,29 % | No disponible |
| WhatIf contrafactuales | 91,0 % | No disponible |

Precisión por agencia (held-out):

| CSN Studiemedel | Förvaltning Nästa Steg | ÖKS Överklagande | ÖNH Överklagande | Skolinspektionen Tillsyn |
|---|---|---|---|---|
| 95,2 % | 96,7 % | 89,6 % | 61,8 % | 88,8 % |

Posición en el leaderboard de 23 modelos: #3 standalone (por detrás de `ting-nemotron35-8b-v1` con 96,31 y `ting-qwen35-4b-v1` con 94,30). En cascada con Tier-0 y Tier-1: 96,58 % de precisión automatizada, 97,88 % de cobertura, latencia media de 111,1 ms.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con un base de 31B en BF16 se requiere aproximadamente 62 GB de pesos, más overhead de activaciones y del adaptador (0,5 GB). En cuantización de 4 bits el base bajaría a unos 16-18 GB (estimación general, no verificada en la información).
- GPU recomendadas: no especificadas por el autor. Por tamaño del base, encajan A100 80 GB, H100 80 GB o configuraciones multi-GPU; en consumer GPU solo cabría con cuantización agresiva (no confirmada).
- Cabe en consumer GPU: no disponible; el adaptador en sí (0,5 GB) es ligero, pero el base de 31B no cabe en GPUs de consumo sin cuantizar.
- Opciones de despliegue: PEFT + `transformers` (ejemplo oficial con `PeftModel.from_pretrained` y `device_map="auto"`); vLLM, llama.cpp, Ollama o TGI no están confirmados en la información.
- Latencia y throughput: ~650 ms para el Tier-2 en el contexto de la cascada (casos de apelación); latencia media de la cascada completa 111,1 ms. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SDB Score | Precision | ECE | Licencia |
|---|---|---|---|---|---|---|
| `naiss-se/ting-nemotron35-8b-v1` | 8,49B | No disponible | 96,31 | 96,96 % | 0,0088 | No disponible |
| `naiss-se/ting-qwen35-4b-v1` | 4B | No disponible | 94,30 | 95,16 % | 0,0104 | No disponible |
| `naiss-se/sv-decision-gemma4-31b` | 31B (LoRA) | No disponible | 93,21 | 93,55 % | 0,0174 | Gemma |

El modelo de 31B ocupa el tercer puesto standalone pese a ser el de mayor tamaño, lo que refleja su papel de escalón de razonamiento para los casos más difíciles (mayor Macro-F1, 85,88 %, en apelaciones) más que de clasificador general. Los tres comparten el mismo benchmark y forman la cascada conformal del ecosistema NAISS.

## Limitaciones y advertencias

- Especialización muy estrecha: solo clasifica decisiones administrativas suecas; no es un asistente general ni responde a prompts abiertos.
- Rendimiento desigual por agencia: ÖNH Överklagande cae al 61,8 %, muy por debajo del resto (89,6 %–96,7 %), por lo que ese dominio requiere revisión humana adicional.
- Riesgo de alucinación en el sentido de clasificaciones erróneas con alta confianza si se usa fuera de la distribución de entrenamiento; la calibración (ECE 0,0174) solo está validada en el benchmark.
- Dependencia de la licencia Gemma del modelo base: el uso comercial está sujeto a los términos de la Gemma License, que incluyen restricciones de uso aceptable.
- Exclusión explícita de datos sensibles: el entrenamiento filtró `jo_tillsyn`, `COURTS` y PII; el modelo no debe aplicarse a esos dominios sin reentrenamiento.
- Requiere el modelo base de 31B para funcionar; el adaptador por sí solo (0,5 GB) no es autónomo.
- La abstención conformal (`tau_97 = 0.82`) y el temperature scaling (`T = 1.35`) son parte del protocolo; usarlo sin ellos invalida las garantías de calibración.
- Documentación y model card presentan discrepancias de nomenclatura (`ting-gemma4-31b-v1` frente a `sv-decision-gemma4-31b`); conviene verificar la versión exacta antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/naiss-se/sv-decision-gemma4-31b
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Dataset de benchmark: https://huggingface.co/datasets/naiss-se/swedish-decision-bench-v1
- Modelo Tier-1: https://huggingface.co/naiss-se/ting-qwen35-4b-v1
- Modelo Tier-2 (referencia en la card): https://huggingface.co/naiss-se/ting-gemma4-31b-v1
- Modelo flagship #1: https://huggingface.co/naiss-se/ting-nemotron35-8b-v1
- Encoder de embeddings sueco: https://huggingface.co/naiss-se/sv-embed-saga-v2
- Paper técnico (PDF en el repo): `paper/paper.pdf` — *Calibrated Swedish Administrative Decision Models, Conformal Cascades, and Precedent-Augmented Retrieval*
