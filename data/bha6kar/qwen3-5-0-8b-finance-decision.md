# bha6kar/Qwen3.5-0.8B-finance-decision

## Resumen

Qwen3.5-0.8B-finance-decision es un adaptador LoRA publicado por el usuario bha6kar sobre el modelo base Qwen/Qwen3.5-0.8B, entrenado con la librería MLX en Apple Silicon para tareas de decisión tipificada en el dominio financiero. El adaptador recibe un registro financiero y una pregunta con opciones fijas, y devuelve una probabilidad calibrada sobre cada opción en lugar de texto libre.

Cubre cuatro flujos de trabajo concretos: transacciones con tarjeta, facturas de proveedor, solicitudes de gasto y actualizaciones de resultados. Frente al modelo base, el adaptador mejora la precisión por pregunta del 45,5 % al 81,7 % y reduce el error de calibración esperado (ECE) de 0,096 a 0,026 en un conjunto de test de 400 registros y 1.600 preguntas, lo que lo hace relevante como demostración de modelos pequeños calibrados para decisiones estructuradas.

El modelo se publica con licencia Apache 2.0, está orientado a inglés y su uso previsto es experimental. El repositorio tiene 0 GB de tamaño declarado, con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 16, escala 20, 16 capas) sobre el modelo base Qwen/Qwen3.5-0.8B |
| Parámetros totales | 0,8B en el modelo base; parámetros del adaptador no disponibles |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible; el ejemplo de uso emplea el modelo base en bf16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Adaptador MLX (library_name: mlx); el modelo base se usa en formato MLX bf16 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-0.8B, un modelo de 0,8B de parámetros de la familia Qwen3.5. Según la model card, Qwen3.5 emplea capas gated delta que durante el entrenamiento en MLX siguen una ruta por token, por lo que el autor recomienda batch 1 con acumulación de gradientes. Los detalles completos de la arquitectura del modelo base no se recogen en la información disponible.

El entrenamiento se realizó con MLX en Apple Silicon sobre datos sintéticos: un modelo profesor denominado `gpt-6-luna` generó 2.000 registros variados en los cuatro flujos, y cada registro recibió tres pasadas de anotación independientes que se agruparon en etiquetas suaves con un suavizado de 0,02. Se usaron 1.600 registros para entrenamiento (10 % para validación) y 400 para test. La función objetivo fue entropía cruzada sobre etiquetas suaves restringida a la distribución del siguiente token entre las letras de las opciones. Los hiperparámetros fueron learning rate 2e-5, 2 épocas, batch 1 con acumulación de gradientes 8, manteniendo la mejor época según la pérdida de validación. El autor advierte que un learning rate de 1e-4 con ese tamaño de batch degradó el modelo por debajo del base (34,4 %).

## Capacidades

- Decisión tipificada con salida en forma de probabilidad sobre un conjunto fijo de opciones, leyendo las probabilidades del siguiente token sobre las letras de las opciones en lugar de muestrear.
- Flujo de transacciones con tarjeta: preguntas de categoría, riesgo de fraude, necesidad de revisión y acción.
- Flujo de facturas de proveedor: sospecha de duplicado, riesgo de cambio de datos bancarios, enrutamiento y urgencia.
- Flujo de solicitudes de gasto: categoría, conformidad con la política, acción y riesgo.
- Flujo de actualizaciones de resultados: sentimiento, guía, materialidad de partidas extraordinarias y riesgo de crédito.
- Calibración de probabilidades medida con ECE de 0,026 en el conjunto de test.
- Generación de texto en inglés mediante el modelo base subyacente.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento; el ejemplo de uso desactiva el modo think del modelo base con el parámetro enable_thinking=False.

## Casos de uso

- Triaje de transacciones con tarjeta: el modelo clasifica cada operación en categoría, riesgo de fraude y acción recomendada, y la probabilidad devuelta permite fijar umbrales de revisión manual por encima de un nivel de confianza.
- Enrutamiento de facturas de proveedor: ante una factura con datos bancarios modificados recientemente, el modelo asigna probabilidades a opciones como auto_approve, budget_holder, finance_manager o reject, lo que permite automatizar la cola de aprobación.
- Detección de duplicados en cuentas a pagar: la pregunta duplicate_suspected devuelve una probabilidad calibrada que puede usarse como señal previa antes de la conciliación manual.
- Revisión de solicitudes de gasto: la combinación de within_policy y action permite filtrar solicitudes conformes y escalar las dudosas con una medida de confianza explícita.
- Análisis de comunicados de resultados: las preguntas de sentimiento, guía y riesgo de crédito generan etiquetas probabilísticas que pueden alimentar un panel de seguimiento de emisores.
- Evaluación comparativa de modelos pequeños: el adaptador sirve como referencia para medir calibración y precisión de modelos de menos de 1B en tareas de decisión estructurada frente a alternativas de mayor tamaño.
- Prototipado en Apple Silicon: al estar entrenado y empaquetado con MLX, permite probar el flujo completo de decisión en un portátil con chip de Apple sin infraestructura GPU dedicada.

## Benchmarks y rendimiento

Conjunto de test reservado de 400 registros y 1.600 preguntas. ECE es el error de calibración esperado sobre 10 bins.

| Modelo | Precisión por pregunta | Precisión por registro completo | ECE | Soft loss |
|---|---|---|---|---|
| Qwen3.5-0.8B base | 45,5 % | 2,0 % | 0,096 | 1,085 |
| Este adaptador | 81,7 % | 47,8 % | 0,026 | 0,498 |
| Phi-4-mini-instruct (3,8B) entrenado igual | 81,6 % | 49,8 % | 0,028 | 0,500 |

Precisión por flujo de trabajo de este adaptador: transacciones con tarjeta 87,3 %, facturas de proveedor 77,3 %, solicitudes de gasto 82,3 %, actualizaciones de resultados 80,0 %.

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un modelo base de 0,8B, el requisito es reducido en comparación con modelos de varios miles de millones de parámetros.
- GPU recomendadas: no disponibles; el flujo de entrenamiento y el ejemplo de uso están orientados a Apple Silicon con MLX.
- Cabe en GPU de consumo: sí, por el tamaño de 0,8B del modelo base, aunque no se documentan modelos concretos de GPU compatibles.
- Opciones de despliegue: MLX (mlx_lm) con el adaptador cargado mediante adapter_path; el modelo base de referencia en el ejemplo es mlx-community/Qwen3.5-0.8B-bf16. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión por pregunta | ECE | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.5-0.8B-finance-decision (este adaptador) | 0,8B + LoRA | No disponible | 81,7 % | 0,026 | Apache 2.0 | Hugging Face, librería MLX |
| Qwen3.5-0.8B base | 0,8B | No disponible | 45,5 % | 0,096 | No disponible en la información | Hugging Face |
| Phi-4-mini-instruct (3,8B) con el mismo entrenamiento | 3,8B | No disponible | 81,6 % | 0,028 | No disponible en la información | Hugging Face (bha6kar/Phi-4-mini-finance-decision) |
| mrm8488/Qwen3.5-0.8B-ft-decision-8k | 0,8B | No disponible | No disponible | No disponible | No disponible en la información | Hugging Face |

El adaptador iguala en precisión por pregunta a un modelo de 3,8B entrenado con el mismo procedimiento, con un ECE ligeramente mejor y un tamaño base casi cinco veces menor.

## Limitaciones y advertencias

- Los registros y etiquetas son sintéticos y redactados desde una perspectiva del Reino Unido; el modelo no se ha probado con transacciones, facturas o solicitudes reales.
- El autor lo presenta como una demostración de modelos pequeños calibrados para decisiones y no como base para decisiones financieras, de fraude o de crédito reales.
- Riesgo de alucinación y sesgos: no se documentan análisis específicos; al tratarse de un adaptador que restringe la salida a letras de opciones, el riesgo principal es una asignación de probabilidad errónea sobre opciones válidas.
- Limitación de idioma: solo inglés; no se ha evaluado en castellano ni en otros idiomas.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribución y aviso correspondientes, pero la naturaleza sintética de los datos limita su validez en producción.
- Dependencia del flujo de MLX: el adaptador está empaquetado para MLX, por lo que no se puede cargar directamente en otros motores de inferencia sin conversión, que no se documenta.
- El entrenamiento exige batch 1 con acumulación de gradientes en MLX por las capas gated delta de Qwen3.5; tasas de aprendizaje más altas degradan el resultado por debajo del modelo base.
- Cero descargas y cero likes en el momento de la consulta, sin validación externa de la comunidad.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/bha6kar/Qwen3.5-0.8B-finance-decision
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio de código, datos y resultados: https://github.com/th3jarvis/finance-slm-foundry
- Configuración de opciones por pregunta: https://github.com/th3jarvis/finance-slm-foundry/blob/main/config/decision.yaml
- MLX: https://github.com/ml-explore/mlx
- Adaptador equivalente sobre Phi-4-mini: https://huggingface.co/bha6kar/Phi-4-mini-finance-decision
- Trabajo inspirador: https://huggingface.co/mrm8488/Qwen3.5-0.8B-ft-decision-8k
