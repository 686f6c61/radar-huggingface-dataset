# CobuildX-AI/cbx-indim-intent-classifier-32M

## Resumen

cbx-indim-intent-classifier-32M es un clasificador de intenciones para peticiones de estilo asistente de voz en siete idiomas de la India (hindi, bengalí, tamil, telugu, kannada, malayo y urdu). Lo desarrolla CobuildX-AI (Cobuild Tech Private Limited) y está construido a partir de InDIM-small, un modelo de 32 millones de parámetros, afinado sobre el conjunto de datos MASSIVE de Amazon Science. Dada una petición corta como "pon una alarma para mañana a las siete", devuelve una de las 60 intenciones de MASSIVE (por ejemplo, `alarm_set`).

La relevancia del modelo está en su relación tamaño-rendimiento: con 31,5 millones de parámetros iguala en precisión a mmBERT-base (307M) y supera en 1,0 punto a mmBERT-small (140M) en todos los idiomas evaluados. Está pensado para ejecutarse en CPU en pocos milisegundos, lo que lo hace apto para enrutado de peticiones en asistentes de voz o chat con presupuesto de cómputo muy ajustado.

La arquitectura es ModernBERT según las etiquetas del repositorio, con pesos en safetensors y una exportación ONNX en fp32. El modelo lee como máximo 96 tokens y está entrenado exclusivamente con texto en escritura nativa, no con transliteraciones ni mezcla de códigos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 31.514.556 (32M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 96 tokens de entrada (el texto más largo se trunca) |
| Tipos de cuantizacion | fp32, fp16 (misma precisión que fp32), int8 dinámica PyTorch (pierde 0,3 puntos); ONNX solo se distribuye en fp32 |
| Idiomas soportados | hi, bn, ta, te, kn, ml, ur (hindi, bengalí, tamil, telugu, kannada, malayo, urdu) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (fp32) |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT de 32M de parámetros, tomado como base de InDIM-small y afinado mediante fine-tuning plano con entropía cruzada sobre el split de entrenamiento de MASSIVE para los mismos siete idiomas. El entrenamiento usó 10 épocas con parada temprana sobre validación y una tasa de aprendizaje de 4e-4. No se menciona uso de RLHF ni DPO; es un ajuste supervisado de clasificación.

El conjunto MASSIVE (FitzGerald et al., 2022) contiene peticiones de asistente de voz traducidas profesionalmente desde el inglés y escritas en escritura nativa. La innovación principal no es arquitectónica sino de eficiencia: el modelo demuestra que un encoder de 32M puede igualar a encoders de 140M y 307M en esta tarea, con latencias de CPU de 5,6 ms para una petición de 12 tokens y 12,9 ms para una entrada larga de unas 60 palabras en un Intel i7-10700 con 8 hilos. La exportación ONNX en fp32 reproduce las mismas decisiones que PyTorch en 1.000 de 1.000 textos de prueba.

## Capacidades

- Clasificación de texto en 60 intenciones de asistente de voz agrupadas por escenario: `alarm_*`, `audio_volume_*`, `calendar_*`, `cooking_*`, `datetime_*`, `email_*`, `general_*`, `iot_*`, `lists_*`, `music_*`, `news_query`, `play_*`, `qa_*`, `recommendation_*`, `social_*`, `takeaway_*`, `transport_*`, `weather_query`.
- Clasificación multilingüe en un único modelo para los siete idiomas, sin necesidad de seleccionar cabecera por idioma.
- Entrada por lotes: el método `classify` acepta un texto o una lista de textos.
- Inferencia en CPU y GPU, con soporte de PyTorch y ONNX Runtime.
- Indicación de truncamiento en la salida (`"truncated": True`) cuando la entrada supera los 96 tokens.
- No soporta tool calling, agentes, visión, audio ni generación de texto; es exclusivamente un clasificador.

## Casos de uso

- Enrutado de peticiones en asistentes de voz: el modelo recibe la transcripción corta del usuario y devuelve la intención (`alarm_set`, `weather_query`, etc.) para despachar al manejador correspondiente; sus 5,6 ms de latencia en CPU permiten incluirlo en el bucle de respuesta sin afectar la experiencia.
- Asistentes de chat multilingües para el mercado indio: un único checkpoint cubre siete idiomas, lo que simplifica el despliegue frente a mantener siete clasificadores separados.
- Automatización de domótica: las intenciones `iot_*` (por ejemplo, `iot_hue_lightoff`) permiten mapear órdenes de voz a comandos de dispositivos sin un modelo grande.
- Enrutado previo en pipelines RAG o de agentes: usar el clasificador como primera etapa de bajo coste para decidir qué herramienta o base de conocimiento consultar, reservando el modelo generativo para la respuesta final.
- Procesamiento por lotes de registros de interacciones: clasificar grandes volúmenes de transcripciones para analítica de intenciones y priorización de casos, aprovechando el modo de lista y la latencia baja.
- Filtrado y escalado en atención al cliente: detectar la intención de la consulta entrante y derivarla al departamento adecuado, con umbral de confianza para enviar los casos dudosos a revisión humana.
- Despliegue en dispositivos con recursos limitados: al caber en CPU y en fp16 sin pérdida de precisión, puede ejecutarse en servidores modestos o en el borde sin GPU.

## Benchmarks y rendimiento

Conjunto de test de MASSIVE, 20.818 peticiones (2.974 por idioma), un modelo para los siete idiomas. Media de 3 ejecuciones de entrenamiento ± desviación típica.

| Modelo | Parámetros | Accuracy | Macro F1 | bn | hi | kn | ml | ta | te | ur |
|---|---|---|---|---|---|---|---|---|---|---|
| InDIM-small (base de este modelo) | 32M | 85,2 ± 0,1 | 82,3 | 85,9 | 86,1 | 85,1 | 85,2 | 84,3 | 84,5 | 85,4 |
| mmBERT-small | 140M | 84,2 ± 0,0 | 81,2 | 84,3 | 85,3 | 83,7 | 84,5 | 83,2 | 83,8 | 84,4 |
| mmBERT-base | 307M | 85,0 ± 0,2 | 82,1 | 84,7 | 86,9 | 84,1 | 85,2 | 84,2 | 84,7 | 85,6 |
| IndicBERT v2 | 278M | 86,4 ± 0,1 | 83,5 | 87,0 | 87,7 | 85,9 | 86,7 | 85,4 | 86,3 | 85,9 |

El repositorio contiene la ejecución con mejor puntuación de validación: accuracy de test 85,25 y macro F1 de 82,83. InDIM-small iguala a mmBERT-base con una décima parte de parámetros y supera en 1,0 punto a mmBERT-small en todos los idiomas. IndicBERT v2 queda 1,2 puntos por encima con 9 veces más parámetros. En latencia de CPU, los clasificadores mmBERT-small y mmBERT-base tardaron aproximadamente 2,5 y 5 veces más que InDIM-small en la misma máquina.

## Requisitos de hardware

- VRAM estimada: despreciable; el modelo de 32M ocupa unos 126 MB en fp32 y unos 63 MB en fp16.
- GPU recomendadas: cualquier GPU moderna sirve; no necesita A100 ni H100. Una RTX 4090 o incluso una GPU integrada es suficiente.
- Cabe en cualquier GPU de consumo e incluso se ejecuta en CPU sin problema.
- Opciones de despliegue: PyTorch con el módulo `cbx_intent` incluido en el repositorio, ONNX Runtime (`onnx/model.onnx`), y compatibilidad declarada con text-embeddings-inference y endpoints.
- Latencia: 5,6 ms para una petición de 12 tokens y 12,9 ms para una entrada de unas 60 palabras en un Intel i7-10700 con 8 hilos y PyTorch fp32, una petición a la vez. Throughput no publicado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Accuracy (MASSIVE) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cbx-indim-intent-classifier-32M | 32M | 96 tokens | 85,2 | Apache-2.0 | Hugging Face |
| mmBERT-small | 140M | no disponible | 84,2 | no disponible | Hugging Face |
| mmBERT-base | 307M | no disponible | 85,0 | no disponible | Hugging Face |
| IndicBERT v2 | 278M | no disponible | 86,4 | no disponible | Hugging Face |

La ventaja competitiva del modelo es la eficiencia: iguala o supera a encoders entre 4 y 9 veces más grandes con una fracción del coste de inferencia. La contrapartida es un contexto muy corto (96 tokens) y un dominio cerrado de 60 intenciones.

## Limitaciones y advertencias

- Dominio cerrado: las 60 intenciones son las de un asistente de voz; las peticiones fuera de ese conjunto reciben igualmente una de las 60 etiquetas, porque no existe clase "otro". Hay que comprobar la puntuación superior y derivar las peticiones de baja confianza a otro flujo.
- Datos traducidos: el texto de MASSIVE procede de traducciones del inglés, por lo que puede diferir de cómo formulan las peticiones los hablantes nativos reales.
- Sin soporte de transliteración ni mezcla de códigos: las peticiones romanizadas ("kal subah 7 baje ka alarm laga do") no estuvieron en el entrenamiento y serán menos precisas.
- Solo siete idiomas: no se entrenó ni evaluó en otros idiomas.
- Contexto de 96 tokens: las entradas más largas se truncan y la salida lo indica.
- Riesgo de alucinación de etiqueta: al no haber clase de rechazo, el modelo siempre asigna una intención, lo que exige umbrales de confianza en producción.
- Uso previsto limitado: enrutado de peticiones corregible por el usuario o con fallback; no debe usarse para decisiones sobre personas sin revisión humana.
- Licencia Apache-2.0 para el modelo; los datos de entrenamiento y test (MASSIVE) son CC BY 4.0, con aviso en NOTICE.
- El modelo se entrega "tal cual", sin garantías; Cobuild Tech Private Limited no se responsabiliza de su uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CobuildX-AI/cbx-indim-intent-classifier-32M
- Modelo base InDIM-small: https://huggingface.co/CobuildX-AI/InDIM-small
- Conjunto de datos MASSIVE: https://huggingface.co/datasets/AmazonScience/massive
- Contacto del autor: hello@cobuildx.ai
