# japan-opendata/ja-sentiment-v1

## Resumen

ja-sentiment-v1 es un clasificador de sentimiento en japones de tres clases (positivo, neutral, negativo) publicado por japan-opendata (Japan Open Data Lab) como parte de su serie de "componentes de modelos de IA en japones". Se construye sobre sbintuitions/modernbert-ja-130m, un encoder ModernBERT adaptado al japones, y devuelve probabilidades calibradas por clase, lo que permite usarlo directamente como score en pipelines de agregacion. Con 132,4 millones de parametros y un peso de repositorio de 1,1 GB, es un modelo compacto pensado para integrarse como pieza de clasificacion en sistemas de produccion, no como modelo generativo.

El modelo resuelve un problema acotado y bien delimitado: asignar polaridad a texto japones corto y medio (resenas de producto, opiniones de hosteleria, mensajes tipo red social, comentarios a soporte, valoraciones de apps). Su propuesta diferencial no es el tamano ni la arquitectura, sino la trazabilidad del dato: todo el corpus de entrenamiento es sintetico, generado con LLM de pesos abiertos con licencias Apache 2.0 y MIT, y verificado por un modelo independiente, evitando datasets de investigacion con restricciones (WRIME, chABSA) o recolecciones de resenas de procedencia dudosa.

Es relevante ahora por dos motivos. Primero, ofrece una licencia Apache 2.0 limpia para uso comercial, algo que no siempre ocurre en el ecosistema de clasificacion de sentimiento en japones. Segundo, publica cifras de evaluacion concretas (accuracy y Macro F1 de 0,9940 en test sellado de 5.000 ejemplos, ECE en torno a 0,005) junto con una comparacion honesta frente a christian-phu/bert-finetuned-japanese-sentiment, advirtiendo explicitamente de que las distribuciones de evaluacion no son equivalentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), base sbintuitions/modernbert-ja-130m |
| Parametros totales | 132.404.739 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | FP32 (ONNX, opset 17); no se incluye version INT8 |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |
| Tarea | text-classification (3 clases: negative / neutral / positive) |
| Tamano del repositorio | 1,1 GB |

## Arquitectura y entrenamiento

La arquitectura es un encoder ModernBERT afinado para clasificacion de secuencias, partiendo de sbintuitions/modernbert-ja-130m (licencia MIT), un modelo de 130 millones de parametros adaptado al japones. La cabeza de clasificacion produce tres logits que se normalizan a probabilidades; la correspondencia exacta de etiquetas se documenta en inference_config.json. El modelo no es generativo ni soporta tool calling: es un clasificador puro de polaridad.

El entrenamiento se realizo exclusivamente con datos sinteticos generados por LLM de pesos abiertos con licencias Apache 2.0 y MIT, y validados por un modelo independiente distinto del generador. El corpus cubre dominios variados (resenas de producto, hosteleria y alojamiento, textos breves estilo red social, comentarios a soporte, valoraciones de apps) e incorpora aproximadamente un 60% de casos dificiles: negaciones, valoraciones mixtas y quejas atenuadas. Una auditoria de 200 muestras aleatorias reporto una validez de etiqueta del 97,5% y una naturalidad del japones del 93,5%. No se emplearon WRIME (uso exclusivamente de investigacion), chABSA (CC BY-NC-SA) ni recolecciones de resenas de origen desconocido. No se documenta en la informacion disponible si hubo RLHF, DPO ni el numero exacto de tokens de entrenamiento.

## Capacidades

- Clasificacion de polaridad en tres clases (positivo, neutral, negativo) con salida de probabilidades por clase.
- Probabilidades calibradas: ECE en torno a 0,005, lo que permite usar el score directamente en agregaciones y umbrales.
- Manejo de casos dificiles: negaciones, valoraciones de doble filo y quejas atenuadas (aproximadamente 60% del corpus de entrenamiento).
- Cobertura de multiples dominios textuales: resenas, hosteleria, redes sociales, soporte y apps.
- Inferencia en CPU eficiente: aproximadamente 17,8 ms por ejemplo en un i7-11700F con la version ONNX FP32.
- Equivalencia PyTorch/ONNX: predicciones identicas entre ambas implementaciones en 200 ejemplos de dev y 200 de test sellado.
- No soporta generacion de texto, tool calling, agentes, vision ni audio.
- Capacidad multilingue: solo japones.

## Casos de uso

- Clasificacion masiva de resenas de producto: procesar lotes de opiniones en japones y agregar la proporcion de positivos, neutrales y negativos por producto o categoria; el bajo coste por inferencia (17,8 ms en CPU) permite ejecutarlo sobre volumenes grandes sin GPU.
- Triaje de tickets de soporte: asignar polaridad a los mensajes entrantes para enrutar primero los negativos a agentes humanos y detectar clientes en riesgo de abandono; las probabilidades calibradas permiten fijar umbrales de escalado con significado estadistico.
- Monitorizacion de reputacion en redes sociales: analizar menciones breves en japones y calcular series temporales de sentimiento; el modelo esta entrenado especificamente con textos cortos de estilo SNS.
- Analisis de encuestas de satisfaccion con respuesta libre: convertir comentarios abiertos en distribuciones de polaridad para informes agregados, usando la clase neutral para separar comentarios informativos de los valorativos.
- Analisis de resenas de hosteleria y restauracion: un dominio explicitamente cubierto en el entrenamiento, util para plataformas de reservas que necesitan resumir la percepcion de un establecimiento.
- Clasificacion de valoraciones de apps en tiendas: detectar caidas de sentimiento tras un lanzamiento y correlacionarlas con versiones o incidencias concretas.
- Filtrado previo en pipelines de moderacion o analitica: descartar o priorizar contenido segun polaridad antes de pasarlo a modelos mas caros, reduciendo coste computacional.

## Benchmarks y rendimiento

| Evaluacion | Metrica | ja-sentiment-v1 | christian-phu/bert-finetuned-japanese-sentiment |
|---|---|---|---|
| Test sellado (5.000 ejemplos, separacion por subtopico, evaluacion unica) | Accuracy / Macro F1 | 0,9940 | 0,6210 |
| Test sellado | Errores positivo-negativo | 2 de 5.000 | no disponible |
| Conjunto verificado manualmente (600 ejemplos, revision visual completa) | Accuracy | 0,9933 | 0,5750 |
| Conjunto verificado manualmente | Errores positivo-negativo | 0 | no disponible |
| Calibracion | ECE | aproximadamente 0,005 | no disponible |

Advertencia del autor: los conjuntos de evaluacion derivan de datos sinteticos y difieren en distribucion y en la definicion de "neutral" respecto a los datos reales de resenas con los que se entreno el modelo comparado. Las cifras deben leerse como grado de coincidencia con las etiquetas verificadas del autor, no como superioridad demostrada sobre resenas reales.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para los pesos (132,4 millones de parametros); en la practica cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU; funciona bien en CPU. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) acelera el throughput, aunque el cuello de botella no sera la memoria.
- Cabe en GPU consumer: si, con margen amplio en cualquier modelo con al menos 1-2 GB de VRAM.
- Opciones de despliegue: ONNX Runtime (version ONNX FP32 incluida), PyTorch con transformers, y servidores de inferencia compatibles con modelos de clasificacion (por ejemplo, Text Embeddings Inference no aplica; vLLM y llama.cpp no son adecuados para un encoder de clasificacion). El repositorio incluye examples/infer_sentiment.py con soporte dual PyTorch/ONNX.
- Latencia: aproximadamente 17,8 ms por ejemplo en CPU (i7-11700F) con ONNX FP32. Throughput en GPU no disponible en la informacion proporcionada.
- Cuantizacion INT8: no incluida en el repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ja-sentiment-v1 | 132,4 M | no disponible | Clasificacion de sentimiento 3 clases (ja) | Apache 2.0 | Hugging Face, Kaggle, demo en Spaces |
| christian-phu/bert-finetuned-japanese-sentiment | no disponible | no disponible | Clasificacion de sentimiento (ja) | no disponible | Hugging Face (referencia de comparacion del autor) |
| sbintuitions/modernbert-ja-130m | 130 M (aproximado) | no disponible | Modelo base encoder (ja) | MIT | Hugging Face |

La comparacion cuantitativa solo esta disponible frente a christian-phu/bert-finetuned-japanese-sentiment, y con la salvedad metodologica ya indicada. No se dispone de datos de otros clasificadores de sentimiento en japones en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenamiento exclusivamente sintetico: aunque la auditoria reporta 97,5% de validez de etiqueta y 93,5% de naturalidad, el modelo puede no generalizar igual de bien a jerga real, errores ortograficos, dialectos o textos muy informales no representados en el corpus generado.
- La definicion de "neutral" es la del autor y puede diferir de la de otros esquemas de anotacion; conviene revisar inference_config.json y validar con datos propios antes de produccion.
- Solo japones: no procesa otros idiomas de forma fiable.
- Riesgo de sesgo derivado del generador sintetico: los LLM que produjeron el corpus pueden introducir patrones estilisticos o sesgos de polaridad que el modelo aprenda.
- Las cifras de benchmarks proceden de conjuntos sinteticos y no deben extrapolarse sin validacion a resenas reales; el propio autor advierte de la no equivalencia con la evaluacion del modelo comparado.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base (MIT) y citar adecuadamente.
- No incluye version cuantizada INT8, lo que limita optimizaciones de latencia en entornos muy restringidos.
- Longitud maxima de contexto no documentada en la informacion disponible; para textos largos habra que truncar o segmentar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/japan-opendata/ja-sentiment-v1
- Pagina del modelo en el sitio del autor: https://jpopendata.jp/models/ja-sentiment-v1/
- Demo en navegador (Spaces): https://huggingface.co/spaces/japan-opendata/ja-sentiment-demo
- Version en Kaggle: https://www.kaggle.com/models/japanopendatalab/ja-sentiment-v1
- Perfil del autor en Hugging Face: https://huggingface.co/japan-opendata
- Modelo base: https://huggingface.co/sbintuitions/modernbert-ja-130m
- Modelo de comparacion: https://huggingface.co/christian-phu/bert-finetuned-japanese-sentiment
