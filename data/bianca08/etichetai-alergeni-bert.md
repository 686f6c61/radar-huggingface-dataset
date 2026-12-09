# Bianca08/etichetai-alergeni-bert

## Resumen

EtichetAI-alergeni-bert es un modelo de clasificación de texto multietiqueta especializado en la detección de alérgenos en listas de ingredientes de productos alimentarios en rumano. Lo desarrolla Bianca08 como trabajo de licenciatura en la Universidad Titu Maiorescu, y parte del modelo base `dumitrescustefan/bert-base-romanian-cased-v1`, un BERT base adaptado al rumano. El modelo resuelve un problema concreto: dado el texto de una lista de ingredientes, determinar para cada uno de los 14 alérgenos regulados por el Reglamento (UE) 1169/2011 si el producto lo contiene o si puede contener trazas, generando 28 salidas binarias.

La relevancia práctica es alta en el ámbito de etiquetado alimentario y comercio electrónico: permite automatizar la clasificación de alérgenos a partir de datos abiertos como Open Food Facts, donde el etiquetado en rumano suele estar incompleto o estructurado de forma irregular. El modelo tiene 124.462.876 parámetros y se distribuye en formatos safetensors y ONNX, con licencia MIT, lo que facilita su integración en pipelines de producción sin restricciones comerciales.

Se trata de un modelo pequeño y especializado, no de propósito general: no genera texto ni razona, sino que emite puntuaciones por etiqueta que se convierten en decisiones binarias mediante umbrales calibrados incluidos en el repositorio (`praguri.json`). Su valor está en la relación entre coste computacional mínimo y una tarea de clasificación bien delimitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT base (transformer encoder), clasificación multietiqueta |
| Parametros totales | 124.462.876 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (BERT base, típicamente 512 tokens) |
| Tipos de cuantizacion | no disponible (repo incluye safetensors y ONNX) |
| Idiomas soportados | rumano (ro) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un BERT base con tokenizador cased adaptado al rumano (`dumitrescustefan/bert-base-romanian-cased-v1`), sobre el que se añade una cabeza de clasificación multietiqueta con 28 salidas: para cada uno de los 14 alérgenos del Reglamento (UE) 1169/2011, una etiqueta de "contiene" y otra de "puede contener trazas". El entrenamiento se realizó sobre aproximadamente 3.900 etiquetas en rumano extraídas de Open Food Facts (licencia ODbL), con una función de pérdida ponderada para compensar el desequilibrio entre clases, un aspecto crítico porque la mayoría de productos no contienen la mayoría de alérgenos.

Los umbrales de decisión no son fijos ni universales: se almacenan en el fichero `praguri.json` del repositorio, lo que permite ajustar la sensibilidad por etiqueta. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de ajuste fino adicionales más allá del entrenamiento supervisado. La innovación principal es la formulación del problema como 28 salidas binarias independientes con umbrales calibrados, en lugar de una clasificación multiclase única.

## Capacidades

- Clasificación multietiqueta de alérgenos en listas de ingredientes en rumano, con 28 salidas binarias (14 alérgenos × "contiene" / "puede contener trazas").
- Detección de alérgenos conforme al Reglamento (UE) 1169/2011.
- Procesamiento de texto de etiquetas alimentarias con formato libre y ruidoso, típico de Open Food Facts.
- Salida de probabilidades por etiqueta, lo que permite ajustar umbrales según el caso de uso.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No tiene capacidades de generación de texto, visión, audio ni modo de pensamiento.
- Capacidad multilingüe limitada al rumano; no se documenta soporte para otros idiomas.

## Casos de uso

- Enriquecimiento de bases de datos de productos: procesar listas de ingredientes de Open Food Facts en rumano y añadir campos estructurados de alérgenos (contiene / trazas) para mejorar la filtrabilidad y la búsqueda por restricciones alimentarias.
- Aplicaciones de compra para consumidores alérgicos: dado el texto de una etiqueta escaneada, mostrar de forma inmediata qué alérgenos contiene el producto y cuáles podrían estar presentes como trazas, usando los umbrales de `praguri.json` para priorizar recall.
- Moderación y control de calidad de catálogos de e-commerce: detectar fichas de producto con etiquetado de alérgenos incompleto o inconsistente antes de publicarlas, marcando las que requieren revisión manual.
- Investigación en seguridad alimentaria: analizar a escala la prevalencia de alérgenos y trazas en categorías de productos rumanos, con la ventaja de que el modelo es pequeño y se puede ejecutar en CPU sobre lotes grandes.
- Integración en pipelines de extracción documental: combinar OCR sobre fotografías de etiquetas con este clasificador para obtener una representación estructurada de alérgenos, usando el formato ONNX para despliegue ligero.
- Filtrado previo en sistemas de recomendación dietética: descartar productos incompatibles con alergias declaradas por el usuario antes de aplicar recomendaciones más costosas, gracias al bajo coste de inferencia del modelo.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| F1 micro (test, 491 productos) | 0,760 |
| Precision (test) | 0,735 |
| Recall (test) | 0,786 |

No se han publicado resultados comparativos con otros modelos en la información disponible. El conjunto de test consta de 491 productos según la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,5 GB (124 M de parámetros × 4 bytes), más overhead de activaciones y tokenizador.
- VRAM estimada en fp16: aproximadamente 0,25 GB; cuantizaciones de 8 bits reducirían aún más el consumo, aunque no se documentan formatos cuantizados en el repositorio.
- Cabe en cualquier GPU consumer, incluidas GTX 1650, RTX 3060 y superiores; también es viable en CPU para lotes moderados.
- Despliegue recomendado con ONNX Runtime (formato incluido en el repo), o con Transformers en PyTorch; también es compatible con servidores de inferencia como TGI o vLLM, aunque su tamaño no los hace necesarios.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, se espera un throughput alto en CPU y muy alto en GPU, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EtichetAI-alergeni-bert | 124,5 M | no disponible | Clasificación de alérgenos en rumano | MIT | Hugging Face |
| dumitrescustefan/bert-base-romanian-cased-v1 | ~124 M | no disponible | Modelo base rumano (MLM) | no disponible | Hugging Face |
| BERT base multilingüe | ~178 M | 512 tokens | Propósito general, requiere ajuste fino | Apache 2.0 | Hugging Face |

No se dispone de información sobre otros modelos especializados en clasificación de alérgenos en rumano para una comparación directa de rendimiento. La comparación con el modelo base es pertinente porque este último no está ajustado para la tarea y necesitaría un entrenamiento supervisado equivalente para alcanzar resultados comparables.

## Limitaciones y advertencias

- El modelo no sustituye la lectura de la etiqueta; la propia model card lo advierte explícitamente. Un falso negativo en alérgenos tiene consecuencias graves para la salud.
- El recall de 0,786 implica que aproximadamente una de cada cinco etiquetas positivas no se detecta en el conjunto de test; en producción conviene ajustar los umbrales hacia mayor recall y aceptar más falsos positivos.
- Entrenado únicamente con etiquetas en rumano de Open Food Facts; el rendimiento en otros idiomas o en formatos de etiqueta muy distintos no está validado.
- El dataset de entrenamiento (~3.900 etiquetas) es pequeño, lo que limita la generalización a categorías de producto poco representadas.
- Posible sesgo hacia los formatos y vocabulario de Open Food Facts, con degradación en etiquetas de otras fuentes o con OCR ruidoso.
- No se documentan evaluaciones de sesgo demográfico ni de robustez frente a texto adversario.
- Licencia MIT: permite uso comercial sin restricciones adicionales, pero el dataset de origen (Open Food Facts, ODbL) puede imponer obligaciones de atribución o compartición si se redistribuyen datos derivados.
- El repositorio tiene muy pocas descargas y ninguna validación externa; debe tratarse como un prototipo de investigación, no como un componente listo para producción sin evaluación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bianca08/etichetai-alergeni-bert
- Modelo base: https://huggingface.co/dumitrescustefan/bert-base-romanian-cased-v1
- Open Food Facts (dataset de origen): https://world.openfoodfacts.org
- Reglamento (UE) 1169/2011 sobre información alimentaria: https://eur-lex.europa.eu/eli/reg/2011/1169/oj
