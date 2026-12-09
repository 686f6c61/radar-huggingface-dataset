# naiss-se/sv-decision-gemma4-31b

## Resumen

`sv-decision-gemma4-31b` es un adaptador LoRA sobre el modelo base `google/gemma-4-31B-it`, desarrollado por Birger Moëll para la infraestructura nacional de supercomputación sueca NAISS. No es un modelo generativo de propósito general, sino un clasificador de decisiones administrativas calibrado para el dominio de la administración pública sueca: recibe un caso (texto de resolución o solicitud) y devuelve una decisión entre opciones etiquetadas, con una probabilidad calibrada que permite abstenerse y derivar el caso a un humano.

El modelo ocupa el segundo puesto global y el primero en Macro-F1 del benchmark abierto SwedishDecisionBench v1 (20 modelos evaluados), con una puntuación SDB de 93,21, una exactitud held-out del 93,55% y un ECE de 0,0174 (frente a 0,2136 del base zero-shot). Está diseñado como el eslabón Tier-2 de una cascada conformal de tres niveles que combina un cabezal de embeddings (Tier-0, menos de 10 ms), un modelo Qwen3.5-4B (Tier-1, unos 80 ms) y este Gemma-4-31B (Tier-2, unos 650 ms) para resolver los casos de apelación más difíciles.

Su relevancia actual radica en que demuestra que un adaptador LoRA pequeño (122,4M parámetros entrenables, 0,39% del total, repo de 0,5 GB) sobre un modelo abierto puede ofrecer decisiones administrativas calibradas y auditables, con abstención conformal y sin exposición a APIs externas, lo que encaja con requisitos de soberanía de datos del sector público.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma-4) con adaptador LoRA sobre capas `nn.Linear` de texto |
| Parametros totales | No disponible (modelo base `google/gemma-4-31B-it`; el nombre sugiere 31B, sin confirmar en la informacion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (entrenamiento en BF16; el adaptador es compatible con las cuantizaciones del base) |
| Idiomas soportados | Sueco (sv) |
| Licencia | Gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google/gemma-4-31B-it`, un transformer decoder-only de la familia Gemma-4. El LoRA se inserta en 410 capas `nn.Linear` de texto, con 122,4M parámetros entrenables (0,39% del total del modelo base). El entrenamiento se realizó en BF16 sobre el clúster Berzelius (GPUs H200) de NAISS, con un dataset balanceado por agencia: límite de 8.000 filas por agencia, 20.632 filas totales.

La innovación principal es la función de pérdida: entropía cruzada conjunta con una pérdida de calibración Brier, seguida de temperature scaling sobre el conjunto de desarrollo (T = 1,35) y un umbral de abstención conformal por split-conformal (tau_97 = 0,82). La inferencia es de un solo paso forward: se comparan los logits de los tokens correspondientes a las letras de opción (A–J) en lugar de generar texto libre, lo que da una distribución de probabilidad calibrada directamente utilizable para decidir o abstenerse. El entrenamiento y la evaluación se hicieron estrictamente sobre datos de administración pública sueca filtrados por cumplimiento, excluyendo `jo_tillsyn`, `COURTS` y PII.

## Capacidades

- Clasificación de decisiones administrativas suecas en un conjunto cerrado de opciones (hasta 10, etiquetadas A–J), con salida de probabilidad calibrada.
- Calibración de confianza: ECE de 0,0174, apta para umbrales de abstención operativos.
- Abstención conformal: umbral tau_97 = 0,82 que deriva casos ambiguos a revisión humana.
- Razonamiento contrafactual: 91,0% de acierto en tareas `WhatIf`.
- Exactitud selectiva: 97,29% con cobertura del 90%.
- Especialización en casos de apelación y supervisión (ÖKS, ÖNH, Skolinspektionen) como escalón de alta precisión de la cascada.
- Capacidad de actuar como juez de recompensa calibrado (`CascadeRLJudge`) en RLVR para post-entrenamiento de LLMs suecos, con puerta de calibración inicial (ECE <= 0,05).
- Routing determinista de flujos agénticos mediante probabilidades calibradas de un solo paso forward, en lugar de tool calling JSON frágil.
- Capacidades del modelo base (generación de texto, código, matemáticas) disponibles pero no el foco del adaptador; el adaptador está orientado a clasificación, no a generación libre.

## Casos de uso

- Soporte a la decisión y triaje en el sector público: el modelo clasifica solicitudes y resoluciones administrativas suecas con probabilidad calibrada, permitiendo derivar automáticamente los casos rutinarios y escalar los complejos; se despliega on-premise sin exposición a APIs externas.
- Escalón Tier-2 de una cascada conformal: recibe únicamente el 6,0% de casos más difíciles (apelaciones de ÖKS, ÖNH y Skolinspektionen) y aporta el mayor Macro-F1 (85,88%) del conjunto, con latencia de unos 650 ms.
- Abstención con revisión humana obligatoria: usando el umbral tau_97 = 0,82, los casos ambiguos (2,1% del tráfico en la cascada) se enrutan a gestores humanos, lo que permite alcanzar 96,58% de exactitud automatizada con 97,88% de cobertura.
- Juez de recompensa calibrado para RLVR: en el post-entrenamiento de LLMs suecos, el modelo puntúa respuestas con probabilidades calibradas y una puerta de calibración inicial (ECE <= 0,05), sustituyendo jueces LLM sin garantías de calibración.
- Routing determinista en flujos agénticos: en lugar de depender de tool calling JSON, el modelo devuelve la probabilidad de cada ruta posible en un solo forward pass, lo que reduce fallos de parseo y hace el enrutamiento auditable.
- Auditoría y trazabilidad de decisiones: al ser un adaptador pequeño con calibración documentada (temperatura, umbral conformal y fichero `calibration.json`), permite reproducir y auditar cada decisión, requisito habitual en administración pública.
- Evaluación comparativa de modelos para administración: sirve como referencia Tier-2 en el benchmark abierto SwedishDecisionBench v1 para medir nuevos modelos suecos en exactitud, Macro-F1 y calibración.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre SwedishDecisionBench v1 (held-out, n = 5.949):

| Metrica | sv-decision-gemma4-31b | gemma-4-31B-it zero-shot |
|---|---|---|
| Exactitud held-out | 93,55% | 64,85% |
| ECE (menor es mejor) | 0,0174 | 0,2136 |
| Macro-F1 | 85,88% | No disponible |
| Exactitud selectiva @ 90% cobertura | 97,29% | No disponible |
| WhatIf (contrafactuales) | 91,0% | No disponible |
| SDB Score | 93,21 | No disponible |

Exactitud por agencia (held-out, n = 5.949):

| CSN Studiemedel | Förvaltning Nästa Steg | ÖKS Överklagande | ÖNH Överklagande | Skolinspektionen Tilsyn |
| :---: | :---: | :---: | :---: | :---: |
| 95,2% | 96,7% | 89,6% | 61,8% | 88,8% |

Rendimiento en cascada de tres niveles (Tier-0 + Tier-1 Qwen3.5-4B + Tier-2 Gemma-4-31B + abstención humana): exactitud automatizada 96,58%, cobertura 97,88% (36,59% Tier-0, 55,27% Tier-1, 6,02% Tier-2, 2,12% abstención humana), latencia media 111,1 ms. Con fusión de precedentes vía `sv-embed-saga-v2`: 94,69 SDB, 86,11% Macro-F1, 0,0070 ECE y +9,8 pp en ÖNH.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,5 GB en el repositorio; el modelo base `gemma-4-31B-it` en BF16 requiere del orden de 62 GB de VRAM (estimación por tamaño, no confirmada en la información).
- GPU recomendadas para el modelo base completo: H200 (usada en el entrenamiento), A100 80 GB, H100 80 GB.
- En GPU de consumo: el base completo en BF16 no cabe en una RTX 4090 (24 GB); requeriría cuantización (4-bit) del base, no documentada en la información disponible.
- Despliegue: el adaptador es PEFT y se carga con `transformers` + `peft`; el resto de opciones (vLLM, llama.cpp, Ollama, TGI) no están documentadas para este adaptador.
- Latencia: unos 650 ms por caso en el rol Tier-2 de la cascada (entorno de referencia no especificado); el throughput no está disponible.
- Para el caso de uso en portátil, la model card remite al Tier-1 (`sv-decision-qwen35-4b`, adaptador LoRA de 82 MB más índice de precedentes de 43 MB), no a este modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rol | SDB / Macro-F1 | Licencia |
|---|---|---|---|---|---|
| sv-decision-gemma4-31b | 31B (base) + LoRA | No disponible | Tier-2 (casos difíciles) | 93,21 / 85,88% | Gemma |
| sv-decision-qwen35-4b | 4B (base) + LoRA | No disponible | Tier-1 (mayoría del tráfico) | 95,16% exactitud standalone, ECE 0,0104 | No disponible |
| SagaEmbed (Tier-0) | Cabezal de embeddings | No aplica | Triaje ultrarrápido (<10 ms) | 36,6% del tráfico | No disponible |
| gemma-4-31B-it (base) | 31B | No disponible | Zero-shot sin adaptar | 64,85% exactitud, ECE 0,2136 | Gemma |

## Limitaciones y advertencias

- Dominio muy restringido: solo sueco y solo decisiones de administración pública sueca; no es un modelo de propósito general.
- Rendimiento desigual por agencia: ÖNH Överklagande cae al 61,8% de exactitud held-out, muy por debajo del resto.
- La auditoría de reproducibilidad del 7 de diciembre de 2026 advierte de solapamiento de entradas held-out, latencias asumidas y garantías conformales no establecidas en la cascada histórica; los resultados originales se mantienen solo por trazabilidad.
- Riesgo de alucinación en generación libre: el adaptador está entrenado para clasificar entre opciones, no para redactar resoluciones; usarlo como generador no está validado.
- La licencia Gemma impone restricciones de uso comercial y obligaciones de la Gemma Terms of Use; conviene revisarlas antes de producción.
- La abstención depende del umbral tau_97 = 0,82 y de la temperatura T = 1,35; recalibrar si cambia el modelo base o la distribución de casos.
- Sesgos potenciales derivados de los datos de administración pública filtrados (exclusión de `jo_tillsyn`, `COURTS` y PII), no cuantificados en la información disponible.
- No hay datos publicados de throughput, contexto máximo ni cuantizaciones validadas para este adaptador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/naiss-se/sv-decision-gemma4-31b
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Dataset de benchmark: https://huggingface.co/datasets/naiss-se/swedish-decision-bench-v1
- Encoder de embeddings: https://huggingface.co/naiss-se/sv-embed-saga-v2
- Tier-1 de la cascada: https://huggingface.co/naiss-se/sv-decision-qwen35-4b
- Auditoría de reproducibilidad v1: https://huggingface.co/naiss-se/ting-cascade-v1/blob/7e6728a18492f6bea3f781032a6ada0849fe2e31/audits/2026-12-07-v1/REPORT.md
- Paper completo (PDF en el repo): https://huggingface.co/naiss-se/sv-decision-gemma4-31b/blob/main/paper/paper.pdf
