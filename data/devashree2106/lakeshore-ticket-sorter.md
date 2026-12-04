# Devashree2106/lakeshore-ticket-sorter

## Resumen

Lakeshore Ticket Sorter es un modelo de clasificación de texto obtenido mediante fine-tuning completo de DistilBERT base uncased sobre un conjunto de 400 mensajes de soporte inventados de un servicio de bicicleta compartida. El modelo asigna cada mensaje a una de cuatro colas de atención: facturación (billing), avería de bicicleta (bike_fault), estación (station) y cuenta (account). Lo desarrolla el usuario Devashree2106 y se publica con licencia MIT, con un tamaño de repositorio de 0,3 GB y 66.956.548 parámetros en formato safetensors.

Se trata de un modelo muy pequeño y de propósito muy acotado: no es un modelo generativo ni un asistente conversacional, sino un clasificador de cuatro clases pensado como sugerencia que una persona debe revisar. Su relevancia es la de un ejemplo de pipeline de clasificación ligero y desplegable en CPU, con métricas publicadas frente a una línea base de regresión logística con TF-IDF.

La model card advierte de que los datos de entrenamiento son sintéticos y generados a partir de un conjunto reducido de patrones de frase, por lo que las métricas pueden ser optimistas respecto a tráfico real de clientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilado de BERT base uncased) |
| Parametros totales | 66.956.548 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (DistilBERT base admite hasta 512 tokens; el autor no lo especifica) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin variantes cuantizadas) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tarea | Clasificación de texto, 4 clases (billing, bike_fault, station, account) |
| Modelo base | distilbert/distilbert-base-uncased |
| Tamaño del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

El modelo parte de DistilBERT base uncased, un encoder transformer de 6 capas y 66 millones de parámetros obtenido por destilación de BERT base. Sobre esa base se realiza un fine-tuning completo (no se indica congelación de capas) añadiendo una cabeza de clasificación de 4 clases. Según la model card, el entrenamiento usa 400 mensajes de soporte inventados procedentes de `tickets_data.py`, con un muestreo estratificado de la partición de entrenamiento de un split 60/20/20. Los hiperparámetros indicados son learning rate 1e-4 y 5 épocas; no se documentan ni el tamaño de batch, ni el optimizador, ni si hubo búsqueda de hiperparámetros.

No se menciona uso de RLHF, DPO ni técnicas de alineación, algo esperable en un clasificador. Tampoco se documentan innovaciones técnicas adicionales: es un fine-tuning estándar de clasificación sobre un encoder destilado, sin decodificación especulativa ni mecanismos de atención lineal.

## Capacidades

- Clasificación de texto corto en cuatro categorías de cola de soporte: billing, bike_fault, station y account.
- Asignación de una única etiqueta por mensaje (clasificación multiclase, no multietiqueta).
- Funcionamiento como sugerencia para revisión humana, según el uso previsto declarado por el autor.
- Inferencia ligera en CPU o GPU de gama baja por el reducido tamaño del modelo.
- No soporta generación de texto, razonamiento multi-paso, tool calling ni capacidades de agente.
- No soporta visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe limitada al inglés; no se declaran otros idiomas.

## Casos de uso

- Triaje de tickets de soporte en un servicio de bicicleta compartida: el modelo recibe el texto del mensaje y devuelve una de las cuatro colas, que un agente humano confirma o corrige antes de enrutar. Es adecuado por su latencia baja y su tamaño reducido.
- Enrutamiento previo en un helpdesk: integrado como paso previo a un sistema de ticketing, reduce el tiempo de asignación manual cuando el volumen de mensajes es alto y las categorías están bien definidas.
- Filtrado y priorización de incidencias de flota: los mensajes clasificados como bike_fault pueden dirigirse a operaciones de mantenimiento, mientras que station se envía a logística de estaciones.
- Clasificación por lotes de históricos de soporte: al ser un encoder pequeño, permite procesar grandes volúmenes de mensajes en CPU para etiquetar datos antiguos o construir analítica por categoría.
- Línea base para experimentación: sirve como referencia rápida frente a enfoques clásicos (TF-IDF + regresión logística) o modelos mayores en tareas de clasificación de tickets con pocas clases.
- Prototipado y demos en entornos sin GPU: el modelo cabe en memoria de cualquier portátil y puede servirse con bibliotecas estándar de transformers sin infraestructura dedicada.
- Detección de mensajes ambiguos: combinado con un umbral de confianza sobre la probabilidad de la clase predicha, puede marcar tickets para revisión humana cuando la certeza es baja.

## Benchmarks y rendimiento

Resultados publicados en la model card. Todas las variantes se entrenaron con las mismas 400 filas; las puntuaciones se calculan sobre 240 filas de test y sobre 40 mensajes escritos a mano.

| Metodo | Accuracy en test | F1 macro en test | Accuracy en 40 mensajes propios |
|---|---|---|---|
| most_common (línea base trivial) | 0,292 | 0,113 | 0,250 |
| tfidf_logreg | 0,833 | 0,835 | 0,825 |
| whole_model (este modelo) | 0,887 | 0,891 | 0,950 |

No se han publicado resultados en benchmarks estándar (MMLU, GLUE, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (66,9 millones de parámetros, unos 268 MB de pesos); en fp16 alrededor de 134 MB.
- GPU recomendadas: no requiere GPU; cualquier GPU con al menos 1 GB de memoria libre es suficiente (GTX 1050, T4, RTX 3060 en adelante).
- Cabe en GPU de consumo y en CPU: es viable en portátiles sin acelerador dedicado.
- Opciones de despliegue: pipeline de `transformers` con PyTorch, ONNX Runtime, o exportación a otros runtimes de inferencia; no se documenta soporte específico de vLLM, llama.cpp, Ollama o TGI, que están orientados a modelos generativos.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera latencia de milisegundos por mensaje en CPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lakeshore Ticket Sorter | 66,9 M | no disponible | Clasificación de 4 colas de soporte | MIT | Hugging Face |
| distilbert-base-uncased | 66,4 M | 512 tokens (arquitectura) | Modelo base de propósito general | Apache 2.0 | Hugging Face |
| tfidf_logreg (línea base del autor) | no aplica | no aplica | Clasificación de 4 colas | no disponible | No publicada como modelo |

No se dispone de comparaciones con otros clasificadores de tickets publicados en la información proporcionada. La comparación más directa es con la línea base TF-IDF + regresión logística del propio autor, que obtiene 0,833 de accuracy frente a 0,887 del modelo, y con el DistilBERT base sin fine-tuning, que no está evaluado en esta tarea.

## Limitaciones y advertencias

- Datos de entrenamiento sintéticos: los 400 mensajes se generaron a partir de un conjunto reducido de patrones de frase, por lo que las métricas pueden sobreestimar el rendimiento con clientes reales.
- El propio autor indica que aproximadamente uno de cada ocho mensajes no dice nada sobre su tema, de modo que ningún modelo puede acertar en esos casos.
- La evaluación con 40 mensajes escritos a mano es una muestra muy pequeña; la accuracy de 0,950 en ese conjunto debe interpretarse como una comprobación aproximada, no como una estimación fiable.
- Solo inglés: no se ha entrenado ni evaluado en otros idiomas.
- Clasificación de una sola etiqueta: no maneja mensajes que pertenezcan a varias colas a la vez.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas con alta confianza en mensajes fuera de distribución.
- Uso previsto limitado a sugerencia con revisión humana; no debe usarse como enrutamiento automático sin supervisión.
- Licencia MIT: permite uso comercial y modificación, pero no se documentan sesgos evaluados ni auditorías del conjunto de datos.
- No se documentan sesgos demográficos o lingüísticos concretos; al ser datos inventados, no hay garantía de representatividad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Devashree2106/lakeshore-ticket-sorter
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- No se han encontrado en la información disponible papers, blogs, repositorios ni demos adicionales.
