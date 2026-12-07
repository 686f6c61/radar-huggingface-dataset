# kirankunapuli/transaction-routing-encoder

## Resumen

transaction-routing-encoder es un clasificador de texto de tres clases (other, paycheck, rent) construido sobre el encoder sentence-transformers/all-MiniLM-L6-v2 y exportado a ONNX con cuantización dinámica int8. Lo desarrolla kirankunapuli como parte del proyecto llm-tag-small, un experimento sobre destilación de etiquetas generadas por un profesor basado en reglas. El modelo recibe una tupla de transacción normalizada con el formato `direction | code | descriptor | amount_bucket | history_bucket` y devuelve la clase logits correspondiente.

El interés del artefacto no está en su rendimiento absoluto, sino en el método: la model card documenta con detalle la brecha entre acuerdo con el profesor y precisión contra un conjunto de validación humano, y muestra cómo una auditoría dirigida por confianza sobre el 8 % de las etiquetas eleva la precisión de 73,2 % a 81,4 % a costa de reducir el acuerdo con el profesor a 0,9160. El checkpoint publicado es deliberadamente el de solo etiquetas plateadas (silver), que reproduce al profesor con fidelidad 1.0.

Con 22 millones de parámetros en el backbone, una longitud máxima de 64 tokens y un peso final de 23,06 MB, el modelo está pensado para ejecutarse en el navegador mediante transformers.js con dtype q8, y no para producción sobre extractos bancarios reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT) con cabeza lineal de 3 clases sobre el embedding `[CLS]` con pooling |
| Parametros totales | 22 M (backbone all-MiniLM-L6-v2) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 64 tokens (max_length de entrenamiento) |
| Tipos de cuantizacion | Int8 dinámica (QUInt8), export ONNX opset 17 |
| Idiomas soportados | Inglés (descriptores en inglés únicamente) |
| Licencia | MIT para el modelo y el código; dataset subyacente CC BY 4.0 |
| Formato de pesos | ONNX (23,06 MB); compatible con transformers.js |

## Arquitectura y entrenamiento

El modelo parte de all-MiniLM-L6-v2, un encoder BERT de 22 millones de parámetros, y añade una cabeza lineal de tres salidas sobre el embedding `[CLS]` con pooling. La entrada se serializa como una cadena con cinco campos separados por barras verticales: dirección, código de transacción, descriptor del comercio, bucket de importe y bucket de historial. El entrenamiento usa 24.000 tuplas sintéticas (17.331 distintas) generadas a partir de 25 familias de casos, con 3 épocas, batch de 96, learning rate 4e-5 con decaimiento lineal a cero, y se ejecuta en CPU con ocho hilos en unos cuatro minutos por corrida.

Las etiquetas de entrenamiento no son humanas: provienen de un profesor basado en reglas que genera las etiquetas del dataset kirankunapuli/transaction-routing-labels. El experimento compara tres variantes: solo etiquetas silver, silver más un 8 % de etiquetas auditadas aleatorias, y silver más un 8 % de etiquetas auditadas dirigidas por confianza. La exportación a ONNX incluye una comprobación de paridad que verifica que el argmax cuantizado coincide con el de PyTorch en tuplas de muestra.

## Capacidades

- Clasificación de transacciones en tres clases: other, paycheck y rent.
- Entrada estructurada de cinco campos con descriptores en inglés.
- Ejecución en navegador mediante transformers.js con cuantización q8.
- Inferencia en CPU sin GPU, con export ONNX de 23,06 MB.
- Reproducción del profesor por reglas con fidelidad prácticamente 1.0 (variante publicada).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de modo thinking, visión ni audio.
- No es un modelo generativo: no produce texto libre, solo logits de clasificación.

## Casos de uso

- Etiquetado de transacciones en el navegador: el modelo se carga con transformers.js y clasifica tuplas normalizadas sin enviar datos a un servidor, gracias a sus 23,06 MB y a la inferencia en CPU.
- Prototipado de pipelines de categorización bancaria: sirve para validar la serialización de campos y el esquema de etiquetas antes de entrenar un modelo con datos reales.
- Estudio de destilación de profesores por reglas: el checkpoint silver-only permite reproducir el comportamiento del profesor y medir la brecha frente a etiquetas humanas.
- Auditoría dirigida por confianza: la variante con auditoría dirigida alcanza 81,4 % de precisión gold, útil como referencia metodológica para seleccionar qué etiquetas revisar a mano.
- Filtrado previo de candidatos en herramientas de finanzas personales: con la advertencia de que solo funciona sobre el dominio sintético de 25 familias y no generaliza a extractos reales.
- Demostración educativa de cuantización int8 en transformers.js: el repositorio incluye una demo estática en Hugging Face Spaces que ilustra el flujo completo de tokenización, inferencia y softmax en el cliente.

## Benchmarks y rendimiento

Resultados medidos sobre un holdout de 3.000 filas con etiquetas humanas (human-gold), que el modelo nunca ve.

| Modelo | Acuerdo con el profesor | Precisión human-gold | 10 familias difíciles |
|---|---:|---:|---:|
| Profesor por reglas | — | 73,2 % | 2,1 % |
| Este modelo, solo etiquetas silver | 1,0000 | 73,2 % | 2,1 % |
| + 8 % de etiquetas auditadas aleatorias | 1,0000 | 73,2 % | 2,1 % |
| + 8 % de etiquetas auditadas dirigidas por confianza | 0,9160 | 81,4 % | 34,8 % |

Desglose por arquetipo:

| Arquetipo | n | Profesor | Estudiante |
|---|---:|---:|---:|
| bank | 1232 | 90,4 % | 90,4 % |
| lender | 789 | 42,6 % | 42,6 % |
| marketplace | 979 | 76,3 % | 76,3 % |

El estudiante iguala al profesor en todas las familias, incluidas las diez que el profesor no sabe leer (employer_opaque, gig_payout, payroll_spelled, employer_llc, landlord_opaque, landlord_portal, rent_lease, payroll_advance, payroll_reversal y rent_reversal), donde ambos se quedan en 0,0 % salvo rent_reversal (24,2 %) y rent_like (52,4 %). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo corre en CPU.
- GPU recomendadas: no requiere GPU; cualquier CPU moderna es suficiente.
- Cabe en cualquier GPU consumer e incluso en el navegador; el peso int8 ocupa 23,06 MB.
- Opciones de despliegue: transformers.js 3.8.1 con dtype q8, ONNX Runtime, y cualquier runtime compatible con ONNX opset 17.
- Latencia y throughput: no disponibles de forma numérica; el entrenamiento completo tarda unos cuatro minutos en CPU con ocho hilos, lo que da una idea del orden de magnitud de la inferencia por lote.
- Memoria en disco: 23,06 MB para el checkpoint ONNX cuantizado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| transaction-routing-encoder | 22 M | 64 tokens | Clasificación de transacciones en 3 clases | MIT | Hugging Face, ONNX int8 |
| sentence-transformers/all-MiniLM-L6-v2 | 22 M | 256 tokens | Embeddings de frases | Apache 2.0 | Hugging Face, ampliamente usado |
| Profesor por reglas (llm-tag-small) | No aplica | No aplica | Clasificación por palabras clave | No disponible | Repositorio llm-tag-small |

La comparación con all-MiniLM-L6-v2 es directa porque es su modelo base: comparten backbone y número de parámetros, pero el modelo aquí descrito añade una cabeza de clasificación y reduce la longitud máxima a 64 tokens. Frente al profesor por reglas, la diferencia clave es que el estudiante reproduce sus aciertos y sus errores con fidelidad cercana a 1.0.

## Limitaciones y advertencias

- Entrenado sobre un corpus sintético de 25 familias; no generaliza a extractos bancarios reales y no está pensado para ello.
- Hereda todos los errores del profesor con fidelidad cercana a 1.0, incluidas las diez familias que el profesor no sabe leer.
- Las confidencias no están calibradas y son sistemáticamente más agudas que las del profesor.
- Solo procesa descriptores en inglés; no se entrenó ninguna variante sin historial.
- Ninguna institución financiera participó en la producción del checkpoint; no hay datos reales de clientes.
- La licencia MIT permite uso comercial del modelo, pero el dataset subyacente es CC BY 4.0 y requiere atribución.
- El checkpoint publicado es la variante silver-only, no la de auditoría dirigida que alcanza 81,4 % de precisión gold.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas confiadas en dominios fuera de la distribución sintética.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kirankunapuli/transaction-routing-encoder
- Dataset de etiquetas: https://huggingface.co/datasets/kirankunapuli/transaction-routing-labels
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Repositorio del proyecto: https://github.com/kirankunapuli/llm-tag-small
- Demo en vivo: https://kirankunapuli-llm-tag-small.static.hf.space
- Librería transformers.js: https://cdn.jsdelivr.net/npm/@huggingface/transformers@3.8.1
