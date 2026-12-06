# naiss-se/sv-decision-qwen35-4b

## Resumen

sv-decision-qwen35-4b es un adaptador LoRA sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por naiss-se (Birger Moëll) para NAISS, la infraestructura nacional de supercomputación académica de Suecia. El modelo está especializado en la toma de decisiones administrativas dentro del ámbito de la administración pública sueca, formuladas como preguntas de opción múltiple sobre casos reales de agencias como CSN, Skolinspektionen o las juntas de apelación ÖKS y ÖNH. Resuelve un problema concreto: convertir un modelo generalista de 4.000 millones de parámetros en un clasificador de decisiones calibrado, con probabilidades fiables y capacidad de abstención.

La relevancia del modelo reside en su enfoque en calibración y conformal prediction, no solo en precisión. Pasa de un 62,46% de acierto zero-shot en el modelo base a un 95,16% en held-out, y reduce el Expected Calibration Error de 0,0827 a 0,0104. Ocupa el primer puesto del SwedishDecisionBench v1 entre 20 modelos evaluados, con un SDB Score de 94,30. El adaptador es de pequeño tamaño (repo de 0,1 GB) y se distribuye bajo licencia Apache 2.0.

El modelo está pensado como Tier-1 dentro de una cascada de tres niveles (Tier-0 SagaEmbed, Tier-1 este modelo, Tier-2 Gemma-4-31B) con puerta de abstención conformal. No es un modelo generativo de propósito general, sino un componente especializado de decisión con salida restringida a una letra de opción y una confianza calibrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (r=32, alpha=64) sobre transformer decoder Qwen/Qwen3.5-4B |
| Parametros totales | 4B (modelo base); adaptador LoRA de ~0,1 GB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens en inferencia (truncación del prompt de decisión); contexto nativo del base no disponible |
| Tipos de cuantizacion | no disponible (entrenado en BF16; el adaptador se aplica sobre el base en BF16) |
| Idiomas soportados | sueco (sv) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 y alpha 64 entrenado en BF16 sobre Qwen/Qwen3.5-4B. El entrenamiento se realizó sobre 43.971 preguntas de decisión administrativa sueca, filtradas por cumplimiento, procedentes de cinco agencias públicas suecas. La función de pérdida combina entropía cruzada con una pérdida de calibración Brier, lo que empuja al modelo no solo a acertar sino a producir distribuciones de probabilidad bien calibradas sobre las opciones.

Tras el entrenamiento se aplicaron dos pasos de post-procesado estadístico: temperature scaling sobre el conjunto de desarrollo con T = 1,20, y un umbral de abstención conformal por split (tau_97 = 0,61). La inferencia es de un solo forward pass: se leen los logits de los tokens correspondientes a las letras de opción, se dividen por la temperatura, se normaliza con softmax y se compara la confianza máxima con el umbral para decidir si el modelo responde o se abstiene. Los datos excluyen explícitamente los conjuntos jo_tillsyn y COURTS, así como información personal identificable.

## Capacidades

- Clasificación de decisiones administrativas suecas en formato de opción múltiple (hasta 10 opciones, letras A-J).
- Salida de probabilidades calibradas por opción, no solo la etiqueta ganadora.
- Abstención selectiva mediante umbral conformal: el modelo indica cuándo no debe decidir solo.
- Evaluación contrafactual (WhatIf) con un 93,0% de acierto.
- Predicción selectiva: 98,60% de acierto con cobertura del 90%.
- Operación en cascada con otros modelos (Tier-0 y Tier-2) y derivación a revisión humana.
- No soporta tool calling, agentes multi-paso, visión ni audio según la información disponible.
- Capacidad multilingüe limitada al sueco.

## Casos de uso

- Triaje automatizado de expedientes en agencias públicas suecas: el modelo clasifica el caso en una de las opciones de decisión y devuelve una confianza; si esta queda por debajo del umbral tau_97 = 0,61, el expediente se deriva a revisión humana.
- Asistencia a funcionarios en la resolución de solicitudes de estudio (CSN): con un 98,0% de acierto held-out en esta agencia, puede preclasificar solicitudes y reducir la carga de revisión manual.
- Segunda opinión calibrada en procesos de apelación (ÖKS, ÖNH): el modelo aporta una probabilidad por opción que el revisor humano puede contrastar, aunque el rendimiento en ÖNH es bajo (47,1%) y requiere supervisión estrecha.
- Componente Tier-1 de una cascada de decisión: recibe los casos que el Tier-0 no resuelve con suficiente confianza y solo pasa al Tier-2 los que quedan por debajo del umbral, con una latencia media de 111,1 ms en la cascada completa.
- Auditoría y control de calidad de decisiones: el modelo puede re-evaluar decisiones ya tomadas y señalar discrepancias con alta confianza, útil para detección de inconsistencias.
- Investigación sobre calibración y conformal prediction: sirve como referencia reproducible para estudiar ECE, temperature scaling y abstención selectiva en dominios administrativos.
- Evaluación contrafactual de políticas: la capacidad WhatIf (93,0%) permite explorar cómo cambiaría la decisión ante variaciones del estado del expediente.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| SDB Score (SwedishDecisionBench v1) | 94,30 (#1 de 20 modelos) |
| Held-out accuracy | 95,16% (base zero-shot: 62,46%) |
| Expected Calibration Error (ECE) | 0,0104 (base zero-shot: 0,0827) |
| Macro-F1 | 85,66% |
| Selective accuracy @ 90% cobertura | 98,60% |
| WhatIf contrafactuales | 93,0% |
| Cascada de 3 niveles: accuracy automatizada | 96,58% |
| Cascada de 3 niveles: cobertura automatizada | 97,88% |
| Cascada de 3 niveles: latencia media | 111,1 ms |

Precisión held-out por agencia (n = 5.949):

| CSN Studiemedel | Förvaltning Nästa Steg | ÖKS Överklagande | ÖNH Överklagande | Skolinspektionen Tillsyn |
|---|---|---|---|---|
| 98,0% | 98,5% | 88,2% | 47,1% | 87,9% |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 4B en BF16 requiere aproximadamente 8-9 GB; en cuantización de 8 bits unos 5 GB y en 4 bits unos 3 GB (estimación para el base, el adaptador añade un consumo mínimo).
- GPU recomendadas: H200 (usada en el entrenamiento en Berzelius), A100, H100 para producción; RTX 4090 y GPUs consumer de 8 GB o más para el base en BF16.
- Cabe en GPU consumer: sí, el base de 4B en 4 u 8 bits entra en RTX 3060/4060 de 8 GB y superiores.
- Opciones de despliegue: transformers + PEFT (el método documentado por el autor), vLLM y TGI para servir el base con el adaptador fusionado, llama.cpp/Ollama si se convierte a GGUF.
- Latencia: 111,1 ms de media en la cascada completa de tres niveles; la latencia del Tier-1 aislado no está publicada.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sv-decision-qwen35-4b | 4B (base) + LoRA | 2.048 en inferencia | Decisión administrativa sueca calibrada | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | Modelo generalista | no disponible en la informacion | Hugging Face |
| Gemma-4-31B (Tier-2 de la cascada) | 31B | no disponible | Modelo generalista usado como Tier-2 | no disponible en la informacion | no disponible |

El modelo base zero-shot obtiene un 62,46% de acierto y un ECE de 0,0827, frente al 95,16% y 0,0104 del adaptador, lo que cuantifica la ganancia de la especialización. No se dispone de datos de otros modelos especializados en administración pública sueca para una comparación directa.

## Limitaciones y advertencias

- Rendimiento muy desigual por agencia: ÖNH Överklagande cae al 47,1% de acierto, muy por debajo de la media; no debe usarse sin supervisión en ese dominio.
- El modelo solo cubre cinco agencias suecas y el idioma sueco; fuera de ese ámbito su validez no está demostrada.
- Riesgo de alucinación estructural bajo en formato de opción múltiple, pero la confianza calibrada no garantiza corrección jurídica; el umbral de abstención debe respetarse en producción.
- No es un modelo generativo: no redacta resoluciones ni explica su razonamiento, solo selecciona una opción con probabilidad.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B tiene su propia licencia que debe verificarse por separado.
- El adaptador depende del base exacto Qwen/Qwen3.5-4B; no es portable a otras versiones sin reentrenamiento.
- La truncación del prompt a 2.048 tokens puede perder información en expedientes largos.
- Los datos excluyen PII y ciertos conjuntos por cumplimiento, lo que puede introducir sesgos de cobertura en los casos filtrados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/naiss-se/sv-decision-qwen35-4b
- Dataset de benchmark: https://huggingface.co/datasets/naiss-se/swedish-decision-bench-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- NAISS: https://www.naiss.se
