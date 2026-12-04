# arte8/lakeshore-ticket-sorter

## Resumen

Lakeshore Ticket Sorter es un modelo de clasificación de texto en inglés desarrollado por el usuario arte8 (Hugging Face) como parte de la práctica de laboratorio AIGC 5005 del Humber College. Se trata de un fine-tuning completo de distilbert-base-uncased, un transformer encoder de tipo BERT destilado, que clasifica mensajes de soporte de un servicio de bicicletas compartidas en cuatro colas de servicio: account, bike_fault, billing y station.

El modelo resuelve un problema acotado de enrutamiento de tickets: dado un mensaje de un usuario, asignarlo a la cola interna adecuada. Con 66,9 millones de parámetros y un repositorio de 0,3 GB, es un modelo ligero pensado para inferencia rápida y económica en CPU o GPU de gama baja. Su relevancia es fundamentalmente didáctica y de prototipado: el propio autor lo describe como un prototipo educativo no apto para enrutamiento autónomo en producción.

La arquitectura subyacente es un transformer encoder de 6 capas con 66 millones de parámetros, entrenado sobre un conjunto de datos sintético de 1.200 mensajes generados por script. El modelo solo soporta inglés y está publicado con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilación de BERT-base) |
| Parametros totales | 66.956.548 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (límite estándar de DistilBERT; no confirmado en la model card) |
| Tipos de cuantizacion | No disponible (pesos safetensors en fp32; cuantización posible vía herramientas externas) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning completo (full fine-tuning) de distilbert-base-uncased, un transformer encoder de 6 capas y 66 millones de parámetros obtenido por destilación de BERT-base. La cabeza de clasificación se adapta a cuatro clases: account, bike_fault, billing y station. No se documentan innovaciones arquitectónicas adicionales; el interés está en el pipeline de entrenamiento, no en la arquitectura.

Los datos de entrenamiento son 1.200 mensajes de soporte sintéticos generados por el script tickets_data.py, con un split estratificado 60/20/20 (720 de entrenamiento, 240 de validación, 240 de test). La configuración seleccionada usó 300 ejemplos de entrenamiento con semilla aleatoria 42. Además se reservaron 40 mensajes escritos de forma independiente para evaluación externa. No se menciona uso de RLHF, DPO ni datos reales de clientes; todo el corpus es sintético y generado artificialmente.

## Capacidades

- Clasificación de texto en inglés en cuatro categorías de cola de servicio: account, bike_fault, billing y station.
- Inferencia de etiqueta única por mensaje (clasificación multiclase).
- Funcionamiento sobre mensajes cortos de soporte al cliente en el dominio de bicicletas compartidas.
- Inferencia ligera apta para CPU y GPU de gama baja.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo thinking ni capacidades de visión o audio.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Prototipado educativo de pipelines de clasificación: sirve para demostrar el ciclo completo de fine-tuning de un encoder y su evaluación con métricas de accuracy y F1 en un contexto de laboratorio.
- Enrutamiento preliminar de tickets en un entorno de pruebas: el modelo puede asignar mensajes sintéticos o de baja criticidad a una de las cuatro colas antes de la revisión humana, como paso de triaje no automatizado.
- Etiquetado asistido de datos: puede usarse para preetiquetar mensajes de soporte y acelerar la anotación manual en la construcción de un dataset real de mayor calidad.
- Baseline de referencia en experimentos de clasificación: al ser un DistilBERT fine-tuneado con métricas publicadas, sirve como punto de comparación frente a modelos mayores o enfoques con LLM en tareas de clasificación de tickets.
- Filtrado de mensajes por temática en demos y aplicaciones internas: permite separar consultas de facturación, cuenta, averías y estaciones en prototipos de dashboards o herramientas internas.
- Evaluación de robustez ante datos sintéticos: útil para estudiar cómo se comporta un clasificador entrenado con datos generados cuando se enfrenta a mensajes escritos por humanos, usando el conjunto externo de 40 mensajes como referencia.

## Benchmarks y rendimiento

| Evaluacion | Resultado |
|---|---|
| Validation accuracy | 0,9167 |
| Test accuracy | 0,8750 |
| Test macro F1 | 0,8776 |
| Own messages accuracy | 0,9500 |
| Own messages macro F1 | 0,9500 |

No se han publicado comparaciones con otros modelos en la información disponible. Los resultados proceden exclusivamente de la model card del autor y se obtuvieron sobre datos sintéticos y un conjunto externo de solo 40 mensajes.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (66,9 M de parámetros); aproximadamente 0,3 GB en fp16.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona también en CPU sin problema.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, GTX 1650, etc.) e incluso en entornos sin GPU.
- Opciones de despliegue: PyTorch nativo, Hugging Face Transformers pipeline, ONNX Runtime, TorchScript; también es convertible a GGUF para llama.cpp u Ollama, aunque no se documenta en el repositorio.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera latencia de milisegundos por mensaje en CPU moderna.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lakeshore Ticket Sorter | 66,9 M | 512 tokens (estándar DistilBERT) | Clasificación de tickets en 4 clases | Apache 2.0 | Hugging Face |
| distilbert-base-uncased | 66,9 M | 512 tokens | Modelo base generalista | Apache 2.0 | Hugging Face |
| BERT-base-uncased | 110 M | 512 tokens | Modelo base generalista | Apache 2.0 | Hugging Face |
| RoBERTa-base | 125 M | 512 tokens | Modelo base generalista | MIT | Hugging Face |

No se dispone de comparaciones de rendimiento frente a otros clasificadores de tickets en la información proporcionada. La comparación se limita a arquitectura, tamaño y licencia.

## Limitaciones y advertencias

- Los datos de entrenamiento son sintéticos e inventados; pueden no representar a clientes reales.
- Los mensajes ambiguos o de temática mixta pueden clasificarse incorrectamente.
- El modelo solo cubre cuatro colas de servicio; cualquier otra categoría queda fuera de su alcance.
- La evaluación externa se realizó con solo 40 mensajes, lo que limita la fiabilidad estadística de las métricas.
- La confianza del modelo no garantiza la corrección de la predicción.
- El autor recomienda revisión humana antes de cualquier uso en producción.
- Solo soporta inglés; mensajes en otros idiomas no están cubiertos.
- Aunque la licencia Apache 2.0 permite uso comercial, el propio autor lo describe como prototipo educativo y no apto para enrutamiento autónomo en producción.
- Riesgo de alucinación no aplica en sentido estricto al ser un clasificador, pero sí existe riesgo de asignaciones erróneas con alta confianza.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arte8/lakeshore-ticket-sorter
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
