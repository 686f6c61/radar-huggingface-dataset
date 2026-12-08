# alessiodicomo/posta-smistata-distilbert-it

## Resumen

posta-smistata-distilbert-it es un modelo de clasificación de texto en italiano, desarrollado por alessiodicomo, que asigna correos electrónicos empresariales a una de diez categorías operativas: `preventivo`, `ordine`, `reclamo`, `amministrazione`, `appuntamento`, `assistenza`, `fornitore`, `candidatura`, `spam` e `informazioni`. El modelo parte de osiria/distilbert-base-italian-cased, un DistilBERT en italiano con 67,16 millones de parámetros, y se ha afinado sobre el conjunto de datos alessiodicomo/posta-pmi-it, compuesto por 2.400 correos sintéticos generados con modelos de frases y 400 correos adicionales escritos localmente con Qwen2.5-3B.

El problema que aborda es concreto: el triaje automático de la bandeja de entrada de una pequeña o mediana empresa italiana, donde la clasificación manual consume tiempo y es propensa a errores. La relevancia del modelo no reside en su tamaño ni en su rendimiento bruto, sino en la honestidad metodológica de su model card: el autor publica resultados sobre un conjunto de 50 correos escritos a mano, no sobre el test sintético, y muestra que una línea base de TF-IDF con regresión logística supera al transformer en ese escenario realista (86% frente a 78%).

Se trata, por tanto, de un modelo pequeño, de licencia Apache 2.0, orientado a una tarea de nicho y con un contexto de 512 tokens propio de la arquitectura BERT. Su valor es más educativo y de referencia para pipelines de clasificación de correo en italiano que de producción a gran escala, y el propio autor lo advierte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilado de BERT) |
| Parametros totales | 67.163.146 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (límite arquitectónico de BERT; entrenamiento con longitud máxima de 192) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16; admite cuantización estándar vía herramientas externas) |
| Idiomas soportados | italiano (it) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un DistilBERT, es decir, un transformer encoder de 6 capas destilado de BERT-base, con 67,16 millones de parámetros y vocabulario en italiano con distinción de mayúsculas y minúsculas (cased) heredado de osiria/distilbert-base-italian-cased. La cabeza de clasificación se ha reentrenado para diez clases. El entrenamiento se realizó durante 3 épocas, con learning rate 5e-5, batch de 16, warmup del 10%, longitud máxima de 192 tokens, precisión fp16 y semilla 123; según el autor, unas 30 segundos sobre una Tesla T4.

El conjunto de datos de afinamiento, alessiodicomo/posta-pmi-it, contiene 2.400 correos sintéticos generados con modelos de frases más 400 correos escritos por Qwen2.5-3B en local. No se menciona el uso de RLHF ni DPO, algo esperable en un modelo de clasificación. La innovación técnica destacable no está en la arquitectura, sino en la metodología de evaluación: el autor descarta el test sintético (que alcanza el 100% con cualquier modelo porque comparte distribución con el entrenamiento) y publica resultados sobre 50 correos escritos a mano con estructuras y vocabulario ausentes en los datos de entrenamiento.

## Capacidades

- Clasificación de texto multietiqueta restringida a diez categorías fijas de correo empresarial italiano.
- Salida con probabilidades por clase y posibilidad de recuperar las tres mejores predicciones mediante `top_k=3` en el pipeline de Transformers.
- Procesamiento de entradas con el formato `Oggetto: <oggetto>\n<texto>`, aprovechando el asunto como señal adicional.
- Comprensión de correos en italiano con distinción de mayúsculas, adecuada para nombres propios y siglas.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agente.
- No dispone de modo de pensamiento, visión ni audio.
- Capacidad multilingüe limitada al italiano; no se ha entrenado ni evaluado en otras lenguas.

## Casos de uso

- Triaje de bandeja de entrada en una pyme italiana: el modelo clasifica cada correo entrante en una de las diez categorías y permite enrutarlo automáticamente al departamento correspondiente (comercial, administración, asistencia técnica), reduciendo el tiempo de gestión manual.
- Priorización de reclamaciones y asistencia: al identificar las clases `reclamo` y `assistenza`, el sistema puede elevar la prioridad de esos correos en la cola de atención y activar alertas al equipo de soporte.
- Filtrado de spam y fraude en correo corporativo: la clase `spam` combinada con las reglas legibles del repositorio GitHub (enlaces sospechosos, peticiones de contraseña, transferencias a IBAN nuevos) permite una primera capa de defensa sin depender solo del modelo.
- Enrutamiento de candidaturas: los correos con currículum se clasifican como `candidatura` y se derivan al sistema de recursos humanos o a un buzón específico, evitando que se mezclen con consultas comerciales.
- Gestión de proveedores y pedidos: las clases `fornitore` y `ordine` permiten separar la correspondencia de compras y suministros del resto, facilitando la conciliación con el ERP o el sistema de facturación.
- Clasificación de solicitudes de presupuesto: los correos `preventivo` se agrupan para que el equipo comercial responda con plantillas y plazos definidos, midiendo además el volumen de oportunidades entrantes.
- Base para un clasificador propio: dado su tamaño reducido y su licencia Apache 2.0, sirve como punto de partida para afinar con los correos reales anonimizados de una empresa, tal y como recomienda el propio autor.

## Benchmarks y rendimiento

| Modelo | Correos escritos a mano (media de 3 ejecuciones) |
|---|---|
| DistilBERT, solo modelos de frases | 72,7% |
| DistilBERT, + correos de Qwen2.5-3B (este modelo) | 74,7% de media; 78% en la ejecución publicada, F1 macro 0,79 |
| TF-IDF palabras y caracteres + regresión logística, + correos de Qwen | 86% |

El test sintético, según el autor, alcanza el 100% con cualquier modelo y no aporta información útil. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (67 millones de parámetros, unos 270 MB de pesos) y alrededor de 0,5 GB contando activaciones y overhead del runtime.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor entrenó y evaluó sobre una Tesla T4.
- Cabe holgadamente en GPU de consumo: GTX 1650, RTX 3050, RTX 4060, RTX 4090, entre otras; también funciona en CPU con latencias de decenas de milisegundos por correo.
- Opciones de despliegue: pipeline de Transformers, Text Generation Inference no aplica (es clasificación), vLLM no es la opción natural para este tamaño, llama.cpp y Ollama no soportan de forma estándar cabezas de clasificación DistilBERT; las vías realistas son Transformers, ONNX Runtime, TorchServe o un servicio FastAPI ligero.
- Latencia y throughput: no se han publicado cifras concretas; el entrenamiento completo en T4 tarda unos 30 segundos, lo que da una idea del reducido coste computacional.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| posta-smistata-distilbert-it | 67,16 M | 512 tokens | 78% en 50 correos manuales, F1 macro 0,79 | Apache 2.0 | Hugging Face |
| alessiodicomo/posta-smistata-tfidf-it | no aplica (TF-IDF + regresión logística) | no aplica | 86% en 50 correos manuales | no disponible en la información | Hugging Face |
| osiria/distilbert-base-italian-cased | 67 M | 512 tokens | no disponible (modelo base sin afinar para esta tarea) | no disponible en la información | Hugging Face |

No se dispone de datos de otros clasificadores de correo en italiano comparables en la información proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sintéticos: no contiene correos reales, por lo que su generalización a bandejas de entrada reales está por validar.
- El propio autor reconoce que una línea base de TF-IDF con regresión logística supera al modelo (86% frente a 78%) en el conjunto de evaluación manual; la variedad de los datos importa más que el tamaño del modelo.
- Errores típicos documentados: peticiones breves y coloquiales clasificadas erróneamente como `informazioni` (por ejemplo, consultas sobre disponibilidad de cita) y problemas de acceso clasificados como `spam`.
- Categorías diseñadas para comercio, servicios y artesanía; no cubren otros dominios empresariales sin reentrenamiento.
- Contexto máximo de 512 tokens y entrenamiento con longitud máxima de 192: los correos largos se truncan y pierden información.
- Solo italiano; no se ha evaluado en otras lenguas.
- Riesgo de alucinación no aplica en sentido estricto (es clasificación, no generación), pero sí de falsos positivos y negativos en las diez clases.
- Licencia Apache 2.0: permite uso comercial, pero el autor recomienda afinar con correos reales anonimizados antes de llevarlo a producción.
- Sin descargas ni likes en el momento de la consulta, lo que implica ausencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alessiodicomo/posta-smistata-distilbert-it
- Conjunto de datos: https://huggingface.co/datasets/alessiodicomo/posta-pmi-it
- Modelo base: https://huggingface.co/osiria/distilbert-base-italian-cased
- Línea base TF-IDF: https://huggingface.co/alessiodicomo/posta-smistata-tfidf-it
- Repositorio GitHub (código, generador de datos y comparativa): https://github.com/alessiodicomo/posta-smistata
