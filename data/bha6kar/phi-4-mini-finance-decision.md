# bha6kar/Phi-4-mini-finance-decision

## Resumen

Phi-4-mini-finance-decision es un adaptador LoRA publicado por el usuario bha6kar sobre el modelo base microsoft/Phi-4-mini-instruct (3.800 millones de parámetros). Su función es leer un registro financiero estructurado (transacciones de tarjeta, facturas de proveedor, notas de gastos o actualizaciones de resultados) y responder a una pregunta tipificada devolviendo una distribución de probabilidad sobre un conjunto fijo de opciones, en lugar de generar texto libre.

La propuesta técnica se centra en la calibración: el adaptador se entrena con etiquetas suaves (soft labels) obtenidas a partir de tres pasadas de anotación independientes, de modo que la distribución objetivo conserva el desacuerdo entre anotadores. En el conjunto de test de 400 registros y 1.600 preguntas, el adaptador mejora la precisión por pregunta del 55,0 % al 81,6 % y reduce el error de calibración esperado (ECE) de 0,157 a 0,028 respecto al modelo base.

Es relevante porque demuestra un patrón de decisión tipificada con un modelo pequeño (3,8B) que cabe en Apple Silicon y expone probabilidades interpretables en lugar de texto generado, un formato útil para enrutado y revisión humana en flujos financieros. El repositorio tiene 0 descargas y 1 like en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (base: microsoft/Phi-4-mini-instruct) |
| Parámetros totales | 3.800 millones (modelo base); parámetros del adaptador no disponibles |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (los pesos se distribuyen en formato MLX sin cuantizar según el tamaño del repo) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | MLX (librería mlx; sin safetensors ni GGUF publicados) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Phi-4-mini-instruct, un transformer decoder-only de 3,8B parámetros. El ajuste fino emplea LoRA con rango 16, escala 20 y 16 capas, tasa de aprendizaje 5e-5, 2 épocas y tamaño de lote 16; se conserva la época con mejor pérdida de validación (0,547 tras la época 1 y 0,472 tras la época 2). El entrenamiento se ejecutó en Apple Silicon con la librería MLX.

Los datos son sintéticos: un modelo profesor denominado gpt-6-luna generó 2.000 registros variados distribuidos en cuatro flujos de trabajo. Cada registro recibió tres pasadas de anotación independientes cuyas salidas se agruparon en etiquetas suaves con suavizado de 0,02, preservando el desacuerdo entre anotadores. El reparto es de 1.600 registros para entrenamiento (10 % reservado para validación) y 400 para test. La función de pérdida es entropía cruzada sobre etiquetas suaves aplicada a la distribución del siguiente token restringida a las letras de las opciones, de modo que la inferencia debe leerse sobre los logits de esas letras en lugar de muestrear texto.

## Capacidades

- Clasificación tipificada con salida probabilística: devuelve una letra de opción y permite leer la distribución softmax sobre las letras de las opciones.
- Flujos cubiertos: `card_transactions` (category, fraud_risk, needs_review, action), `supplier_invoices` (duplicate_suspected, bank_change_risk, route, urgency), `expense_claims` (category, within_policy, action, risk) y `earnings_updates` (sentiment, guidance, one_offs_material, credit_risk).
- Calibración de probabilidades: ECE de 0,028 en el conjunto de test, frente a 0,157 del modelo base.
- Procesamiento de registros financieros en texto estructurado con múltiples campos.
- No hay soporte documentado de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Enrutado de facturas de proveedor: el modelo responde a `route` con opciones como `auto_approve`, `budget_holder`, `finance_manager` o `reject`, y la probabilidad asociada permite fijar un umbral de autoaprobación y desviar el resto a revisión humana.
- Detección de riesgo por cambio de datos bancarios: la pregunta `bank_change_risk` sobre facturas con datos de cuenta modificados recientemente sirve como señal previa en un control antifraude de proveedores.
- Triaje de notas de gastos: las preguntas `within_policy` y `action` permiten preclasificar gastos conforme a política y separar los que requieren justificación adicional.
- Marcado de posibles duplicados: la pregunta `duplicate_suspected` sobre facturas entrantes se usaría como filtro de primera pasada antes de la conciliación contable.
- Análisis de comunicados de resultados: las preguntas `sentiment`, `guidance`, `one_offs_material` y `credit_risk` permiten extraer etiquetas estructuradas de un texto de resultados para alimentar un panel o un pipeline de scoring.
- Clasificación de transacciones de tarjeta: `category` y `fraud_risk` proporcionan etiquetas con probabilidad para categorización de movimientos y priorización de alertas.
- Revisión asistida con umbral de confianza: al leer la distribución sobre las opciones, los casos con probabilidad baja pueden enviarse a un revisor, lo que reduce el volumen de revisión manual.

## Benchmarks y rendimiento

Conjunto de test reservado de 400 registros y 1.600 preguntas. ECE es el error de calibración esperado sobre 10 bins.

| Modelo | Precisión por pregunta | Precisión por registro completo | ECE | Soft loss |
|---|---|---|---|---|
| Phi-4-mini-instruct base | 55,0 % | 15,8 % | 0,157 | 1,086 |
| Este adaptador | 81,6 % | 49,8 % | 0,028 | 0,500 |
| Qwen3.5-0.8B afinado del mismo modo | 81,7 % | 47,8 % | 0,026 | 0,498 |

Desglose por flujo de trabajo de este adaptador: transacciones de tarjeta 88,8 %, facturas de proveedor 79,0 %, notas de gastos 76,8 %, actualizaciones de resultados 81,8 %.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia del modelo base de 3,8B en FP16 serían necesarios del orden de 8 GB de memoria para los pesos, cifra no confirmada por el autor.
- GPU recomendadas: no disponible. El adaptador se entrenó e infiere con MLX, orientado a Apple Silicon (series M).
- Cabe en GPU de consumo: el modelo base de 3,8B es compatible con GPU de consumo en cuantizaciones reducidas, pero no hay datos publicados de cuantización ni de consumo de memoria para este adaptador.
- Opciones de despliegue: MLX (`mlx_lm`) con `adapter_path` mediante `snapshot_download` de `huggingface_hub`. No se documentan vLLM, llama.cpp, Ollama ni TGI, y no se publican pesos en GGUF ni safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión por pregunta (test del autor) | ECE | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este adaptador (Phi-4-mini, 3,8B) | 3.800 M | No disponible | 81,6 % | 0,028 | MIT | MLX, Hugging Face |
| Qwen3.5-0.8B-finance-decision | 800 M (implícito en el nombre) | No disponible | 81,7 % | 0,026 | No disponible | MLX, Hugging Face |
| Phi-4-mini-instruct base | 3.800 M | No disponible | 55,0 % | 0,157 | No disponible en la información | Hugging Face |

El adaptador de Qwen3.5-0.8B alcanza la misma precisión por pregunta con menos de una cuarta parte del tamaño y mejor ECE; este adaptador obtiene una precisión ligeramente superior en registro completo (49,8 % frente a 47,8 %).

## Limitaciones y advertencias

- Los registros y las etiquetas son sintéticos y redactados desde una perspectiva británica (importes en GBP, referencias a normativa local).
- El modelo no se ha probado con transacciones, facturas ni notas de gastos reales.
- El autor lo presenta como una demostración de modelos pequeños de decisión calibrada y advierte explícitamente de que no debe usarse como base para decisiones financieras, de fraude o de crédito reales.
- Riesgo de alucinación: aunque la salida se restringe a letras de opción, el modelo puede asignar probabilidad alta a una opción incorrecta si el registro se aleja de la distribución sintética de entrenamiento.
- Solo se ha validado en inglés; no hay evaluación multilingüe.
- Dependencia de la infraestructura MLX: no hay pesos en GGUF ni safetensors, por lo que el despliegue fuera de Apple Silicon exige exportación previa no documentada.
- Licencia MIT para el adaptador; los términos del modelo base deben verificarse por separado antes de uso comercial.
- Repositorio con 0 descargas y 1 like: no existe validación independiente más allá de los resultados reportados por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bha6kar/Phi-4-mini-finance-decision
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Repositorio de código, datos y resultados: https://github.com/th3jarvis/finance-slm-foundry
- Configuración de opciones por pregunta: https://github.com/th3jarvis/finance-slm-foundry/blob/main/config/decision.yaml
- Adaptador comparable: https://huggingface.co/bha6kar/Qwen3.5-0.8B-finance-decision
- Trabajo que inspiró el enfoque: https://huggingface.co/mrm8488/Qwen3.5-0.8B-ft-decision-8k
- Librería MLX: https://github.com/ml-explore/mlx
