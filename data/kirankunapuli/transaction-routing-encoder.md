# kirankunapuli/transaction-routing-encoder

## Resumen

Transaction Routing Encoder es un clasificador de texto de 22,7 millones de parámetros desarrollado por kirankunapuli, pensado para enrutar transacciones bancarias en tres categorías: nómina (paycheck), alquiler (rent) y otras (other). Se construye mediante destilación de conocimiento desde Ministral 3 8B Instruct hacia una versión ampliada de MiniLM, partiendo del modelo base sentence-transformers/all-MiniLM-L6-v2. El resultado es un encoder BERT muy ligero que puede ejecutarse en navegador o en dispositivos con recursos limitados.

El modelo resuelve un problema concreto de ingeniería financiera: clasificar descripciones de transacciones (con campos de dirección, código, descriptor, bucket de importe e historial de pagos) sin necesidad de invocar un LLM grande en producción. La entrada sigue el orden `direction | code | descriptor | amount_bucket | history_bucket` y se trunca a 64 tokens, lo que mantiene la latencia muy baja.

Su relevancia actual radica en que demuestra un patrón práctico de destilación: usar un LLM grande para etiquetar datos sintéticos y entrenar un modelo pequeño desplegable en entornos edge o serverless. Incluye pesos PyTorch y una exportación ONNX int8 de 23,05 MB compatible con Transformers.js, lo que facilita su integración en aplicaciones web. La licencia es Apache 2.0 y el repositorio ocupa aproximadamente 0,1 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT / MiniLM) para clasificación de secuencias |
| Parámetros totales | 22.714.371 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 64 tokens (truncado en el tokenizador) |
| Tipos de cuantización | int8 (exportación ONNX); pesos PyTorch en precisión completa |
| Idiomas soportados | no disponibles (entrenado con registros ficticios en inglés) |
| Licencia | Apache 2.0 (modelo); CC BY 4.0 (dataset) |
| Formato de pesos | safetensors (PyTorch) y ONNX int8 |

## Arquitectura y entrenamiento

El modelo es un encoder transformer tipo BERT, derivado de all-MiniLM-L6-v2, con una cabeza de clasificación de tres clases (`0: other`, `1: paycheck`, `2: rent`). La innovación no está en la arquitectura sino en el pipeline de destilación: Ministral 3 8B Instruct asignó una etiqueta a cada una de las 15.911 entradas distintas del profesor, que se mapean a 23.848 registros sintéticos elegibles de la configuración `llm_teacher_full`. El pipeline excluye filas con coincidencia exacta visible al profesor en cualquiera de los conjuntos de evaluación, para evitar filtración de datos.

El checkpoint liberado corresponde a la ejecución preseleccionada con semilla 11, entrenada en una RTX 3090 durante cuatro épocas, con batch size 64 y learning rate 4e-5. Además del descriptor de transacción, MiniLM recibe un campo de historial de pagos (`history_bucket`), lo que aporta señal contextual adicional. No se documenta uso de RLHF ni DPO; el entrenamiento es supervisado por destilación de etiquetas del profesor.

## Capacidades

- Clasificación de transacciones en tres etiquetas: paycheck, rent y other.
- Procesamiento de entradas estructuradas con cinco campos concatenados (dirección, código, descriptor, bucket de importe, bucket de historial).
- Inferencia ligera en PyTorch y en ONNX int8 (23,05 MB), apta para navegador mediante Transformers.js.
- Compatible con text-embeddings-inference y endpoints de Hugging Face.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de modo thinking, visión ni audio.
- Capacidad multilingüe no documentada; el entrenamiento y la evaluación usan registros ficticios en inglés.

## Casos de uso

- Enrutamiento de transacciones en banca personal: clasificar cada movimiento como nómina, alquiler u otro para alimentar presupuestos automáticos, aprovechando la ventana de 64 tokens y la baja latencia del encoder.
- Etiquetado en tiempo real en aplicaciones móviles: la exportación ONNX int8 permite ejecutar el modelo en el dispositivo sin enviar datos financieros al servidor.
- Preprocesado en pipelines de datos financieros: usar el clasificador como primer filtro antes de invocar modelos mayores o reglas de negocio, reduciendo coste computacional.
- Integración en el navegador con Transformers.js: clasificar transacciones en una web de finanzas personales sin backend adicional, gracias al tamaño de 23,05 MB del ONNX.
- Detección de pagos recurrentes: la inclusión del campo `history_bucket` permite identificar alquileres y nóminas recurrentes a partir del historial de pagos.
- Prototipado rápido de clasificadores de dominio: sirve como plantilla de destilación desde un LLM grande a un encoder pequeño para otras taxonomías de transacciones.
- Enrutamiento en sistemas de conciliación contable: separar movimientos recurrentes de gastos puntuales antes de aplicar reglas de matching.

## Benchmarks y rendimiento

| Conjunto de evaluación | Filas | Precisión PyTorch | Precisión ONNX int8 | Acuerdo entre formatos |
|---|---:|---:|---:|---:|
| Holdout de plantilla original | 3.000 | 88,13% | 88,00% | 99,07% |
| Descripciones escritas por modelo, todas | 360 | 68,89% | 66,94% | 97,50% |
| Descripciones escritas por modelo, revisadas | 304 | 71,38% | 69,08% | 97,70% |

La caída de precisión en descripciones escritas por modelo (frente al holdout de plantilla) indica menor robustez ante variaciones léxicas no vistas. El Space del proyecto reporta además medias sobre las tres semillas de entrenamiento de MiniLM.

## Requisitos de hardware

- VRAM estimada: menos de 1 GB en precisión completa para inferencia; el ONNX int8 ocupa 23,05 MB en disco y puede ejecutarse en CPU.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3090 usada en entrenamiento); para inferencia basta CPU o incluso navegador.
- Cabe en cualquier GPU consumer e integrada; también en dispositivos móviles vía ONNX Runtime.
- Opciones de despliegue: PyTorch con transformers, ONNX Runtime, Transformers.js, text-embeddings-inference y endpoints de Hugging Face.
- Latencia y throughput: no disponibles de forma explícita; por el tamaño (22,7 M de parámetros) y la ventana de 64 tokens se espera latencia de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Transaction Routing Encoder | 22,7 M | 64 tokens | Clasificación de transacciones (3 clases) | Apache 2.0 | Hugging Face, ONNX int8 |
| sentence-transformers/all-MiniLM-L6-v2 | 22,7 M | 256 tokens | Embeddings de frases | Apache 2.0 | Hugging Face |
| DistilBERT base | 66 M | 512 tokens | Clasificación / embeddings genéricos | Apache 2.0 | Hugging Face |

Frente a all-MiniLM-L6-v2, este modelo añade una cabeza de clasificación específica y una ventana más corta (64 tokens) optimizada para descriptores de transacción. Frente a DistilBERT, ofrece un tercio de los parámetros y un dominio mucho más acotado. No se dispone de comparativas de rendimiento con otros clasificadores de transacciones en la información proporcionada.

## Limitaciones y advertencias

- Entrenado y evaluado con registros ficticios en inglés; la precisión reportada es específica de esos conjuntos sintéticos y no garantiza generalización a datos reales.
- Descripciones cortas o ambiguas pueden provocar falsos negativos en nóminas y alquileres.
- Las puntuaciones del modelo no están calibradas; no deben interpretarse como probabilidades fiables sin post-procesado.
- Ventana de contexto muy limitada (64 tokens), insuficiente para descripciones largas o contexto adicional.
- Posibles sesgos derivados de los datos sintéticos generados por Ministral 3 8B Instruct; no se documenta análisis de sesgo.
- Riesgo de alucinación bajo, al ser un clasificador y no un generador, pero puede asignar etiquetas erróneas con alta confianza.
- Licencia Apache 2.0 permite uso comercial del modelo; el dataset asociado es CC BY 4.0 y requiere atribución.
- Solo tres clases; no cubre otras categorías de transacción sin reentrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kirankunapuli/transaction-routing-encoder
- Dataset: https://huggingface.co/datasets/kirankunapuli/transaction-routing-labels
- Código fuente y evaluación: https://github.com/kirankunapuli/llm-tag-small/tree/master/experiments
- Demo en vivo: https://kirankunapuli-llm-tag-small.static.hf.space
- Revisión original entrenada con reglas: https://huggingface.co/kirankunapuli/transaction-routing-encoder/tree/b9a33c33874246dcc8e6b483d75fae60b9bfc0ca
- Métricas por clase y predicciones: https://github.com/kirankunapuli/llm-tag-small/tree/master/results/teacher_full
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
