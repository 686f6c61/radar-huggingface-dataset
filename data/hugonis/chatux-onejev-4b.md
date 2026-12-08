# hugonis/chatux-onejev-4b

## Resumen

ChatUX OneJev 4B (v2) es un modelo multimodal de decisión "System-One" especializado en evaluar la calidad visual de interfaces de chat con IA. Lo desarrolla el autor independiente hugonis y se construye fusionando un adaptador LoRA sobre el modelo base OmniJev/OneJev1.6-4B (4.539 millones de parámetros, arquitectura etiquetada como qwen3_5). El modelo no genera texto libre: recibe una captura de pantalla junto con un conjunto de preguntas estructuradas y emite decisiones calibradas (puntuaciones ordinales, elecciones múltiples y respuestas sí/no) sobre si una UI es apta para producción.

La relevancia de esta versión v2 radica en la corrección de dos defectos de la v1: un desequilibrio de clases (69% FAIL) y una curva objetivo ordinal comprimida que infravaloraba interfaces limpias. La v2 usa un split equilibrado 50/50 y objetivos gaussianos suaves, mejorando la separación entre pantallas limpias y defectuosas de +0.2277 a +0.6957 y reduciendo el MAE de design_quality un 30,8%. Está pensado como puerta de calidad automatizada en pipelines de diseño y QA de producto.

El modelo se distribuye en bfloat16, con licencia Apache 2.0, y se sirve mediante la herramienta Flide, que expone un endpoint /v1/systemone para peticiones multi-pregunta sobre una sola imagen. Su tamaño de 4B lo hace desplegable en GPUs de consumo, incluyendo configuraciones tensor-parallel sobre dos GPUs de 8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base qwen3_5), con torre de visión congelada y lm_head congelado |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (budget de 4096 mencionado en el ejemplo de despliegue) |
| Tipos de cuantizacion | bfloat16 nativo; INT8 usado en benchmarks; float32 para la fusión del adaptador |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de OmniJev/OneJev1.6-4B, un transformer multimodal con torre de visión, sobre el que se aplica un adaptador PEFT LoRA (r=32, alpha=64, dropout=0.05) en 248 proyecciones lineales del bloque de lenguaje. Durante el entrenamiento se congelan la torre de visión y el lm_head. El adaptador se entrena en bfloat16, se fusiona en float32 y se exporta de nuevo en bfloat16. La función de pérdida es la readout loss oficial de OneJev (Cross-Entropy + 1.0 * Brier) calculada en el token final sobre los slots de respuesta de qev-labels-v2.

Los datos de entrenamiento consisten en 1.344 filas de decisión balanceadas 50/50 PASS/FAIL, extraídas de 192 pantallas equilibradas sobre 177 capturas reales de escritorio y móvil. Se combinan hilos de chat multi-turno limpios (con markdown, bloques de código y paneles de razonamiento) con inyecciones de defectos CSS sobre el DOM en vivo. Como aumentación se aplica permutación aleatoria del orden de opciones por fila y época, junto con formatos de estado JSON mixtos, para eliminar el sesgo de posición. El entrenamiento se ejecuta 3 épocas en A100 con lr=8e-5, decaimiento coseno y batch de 16; la época 3 es la que ofrece el mejor Brier en INT8 en vivo (0.1898).

La innovación principal es el uso de objetivos gaussianos suaves (sigma=0.38, mapeo (score - 1.8) / 1.9 a [0, 4]) en lugar de etiquetas ordinales duras, lo que calibra las puntuaciones de interfaces limpias en el rango 3.6–3.9 / 4.0 y mantiene los defectos graves por debajo de 1.5 / 4.0.

## Capacidades

- Evaluación visual de calidad de UI: recibe una captura y emite decisiones estructuradas sobre ship_ready, design_quality (escala 0–4), primary_defect (5 clases), legible_contrast, clean_layout, touch_ergonomics y readable_typography.
- Salidas calibradas: probabilidades y puntuaciones con Brier score y ECE medidos, aptas para umbrales de decisión automática.
- Respuestas multi-pregunta en una sola pasada: hasta 7 preguntas por captura con latencia mediana de 260 ms en INT8.
- Comprensión de UI de chat con IA: hilos multi-turno, markdown, bloques de código y paneles de razonamiento.
- Detección de defectos visuales concretos: bajo contraste, colisiones de botones, tipografía aplastada, layouts sucios y ergonomía táctil deficiente.
- Soporte de viewport de escritorio y móvil.
- No soporta tool calling ni razonamiento agéntico multi-paso; es un modelo de decisión de un solo paso (System-One).
- Capacidades multilingües: no disponibles.

## Casos de uso

- Puerta de calidad en CI/CD de frontend: integrar el endpoint /v1/systemone en un pipeline que capture la UI tras cada build y bloquee el despliegue si ship_ready cae por debajo de un umbral (por ejemplo, 0.5), aprovechando la separación limpia/defectuosa de +0.6957.
- QA visual automatizado de productos de chat con IA: auditar regresiones de diseño en hilos multi-turno con markdown y bloques de código, un escenario que el modelo cubre explícitamente en su conjunto de entrenamiento.
- Auditoría de accesibilidad de contraste: usar la pregunta legible_contrast, que en el holdout alcanza 100% de precisión y Brier 0.0000, para detectar textos lavados o enlaces poco legibles.
- Triage de defectos en revisiones de diseño: la pregunta primary_defect (5 clases) permite clasificar automáticamente el defecto dominante y enrutar el ticket al equipo correspondiente.
- Monitorización de calidad en producción: desplegar el modelo en un servicio ligero (Flide, 12 GB de VRAM en una GPU o tensor-parallel sobre 2x 8 GB) que evalúe capturas periódicas de la app real y alerte de degradaciones.
- Evaluación comparativa de variantes de diseño: puntuar design_quality (0–4) de distintas propuestas de UI para priorizar iteraciones con una métrica calibrada y reproducible.
- Filtrado de datasets de diseño: usar las puntuaciones ordinales para etiquetar grandes volúmenes de capturas y construir conjuntos de referencia de UI limpias frente a defectuosas.

## Benchmarks y rendimiento

Medidos en vivo con Flide sobre una GPU de 8 GB, cuantización INT8, latencia mediana de 260 ms por captura de 7 preguntas. Holdout: 18 pantallas de producción no vistas y 126 filas de decisión de T3 Chat y la réplica de Claude de assistant-ui.

| Metrica | Zero-shot OneJev1.6-4B | v1 | v2 | v2 vs v1 |
|---|---:|---:|---:|---:|
| Overall accuracy | 68.25% | 87.30% | 86.51% | -0.79 pts |
| Overall Brier | 0.4177 | 0.2071 | 0.1898 | -8.4% |
| Overall ECE | 0.1139 | 0.1188 | 0.0870 | -26.8% |
| design_quality MAE (0–4) | no disponible | 0.8463 | 0.5858 | -30.8% |
| ship_ready clean mean | no disponible | 0.4085 | 0.9889 | +0.5804 |
| ship_ready clean-vs-fail gap | no disponible | +0.2277 | +0.6957 | 3.1x |
| ship_ready (noul) | 50.0% acc / 0.6226 Brier | 72.2% acc / 0.3143 Brier | 77.8% acc / 0.3383 Brier | +5.6 pts acc |
| legible_contrast (noul) | 100.0% acc / 0.1278 Brier | 100.0% acc / 0.0005 Brier | 100.0% acc / 0.0000 Brier | -100% Brier |
| clean_layout (noul) | 83.3% acc / 0.3084 Brier | 88.9% acc / 0.1777 Brier | 88.9% acc / 0.1432 Brier | -19.4% Brier |
| touch_ergonomics (noul) | 83.3% acc / 0.3787 Brier | 88.9% acc / 0.2358 Brier | 88.9% acc / 0.2113 Brier | -10.4% Brier |
| readable_typography (noul) | 88.9% acc / 0.2318 Brier | 100.0% acc / 0.0290 Brier | 100.0% acc / 0.0024 Brier | -91.7% Brier |
| primary_defect (choice 5 vías) | 61.1% acc / 0.5806 Brier | 88.9% acc / 0.3248 Brier | 77.8% acc / 0.3575 Brier | -11.1 pts |
| design_quality (score 0–4) | 11.1% acc / 0.6740 Brier | 72.2% acc / 0.3674 Brier | 72.2% acc / 0.2761 Brier | -24.9% Brier |

Pantallas limpias no vistas de T3 Chat y assistant-ui puntúan 3.78–3.91 / 4.0 con ship_ready entre 0.96 y 1.00; los fallos de bajo contraste, colisión de botones y tipografía aplastada caen a 0.77–2.14 / 4.0 con ship_ready cerca de 0.00–0.01.

## Requisitos de hardware

- VRAM estimada: 12 GB mínimo en una sola GPU para servir el checkpoint en bfloat16 (según el quickstart de Flide); con cuantización INT8 los benchmarks se ejecutan en una GPU de 8 GB.
- GPU recomendadas: A100 para entrenamiento (usada en el fine-tuning); para inferencia sirven RTX 3070 Ti, RTX 4080/4090, A10, L4 y similares con al menos 8–12 GB.
- Cabe en GPU de consumo: sí, con una GPU de 12 GB o mediante tensor-parallel sobre dos GPUs de 8 GB (por ejemplo, 2x RTX 3070 Ti).
- Opciones de despliegue: Flide (pip install flide; flide serve con soporte de tensor-parallel, budget de 4096 y desactivación de CUDA graphs en multi-GPU). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 260 ms de mediana por captura de 7 preguntas en INT8 sobre una GPU de 8 GB; no se publican cifras de throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chatux-onejev-4b v2 | 4.539M | no disponible | Evaluación visual de UI de chat | Apache 2.0 | Hugging Face |
| OmniJev/OneJev1.6-4B (base) | 4B (aprox.) | no disponible | Modelo multimodal System-One general | no disponible en la información | Hugging Face |
| chatux-onejev-4b v1 | 4.539M | no disponible | Evaluación visual de UI de chat | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables de evaluación visual de UI en la información proporcionada. Frente a su base zero-shot, la v2 mejora la accuracy global de 68,25% a 86,51% y reduce el Brier de 0.4177 a 0.1898; frente a la v1, mejora calibración (ECE -26,8%) y separación limpia/defectuosa (3,1x), a costa de una ligera caída de accuracy (-0,79 pts) y de primary_defect (-11,1 pts).

## Limitaciones y advertencias

- Dominio muy restringido: solo evalúa UI de chat con IA; no es un modelo de propósito general ni genera texto libre.
- Regresión en primary_defect respecto a v1 (77,8% frente a 88,9% de accuracy), por lo que la clasificación del defecto dominante es menos fiable que en la versión anterior.
- El holdout es pequeño (18 pantallas, 126 filas), lo que limita la significación estadística de las métricas.
- Riesgo de sesgo hacia el estilo visual de las capturas de entrenamiento (T3 Chat, assistant-ui, capturas de escritorio y móvil concretas); puede no generalizar a otras estéticas o sistemas de diseño.
- Posible alucinación en las puntuaciones ordinales cuando la captura se aleja de la distribución de entrenamiento; se recomienda validar umbrales con datos propios.
- Idiomas soportados no documentados; las instrucciones de las preguntas están en inglés.
- Requiere la herramienta Flide para el endpoint /v1/systemone; no hay integración documentada con stacks de inferencia estándar.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base OmniJev/OneJev1.6-4B debe verificarse por separado.
- El modelo está congelado en visión y lm_head, lo que limita su adaptación a nuevas taxonomías de defectos sin reentrenamiento del adaptador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hugonis/chatux-onejev-4b
- Adaptador LoRA v2: https://huggingface.co/hugonis/chatux-onejev-4b-lora
- Modelo base: https://huggingface.co/OmniJev/OneJev1.6-4B
- Paquete Flide en PyPI: https://pypi.org/project/flide/
