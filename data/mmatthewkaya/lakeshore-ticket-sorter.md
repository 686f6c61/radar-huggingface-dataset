# mmatthewkaya/lakeshore-ticket-sorter

## Resumen

Lakeshore Ticket Sorter es un modelo de clasificación de texto obtenido mediante fine-tuning completo de DistilBERT sobre un conjunto de mensajes de soporte de un servicio de bicicletas compartidas. Lo desarrolla mmatthewkaya como parte de un ejercicio académico de ajuste fino y publicación de modelos, y resuelve un problema muy acotado: asignar cada ticket entrante a una de cuatro categorías (`account`, `bike_fault`, `billing`, `station`). Su relevancia es la de un artefacto docente reproducible: documenta el proceso completo de entrenamiento, las semillas utilizadas y las métricas obtenidas, y sirve como referencia de un pipeline de clasificación ligero.

Arquitectónicamente es un transformer encoder de tipo DistilBERT, con 66.956.548 parámetros totales (6 capas, sin componente de generación) y una longitud de contexto limitada por el truncado a 128 tokens aplicado en el entrenamiento. No es un modelo generativo ni admite tool calling: es un clasificador de secuencia con una cabeza de clasificación de 4 clases.

El punto crítico para evaluar su utilidad es que todo el entrenamiento se realizó sobre datos sintéticos generados por un script del instructor, con un subconjunto de solo 300 registros de entrenamiento y etiquetas no perfectamente consistentes. El propio autor advierte que los resultados no establecen fiabilidad sobre tickets reales, por lo que debe tratarse como una demostración metodológica más que como un componente listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, 6 capas) con cabeza de clasificación de 4 clases |
| Parametros totales | 66.956.548 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (truncado fijado en entrenamiento; máximo nativo de DistilBERT: 512) |
| Tipos de cuantizacion | no disponible (no se documentan versiones cuantizadas; al ser safetensors FP32 se puede convertir a int8/GGUF con herramientas externas) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 0,3 GB) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint `distilbert-base-uncased` en la revisión `12040accade4e8a0f71eabdb258fecc2e7e948be` y aplica fine-tuning completo del encoder más una cabeza de clasificación lineal de 4 salidas. DistilBERT es una destilación de BERT-base con 6 capas y atención multi-cabeza estándar; no incorpora innovaciones como atención lineal ni decodificación especulativa, y al ser un encoder bidireccional no genera texto.

Los datos de entrenamiento son 1.200 tickets sintéticos producidos por el generador `tickets_data.py` del instructor, con un split estratificado fijo 60/20/20 y semilla 2026 (720 entrenamiento, 240 validación, 240 test). El modelo final se entrenó únicamente con 300 registros estratificados de entrenamiento, en CPU, durante 3 épocas, con AdamW (weight decay 0,01), learning rate constante de 2e-05, batch size 16, sin scheduler, sin warmup y sin gradient clipping. Las secuencias se truncaron a 128 tokens y se aplicó padding por lote. Se ejecutaron tres semillas (2026, 2027, 2028) y la semilla 2026 se fijó a priori como la definitiva. No se documenta RLHF, DPO ni ninguna fase de alineación adicional.

## Capacidades

- Clasificación de texto en inglés en 4 categorías cerradas: `account`, `bike_fault`, `billing`, `station`.
- Salida de probabilidades softmax por clase (no calibradas, según advierte el autor).
- Procesamiento de mensajes cortos de soporte (hasta 128 tokens tras truncado).
- Inferencia en CPU viable por el tamaño reducido del modelo.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo thinking, visión ni audio.
- Multilingüismo: únicamente inglés; no hay evidencia de transferencia a otros idiomas.

## Casos de uso

- Triaje de tickets de soporte en un servicio de bicicletas compartidas: el modelo asigna cada mensaje entrante a una de las cuatro colas (`account`, `bike_fault`, `billing`, `station`) para que el equipo humano lo revise en el orden adecuado. Es adecuado por su latencia baja en CPU y su tamaño reducido, aunque solo tras validación con datos reales.
- Enrutado previo en un sistema de helpdesk: integrado como primer paso de un pipeline que derive tickets a colas especializadas; su salida softmax puede usarse como umbral de confianza para escalar a revisión humana los casos dudosos.
- Etiquetado asistido de históricos: aplicar el modelo a un backlog de tickets ya resueltos para proponer etiquetas y acelerar la anotación manual, dado que el modelo se entrenó con plantillas sintéticas similares en estructura.
- Filtro de categoría en un chatbot de atención al cliente: clasificar el mensaje inicial del usuario antes de elegir la respuesta o el flujo de conversación, aprovechando que el modelo requiere muy poca memoria (menos de 1 GB en FP32).
- Prototipado y docencia: servir como ejemplo reproducible de fine-tuning de DistilBERT con métricas documentadas, semillas fijas y comparación contra una línea base TF-IDF, útil en cursos de NLP aplicado.
- Validación de pipelines de clasificación: usar el modelo como referencia en tests de integración de un sistema de clasificación de tickets, comparando las predicciones esperadas sobre el conjunto sintético de test.
- Demo de despliegue ligero: publicarlo con Text Embeddings Inference o un endpoint compatible de Hugging Face para exponer una API de clasificación con coste mínimo de infraestructura.

## Benchmarks y rendimiento

Los resultados publicados por el autor corresponden al conjunto sintético de test (240 registros) y a validación con 300 registros de entrenamiento:

| Metodo | Precision val. media | Rango val. | Precision test | F1 macro test |
|---|---:|---:|---:|---:|
| Mayoría | 0,2917 | 0,2917–0,2917 | 0,2875 | 0,1117 |
| TF-IDF + regresión logística | 0,8694 | 0,8458–0,8875 | 0,8500 | 0,8496 |
| DistilBERT fine-tuning completo | 0,9097 | 0,9000–0,9250 | 0,8875 | 0,8924 |

La ejecución bloqueada con semilla 2026 reprodujo una precisión de validación de 0,9042. Sobre 40 mensajes redactados manualmente por el autor y excluidos de entrenamiento y selección, el modelo acertó 38/40 (precisión 0,9500, F1 macro 0,9500). No se han publicado resultados de benchmarks estándar (MMLU, GLUE, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,27 GB para los pesos (66,96 M de parámetros), más overhead de activaciones; en la práctica cabe en menos de 1 GB.
- En int8 la huella de pesos baja a unos 67 MB; en FP16 a unos 134 MB.
- GPU recomendadas: no requiere GPU; funciona en CPU sin problema. Cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090) es sobredimensionada para este modelo.
- Cabe en cualquier GPU consumer y en dispositivos de borde con memoria limitada.
- Opciones de despliegue: transformers (PyTorch), Text Embeddings Inference (el repo está marcado como `text-embeddings-inference` y `endpoints_compatible`), ONNX Runtime y conversión a GGUF para llama.cpp si se desea. No se documentan latencias ni throughput medidos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Lakeshore Ticket Sorter | 66,96 M | 128 tokens (truncado) | Clasificación de tickets en 4 clases | apache-2.0 | Hugging Face |
| distilbert-base-uncased (base) | 66,96 M | 512 tokens | Modelo base sin cabeza de clasificación | apache-2.0 | Hugging Face |
| TF-IDF + regresión logística (línea base del autor) | no aplica (modelo lineal) | no aplica | Clasificación de tickets en 4 clases | no disponible | Reproducible con scikit-learn |

La comparación relevante es contra la línea base TF-IDF del propio autor, que obtiene 0,8500 de precisión en test frente a 0,8875 de DistilBERT, una mejora de 3,75 puntos porcentuales con un coste computacional muy superior. No se dispone de comparación con otros clasificadores fine-tuned de la misma tarea en la información proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sintéticos: los resultados no establecen fiabilidad sobre tickets reales de soporte.
- Fuga de datos documentada: 45 textos exactos compartidos entre entrenamiento y validación y 53 entre entrenamiento y test; además, plantillas casi duplicadas pueden cruzar particiones, lo que infla las métricas.
- 28 textos distintos presentan etiquetas inconsistentes en el dataset, lo que introduce ruido irreducible en el aprendizaje.
- Solo 300 registros de entrenamiento: capacidad limitada para generalizar a vocabulario y estructuras no vistas.
- Contexto truncado a 128 tokens: los mensajes más largos pierden información.
- Solo inglés: no hay soporte ni evaluación en castellano ni en otros idiomas.
- Las puntuaciones softmax no están calibradas, por lo que no deben interpretarse directamente como probabilidades fiables para umbrales automáticos.
- Licencia apache-2.0: permite uso comercial, pero el autor no ofrece garantías y el paquete hereda la licencia del checkpoint upstream de DistilBERT.
- No apto para producción sin una validación previa con datos reales etiquetados y un análisis de errores por clase.
- Riesgo de alucinación no aplicable en sentido generativo (es un clasificador), pero sí de clasificaciones erróneas con alta confianza aparente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mmatthewkaya/lakeshore-ticket-sorter
- Checkpoint base DistilBERT: https://huggingface.co/distilbert/distilbert-base-uncased/tree/12040accade4e8a0f71eabdb258fecc2e7e948be
- Repositorio del proyecto y resultados de evaluación: https://github.com/matthewkaya/lab09-fine-tune-and-publish/blob/main/reports/own_messages.json
