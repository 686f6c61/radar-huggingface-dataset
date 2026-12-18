# metafloor-ai/manifest-demand-4b-v0.7

## Resumen

manifest-demand-4b-v0.7 es un adaptador LoRA de PEFT para planificación y previsión de la demanda dentro de la cadena de suministro, desarrollado por MetaFloor como parte de su familia Manifest v0.7. No es un modelo completo: se aplica sobre el modelo base Qwen/Qwen3.5-4B (4.000 millones de parámetros, arquitectura Qwen3.5 con atención lineal) y responde preguntas de escenario en un único dominio, la planificación de la demanda.

El adaptador mejora al modelo base en 8,8 puntos sobre 50 preguntas de evaluación reservadas del área (41,0 → 49,8 en una escala 0-100), con una ganancia relativa del 21% y una ventaja en el 68% de las preguntas. Es el mayor incremento de los ocho modelos de área de esta release y supera también a la release anterior de MetaFloor (Manifest v0.6 4B) en 9,2 puntos.

Su relevancia radica en que demuestra un caso de ajuste muy económico (0,6 horas de GPU, adaptador de 122 MB) para especializar un modelo de 4B en un dominio vertical concreto, con licencia Apache-2.0 y pesos safetensors compatibles con el ecosistema PEFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen3.5-4B (transformer con atención lineal) |
| Parametros totales | No disponible (adaptador LoRA de 122 MB; el modelo base tiene 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.5-4B) |
| Tipos de cuantizacion | No disponible (los pesos del adaptador se distribuyen en safetensors; la cuantización depende del modelo base) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA de rango 16 y alpha 16, con dropout 0,05, sobre las proyecciones q_proj, k_proj, v_proj y o_proj de la atención, sobre in_proj_qkv, in_proj_z y out_proj de la atención lineal, y sobre gate_proj, up_proj y down_proj del MLP. Se entrenó con transformers 5.5.0, peft 0.20.0, kernels de flash-linear-attention y precisión bf16.

El entrenamiento consistió en una única etapa de SFT desde el modelo base, con 4.359 filas de preguntas y respuestas de cadena de suministro restringidas a planificación y previsión de la demanda (más 83 de validación), 2,9 millones de tokens por época, 2 épocas, learning rate 2e-4 y 312 pasos. El coste total fue de 0,6 horas de GPU en una GPU alquilada de 24 GB o más. La pérdida de entrenamiento media fue 1,471 y la de validación final 1,425. Los datos son sintéticos y las respuestas fueron generadas por Claude a partir de escenarios producidos por código.

## Capacidades

- Respuesta a preguntas de escenario de planificación y previsión de la demanda en cadena de suministro.
- Generación de texto conversacional en inglés.
- Razonamiento de dominio acotado a un área concreta de supply chain.
- Funciona con el modo de pensamiento desactivado (thinking off) y un system prompt específico de "senior supply chain expert".
- No se han evaluado capacidades de tool calling, agentes, visión, audio ni razonamiento multi-paso tras el ajuste.

## Casos de uso

- Análisis de escenarios de previsión de demanda: el modelo responde preguntas hipotéticas siempre que todos los números relevantes se incluyan en la propia pregunta, tal como se hizo en el conjunto de evaluación.
- Asistencia a planificadores de demanda: se puede integrar en un asistente interno que responda consultas sobre niveles de stock, variaciones de demanda o impacto de cambios en supuestos, con el system prompt de dominio.
- Evaluación de supuestos de forecasting: útil para contrastar rápidamente cálculos de demanda bajo distintos escenarios numéricos antes de validarlos con herramientas de planificación.
- Prototipado de asistentes verticales de bajo coste: el adaptador de 122 MB se puede cargar sobre Qwen3.5-4B en una GPU de 24 GB, lo que permite desplegar especialistas de dominio sin reentrenar el modelo base.
- Generación de borradores de análisis explicativos: el modelo produce respuestas concisas que un analista puede revisar y ampliar, siempre tratando los números como análisis a verificar.
- Investigación sobre ajuste eficiente: sirve como referencia reproducible de SFT con LoRA en 0,6 horas de GPU para especialización vertical de modelos de 4B.

## Benchmarks y rendimiento

| Test | Modelo base | Items | Base | Este modelo | Ganancia (IC 95%) | Relativa | Mejor / igual / peor |
|---|---|---|---|---|---|---|---|
| Preguntas de su área (50 de QA-SC-400): planificación y previsión de la demanda | Qwen3.5-4B | 50 | 41,0 | 49,8 | +8,8 (+3,8 a +13,6) | +21% | 68% / 20% / 12% |

| Test | Comparado con | Items | Su puntuación | Este modelo | Diferencia (IC 95%) | Mejor / igual / peor |
|---|---|---|---|---|---|---|
| Preguntas de planificación y previsión de la demanda (50 de QA-SC-400) | Manifest v0.6 4B (manifest-orchestrator-4b) | 50 | 40,6 | 49,8 | +9,2 (+5,2 a +13,2) | 70% / 20% / 10% |
| Preguntas de planificación y previsión de la demanda (50 de QA-SC-400) | Manifest v0.6 2B specialist (manifest-specialist-demand-planning) | 50 | 42,0 | 49,8 | +7,8 (+4,4 a +11,2) | 62% / 30% / 8% |

Las puntuaciones son 0-100, con decodificación greedy, thinking off y el mismo system prompt para todos los modelos. La corrección la realizó Claude Sonnet con una rúbrica de 1-10 mostrada x10 y un control de canarios (3,6% de falsos positivos). No se han publicado resultados en benchmarks públicos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el adaptador pesa 122 MB y el modelo base Qwen3.5-4B en bf16 requiere aproximadamente 8-9 GB de VRAM.
- GPU recomendadas: el entrenamiento se realizó en una GPU alquilada de 24 GB o más; para inferencia cabe en GPUs consumer de gama alta como RTX 4090 (24 GB).
- Cabe en GPU consumer: sí, en tarjetas con 24 GB o más en bf16; con cuantización del modelo base cabría en GPUs de 8-16 GB.
- Opciones de despliegue: transformers + peft (procedimiento oficial de la model card); el resto de opciones (vLLM, llama.cpp, Ollama, TGI) no están documentadas para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en el área | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| manifest-demand-4b-v0.7 | Adaptador LoRA sobre 4B | No disponible | 49,8 (50 preguntas) | Apache-2.0 | Hugging Face |
| Manifest v0.6 4B (manifest-orchestrator-4b) | 4B | No disponible | 40,6 (mismas 50 preguntas) | No disponible | Hugging Face |
| Manifest v0.6 2B specialist (manifest-specialist-demand-planning) | 2B | No disponible | 42,0 (mismas 50 preguntas) | No disponible | Hugging Face |
| Qwen3.5-4B (base) | 4B | No disponible | 41,0 (mismas 50 preguntas) | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Las respuestas de entrenamiento y la corrección de la evaluación las realizó Claude, por lo que el juez podría favorecer el estilo de este modelo.
- Solo se ha evaluado en 50 preguntas de su propia área; para preguntas de las ocho áreas existe manifest-supply-chain-4b-v0.7.
- No se ha probado en benchmarks públicos; las pruebas son conjuntos reservados propios construidos con los mismos motores que los datos de entrenamiento.
- Las habilidades generales (chat, código, matemáticas, otros dominios) no se evaluaron tras el ajuste y pueden ser inferiores a las del modelo base.
- Los escenarios de entrenamiento son sintéticos y los números son hipotéticos: los resultados deben tratarse como análisis a verificar, no como asesoramiento financiero, legal u operativo.
- Solo inglés.
- Requiere thinking off y el system prompt específico para reproducir los resultados publicados; desviarse de esa configuración puede degradar el rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/metafloor-ai/manifest-demand-4b-v0.7
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
