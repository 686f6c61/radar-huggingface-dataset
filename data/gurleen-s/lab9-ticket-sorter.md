# gurleen-s/lab9-ticket-sorter

## Resumen

Lab9-ticket-sorter es un modelo de clasificación de texto en inglés obtenido por ajuste fino (fine-tuning) completo de distilbert-base-uncased sobre un corpus sintético de mensajes de soporte de un servicio de bicicletas compartidas. Lo desarrolla la usuaria de Hugging Face gurleen-s como demostración para un curso, y su función concreta es asignar cada mensaje corto a una de cuatro colas: facturación (billing), avería de bicicleta (bike_fault), estación (station) y cuenta (account).

El modelo es un transformer encoder de tipo DistilBERT con 66.956.548 parámetros totales (6 capas, arquitectura destilada de BERT-base), un tamaño de repositorio de 0,3 GB y pesos en formato safetensors. No es un modelo generativo ni de razonamiento: es un clasificador discriminativo de 4 clases con una ventana práctica de 64 tokens, según declara el propio autor.

Su relevancia es acotada y de carácter didáctico: sirve como ejemplo reproducible de un pipeline de clasificación con DistilBERT, con una comparación honesta frente a una línea base de TF-IDF más regresión logística. No está pensado para producción real ni para decisiones sobre clientes, tal como advierte su model card.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilado de BERT-base) |
| Parámetros totales | 66.956.548 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 64 tokens en la práctica (el autor no probó secuencias más largas; se truncan) |
| Tipos de cuantización | No disponible (el autor no publica variantes cuantizadas) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de distilbert-base-uncased, un encoder transformer de 6 capas y 66 millones de parámetros obtenido por destilación de BERT-base, con vocabulario WordPiece sin distinción de mayúsculas. Sobre él se aplica un ajuste fino completo (no solo la cabeza de clasificación) durante 5 épocas con tasa de aprendizaje 5e-05, para una tarea de clasificación de 4 etiquetas.

Los datos de entrenamiento son 400 mensajes extraídos con semilla 0 de un conjunto de 1.200 mensajes inventados, con un reparto fijo 60/20/20 en entrenamiento, validación y test realizado antes de cualquier ajuste. No hay información sobre RLHF, DPO ni técnicas de alineación, algo esperable en un clasificador. La innovación técnica es inexistente por diseño: se trata de un fine-tuning estándar con comparación frente a una línea base clásica.

## Capacidades

- Clasificación de texto en inglés en 4 categorías: billing, bike_fault, station y account.
- Asignación de una única etiqueta por mensaje corto de soporte (clasificación multiclase, no multietiqueta).
- Inferencia rápida y ligera gracias al tamaño reducido de DistilBERT (66 millones de parámetros).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No tiene capacidades multilingües: solo inglés.
- No dispone de modo de razonamiento, visión ni audio.
- No genera texto: únicamente devuelve etiquetas y puntuaciones de confianza.

## Casos de uso

- Enrutado de tickets en una demo de soporte: el modelo sugiere una cola para cada mensaje entrante de un servicio de bicicletas compartidas, con revisión humana posterior, tal como indica su uso previsto.
- Prototipado de pipelines de clasificación: sirve para validar la integración de un clasificador DistilBERT con la librería transformers antes de invertir en datos reales.
- Material docente: ejemplo reproducible de fine-tuning completo, partición de datos y comparación con línea base TF-IDF para cursos de NLP.
- Etiquetado asistido de datos: usar las predicciones como preetiquetas para revisión manual en la construcción de un corpus real de tickets.
- Clasificación de bajo coste en CPU: al tener 66 millones de parámetros, puede ejecutarse en entornos sin GPU para demos y pruebas de integración.
- Filtrado previo en un sistema mayor: descartar o redirigir mensajes claramente asignables a facturación o avería antes de un análisis más costoso.

## Benchmarks y rendimiento

| Método | Precisión validación (media de 3 semillas) | Precisión test | F1 macro test |
|---|---|---|---|
| Etiqueta más frecuente | 0,292 | 0,288 | 0,112 |
| TF-IDF + regresión logística | 0,879 | 0,846 | 0,849 |
| Fine-tuned (completo) | 0,921 | 0,892 | 0,896 |

El autor reporta además una precisión de 0,825 sobre 40 mensajes propios. Todos los métodos se evaluaron con los mismos 400 mensajes de entrenamiento y los mismos 240 de validación y 240 de test; el test se puntuó una sola vez.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,27 GB de pesos, con overhead adicional de activaciones; cabe holgadamente en cualquier GPU con 2 GB o más.
- En fp16 la huella de pesos baja a unos 0,13 GB.
- GPU recomendadas: cualquier GPU consumer moderna (GTX 1650, RTX 3060, RTX 4090) o incluso CPU para lotes pequeños; no requiere A100 ni H100.
- Cabe en GPU consumer y en CPU; el cuello de botella será el throughput, no la memoria.
- Opciones de despliegue: transformers (pipeline de text-classification), Text Embeddings Inference no aplica, ONNX Runtime y TorchScript para optimización; llama.cpp y Ollama no aplican al no ser un modelo generativo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lab9-ticket-sorter | 66,9 M | 64 tokens (práctico) | Clasificación 4 clases | Apache 2.0 | Hugging Face |
| distilbert-base-uncased | 66,9 M | 512 tokens | Encoder base (fine-tuning) | Apache 2.0 | Hugging Face |
| bert-base-uncased | 110 M | 512 tokens | Encoder base (fine-tuning) | Apache 2.0 | Hugging Face |
| TF-IDF + regresión logística | No aplica | No aplica | Clasificación 4 clases | No aplica | Línea base del propio autor |

El modelo supera a la línea base TF-IDF en test (0,892 frente a 0,846 de precisión), pero con un coste computacional y de despliegue mayor. Frente a distilbert-base-uncased, la diferencia es que este último es un modelo base sin cabeza de clasificación entrenada para la tarea.

## Limitaciones y advertencias

- Los datos de entrenamiento son inventados y repiten un conjunto reducido de patrones de frase, por lo que el rendimiento con clientes reales será probablemente inferior al de la tabla.
- Aproximadamente uno de cada ocho mensajes no indica su tema, de modo que ningún modelo puede acertarlos.
- Solo inglés; no se evaluó ni se soporta otro idioma.
- No se probaron mensajes de más de 64 tokens: las secuencias más largas se truncan y pueden perder información relevante.
- El propio autor indica que no debe usarse para tomar decisiones sobre un cliente y que una persona debe revisar la sugerencia.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas con alta confianza en dominios distintos al sintético.
- Licencia Apache 2.0, que permite uso comercial, pero la calidad del modelo y sus datos sintéticos hacen desaconsejable su uso en producción sin reentrenamiento con datos reales.
- No se han publicado datos de sesgos demográficos ni evaluaciones de robustez.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gurleen-s/lab9-ticket-sorter
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
