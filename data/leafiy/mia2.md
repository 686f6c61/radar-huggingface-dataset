# leafiy/mia2

## Resumen
Mia2 es un modelo de clasificación de sentimiento binario (positivo/negativo) para texto en chino, desarrollado por el usuario leafiy a partir de uno de los modelos base de la familia Qwen: Qwen/Qwen3.5-2B. El modelo hereda el backbone de lenguaje de 1.881.829.186 parámetros y le añade una cabeza de clasificación independiente fine-tuned para puntuar con valores de 0 y 1 cada texto.

A diferencia de los evaluadores de sentimiento generalistas, Mia2 está pensado para pipelines de análisis de reseñas a gran escala: el autor documenta que en 4.898 reseñas de dominio real (hotel, electrodomésticos de JD y dos apps de comida a domicilio) el modelo coincide con la etiqueta derivada de la valoración original en el 98,00 % de los casos, con una recall media del 97,45 % entre clases; en un conjunto independiente de 1.408 textos de géneros más diversos la exactitud baja al 81,25 %. Es relevante por su licencia Apache 2.0, su tamaño moderado (apto para inferencia local) y porque trata cada texto de forma independiente, sin contexto entre muestras, lo que simplifica su integración como servicio de scoring.

El modelo está publicado con 0 descargas y 0 «likes» en el momento de redactar esta ficha, por lo que se considera un artefacto reciente y casi sin validación de la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de Qwen/Qwen3.5-2B con cabeza de clasificación añadida (qwen3_5_text) |
| Parametros totales | 1.881.829.186 (según metadatos del Hub) |
| Parametros activos | no disponible (no se indica MoE) |
| Longitud de contexto | no disponible como contexto conversacional; la limitación efectiva documentada es de 512 caracteres tras eliminar espacios en los extremos |
| Tipos de cuantizacion | no disponible (el formato publicado es BF16 safetensors) |
| Idiomas soportados | chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; el repo pesa 3,8 GB |
| Frameworks | PyTorch |
| Tarea | text-classification (sentiment-analysis binario de sentimiento) |
| Modelo base | Qwen/Qwen3.5-2B |

## Arquitectura y entrenamiento
Mia2 parte del backbone Qwen/Qwen3.5-2B (arquitectura `qwen3_5_text`) y lo combina con una cabeza de clasificación independiente con dos salidas (positivo y negativo). El fine-tuning se realizó con 40.960 muestras etiquetadas como positivas y negativas, durante 2 épocas. No se proporcionan datos sobre el uso de RLHF, DPO ni otras técnicas de alineación.

La inferencia se ejecuta localmente con las librerías `transformers` (versión validada 5.17.0) y PyTorch 2.14.0 con CUDA 13.0 en BF16, cargando el backbone y la cabeza desde el paquete `mia2` incluido en el repositorio. El pipeline trata cada texto de forma aislada, truncando a 512 caracteres tras eliminar espacios en los extremos; las cadenas vacías devuelven `empty=True` y no participan en el scoring. Las puntuaciones devueltas no están calibradas.

## Capacidades
- Clasificación binaria de sentimiento (positivo/negativo) en chino.
- Procesamiento individual de cada texto, sin memoria entre llamadas.
- Truncado automático a 512 caracteres tras recortar espacios (flag `truncated`).
- Gestión de entradas vacías (flag `empty=True`, excluidas del scoring).
- Inferencia offline mediante PyTorch y Transformers, sin llamadas a red.
- No dispone de capacidades de generación, tool calling, razonamiento multi-paso ni visión.

## Casos de uso
- Monitorización de reseñas de comercio electrónico: se aplica a los comentarios de clientes en chino para obtener la proporción de positivos y negativos por producto; el autor valida 98,00 % de coincidencia sobre reseñas de JD en su conjunto de evaluación.
- Atención al cliente y triaje: cada mensaje recibido se etiqueta como positivo o negativo y se enruta a cola humana solo los negativos, reduciendo el volumen de revisión manual.
- Análisis de sentimiento de reseñas de hotelería: agregar el porcentaje de positivos por establecimiento y detectar caídas en el tiempo a partir del scoring diario.
- Evaluación de plataformas de comida a domicilio: se usó en dos aplicaciones del sector como dominio de validación (parte de los 4.898 textos reportados), por lo que es directamente válido para ese tipo de comentarios.
- Detección de quejas en foros o canales de soporte: con 512 caracteres de longitud cubre la mayoría de comentarios breves; los negativos recurrentes se marcan para revisión.
- Clasificación previa a pipelines más caros: filtrar primero los textos negativos y aplicar después un modelo generativo o un analizador de causas solo a las reseñas negativas.

## Benchmarks y rendimiento
Los datos publicados por el autor no son de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.), sino de evaluación ad hoc sobre dominios concretos.

| Evaluacion | Metrica | Resultado | Tamaño del conjunto |
|---|---|---|---|
| Coincidencia con la puntuación original (hotel, JD y dos apps de comida) | Exactitud | 98,00 % | 4.898 reseñas |
| Recall medio de las dos clases (positivo/negativo) | Recall macro | 97,45 % | 4.898 reseñas |
| Proporción de ejemplos positivos | Prevalencia | 92,94 % | 4.898 reseñas |
| Conjunto de géneros diversos con etiquetas manuales de sentimiento | Exactitud | 81,25 % | 1.408 textos |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- VRAM estimada: el repo ocupa 3,8 GB en BF16; con la sobrecarga del framework se necesitan aproximadamente 4 a 5 GB de VRAM para inferencia en BF16.
- GPU recomendadas: una RTX 3060 de 12 GB o superior, RTX 4070/4080, RTX 4090, A10, L4, A100 o H100.
- Cabe en GPU de consumo actuales (RTX 30xx/40xx/50xx) siempre que dispongan de más de 8 GB de VRAM; en 8 GB probablemente quepa con cuantización a 8 bits o 4 bits, no disponible en el repo como artefacto publicado.
- Opciones de despliegue: es un modelo de clasificación, no de generación, por lo que no se sirve con vLLM ni llama.cpp en el sentido habitual; el autor ofrece un paquete propio `mia2` basado en PyTorch y Transformers. Se puede desplegar como servicio FastAPI propio o con cualquier servidor de inferencia que soporte `AutoModelForSequenceClassification`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
No se han encontrado modelos directamente comparables en la información proporcionada (clasificadores de sentimiento binario en chino sobre backbone Qwen). Como referencias de la misma categoría, se pueden considerar los modelos de clasificación de sentimiento en chino disponibles en el Hub (por ejemplo, variantes de BERT/RoBERTa en chino), pero no se dispone de sus resultados en este contexto para comparar.

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| leafiy/mia2 | 1,88 mil millones | limitado a 512 caracteres | 98,00 % en 4.898 reseñas; 81,25 % en 1.408 textos diversos | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3.5-2B (base) | 2 mil millones aprox. | no disponible | no disponible | no disponible en la ficha | Hugging Face |
| Otros clasificadores de sentimiento en chino | no disponible | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias
- El propio autor reconoce que las puntuaciones no están calibradas: un 0,9 no equivale al 90 % de probabilidad. Hay que tratarlas como ordenación, no como probabilidad.
- Desempeño muy dependiente del dominio: 98,00 % en reseñas de los dominios de entrenamiento frente a 81,25 % en textos diversos. Conviene re-evaluar antes de moverlo a otros dominios.
- Solo entiende chino. Otros idiomas no están soportados de forma documentada.
- Truncado a 512 caracteres: un texto largo se clasifica solo por su prefijo, con la consiguiente pérdida de información.
- Sesgo de prevalencia: el 92,94 % de los ejemplos de evaluación son positivos, por lo que el modelo puede favorecer la etiqueta positiva. Hay que vigilar la tasa de falsos positivos.
- Clasificación sin contexto: cada texto se decide por sí solo; no hay memoria de conversaciones previas ni del histórico del usuario.
- Licencia Apache 2.0, por lo que permite uso comercial, pero el aviso de peso de la comunidad no está validado: el modelo tiene 0 descargas y 0 likes y no hay auditoría externa de su funcionamiento.
- Dependencias de versión: el ejemplo se validó con PyTorch 2.14.0 (CUDA 13.0) y Transformers 5.17.0; otras combinaciones no han sido probadas.
- No dispone de controles de seguridad de contenido, filtrado de datos personales ni mecanismos antialucinación; su salida es una etiqueta, pero la decisión automatizada a partir de ella puede ser errónea.

## Enlaces
- Hugging Face: https://huggingface.co/leafiy/mia2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Ficha del usuario: https://huggingface.co/leafiy
- Otros enlaces (papers, blogs, repos, demos): no disponibles en la información proporcionada.
