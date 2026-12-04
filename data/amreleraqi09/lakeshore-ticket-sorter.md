# amreleraqi09/lakeshore-ticket-sorter

## Resumen

Lakeshore Ticket Sorter es un modelo de clasificación de texto basado en DistilBERT, desarrollado por el usuario amreleraqi09 como ejercicio de curso (Humber AIGC 5005, Lab 09). Su función es sugerir una cola de soporte (billing, bike_fault, station o account) a partir de un mensaje corto de cliente en inglés, con el objetivo de que una persona confirme la asignación antes de enrutar el ticket. Se trata de un fine-tuning completo de `distilbert-base-uncased`, no de un ajuste con adaptadores.

El modelo es deliberadamente pequeño y acotado: 66,9 millones de parámetros, licencia Apache 2.0 y únicamente inglés. No está pensado para producción real, sino como demostración didáctica de un pipeline de clasificación de tickets con comparación frente a líneas base clásicas (regresión logística sobre TF-IDF y la clase mayoritaria). Su relevancia es limitada fuera del ámbito educativo, pero resulta útil como referencia de cómo estructurar y evaluar una tarea de clasificación multiclase con datos sintéticos.

La información disponible no incluye detalles sobre la composición exacta del dataset más allá de las 600 frases inventadas por un generador, ni sobre hiperparámetros de entrenamiento, ni sobre el tokenizador más allá del heredado de DistilBERT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilado de BERT) |
| Parametros totales | 66.956.548 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada de DistilBERT, típicamente 512 tokens; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización posible vía herramientas externas, no documentada) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | distilbert/distilbert-base-uncased |
| Tarea | clasificación de texto multiclase (4 etiquetas) |
| Tamaño del repositorio | 0,3 GB |
| Descargas | 28 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo parte de `distilbert-base-uncased`, un encoder transformer de 6 capas y 66 millones de parámetros obtenido por destilación de BERT-base. Sobre esa base se aplicó un fine-tuning completo (todos los pesos actualizados, no solo la cabeza de clasificación) para una tarea de clasificación en cuatro clases: billing, bike_fault, station y account. No se documenta en la model card el número de épocas, la tasa de aprendizaje, el tamaño de batch ni el optimizador empleado.

Los datos de entrenamiento son 600 mensajes inventados generados por el script `tickets_data.py` (función `make_tickets()` con argumentos por defecto), muestreados de forma estratificada a partir de una partición fija 60/20/20 con semilla 42. El conjunto de test consta de 240 filas. La selección de hiperparámetros se hizo sobre validación y el test se usó una sola vez. No se menciona uso de RLHF, DPO ni técnicas de alineación; es un entrenamiento supervisado convencional. La innovación técnica es nula más allá del propio ejercicio comparativo con líneas base.

## Capacidades

- Clasificación de texto corto en inglés en cuatro categorías de cola de soporte: billing, bike_fault, station y account.
- Salida de una única etiqueta sugerida por mensaje, pensada para revisión humana posterior.
- No genera texto libre: es un modelo discriminativo, no generativo.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agente.
- Multilingüismo: solo inglés; no se ha entrenado ni evaluado en otros idiomas.
- No dispone de modo thinking, visión, audio ni capacidades multimodales.
- Capacidad de generalización limitada a mensajes con patrones similares a los del generador sintético.

## Casos de uso

- Clasificación de tickets de soporte en un prototipo interno: dado un mensaje corto en inglés, el modelo devuelve una de las cuatro colas y un operador humano valida la sugerencia antes de enrutar. Adecuado por su bajo coste computacional y su tamaño reducido.
- Evaluación comparativa de enfoques de clasificación: sirve como referencia de fine-tuning de transformer frente a líneas base TF-IDF + regresión logística en un ejercicio académico o un tutorial.
- Filtrado previo en un pipeline de atención al cliente: como primer paso para agrupar mensajes por temática antes de un sistema más complejo, siempre con revisión humana.
- Docencia y formación en NLP: ejemplo reproducible de partición estratificada, selección de hiperparámetros en validación y evaluación única en test.
- Pruebas de integración de clasificadores pequeños en entornos con recursos limitados: 66,9 M de parámetros permiten ejecución en CPU para volúmenes moderados.
- Generación de etiquetas de weak supervision: usar las predicciones del modelo como señal preliminar para anotar nuevos tickets que luego se revisan manualmente.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card, sobre 240 filas de test y sobre 40 mensajes propios adicionales:

| Metodo | Test accuracy | Test macro F1 | Accuracy en 40 mensajes propios |
|---|---|---|---|
| most_common | 0,292 | 0,113 | 0,250 |
| tfidf_logreg | 0,867 | 0,863 | 0,850 |
| distilbert_full | 0,908 | 0,910 | 0,925 |

No se han publicado resultados de benchmarks estándar (MMLU, GLUE, etc.) en la información disponible. Las cifras anteriores proceden de un conjunto sintético y no son comparables con evaluaciones sobre datos reales.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,27 GB solo para pesos (66,9 M × 4 bytes), más activaciones y overhead; en la práctica cabe en cualquier GPU con 1 GB o más.
- En fp16: alrededor de 0,13 GB de pesos; cuantización a int8 no documentada pero viable con herramientas externas.
- GPU recomendadas: cualquier GPU consumer moderna (GTX 1650, RTX 3060, RTX 4090) es sobrada; también funciona en CPU para volúmenes pequeños o moderados.
- Cabe en GPU consumer sin problema; incluso en Raspberry Pi o entornos embebidos con suficiente RAM.
- Opciones de despliegue: `transformers` con PyTorch, ONNX Runtime, TorchScript, y potencialmente llama.cpp u Ollama si se convierte a GGUF (no documentado por el autor). vLLM y TGI son compatibles pero sobredimensionados para este tamaño.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera latencia de milisegundos por mensaje en GPU y de decenas de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lakeshore Ticket Sorter | 66,9 M | no disponible | Clasificación 4 clases (inglés) | Apache 2.0 | Hugging Face |
| distilbert-base-uncased | 66,9 M | 512 tokens | Modelo base (MLM) | Apache 2.0 | Hugging Face |
| bert-base-uncased | 110 M | 512 tokens | Modelo base (MLM) | Apache 2.0 | Hugging Face |
| TF-IDF + regresión logística | no aplica | no aplica | Clasificación 4 clases | no aplica | scikit-learn |

La comparación de rendimiento solo es posible contra las líneas base del propio autor (ver sección de benchmarks). No se dispone de comparaciones con otros clasificadores de tickets publicados.

## Limitaciones y advertencias

- Entrenado con 600 mensajes sintéticos generados por un script que repite un conjunto pequeño de patrones de frase; los resultados probablemente sean optimistas frente a mensajes reales de clientes.
- Aproximadamente uno de cada ocho mensajes no aporta información sobre su temática y uno de cada diez mezcla dos temas, por lo que ningún modelo puede acertar siempre.
- Solo inglés; no se ha evaluado en otros idiomas ni con variantes dialectales.
- No apto para enrutar mensajes reales sin revisión humana, según indica el propio autor.
- Riesgo de alucinación no aplica en sentido estricto (modelo discriminativo), pero sí de clasificaciones erróneas con alta confianza en entradas fuera de distribución.
- Sesgos conocidos: no documentados; al proceder de datos sintéticos, los sesgos reflejan los del generador y no los de una población real.
- Licencia Apache 2.0 permite uso comercial, pero el autor desaconseja explícitamente el uso en producción sin supervisión humana.
- No se documentan hiperparámetros, tokenizador ni detalles del proceso de entrenamiento, lo que dificulta la reproducibilidad exacta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/amreleraqi09/lakeshore-ticket-sorter
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
