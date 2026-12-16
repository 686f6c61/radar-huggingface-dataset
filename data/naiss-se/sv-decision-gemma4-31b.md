# naiss-se/sv-decision-gemma4-31b

## Resumen

`sv-decision-gemma4-31b` es un adaptador LoRA en PEFT sobre el modelo base `google/gemma-4-31B-it`, desarrollado por Birger Moëll para la infraestructura nacional de supercomputación académica de Suecia (NAISS) y entrenado en el clúster Berzelius con GPUs H200. No es un modelo generativo de propósito general, sino un modelo de decisión calibrado especializado en administración pública sueca: dado un estado de expediente y una pregunta con opciones discretas, devuelve una distribución de probabilidad calibrada sobre la respuesta correcta en un único forward pass.

El adaptador resuelve el problema de la fiabilidad en decisiones automatizadas de alto impacto: el modelo base Gemma 4 31B obtiene un 64,85 % de acierto zero-shot y un ECE de 0,2136, mientras que el adaptador alcanza un 93,55 % de acierto y reduce el ECE a 0,0174. El entrenamiento combina pérdida de entropía cruzada con pérdida de calibración Brier, seguido de escalado de temperatura en dev (`T = 1.35`) y un umbral de abstención conformal (`tau_97 = 0.82`) que permite derivar casos ambiguos a revisión humana.

Su relevancia actual radica en que forma parte de un stack soberano sueco compuesto por un encoder de embeddings (`sv-embed-saga-v2`), un benchmark abierto (`swedish-decision-bench-v1`) y un cascada conformal de tres niveles. Este adaptador actúa como Tier-2 de escalado para los casos más difíciles de apelación, logrando el puesto #2 global y #1 en Macro-F1 (85,88 %) en SwedishDecisionBench v1 entre 20 modelos evaluados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only `google/gemma-4-31B-it` |
| Parametros totales | 122,4M parámetros entrenables en el adaptador (0,39 % del base, 410 capas `nn.Linear` de texto); tamaño del repo 0,5 GB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el prompt de ejemplo trunca el estado del expediente a 5.000 caracteres) |
| Tipos de cuantizacion | No disponible (entrenamiento en BF16; el adaptador hereda las cuantizaciones del base) |
| Idiomas soportados | Sueco (`sv`) |
| Licencia | `gemma` (licencia de Google Gemma) |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango bajo montado sobre `google/gemma-4-31B-it`, un transformer decoder-only de 31.000 millones de parámetros. El adaptador entrena 122,4M parámetros (0,39 % del total) distribuidos en 410 capas `nn.Linear` de texto, con un límite de 8.000 ejemplos por agencia y un total de 20.632 filas de entrenamiento en precisión BF16. Los datos provienen de `naiss-se/swedish-decision-bench-v1`, filtrados por cumplimiento normativo y excluyendo `jo_tillsyn`, `COURTS` y datos personales (PII).

La innovación técnica principal es la calibración explícita: la función de pérdida combina entropía cruzada con pérdida de calibración Brier, y tras el entrenamiento se aplica escalado de temperatura (`T = 1.35`) sobre el conjunto de desarrollo y se fija un umbral de abstención conformal (`tau_97 = 0.82`) mediante split-conformal prediction. La inferencia se realiza en un único forward pass, extrayendo los logits de los tokens correspondientes a las letras de opción (A-J) en lugar de generar texto libre, lo que elimina la variabilidad de la decodificación y hace determinista la salida probabilística.

## Capacidades

- Clasificación de decisiones administrativas suecas en formato de opción múltiple (hasta 10 opciones, letras A-J).
- Estimación de probabilidad calibrada por opción en un único forward pass, con ECE de 0,0174.
- Abstención selectiva mediante umbral conformal (`tau_97 = 0.82`) para derivar casos ambiguos a revisión humana.
- Razonamiento sobre expedientes administrativos con contexto de hasta 5.000 caracteres en el prompt de referencia.
- Evaluación contrafactual (`WhatIf`) con un 91,0 % de acierto.
- Soporte de tool calling: no disponible de forma nativa; el modelo está pensado para routing determinista de flujos agénticos mediante probabilidades calibradas.
- Capacidades multilingües: únicamente sueco.
- Modo thinking: no disponible.
- Visión y audio: no disponibles.

## Casos de uso

- **Soporte a la decisión y triaje en el sector público:** el modelo actúa como Tier-2 de una cascada conformal y resuelve el 6,0 % de casos más difíciles (apelaciones ante ÖKS, ÖNH y Skolinspektionen) con un 85,88 % de Macro-F1, derivando el 2,1 % restante a revisión humana mediante abstención conformal. Es adecuado porque opera on-premise sin exposición a APIs externas y ofrece probabilidades calibradas auditables.
- **Evaluación de recompensas en RLVR (`CascadeRLJudge`):** se emplea como juez de recompensa calibrado para el post-entrenamiento de modelos suecos, con una puerta de calibración obligatoria (`ECE <= 0.05`) al arranque. Su ECE de 0,0174 lo hace apto para esta función sin necesidad de recalibración.
- **Routing determinista de flujos agénticos:** sustituye el enrutamiento frágil basado en JSON de tool calling por una única pasada forward que devuelve probabilidades calibradas sobre la acción correcta, lo que reduce la latencia y elimina errores de formato.
- **Explicabilidad mediante precedentes (`praxis`):** combinado con `sv-embed-saga-v2` y su índice de kNN de precedentes (512 dimensiones, menos de 2 ms), el modelo permite adjuntar casos precedentes citables a cada decisión, lo que facilita la revisión por parte de funcionarios.
- **Despliegue en infraestructura soberana:** al ser un adaptador de 0,5 GB sobre un base abierto, puede desplegarse en clústeres nacionales (Berzelius/H200) o en entornos on-premise con GPUs de datacenter, manteniendo los datos de los ciudadanos dentro de la infraestructura pública.
- **Análisis contrafactual de expedientes:** con un 91,0 % de acierto en preguntas `WhatIf`, el modelo permite simular cómo cambiaría la decisión ante modificaciones del estado del expediente, útil para formación de funcionarios y auditoría de criterios.

## Benchmarks y rendimiento

Resultados publicados en SwedishDecisionBench v1 (20 modelos evaluados):

| Metrica | Valor |
|---|---|
| SDB Score | 93,21 (#2 global, #1 Macro-F1) |
| Accuracy held-out | 93,55 % (zero-shot base: 64,85 %) |
| Expected Calibration Error (ECE) | 0,0174 (zero-shot base: 0,2136) |
| Macro-F1 | 85,88 % |
| Selective Accuracy @ 90 % cobertura | 97,29 % |
| WhatIf Counterfactuals | 91,0 % |

Precisión held-out por agencia (`n = 5.949`):

| Agencia | Precision |
|---|---|
| CSN Studiemedel | 95,2 % |
| Förvaltning Nästa Steg | 96,7 % |
| ÖKS Överklagande | 89,6 % |
| ÖNH Överklagande | 61,8 % |
| Skolinspektionen Tillsyn | 88,8 % |

Cascada conformal de tres niveles (Tier-0 `SagaEmbed` → Tier-1 `sv-decision-qwen35-4b` → Tier-2 `sv-decision-gemma4-31b` → abstención humana):

| Metrica | Valor |
|---|---|
| Automated Accuracy | 96,58 % |
| Automated Coverage | 97,88 % (36,59 % Tier-0 · 55,27 % Tier-1 · 6,02 % Tier-2 · 2,12 % abstención) |
| Latencia media | 111,1 ms |

Fusión con precedentes (`sv-embed-saga-v2`): SDB 94,69, Macro-F1 86,11 %, ECE 0,0070, +9,8 pp en ÖNH.

## Requisitos de hardware

- **VRAM estimada:** el adaptador pesa 0,5 GB, pero la inferencia requiere cargar el base `google/gemma-4-31B-it` en BF16, lo que supone aproximadamente 62 GB de VRAM. Con cuantización de 8 bits del base se reduciría a unos 31 GB; con 4 bits, a unos 16 GB (estimación orientativa, no publicada por el autor).
- **GPU recomendadas:** H200 (entorno de entrenamiento declarado, clúster Berzelius de NAISS); H100, A100 80 GB para inferencia en BF16; GPUs de 40-48 GB con cuantización de 8 bits.
- **Consumer GPU:** no cabe en BF16 en GPUs de consumo; con cuantización de 4 bits del base podría ejecutarse en RTX 4090 (24 GB) o RTX 3090, aunque no hay datos publicados de rendimiento en ese escenario.
- **Opciones de despliegue:** `transformers` + `peft` (código de inferencia publicado en la model card); vLLM y TGI no están documentados para este adaptador; llama.cpp/Ollama no son aplicables directamente al formato PEFT sin conversión previa a GGUF.
- **Latencia:** aproximadamente 650 ms por caso como Tier-2 en la cascada; la latencia media del sistema completo es de 111,1 ms. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento SDB v1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `naiss-se/sv-decision-gemma4-31b` | 31B base + 122,4M LoRA | No disponible | SDB 93,21; Macro-F1 85,88 %; ECE 0,0174 | gemma | Hugging Face (PEFT) |
| `naiss-se/sv-decision-qwen35-4b` | 4B base + adaptador (82 MB LoRA + 43 MB índice) | No disponible | Tier-1: 95,16 % accuracy, ECE 0,0104 | No disponible | Hugging Face |
| `google/gemma-4-31B-it` (base zero-shot) | 31B | No disponible | 64,85 % accuracy, ECE 0,2136 | gemma | Hugging Face |
| Tier-0 `SagaEmbed` (embedding head) | No disponible | No disponible | Resuelve 36,6 % del tráfico en <10 ms | No disponible | Parte del stack NAISS |

El adaptador de 31B se distingue del Tier-1 de 4B por su mayor capacidad de razonamiento en casos de apelación (mayor Macro-F1), a costa de una latencia 8 veces superior (650 ms frente a 80 ms). Frente al base sin adaptar, la mejora en accuracy es de +28,7 puntos y el ECE se reduce en más de un orden de magnitud.

## Limitaciones y advertencias

- **Idioma único:** solo sueco; no se ha validado en otros idiomas y el prompt de referencia está redactado en sueco.
- **Dominio restringido:** entrenado exclusivamente para decisiones administrativas suecas; su uso fuera de ese dominio no está evaluado y probablemente degrade su calibración.
- **Rendimiento desigual por agencia:** ÖNH Överklagande obtiene solo un 61,8 % de acierto, muy por debajo del resto (89,6-96,7 %), lo que indica dificultad específica en ese tipo de apelaciones.
- **Riesgo de alucinación:** mitigado parcialmente por el formato de opción múltiple y la abstención conformal, pero el modelo no genera explicaciones ni fundamentos jurídicos; la salida es una distribución sobre opciones.
- **Restricciones de licencia:** la licencia `gemma` impone las condiciones de uso de Google Gemma, que deben revisarse antes de un despliegue comercial; el autor no documenta excepciones.
- **Dependencia del base:** el adaptador no es autónomo; requiere descargar y ejecutar `google/gemma-4-31B-it`, con el coste de VRAM asociado.
- **Datos excluidos:** el entrenamiento excluye `jo_tillsyn`, `COURTS` y PII, por lo que no cubre esos ámbitos.
- **Umbral conformal fijado:** `tau_97 = 0.82` y `T = 1.35` están calibrados para el conjunto de desarrollo; cambios en la distribución de casos pueden invalidar la garantía de cobertura del 97 %.
- **Advertencia de producción:** el autor recomienda abstención humana obligatoria; el modelo está diseñado como soporte a la decisión, no como decisor final.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/naiss-se/sv-decision-gemma4-31b
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Dataset de benchmark: https://huggingface.co/datasets/naiss-se/swedish-decision-bench-v1
- Encoder de embeddings: https://huggingface.co/naiss-se/sv-embed-saga-v2
- Modelo Tier-1: https://huggingface.co/naiss-se/sv-decision-qwen35-4b
- Paper técnico: `paper/paper.pdf` en el repositorio del modelo (*Calibrated Swedish Administrative Decision Models, Conformal Cascades, and Precedent-Augmented Retrieval*)
- Artefactos de calibración: `calibration.json` en el repositorio del modelo
- Organización NAISS: https://huggingface.co/naiss-se
