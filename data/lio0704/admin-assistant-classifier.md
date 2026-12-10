# Lio0704/admin-assistant-classifier

## Resumen

El modelo `admin-assistant-classifier` es un clasificador de texto basado en `distilbert-base-multilingual-cased` afinado para encaminar preguntas de estudiantes internacionales en Francia hacia una de siete categorías administrativas. Lo desarrolla el equipo formado por Norelle Chy-Glasscock, Isabelle Liew Yu Chen, Thien-Anh Nguyen y Lio Suchet-Wang como proyecto de la asignatura Business Data Science (AIDAMS), y actúa como la etapa de enrutamiento de un asistente administrativo publicado en Hugging Face Spaces.

El problema que resuelve es concreto: distinguir entre consultas generales, que pueden responderse automáticamente mediante un pipeline RAG sobre páginas oficiales francesas, y consultas de caso personal (`personal_case`), que deben derivarse a la prefectura o a la oficina internacional del centro educativo. Con 135,3 millones de parámetros y una longitud máxima de entrenamiento de 64 tokens, el modelo compite en precisión con un LLM de 3B parámetros (Qwen2.5-3B-Instruct) siendo unas 45 veces más pequeño, lo que lo hace adecuado para un despliegue de bajo coste.

Su relevancia es la de un caso práctico de destilación aplicada a una tarea de clasificación estrecha: demuestra que para un dominio acotado y un conjunto de etiquetas cerrado, un encoder pequeño afinado puede igualar a un LLM generativo en exactitud y superarlo en la detección de la clase crítica, a una fracción del coste computacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilado de BERT) |
| Parametros totales | 135.330.055 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 64 tokens (longitud máxima usada en entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés y francés (según model card) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La base es DistilBERT multilingüe con casing, un encoder transformer de 6 capas destilado de BERT que conserva aproximadamente el 97 % del rendimiento de su modelo profesor con cerca de la mitad de parámetros. Sobre esta base se añade una cabeza de clasificación de 7 clases. El modelo se afinó durante 8 épocas, con batch size 16, learning rate 5e-5 y longitud máxima de 64 tokens.

Los datos de entrenamiento son 406 preguntas en inglés y francés escritas para imitar consultas reales de estudiantes (registro formal e informal, con erratas y franglais). Un primer borrador se generó con una herramienta de IA y cada etiqueta fue revisada y corregida manualmente por el equipo. El 20 % de las preguntas se reservó antes del entrenamiento, estratificado por categoría con semilla 0, eliminando previamente las que aparecían también en la evaluación del RAG. No se documenta el uso de RLHF ni DPO, algo esperable en una tarea de clasificación supervisada.

## Capacidades

- Clasificación de texto en 7 categorías administrativas: `visa_residence`, `housing`, `banking`, `health_insurance`, `work`, `daily_life` y `personal_case`.
- Detección de consultas de caso personal para derivación a atención humana (prefectura u oficina internacional).
- Procesamiento bilingüe inglés-francés, incluyendo texto informal, con erratas y mezcla de idiomas (franglais).
- Salida de etiqueta con puntuación de confianza (por ejemplo, `personal_case` con 0,97 en el ejemplo de la model card).
- Integración directa con el pipeline `text-classification` de transformers y compatibilidad con text-embeddings-inference y endpoints.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento; es un clasificador puro.

## Casos de uso

- Enrutamiento de consultas en un asistente administrativo: el modelo recibe cada pregunta del estudiante y decide si se responde con RAG sobre páginas oficiales o se deriva a un humano, lo que reduce la carga del personal en las consultas repetitivas.
- Triaje en oficinas internacionales universitarias: clasificar el correo entrante por temática (visado, vivienda, banca, seguro de salud, trabajo, vida diaria) para asignarlo al servicio correspondiente.
- Filtro previo a un LLM generativo: usar el clasificador como primera etapa barata que descarta o etiqueta consultas antes de invocar un modelo mayor, reduciendo coste por consulta en producción.
- Detección de casos sensibles: identificar consultas sobre denegaciones, recursos o resultados de expedientes propios para activar un protocolo de derivación con aviso legal.
- Clasificación por lotes de históricos de preguntas: procesar volúmenes de consultas archivadas para analizar qué temas generan más dudas entre estudiantes internacionales.
- Prototipado rápido en entornos con pocos recursos: al pesar unos 0,5 GB, puede desplegarse en CPU o en GPU de gama baja para demos y pruebas de concepto.

## Benchmarks y rendimiento

| Modelo | Exactitud en 81 preguntas reservadas | Exactitud en 14 preguntas informales escritas a mano |
|---|---|---|
| DistilBERT sin afinar | 13,6 % | no disponible |
| Qwen2.5-3B-Instruct, prompt simple | 82,7 % | 86 % |
| Este modelo | 82,7 % | 86 % |

Validación cruzada de 5 folds (324 preguntas de entrenamiento, estratificada; cada fold entrena con ~259 preguntas):

| Métrica | Este modelo | Qwen2.5-3B-Instruct, prompt simple |
|---|---|---|
| Exactitud, media ± desviación | 81,8 % ± 4,9 % | 78,4 % ± 5,7 % |
| Preguntas `personal_case` detectadas | 41/46 | 28/46 |
| Preguntas generales enviadas erróneamente a humano | 11/278 | 9/278 |

El modelo acierta en 4 de los 5 folds frente al LLM y detecta 11 de 12 preguntas `personal_case` reservadas frente a 9 del LLM. La matriz de confusión y el detalle de errores están en el cuaderno del repositorio de GitHub.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (135 M de parámetros); en fp16, alrededor de 0,3 GB.
- GPU recomendadas: cualquiera con al menos 2 GB de memoria; funciona también en CPU para volúmenes moderados.
- Cabe en cualquier GPU de consumo (GTX 1050, RTX 3060, RTX 4090) e incluso en entornos sin GPU.
- Opciones de despliegue: pipeline de transformers, text-embeddings-inference, endpoints de Hugging Face, o exportación a ONNX para latencia baja.
- Latencia y throughput: no se han publicado mediciones; por el tamaño del modelo y la longitud máxima de 64 tokens, se espera latencia de milisegundos por consulta en GPU y de decenas de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Exactitud (81 preguntas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| admin-assistant-classifier | 135 M | 64 tokens | 82,7 % | no disponible | Hugging Face |
| Qwen2.5-3B-Instruct (prompt simple) | 3 B | 32 768 tokens (típico) | 82,7 % | no disponible en la información | Hugging Face |
| distilbert-base-multilingual-cased sin afinar | 135 M | 512 tokens | 13,6 % | no disponible en la información | Hugging Face |

La comparación relevante es con el LLM de 3B: misma exactitud en el conjunto reservado, menor en validación cruzada, mejor detección de la clase crítica y un tamaño unas 45 veces menor. Frente al DistilBERT base sin afinar, la mejora es de 69 puntos porcentuales, lo que confirma que la ganancia proviene del ajuste fino sobre el dominio.

## Limitaciones y advertencias

- Entrenado con unas 400 preguntas escritas por el equipo, no con tráfico real de usuarios; el rendimiento en producción puede degradarse.
- Las preguntas fuera de alcance (otros países, mascotas, restaurantes) no tienen categoría propia y se fuerzan a una de las 7 etiquetas, generando clasificaciones erróneas silenciosas.
- Longitud máxima de 64 tokens: consultas largas se truncan y pueden perder información relevante para la clasificación.
- Solo cubre inglés y francés; preguntas en otros idiomas no están soportadas.
- Es una etapa de enrutamiento de un proyecto estudiantil, no asesoramiento legal ni administrativo; los casos personales deben derivarse siempre a un profesional.
- Licencia no especificada: no se puede confirmar el uso comercial sin consultar al autor.
- Riesgo de sesgo derivado de la generación inicial de datos con IA y de la composición limitada del conjunto de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lio0704/admin-assistant-classifier
- Demo (Space): https://huggingface.co/spaces/Lio0704/admin-assistant-intl-students
- Repositorio con código, datos y evaluación: https://github.com/Isabelle333/BusinessData_Admin_Assistant
- Modelo base: https://huggingface.co/distilbert/distilbert-base-multilingual-cased
