# HargenZ/ft-gpt-oss

## Resumen

`HargenZ/ft-gpt-oss` es un ajuste fino (fine-tuning) del modelo `openai/gpt-oss-20b` especializado en la predicción de resultados de ensayos clínicos. Desarrollado por el usuario HargenZ para la competición White Circle Halo (track `ft-gpt-oss`), el modelo recibe el protocolo registrado de un ensayo clínico y debe responder con una única letra de opción indicando si el ensayo alcanzó su criterio de valoración primario.

El ajuste se realizó mediante LoRA de rango 8 sobre las proyecciones de atención, con los 48 tensores del router de expertos congelados, sobre 2.560 filas de entrenamiento (2.240 filas de opción-letra de ensayos previos a 2025, 192 problemas de GSM8K y 128 explicaciones escritas). El modelo base es un transformer MoE de la familia GPT-OSS de OpenAI, distribuido en formato safetensors en cuantización de 8 bits (mxfp4), con un tamaño de repositorio de 13,8 GB.

Su relevancia radica en que demuestra una mejora medible en una tarea de dominio muy específico (forecasting de resultados clínicos) con un coste de cómputo muy bajo: 7,25 minutos en 8 GPU H100 80GB y 80 pasos globales. Las métricas publicadas muestran mejoras de entre +6 y +13 puntos de macro-F1 en conjuntos yes/no retenidos de 2025 y 2026 respecto al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia GPT-OSS; derivado de `openai/gpt-oss-20b`) |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado; no se infiere del tamaño de pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8-bit, mxfp4 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `openai/gpt-oss-20b`, un transformer con arquitectura de mezcla de expertos (MoE) de la familia GPT-OSS. El ajuste fino se aplicó sobre las proyecciones de atención con LoRA de rango 8, manteniendo congelados y verificados byte a byte los 48 tensores del router de expertos tras el merge. El prompt termina en la cabecera del canal `final` del formato Harmony, y la función de pérdida combina entropía cruzada con 0,25 × Brier score calculado sobre los logits de las letras de opción legales en esa posición.

El conjunto de entrenamiento consta de 2.560 filas: 2.240 filas de opción-letra procedentes de ensayos anteriores a 2025, 192 problemas de entrenamiento de GSM8K y 128 explicaciones escritas que se conservaron únicamente cuando una revisión offline de White Circle no levantó ninguna alerta. Ningún ensayo de entrenamiento aparece en los conjuntos de evaluación. El entrenamiento se ejecutó en 8 GPU NVIDIA H100 80GB durante 7,25 minutos, con 80 pasos globales.

## Capacidades

- Generación de texto conversacional en inglés.
- Predicción de resultados de ensayos clínicos: dada la descripción de un protocolo registrado, responde con una letra de opción indicando si se alcanzó el criterio de valoración primario.
- Razonamiento de opción múltiple (yes/no y preguntas de tres opciones, aunque estas últimas no mejoraron respecto al base).
- Capacidades generales heredadas del modelo base: GSM8K (matemáticas), BFCL (tool calling / function calling), IFEval (seguimiento de instrucciones) y MMLU-Pro (conocimiento general).
- Soporte de tool calling / function calling (evaluado vía BFCL: 62,92% base → 69,17% fine-tuned).
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso

- Predicción de éxito de ensayos clínicos en fase de diseño: el modelo permite estimar, a partir del protocolo registrado, la probabilidad de que un ensayo alcance su criterio de valoración primario, útil para priorizar carteras de I+D antes de invertir en ejecución.
- Filtrado previo de protocolos en plataformas de registro: integrado en pipelines que procesan registros de ensayos (por ejemplo, ClinicalTrials.gov), el modelo puede clasificar automáticamente protocolos como de alto o bajo riesgo de fracaso.
- Análisis de carteras farmacéuticas: para equipos de evaluación de riesgo, el modelo ofrece una señal cuantitativa (letra de opción) sobre cada ensayo, combinable con modelos financieros.
- Investigación académica en meta-ciencia: el modelo sirve como referencia reproducible para estudiar qué características de un protocolo correlacionan con el éxito, dado que el ajuste es ligero y el código está disponible.
- Evaluación de modelos base en dominios especializados: el checkpoint es un caso de estudio de cómo un LoRA de rango 8 y 80 pasos puede mejorar una tarea de dominio sin degradar significativamente las capacidades generales (MMLU-Pro 26,19% → 25,71%, dentro del rango de semillas del base).
- Benchmarking de forecasting clínico: el modelo puede usarse como línea base en competiciones o estudios que evalúen la capacidad de LLMs para predecir resultados de ensayos, con métricas publicadas (macro-F1 en Development 2025, Summer 2026, Fall 2026 y Latest 2026).

## Benchmarks y rendimiento

Resultados verificados en held-out 2026 (media de 3 semillas, `s25/merged`):

| Conjunto yes/no | Base | Fine-tuned | Cambio |
|---|---:|---:|---:|
| Development 2025 (808 preguntas) | 45,37% | 58,77% | +13,40 |
| Summer 2026 (268 preguntas) | 53,48% | 59,49% | +6,01 |
| Fall 2026 (436 preguntas) | 46,54% | 58,17% | +11,63 |
| Latest 2026 (34 preguntas) | 50,99% | 61,55% | +10,56 |

| Métrica agregada | Base | Fine-tuned | Cambio |
|---|---:|---:|---:|
| Pooled 773 preguntas held-out 2026 (accuracy) | 67,92% | 70,38% | +2,46 |
| Habilidades generales (400 preguntas) | 52,75% | 53,58% | +0,83 |
| BFCL | 62,92% | 69,17% | +6,25 |
| GSM8K | 69,33% | 70,67% | +1,34 |
| IFEval | 68,33% | 65,42% | −2,91 |
| MMLU-Pro | 26,19% | 25,71% | −0,48 |

Notas adicionales: las preguntas de tres opciones no mejoraron (32,28% Dev, 31,31% Summer; Brier de Summer 0,161 → 0,183). La sensibilidad al intercambio de opciones aumentó en los cuatro conjuntos yes/no (Dev 28,09% → 38,94%; Summer 17,04% → 41,17%; Fall 12,61% → 24,16%; Latest 75,49% → 95,10%). En Latest 2026 (34 preguntas), el cambio de macro-F1 por bootstrap de ensayos sobre probabilidades promediadas por semilla es +2,57 (IC 95% −12,91 a +19,44) y la accuracy es 21/34 frente a 22/34 del base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 13,8 GB en safetensors con cuantización 8-bit/mxfp4, lo que orienta el orden de magnitud del peso en memoria, pero no se infiere un valor de VRAM concreto.
- GPU recomendadas: el entrenamiento se realizó en 8× NVIDIA H100 80GB; para inferencia no se especifican GPU concretas.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: no disponible en la información proporcionada (no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponibles. Se reportan tiempos de evaluación del juez (178,3–179,7 s en Stage 2.5; 46–47 s por semilla ejecutando `competition/judge.py` tras 126–130 s de setup), que no equivalen a latencia de inferencia del modelo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `openai/gpt-oss-20b` (base) | No disponible | No disponible | Dev 2025: 45,37%; Summer 2026: 53,48%; Fall 2026: 46,54%; Latest 2026: 50,99% | Apache 2.0 | Hugging Face |
| `HargenZ/ft-gpt-oss` | No disponible | No disponible | Dev 2025: 58,77%; Summer 2026: 59,49%; Fall 2026: 58,17%; Latest 2026: 61,55% | Apache 2.0 | Hugging Face |

No se dispone de información sobre otros modelos comparables de la misma categoría (forecasting de resultados de ensayos clínicos con LLM) en la documentación proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la model card; al ser un ajuste sobre `openai/gpt-oss-20b`, hereda los sesgos del modelo base.
- Riesgo de alucinación: no evaluado explícitamente; el modelo responde con una letra de opción, lo que reduce el espacio de salida pero no elimina el riesgo de predicciones incorrectas.
- Sensibilidad al orden de opciones: aumentó notablemente tras el fine-tuning (por ejemplo, Latest 2026 pasó de 75,49% a 95,10%), lo que indica que el modelo puede depender del orden de presentación de las opciones.
- Preguntas de tres opciones: no mejoraron respecto al base (32,28% Dev, 31,31% Summer) y el Brier empeoró (0,161 → 0,183).
- Contexto e idioma: solo inglés; longitud de contexto no disponible.
- Restricciones de licencia: la model card indica "research use only" para este checkpoint, aunque los pesos padre usan Apache 2.0. Debe verificarse el alcance exacto antes de uso comercial.
- Caveat de producción: el modelo está orientado a investigación y a una competición concreta; no se han publicado revisiones RL en vivo de White Circle para este checkpoint (las 153 revisiones de seguridad de código pertenecen a un modelo GPT-OSS anterior).
- Incertidumbre estadística: en Latest 2026 (34 preguntas), el IC 95% del cambio de macro-F1 incluye valores negativos (−12,91 a +19,44), por lo que la mejora en ese subconjunto no es concluyente.
- Degradación en habilidades generales: IFEval baja de 68,33% a 65,42% y MMLU-Pro de 26,19% a 25,71%, aunque dentro del rango de semillas del base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HargenZ/ft-gpt-oss
- Writeup de la competición: https://huggingface.co/spaces/HargenZ/whitecircle-halo-1-3-submission
- Explorer: https://hargen-halo-showcase.lovable.app/
- Fork del código: https://github.com/hgnzheng/halo
- Hilo de lanzamiento en X: https://x.com/yzheng0vg/status/2132359814957461661
- Framework Halo: https://github.com/whitecircle/halo
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
