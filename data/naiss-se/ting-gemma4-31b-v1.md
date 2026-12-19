# naiss-se/ting-gemma4-31b-v1

## Resumen

`ting-gemma4-31b-v1` es un adaptador LoRA (PEFT) desarrollado por NAISS (National Academic Infrastructure for Supercomputing in Sweden) sobre el modelo base `google/gemma-4-31B-it`. Su propósito es convertir un LLM generalista de 31.000 millones de parámetros en un clasificador de decisiones administrativas suecas calibrado, orientado a tareas de "system-one": un único pase hacia adelante que emite una distribución de probabilidad calibrada sobre opciones discretas, en lugar de generación libre de texto.

El modelo está entrenado y evaluado sobre `naiss-se/swedish-decision-bench-v1`, un benchmark abierto de decisiones de la administración pública sueca. Según la model card, ocupa el puesto #2 global y #1 en Macro-F1 (85,88 %) en dicho benchmark, con una precisión held-out del 93,55 % frente al 64,85 % del modelo base en zero-shot, y un ECE de 0,0174 frente a 0,2136 del base. Está pensado como el nivel Tier-2 de una cascada conforme de tres niveles que deriva los casos ambiguos a abstención humana.

Su relevancia radica en la combinación de calibración explícita (temperature scaling y umbral conforme de abstención), cumplimiento de datos públicos suecos filtrados por privacidad y despliegue on-premise sin exposición a APIs externas, lo que encaja con los requisitos de soberanía de datos del sector público.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only `google/gemma-4-31B-it` |
| Parametros totales | 31B (modelo base); adaptador LoRA de 122,4M parámetros entrenables (0,39 %) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base) |
| Tipos de cuantizacion | No disponible (adaptador en BF16; cuantización del base no especificada) |
| Idiomas soportados | Sueco (sv) |
| Licencia | Gemma |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); tamaño del repo 0,5 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre las 410 capas `nn.Linear` de texto del modelo base, con rango LoRA `cap=8.000` por agencia, sumando 122,4M parámetros entrenables (0,39 % del total). El entrenamiento se realizó en BF16 en el supercomputador Berzelius de la Universidad de Linköping, financiado por la Knut and Alice Wallenberg Foundation y operado por NAISS.

El conjunto de entrenamiento consta de 20.632 filas balanceadas por agencia, con un máximo de 8.000 ejemplos por agencia, procedentes de datos de administración pública sueca filtrados por cumplimiento (excluyendo `jo_tillsyn`, `COURTS` y datos personales). La función de pérdida combina entropía cruzada con pérdida de calibración Brier. Tras el entrenamiento se aplica temperature scaling sobre el conjunto de desarrollo (`T = 1.35`) y se fija un umbral de abstención conforme por split-conformal (`tau_97 = 0.82`). El modelo está diseñado como escalón Tier-2 de alta capacidad de razonamiento para casos difíciles de apelación (`ÖKS`, `ÖNH`, `Skolinspektionen`).

## Capacidades

- Clasificación de decisiones administrativas en formato de opción múltiple (letras A-J) mediante un único pase hacia adelante con probabilidades calibradas.
- Calibración de confianza explícita: ECE de 0,0174 y umbral conforme de abstención para derivar casos ambiguos a revisión humana.
- Razonamiento sobre casos de apelación complejos (ÖKS, ÖNH, Skolinspektionen) dentro de la cascada Tier-2.
- Evaluación de contrafactuales (`WhatIf`) con un 91,0 % de acierto según la model card.
- Precisión selectiva del 97,29 % con cobertura del 90 %.
- Integración con recuperación aumentada de precedentes (*praxis*) mediante el encoder `naiss-se/sv-embed-saga-v2` y kNN de precedentes de 512 dimensiones.
- Capacidad de juicio de recompensa calibrado (`CascadeRLJudge`) para post-entrenamiento de LLMs en sueco, con puerta de calibración `ECE <= 0.05`.
- Enrutamiento determinista de flujos agénticos mediante probabilidades calibradas en un solo pase.
- Soporte exclusivo de sueco; no se documentan capacidades multilingües adicionales.

## Casos de uso

- Soporte a la decisión y triaje en el sector público: el modelo clasifica expedientes administrativos suecos con probabilidades calibradas y un umbral conforme de abstención (`tau_97 = 0.82`), de modo que los casos ambiguos (2,12 % del tráfico en la cascada) se derivan a funcionarios humanos, cumpliendo requisitos de supervisión.
- Cascada conforme de tres niveles: el adaptador actúa como Tier-2 (~650 ms) para el 6,0 % de casos más difíciles de apelación, elevando la precisión automatizada de la cascada al 96,58 % con una cobertura del 97,88 % y latencia media de 111,1 ms.
- Evaluación de recompensas en post-entrenamiento (RLVR): se usa como juez calibrado en `CascadeRLJudge` para ajustar LLMs en sueco, con verificación obligatoria de `ECE <= 0.05` antes de arrancar.
- Enrutamiento agéntico determinista: sustituye el enrutamiento frágil basado en JSON por un único pase con probabilidades calibradas sobre las acciones o herramientas disponibles.
- Recuperación aumentada de precedentes: combinado con `sv-embed-saga-v2` (kNN de precedentes en menos de 2 ms), permite citar casos de *praxis* sueca para explicabilidad ante el ciudadano o el revisor.
- Despliegue on-premise en administraciones públicas: al ser un adaptador LoRA de 0,5 GB sobre un modelo abierto con licencia Gemma, puede ejecutarse sin exposición a APIs externas ni salida de datos fuera de la infraestructura.
- Evaluación de políticas y análisis contrafactual: el 91,0 % de acierto en `WhatIf` permite simular el efecto de cambios normativos o de criterios sobre decisiones tipo.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre `SwedishDecisionBench v1` (20 modelos evaluados):

| Metrica | Valor | Base zero-shot |
|---|---|---|
| SDB Score | 93,21 (#2 global, #1 Macro-F1) | No disponible |
| Precision held-out | 93,55 % | 64,85 % |
| ECE (menor es mejor) | 0,0174 | 0,2136 |
| Macro-F1 | 85,88 % | No disponible |
| Precision selectiva @ 90 % cobertura | 97,29 % | No disponible |
| WhatIf contrafactuales | 91,0 % | No disponible |

Precisión held-out por agencia (`n = 5.949`):

| CSN Studiemedel | Förvaltning Nästa Steg | ÖKS Överklagande | ÖNH Överklagande | Skolinspektionen Tillsyn |
|---|---|---|---|---|
| 95,2 % | 96,7 % | 89,6 % | 61,8 % | 88,8 % |

Rendimiento en cascada (Tier-0 → Tier-1 → Tier-2 → abstención humana):

| Metrica | Valor |
|---|---|
| Precision automatizada | 96,58 % |
| Cobertura automatizada | 97,88 % |
| Reparto de tráfico | 36,59 % Tier-0, 55,27 % Tier-1, 6,02 % Tier-2, 2,12 % abstención humana |
| Latencia media | 111,1 ms |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El modelo base es de 31B parámetros; en BF16 requeriría del orden de 62 GB de VRAM, aunque este dato no está confirmado en la model card.
- GPU recomendadas: no disponible. El entrenamiento se realizó en el supercomputador Berzelius (NAISS).
- Cabe en GPU de consumo: no disponible; el modelo base de 31B no cabe en GPU de consumo en BF16 sin cuantización.
- Opciones de despliegue: el ejemplo de la model card usa `transformers` + `peft` (`PeftModel.from_pretrained`) con `device_map="auto"` y `dtype=torch.bfloat16`. No se documentan otras opciones (vLLM, llama.cpp, Ollama, TGI).
- Latencia y throughput: ~650 ms por caso como Tier-2 en la cascada; latencia media de la cascada completa 111,1 ms. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento SDB v1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ting-gemma4-31b-v1` (este) | 31B base + LoRA 122,4M | No disponible | SDB 93,21, Macro-F1 85,88 %, ECE 0,0174 | Gemma | Hugging Face (83 descargas) |
| `sv-decision-qwen35-4b` | No disponible (Tier-1 de la cascada) | No disponible | Precisión standalone 95,16 %, ECE 0,0104 | No disponible | Hugging Face |
| `google/gemma-4-31B-it` (base) | 31B | No disponible | Precisión zero-shot 64,85 %, ECE 0,2136 | Gemma | Hugging Face |

## Limitaciones y advertencias

- Sesgos: el modelo está entrenado exclusivamente con datos de administración pública sueca filtrados por cumplimiento; puede heredar sesgos de dichos datos y de las decisiones históricas reflejadas en ellos.
- Riesgo de alucinación: reducido por el formato de clasificación de opción múltiple con un único pase, pero el modelo no está pensado para generación libre de texto; usarlo fuera de ese formato puede degradar la calibración.
- Limitaciones de idioma: solo sueco (sv); no se documenta rendimiento en otros idiomas.
- Precisión desigual por agencia: ÖNH Överklagande alcanza solo el 61,8 %, muy por debajo de otras agencias (95,2 %-96,7 %), lo que debe tenerse en cuenta en producción.
- Restricciones de licencia: licencia Gemma, con las condiciones de uso que impone el modelo base; no es una licencia permisiva tipo Apache o MIT.
- Caveat de producción: el umbral conforme `tau_97 = 0.82` y la temperatura `T = 1.35` son específicos de la distribución de datos del benchmark; recalibrar antes de desplegar sobre datos nuevos.
- Dependencia del modelo base: el adaptador requiere `google/gemma-4-31B-it`; no es un modelo autónomo.
- El repo tiene 83 descargas y 0 likes en el momento de la consulta, lo que indica un uso todavía limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/naiss-se/ting-gemma4-31b-v1
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Dataset de benchmark: https://huggingface.co/datasets/naiss-se/swedish-decision-bench-v1
- Encoder de embeddings sueco: https://huggingface.co/naiss-se/sv-embed-saga-v2
- Modelo Tier-1 de la cascada: https://huggingface.co/naiss-se/sv-decision-qwen35-4b
- Paper técnico: `paper/paper.pdf` dentro del repositorio del modelo (*Calibrated Swedish Administrative Decision Models, Conformal Cascades, and Precedent-Augmented Retrieval*)
