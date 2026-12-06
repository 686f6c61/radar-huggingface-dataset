# naiss-se/sv-decision-gemma4-31b

## Resumen

sv-decision-gemma4-31b es un adaptador LoRA (PEFT) entrenado sobre el modelo base google/gemma-4-31B-it, desarrollado por Birger Moëll para la infraestructura nacional de supercomputación académica sueca (NAISS) sobre clústeres Berzelius con GPUs Hopper H200. El modelo resuelve una tarea muy concreta: la clasificación de decisiones administrativas dentro del ámbito de la administración pública sueca, eligiendo una opción entre varias (formato tipo test A-J) a partir de un expediente y una pregunta jurídico-administrativa. No es un modelo generativo de propósito general, sino un clasificador calibrado de un solo paso (single forward pass) pensado como escalón de alta precisión en una arquitectura en cascada.

Su relevancia radica en la combinación de calibración probabilística (temperature scaling con T=1.35 y umbral de abstención conformal tau_97=0.82) con un rendimiento medido sobre un banco propio, SwedishDecisionBench v1, donde ocupa la posición #2 global y #1 en Macro-F1 entre 20 modelos evaluados. El adaptador entrena solo 122,4M de parámetros (0,39% del total) sobre 410 capas nn.Linear, con un tamaño de repositorio de 0,5 GB, lo que lo hace ligero de distribuir aunque dependa del modelo base completo para inferencia.

La propuesta técnica es interesante porque separa la precisión bruta de la capacidad de "saber cuándo no sabe": el modelo incorpora una puerta de abstención que deriva casos dudosos a un humano o a otro nivel de la cascada. Está entrenado y evaluado exclusivamente sobre datos de administración pública sueca filtrados por cumplimiento (excluyendo categorías como jo_tillsyn, COURTS y datos personales).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only google/gemma-4-31B-it |
| Parametros totales | 31B (modelo base); adaptador LoRA de 122,4M parámetros entrenables (0,39%) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens en la configuración de inferencia del ejemplo (límite del prompt truncado); contexto nativo del base no disponible |
| Tipos de cuantizacion | no disponible (entrenamiento y ejemplo en BF16) |
| Idiomas soportados | sueco (sv) |
| Licencia | gemma |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el base en safetensors/transformers |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un transformer decoder-only de 31B parámetros (Gemma 4). El entrenamiento es un LoRA BF16 balanceado por agencia con tope de 8.000 ejemplos por agencia, sobre un total de 20.632 filas, afectando a 410 capas de texto nn.Linear con 122,4M parámetros entrenables. La función de pérdida combina entropía cruzada con una pérdida de calibración Brier, lo que empuja al modelo no solo a acertar sino a producir probabilidades bien calibradas.

Tras el entrenamiento se aplican dos mecanismos de post-procesado: temperature scaling sobre el conjunto de desarrollo con T=1.35, y un umbral de abstención conformal por split (tau_97=0.82). El resultado es una inferencia calibrada de un solo forward pass: se leen los logits de los tokens correspondientes a las letras de opción, se dividen por la temperatura, se normaliza con softmax y se compara la confianza máxima con el umbral para decidir si se abstiene. Los datos de entrenamiento y evaluación provienen de un conjunto de administración pública sueca filtrado por cumplimiento normativo.

## Capacidades

- Clasificación de decisiones administrativas suecas en formato de opción múltiple (selección de una letra entre A y J).
- Producción de distribuciones de probabilidad calibradas sobre las opciones, no solo la etiqueta ganadora.
- Abstención selectiva: marca como "abstenerse" cuando la confianza cae por debajo de tau_97=0.82, derivando el caso a un nivel superior o a revisión humana.
- Razonamiento jurídico-administrativo de dominio acotado (expedientes, preguntas y alternativas de resolución).
- Capacidad de contrafactuales tipo WhatIf (91,0% según la model card).
- No soporta (o no se documenta) tool calling, function calling, agentes multi-paso, visión, audio ni modo thinking explícito.

## Casos de uso

- Triaje de expedientes en administración pública: dado un expediente y una pregunta de resolución, el modelo devuelve la opción más probable con su confianza, permitiendo priorizar los casos claros y escalar los dudosos.
- Escalón Tier-2 en cascadas de decisión: se usa como último nivel automático antes de la abstención humana para casos difíciles de apelación (ÖKS, ÖNH, Skolinspektionen), donde aporta precisión en los casos que los niveles inferiores no resuelven con seguridad.
- Filtrado previo a revisión humana: con el umbral conformal, se automatiza el subconjunto de casos con confianza alta y se deriva el resto, reduciendo carga de revisión manual.
- Auditoría y control de calidad de resoluciones: comparar la decisión propuesta por el modelo con la decisión real para detectar discrepancias sistemáticas por agencia.
- Análisis de sensibilidad (WhatIf): modificar elementos del expediente y observar cómo cambia la distribución de probabilidad, útil para formación de funcionarios o análisis de criterios.
- Evaluación comparativa de modelos en dominio administrativo sueco: sirve como referencia Tier-2 en el banco SwedishDecisionBench v1 para medir otros modelos.
- Sistemas de ayuda a la decisión con trazabilidad probabilística: la salida incluye probabilidades por opción y una señal de abstención, lo que facilita integrarlo en flujos con requisitos de explicabilidad.

## Benchmarks y rendimiento

Datos publicados en la model card sobre SwedishDecisionBench v1 (20 modelos):

| Metrica | Resultado |
|---|---|
| SDB Score (ranking global) | 93,21 (#2 de 20; #1 en Macro-F1) |
| Held-out accuracy | 93,55% (frente a 64,85% zero-shot del base) |
| Expected Calibration Error (ECE, menor es mejor) | 0,0174 (frente a 0,2136 zero-shot) |
| Macro-F1 | 85,88% |
| Selective accuracy @ 90% cobertura | 97,29% |
| WhatIf contrafactuales | 91,0% |

Precisión held-out por agencia (n = 5.949):

| Agencia | Precision |
|---|---|
| CSN Studiemedel | 95,2% |
| Förvaltning Nästa Steg | 96,7% |
| ÖKS Överklagande | 89,6% |
| ÖNH Överklagande | 61,8% |
| Skolinspektionen Tilsyn | 88,8% |

Resultados de la cascada de 3 niveles (Tier-0 SagaEmbed + Tier-1 Qwen3.5-4B + Tier-2 Gemma-4-31B + abstención humana):

| Metrica | Resultado |
|---|---|
| Precision automatizada | 96,58% |
| Cobertura automatizada | 97,88% (36,59% Tier-0, 55,27% Tier-1, 6,02% Tier-2, 2,12% abstención humana) |
| Latencia media | 111,1 ms |

## Requisitos de hardware

- El adaptador LoRA pesa 0,5 GB, pero la inferencia requiere cargar el modelo base google/gemma-4-31B-it completo en BF16, lo que implica del orden de 60 GB de VRAM (estimación para 31B en BF16; no confirmada en la información disponible).
- GPU recomendadas: H200 (entorno de entrenamiento declarado, clúster Berzelius), A100 80GB y H100 para BF16 sin cuantizar.
- En GPU de consumo (RTX 4090 24GB) no cabe en BF16; requeriría cuantización del base, cuyo soporte no está documentado en la información disponible.
- Opciones de despliegue: transformers + peft (ejemplo oficial), potencialmente vLLM o TGI con el adaptador, aunque no se documenta compatibilidad explícita.
- Latencia: el ejemplo es un único forward pass; en la cascada, el Tier-2 representa el 6,02% del tráfico con una latencia media global de 111,1 ms. Throughput específico del modelo no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en SDB v1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sv-decision-gemma4-31b | 31B (LoRA 122,4M) | 2048 en ejemplo | SDB 93,21 (#2, #1 Macro-F1) | gemma | Hugging Face |
| google/gemma-4-31B-it (zero-shot) | 31B | no disponible | 64,85% accuracy | gemma | Hugging Face |
| Qwen3.5-4B (Tier-1 de la cascada) | 4B | no disponible | no disponible (usado como Tier-1) | no disponible | no disponible |

No se dispone de datos de benchmarks de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: solo clasifica decisiones administrativas suecas; no es un modelo generativo general ni responde preguntas abiertas.
- Idioma exclusivamente sueco; no soporta castellano ni otros idiomas.
- Rendimiento desigual por agencia: ÖNH Överklagande cae a 61,8% de precisión, muy por debajo de la media, lo que desaconseja su uso sin revisión en ese subdominio.
- Riesgo de alucinación estructural: al forzar la elección de una letra, el modelo siempre emite una opción aunque el caso no encaje; la abstención conformal mitiga pero no elimina este riesgo.
- La calibración (T=1.35, tau_97=0.82) está ajustada a un conjunto de desarrollo concreto; puede degradarse en distribuciones distintas.
- Licencia gemma: uso comercial sujeto a los términos de la licencia Gemma de Google; revisar condiciones antes de producción.
- Datos filtrados por cumplimiento (excluye jo_tillsyn, COURTS y PII), lo que puede dejar fuera casos legítimos de esos ámbitos.
- Dependencia del modelo base completo para inferencia; el adaptador por sí solo no es desplegable.
- Fecha de creación 2026-12-06 con 0 descargas y 0 likes: madurez y validación externa no confirmadas.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/naiss-se/sv-decision-gemma4-31b
- Dataset de benchmark: https://huggingface.co/datasets/naiss-se/swedish-decision-bench-v1
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- NAISS (National Academic Infrastructure for Supercomputing in Sweden): no disponible en la información proporcionada
- Paper, blog o repositorio adicional: no disponible en la información proporcionada
