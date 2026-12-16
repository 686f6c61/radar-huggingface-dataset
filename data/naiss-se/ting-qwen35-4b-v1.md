# naiss-se/ting-qwen35-4b-v1

## Resumen

`ting-qwen35-4b-v1` (denominado `sv-decision-qwen35-4b` en su model card) es un adaptador LoRA de PEFT entrenado sobre el modelo base `Qwen/Qwen3.5-4B` por Birger Moëll para NAISS (National Academic Infrastructure for Supercomputing in Sweden). Su propósito no es la generación de texto abierta, sino actuar como un clasificador de decisiones administrativas suecas con probabilidades calibradas: dado un caso y una pregunta de opción múltiple, devuelve una letra de respuesta con una distribución de confianza fiable. El adaptador ocupa aproximadamente 82 MB sobre el modelo base de 4.000 millones de parámetros.

El modelo resuelve un problema concreto de la administración pública sueca: la necesidad de sistemas de apoyo a la decisión que sean calibrados (es decir, que la confianza declarada corresponda a la precisión real) y que puedan abstenerse de forma controlada cuando el caso es ambiguo, derivándolo a un humano. Se entrenó con una pérdida conjunta de entropía cruzada y Brier, seguida de escalado de temperatura y un umbral de abstención conformal. Según la model card, alcanza el primer puesto en el benchmark SwedishDecisionBench v1 con una puntuación SDB de 94,30 y una precisión held-out del 95,16 %, partiendo de un 62,46 % en zero-shot sobre el modelo base.

Su relevancia actual radica en que forma parte de una pila soberana de IA sueca compuesta por un encoder de embeddings (`sv-embed-saga-v2`), el benchmark abierto (`swedish-decision-bench-v1`) y modelos post-entrenados, con despliegue en cascada de tres niveles y abstención conformal. Todo el entrenamiento y la evaluación se realizaron sobre datos de administración pública sueca filtrados por cumplimiento normativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5-4B) con adaptador LoRA (`r=32`, `alpha=64`) |
| Parametros totales | 4.000 millones (modelo base) + adaptador LoRA de ~82 MB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el ejemplo de inferencia trunca a 2048 tokens) |
| Tipos de cuantizacion | No disponible (entrenado en BF16; el adaptador es compatible con cuantizaciones del modelo base) |
| Idiomas soportados | Sueco (`sv`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 y alpha 64 entrenado en BF16 sobre `Qwen/Qwen3.5-4B`, un transformer decoder-only de 4.000 millones de parámetros. El entrenamiento se realizó en el clúster Berzelius (GPU H200) de NAISS, con 43.971 preguntas de decisión administrativa sueca filtradas por cumplimiento, procedentes de cinco agencias públicas suecas: CSN (Studiemedel), Förvaltning Nästa Steg, ÖKS (Överklagande), ÖNH (Överklagande) y Skolinspektionen (Tillsyn). Se excluyeron explícitamente los conjuntos `jo_tillsyn`, `COURTS` y datos personales (PII).

La innovación técnica principal es la calibración. En lugar de una pérdida de entropía cruzada estándar, se entrenó con una pérdida conjunta de entropía cruzada y Brier, seguida de escalado de temperatura en el conjunto de desarrollo (`T = 1.20`) y un umbral de abstención conformal por split-conformal (`tau_97 = 0.61`). El resultado es un modelo que produce probabilidades calibradas (ECE de 0,0104 frente a 0,0827 en zero-shot) en un único forward pass, sin necesidad de muestreo ni generación autoregresiva completa. La inferencia se realiza evaluando los logits de los tokens correspondientes a las letras A-J.

## Capacidades

- Clasificación de decisiones administrativas suecas en formato de opción múltiple (hasta 10 opciones, letras A-J).
- Probabilidades calibradas por clase en un único forward pass, con ECE de 0,0104.
- Abstención conformal controlada: el umbral `tau_97 = 0.61` permite derivar casos ambiguos a revisión humana.
- Razonamiento contrafactual (`WhatIf`): 93,0 % de precisión según la model card.
- Evaluación selectiva: 98,60 % de precisión selectiva con una cobertura del 90 %.
- Integración en cascada de tres niveles (Tier-0 embeddings, Tier-1 este modelo, Tier-2 Gemma-4-31B) con abstención humana final.
- Fusión aumentada con precedentes mediante kNN sobre embeddings de 512 dimensiones (`sv-embed-saga-v2`), que aporta casos de praxis citables.
- Soporte de tool calling o function calling: no disponible (el modelo está diseñado como clasificador, no como agente generativo).
- Capacidades multilingües: solo sueco.

## Casos de uso

- Apoyo a la decisión y triaje en el sector público: el modelo clasifica solicitudes administrativas (becas de estudio, apelaciones, inspecciones escolares) con probabilidades calibradas y puede desplegarse on-premise sin exposición a API externas, cumpliendo requisitos de soberanía de datos.
- Abstención conformal obligatoria en flujos de producción: con el umbral `tau_97 = 0.61`, los casos con confianza insuficiente se derivan automáticamente a un gestor humano, lo que permite alcanzar un 96,58 % de precisión automatizada con un 97,88 % de cobertura en la cascada completa.
- Juez de recompensa calibrado (`CascadeRLJudge`) para post-entrenamiento de LLMs suecos: el modelo actúa como evaluador de recompensas en RLVR con una puerta de calibración de arranque estricta (`ECE <= 0.05`), gracias a su fiabilidad probabilística.
- Enrutamiento determinista de flujos agénticos: sustituye el enrutamiento frágil basado en JSON por probabilidades calibradas obtenidas en un único forward pass, lo que reduce latencia y errores de parseo en pipelines de agentes.
- Despliegue en portátil o edge: al ser un adaptador LoRA de 82 MB más un índice de precedentes de 43 MB, puede ejecutarse sobre el modelo base en un portátil (la model card menciona un MacBook Pro M5) para prototipado o entornos con recursos limitados.
- Fusión aumentada con precedentes para explicabilidad: combinado con `sv-embed-saga-v2`, el modelo recupera casos de praxis sueca citables que respaldan la decisión, lo que facilita la revisión humana y el cumplimiento de requisitos de motivación administrativa.
- Evaluación de políticas y análisis contrafactual: la capacidad `WhatIf` (93,0 %) permite simular cómo cambiaría la decisión ante modificaciones en el estado del caso, útil para formación de gestores y auditoría de criterios.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| SwedishDecisionBench v1 (SDB Score) | 94,30 (#1 de 20 modelos) |
| Precision held-out | 95,16 % (zero-shot base: 62,46 %) |
| Expected Calibration Error (ECE) | 0,0104 (zero-shot: 0,0827) |
| Macro-F1 | 85,66 % |
| Precision selectiva @ 90 % cobertura | 98,60 % |
| Contrafactuales WhatIf | 93,0 % |
| Cascada completa: precision automatizada | 96,58 % |
| Cascada completa: cobertura automatizada | 97,88 % |
| Cascada completa: latencia media | 111,1 ms |
| Fusion con precedentes (sv-embed-saga-v2) | SDB 94,69, Macro-F1 86,11 %, ECE 0,0070, +9,8 pp en ÖNH |

Precisión held-out por agencia (n = 5.949):

| Agencia | Precision |
|---|---|
| CSN Studiemedel | 98,0 % |
| Förvaltning Nästa Steg | 98,5 % |
| ÖKS Överklagande | 88,2 % |
| ÖNH Överklagande | 47,1 % |
| Skolinspektionen Tillsyn | 87,9 % |

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA ocupa ~82 MB; el modelo base Qwen3.5-4B en BF16 requiere aproximadamente 8-9 GB de VRAM. En cuantización de 8 bits, en torno a 4-5 GB; en 4 bits, en torno a 2,5-3 GB (estimaciones orientativas, no publicadas en la model card).
- GPU recomendadas: H200 (usada en entrenamiento), A100, H100 para producción; RTX 4090 o similares para inferencia en BF16.
- Cabe en GPU consumer: sí, en GPUs con 8 GB o más en BF16 y en GPUs de 4-6 GB con cuantización de 4 u 8 bits. La model card menciona ejecución en un MacBook Pro M5.
- Opciones de despliegue: transformers + PEFT (ejemplo oficial en la model card), vLLM (con soporte de adaptadores LoRA), llama.cpp/Ollama (si se fusiona el adaptador con el modelo base y se convierte a GGUF), TGI.
- Latencia y throughput: ~80 ms por decisión en Tier-1 según la model card; latencia media de la cascada completa de 111,1 ms. El throughput no está publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sv-decision-qwen35-4b` (este) | 4B + LoRA | No disponible | SDB 94,30, ECE 0,0104, 95,16 % acc | Apache 2.0 | Hugging Face |
| `sv-decision-gemma4-31b` | 31B | No disponible | #1 standalone Macro-F1 85,88 % | No disponible | Hugging Face (naiss-se) |
| Tier-0 `SagaEmbed` (embedding) | No disponible | No disponible | 36,6 % del tráfico, <10 ms | No disponible | Hugging Face (naiss-se) |
| `Qwen/Qwen3.5-4B` (base zero-shot) | 4B | No disponible | 62,46 % acc, ECE 0,0827 | Apache 2.0 | Hugging Face |

La comparativa se limita al ecosistema NAISS y al modelo base, ya que no hay modelos públicos equivalentes de clasificación administrativa sueca calibrada. El Tier-2 (`sv-decision-gemma4-31b`) sacrifica latencia (~650 ms) por precisión en los casos más difíciles; este Tier-1 ofrece el equilibrio velocidad/precisión de la cascada.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo está entrenado exclusivamente con datos de cinco agencias públicas suecas; su comportamiento fuera de ese dominio administrativo no está validado.
- Riesgo de alucinación: bajo en el formato de opción múltiple restringido, pero el modelo no debe usarse para generación libre de texto ni para fundamentar hechos fuera de las opciones proporcionadas.
- Limitaciones de idioma: solo sueco (`sv`); no se ha evaluado en otros idiomas.
- Limitaciones de contexto: el ejemplo de inferencia trunca a 2048 tokens y el estado del caso a 5000 caracteres; no se especifica la ventana máxima real del modelo base.
- Rendimiento desigual por agencia: ÖNH Överklagande cae al 47,1 %, muy por debajo del resto (88-98,5 %), lo que exige cautela en ese dominio concreto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B tiene su propia licencia que debe verificarse; los datos de entrenamiento excluyen PII y conjuntos sensibles, pero el cumplimiento normativo en producción es responsabilidad del despliegue.
- Caveat de producción: el umbral de abstención `tau_97 = 0.61` y la temperatura `T = 1.20` están calibrados para el conjunto de desarrollo; cambios en la distribución de casos pueden degradar la calibración y requieren recalibración.
- No es un modelo de propósito general: no soporta tool calling, agentes generativos ni visión; su uso previsto es la clasificación calibrada.

## Enlaces

- Hugging Face: https://huggingface.co/naiss-se/ting-qwen35-4b-v1
- Model card del modelo (referenciada): https://huggingface.co/naiss-se/sv-decision-qwen35-4b
- Dataset de benchmark: https://huggingface.co/datasets/naiss-se/swedish-decision-bench-v1
- Encoder de embeddings: https://huggingface.co/naiss-se/sv-embed-saga-v2
- Modelo Tier-2: https://huggingface.co/naiss-se/sv-decision-gemma4-31b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Paper (PDF, referenciado en la model card): `paper/paper.pdf` en el repositorio del modelo
