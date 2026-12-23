# fqeejbwqfvw/hw2

## Resumen

`fqeejbwqfvw/hw2` es un modelo de clasificación de emociones en inglés obtenido mediante ajuste fino de `distilbert-base-uncased` sobre el dataset `dair-ai/emotion`. Lo publica el usuario `fqeejbwqfvw` como experimento de curso, no como modelo de producción: se congelaron la capa de embeddings y los cinco primeros bloques del encoder, y solo se entrenaron el último bloque y la cabeza de clasificación.

El modelo clasifica textos cortos en inglés en seis etiquetas: sadness, joy, love, anger, fear y surprise. Con 66,96 millones de parámetros y un repo de 0,3 GB, es un modelo pequeño y ligero, adecuado para tareas de análisis de sentimiento y emoción en textos breves, no para generación ni razonamiento.

Su relevancia es limitada fuera del ámbito académico: tiene 21 descargas, ninguna interacción y un entrenamiento de una sola época con hiperparámetros documentados de forma parcial. Sirve como referencia reproducible de un pipeline de ajuste fino con congelación parcial de capas sobre DistilBERT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder, 6 capas, destilado de BERT) |
| Parametros totales | 66.958.086 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (DistilBERT base usa 512 tokens, pero no se indica en la ficha) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion dinamica en transformers, no documentada) |
| Idiomas soportados | inglés (`language: en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tarea | text-classification (6 clases de emoción) |
| Dataset de entrenamiento | dair-ai/emotion |
| Modelo base | distilbert/distilbert-base-uncased |

## Arquitectura y entrenamiento

El modelo parte de `distilbert-base-uncased`, un transformer encoder de 6 capas y 66 millones de parámetros destilado de BERT-base. Se congelaron la capa de embeddings y los cinco primeros bloques del encoder; solo se entrenaron el sexto bloque y la cabeza de clasificación lineal sobre las seis etiquetas de emoción.

El ajuste fino se realizó con AdamW, learning rate 0,001, batch size 64 y una única época, con semilla 42. Se ejecutaron cuatro configuraciones sobre 16.000 ejemplos de entrenamiento y se seleccionó la mejor según la precisión sobre 2.000 ejemplos de validación. No se documenta el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicó regularización adicional (dropout, weight decay o early stopping). Tampoco se menciona ningún mecanismo de RLHF, DPO ni decodificación especulativa, algo esperable en un modelo de clasificación.

## Capacidades

- Clasificación de emociones en textos cortos en inglés en seis clases: sadness, joy, love, anger, fear y surprise.
- Salida de probabilidades por clase mediante la cabeza de clasificación estándar de transformers.
- Integración directa con el pipeline `text-classification` de transformers.
- Compatibilidad con `text-embeddings-inference` y endpoints compatibles según los tags del Hub.
- No soporta generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni agentes.
- Capacidad multilingüe: no; el modelo está entrenado y etiquetado solo para inglés.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Análisis de sentimiento y emoción en reseñas cortas de producto: el modelo devuelve una de seis emociones por reseña, útil para agregar métricas de satisfacción por categoría o por periodo.
- Monitorización de comentarios en redes sociales: clasificación por lotes de mensajes breves en inglés para detectar picos de anger o fear y activar alertas de reputación.
- Enrutado de tickets de soporte: asignar etiquetas emocionales a mensajes de clientes para priorizar casos con carga emocional negativa, siempre con revisión humana.
- Investigación académica en psicología computacional: análisis de corpus de textos breves con una etiqueta de emoción estandarizada, aunque con las cautelas de validez que se indican más abajo.
- Etiquetado asistido de datasets: pre-anotación de textos cortos para acelerar la revisión manual en proyectos de anotación.
- Filtrado de contenido en foros o comunidades: detección de mensajes con carga de anger o sadness para moderación preventiva, combinada con otras señales.
- Clasificación en pipelines de streaming: al ser un modelo de 67 millones de parámetros, puede ejecutarse en CPU con latencia baja para volúmenes moderados, sin GPU.

## Benchmarks y rendimiento

Los únicos resultados publicados en la información disponible son los del autor sobre el split de test de 2.000 ejemplos de `dair-ai/emotion`:

| Metrica | Valor |
|---|---|
| Accuracy (test, 2.000 ejemplos) | 83,85 % |
| Macro F1 (test, 2.000 ejemplos) | 77,06 % |

No se han publicado resultados de benchmarks estándar (MMLU, GLUE, SuperGLUE, etc.) en la información disponible. Tampoco se han publicado comparativas frente a otros clasificadores de emoción.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3 GB en fp32 (66,96 M de parámetros), y alrededor de 0,15 GB en fp16 o int8. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; funciona igualmente en CPU.
- Cabe en GPU consumer: sí, en modelos como RTX 3060, RTX 4060, RTX 4090 o incluso GPUs integradas, y también en CPU.
- Opciones de despliegue: transformers (pipeline `text-classification`), `text-embeddings-inference` (según los tags del Hub), endpoints compatibles y servidores de inferencia estándar de Hugging Face. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles. Por el tamaño del modelo, se espera latencia de milisegundos por texto en GPU y de decenas de milisegundos en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fqeejbwqfvw/hw2 | 66,96 M | no disponible | Clasificación de emociones (6 clases) | Apache 2.0 | Hugging Face (21 descargas) |
| distilbert-base-uncased-finetuned-sst-2-english | ~67 M | 512 tokens | Análisis de sentimiento binario | Apache 2.0 | Hugging Face |
| roberta-base-go_emotions | ~125 M | 512 tokens | Clasificación de emociones (28 clases) | MIT | Hugging Face |
| j-hartmann/emotion-english-distilroberta-base | ~82 M | 512 tokens | Clasificación de emociones (7 clases) | Apache 2.0 | Hugging Face |

La comparativa se basa en modelos conocidos de la misma categoría; no se han publicado métricas comparativas en la información disponible para este modelo frente a los anteriores. El modelo destaca por su licencia permisiva y su tamaño reducido, pero carece de documentación de contexto, cuantización y evaluación frente a alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos demográficos ni de dominio, pero al entrenarse sobre `dair-ai/emotion` hereda los sesgos de ese corpus.
- Riesgo de alucinación: no aplica en el sentido generativo, pero la clasificación puede ser errónea en textos con ironía, emociones mixtas o citas, tal como advierte el autor.
- Limitaciones de contexto e idioma: solo inglés y textos cortos; no se especifica la longitud máxima de entrada en la ficha.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo se publica como experimento de curso y sin garantías de calidad para producción.
- Caveat importante: el autor indica explícitamente que no debe usarse para evaluar la salud mental de una persona. Cualquier uso en ese ámbito queda desaconsejado.
- Entrenamiento limitado: una sola época, sin documentación de tokens totales ni de regularización, lo que reduce la fiabilidad de las métricas fuera del split de test.
- Sin soporte de cuantización documentado ni de despliegue en motores de alto rendimiento como vLLM u Ollama.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fqeejbwqfvw/hw2
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset: https://huggingface.co/datasets/dair-ai/emotion
