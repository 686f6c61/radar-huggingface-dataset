# bha6kar/Phi-4-mini-finance-decision

## Resumen
Phi-4-mini-finance-decision es un adaptador LoRA publicado por el usuario bha6kar sobre el modelo base microsoft/Phi-4-mini-instruct (3.800 millones de parámetros). Convierte al modelo en un clasificador de decisiones financieras tipificadas: lee un registro financiero y responde a una pregunta concreta devolviendo una probabilidad calibrada sobre un conjunto fijo de opciones.

Cubre cuatro flujos de trabajo: transacciones con tarjeta, facturas de proveedores, notas de gastos y actualizaciones de resultados. La contribución principal es la calibración: el adaptador reduce el error de calibración esperado (ECE) de 0,157 a 0,028 y eleva la exactitud por pregunta del 55,0 % al 81,6 % respecto al modelo base.

Es relevante ahora porque demuestra un patrón de modelos pequeños entrenados con etiquetas blandas para toma de decisiones auditables, donde interesa más la distribución de probabilidad que la respuesta puntual. El adaptador se entrenó con MLX en Apple Silicon y se distribuye con licencia MIT, orientado a demostración e investigación más que a producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Phi-4-mini-instruct) con adaptador LoRA |
| Parámetros totales | 3.800 millones en el modelo base; parámetros del adaptador LoRA: no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | MLX (adaptador LoRA sobre el modelo base) |

## Arquitectura y entrenamiento
El adaptador se aplica sobre Phi-4-mini-instruct, un transformer decoder-only de 3.800 millones de parámetros. La configuración LoRA usa rango 16, escala 20 y se aplica en 16 capas. El entrenamiento se hizo con MLX en Apple Silicon, con tasa de aprendizaje 5e-5, 2 épocas y tamaño de lote 16, conservando la mejor época según pérdida de validación (0,547 tras la época 1 y 0,472 tras la época 2).

La innovación está en los objetivos y los datos. Los datos son sintéticos: un modelo maestro (gpt-6-luna) generó 2.000 registros variados repartidos entre los cuatro flujos, y cada registro recibió tres pasadas de anotación independientes que se agruparon en etiquetas blandas con suavizado de 0,02, de modo que el objetivo conserva el desacuerdo entre anotadores. La función de pérdida es entropía cruzada de etiquetas blandas sobre la distribución del siguiente token restringida a las letras de las opciones. El conjunto de entrenamiento tiene 1.600 registros (10 % reservado a validación) y 400 para prueba.

## Capacidades
- Clasificación de decisiones financieras en cuatro flujos: `card_transactions`, `supplier_invoices`, `expense_claims` y `earnings_updates`.
- Respuesta a preguntas tipificadas con opciones fijas: por ejemplo, categoría, riesgo de fraude, necesidad de revisión y acción en transacciones con tarjeta; duplicado sospechoso, riesgo por cambio de cuenta bancaria, ruta y urgencia en facturas; sentimiento, guía, partidas no recurrentes materiales y riesgo de crédito en resultados.
- Salida como una letra de opción; la distribución de probabilidad se obtiene leyendo los logits del siguiente token sobre las letras de las opciones.
- Probabilidades calibradas (ECE de 0,028), adecuadas para umbrales y enrutado de decisiones.
- Generación de texto heredada del modelo base Phi-4-mini-instruct: razonamiento, código y matemáticas básicas (capacidades no evaluadas en este adaptador).
- Capacidad multilingüe limitada al inglés.
- No se documenta soporte de tool calling, agentes ni visión en el adaptador.

## Casos de uso
- Enrutado de facturas de proveedores: el adaptador responde a `route` y `urgency` sobre el texto de la factura; las probabilidades permiten autoaprobar por debajo de un umbral y escalar al gestor de presupuesto o a finanzas por encima. Es adecuado porque la pregunta `route` obtiene una exactitud del 79,0 %.
- Detección de duplicados y riesgo por cambio de cuenta en cuentas a pagar: preguntas `duplicate_suspected` y `bank_change_risk` sobre el registro de factura, con umbral de probabilidad para bloquear el pago y enviar a revisión manual.
- Categorización de transacciones con tarjeta: pregunta `category` sobre el registro de la operación, con `fraud_risk` y `needs_review` como señales complementarias; el flujo `card_transactions` alcanza un 88,8 % de exactitud por pregunta.
- Triage de notas de gastos: preguntas `within_policy`, `action` y `risk` para determinar si un gasto está dentro de política, si requiere corrección o escalado; `expense_claims` obtiene un 76,8 %.
- Análisis preliminar de actualizaciones de resultados: `sentiment`, `guidance` y `one_offs_material` sobre el texto de la actualización, útil para priorizar documentos antes de la revisión de un analista; `earnings_updates` obtiene un 81,8 %.
- Evaluación de métodos de calibración: el adaptador sirve como referencia reproducible para comparar ECE y pérdida blanda entre modelos pequeños de decisión en tareas financieras sintéticas.

## Benchmarks y rendimiento

Conjunto de prueba reservado de 400 registros y 1.600 preguntas. ECE = error de calibración esperado en 10 bins.

| Modelo | Exactitud por pregunta | Exactitud por registro completo | ECE | Pérdida blanda |
|---|---|---|---|---|
| Phi-4-mini-instruct base | 55,0 % | 15,8 % | 0,157 | 1,086 |
| Este adaptador | 81,6 % | 49,8 % | 0,028 | 0,500 |
| Qwen3.5-0.8B entrenado igual | 81,7 % | 47,8 % | 0,026 | 0,498 |

Exactitud por flujo de trabajo de este adaptador: transacciones con tarjeta 88,8 %, facturas de proveedores 79,0 %, notas de gastos 76,8 %, actualizaciones de resultados 81,8 %.

## Requisitos de hardware
- VRAM estimada: no disponible en la información proporcionada. El modelo base Phi-4-mini-instruct tiene 3.800 millones de parámetros; en pesos de 16 bits ocuparía del orden de 7,6 GB, cifra estimada y no confirmada por la fuente.
- Motor documentado: MLX (`mlx_lm`), sobre Apple Silicon.
- GPU recomendadas: no disponibles; el flujo de uso indicado es Apple Silicon con MLX.
- Otras opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponibles.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Exactitud por pregunta | ECE | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| bha6kar/Phi-4-mini-finance-decision | 3.800 millones (base) + LoRA | no disponible | 81,6 % | 0,028 | MIT | Hugging Face, MLX |
| bha6kar/Qwen3.5-0.8B-finance-decision | 0,8B (base) + LoRA | no disponible | 81,7 % | 0,026 | no disponible | Hugging Face |
| microsoft/Phi-4-mini-instruct | 3.800 millones | no disponible | 55,0 % | 0,157 | no disponible | Hugging Face |
| mrm8488/Qwen3.5-0.8B-ft-decision-8k | 0,8B (base) + LoRA | no disponible | no disponible | no disponible | no disponible | Hugging Face |

El adaptador sobre Qwen3.5-0.8B logra la misma exactitud por pregunta con menos de una cuarta parte del tamaño; este adaptador es ligeramente mejor en exactitud por registro completo (49,8 % frente a 47,8 %).

## Limitaciones y advertencias
- Los registros y las etiquetas son sintéticos y redactados desde una perspectiva del Reino Unido.
- El modelo no se ha probado con transacciones, facturas ni notas de gastos reales.
- Está pensado como demostración de modelos pequeños de decisión calibrados, no como base para decisiones financieras, de fraude o de crédito reales.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no evaluado; la tarea se restringe a elegir entre opciones fijas, pero el modelo base conserva capacidad generativa libre.
- Cobertura de idioma limitada al inglés.
- Depende del modelo base: hay que cargar microsoft/Phi-4-mini-instruct junto con el adaptador; no es un modelo autónomo.
- Las opciones válidas por pregunta están definidas en `config/decision.yaml` del repositorio asociado; usarlas fuera de ese conjunto no es fiable.
- No se documentan cuantizaciones ni requisitos de hardware probados.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/bha6kar/Phi-4-mini-finance-decision
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Código, datos y resultados: https://github.com/th3jarvis/finance-slm-foundry
- Configuración de opciones: https://github.com/th3jarvis/finance-slm-foundry/blob/main/config/decision.yaml
- Adaptador comparado (Qwen3.5-0.8B): https://huggingface.co/bha6kar/Qwen3.5-0.8B-finance-decision
- Inspiración del enfoque: https://huggingface.co/mrm8488/Qwen3.5-0.8B-ft-decision-8k
- Librería MLX: https://github.com/ml-explore/mlx
