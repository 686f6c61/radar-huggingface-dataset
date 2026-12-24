# AlmarCode/abaya-comments-classifier

## Resumen
Abaya Comments Classifier es un modelo de clasificación de texto en cuatro clases (Positive, Negative, Neutral e Inappropriate) para comentarios de clientes en árabe e inglés, orientado a tiendas de abayas y comercio electrónico. Lo desarrolla AlmarCode y se publica en Hugging Face con la librería Keras.

El modelo no entrena un transformer desde cero: congela el encoder multilingüe `cardiffnlp/twitter-xlm-roberta-base-sentiment` (768 dimensiones por subpalabra) y añade una cabeza propia en Keras con 435.012 pesos entrenables (`Dropout(0.3)`, `Bidirectional(LSTM(64))`, `GlobalMaxPooling1D`, `Dense(64)`, `Dropout(0.5)` y `Dense(4, softmax)`). Se entrenó sobre 25.444 comentarios del dataset `AlmarCode/abaya-comments` y reporta un 91,9 % de precisión en un conjunto de test de 160 comentarios y un 80 % en un conjunto "hard" de 80 comentarios coloquiales.

Su relevancia práctica es acotada pero clara: ofrece un pipeline listo para moderación y análisis de opiniones de reseñas en árabe dialectal, un idioma con pocos clasificadores específicos de dominio, con un umbral operativo de confianza (<60 %) para revisión humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder XLM-RoBERTa congelado + cabeza Keras: Bidirectional(LSTM(64)) + GlobalMaxPooling1D + Dense(64) + Dense(4, softmax) |
| Parametros totales | no disponible (pesos entrenables de la cabeza: 435.012; el encoder base XLM-RoBERTa no se cuantifica en la ficha) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible para el transformer; el pipeline divide comentarios de más de 32 word pieces en segmentos solapados |
| Tipos de cuantizacion | no disponible (formato nativo Keras; no se documentan variantes cuantizadas) |
| Idiomas soportados | Árabe y inglés (`ar`, `en`) |
| Licencia | other (la model card advierte de que el encoder base no declara licencia y recomienda verificarla antes de uso comercial) |
| Formato de pesos | `.keras` (`abaya_comments_model.keras`) con `classes.json`, `predict.py` y notebook de entrenamiento |

## Arquitectura y entrenamiento
El flujo de preprocesado elimina enlaces, menciones y signos diacríticos árabes (`tashkeel`), y reduce letras repetidas. Cada comentario se tokeniza y pasa por el encoder XLM-RoBERTa congelado, que produce vectores de 768 dimensiones por subpalabra. Sobre esa secuencia se aplica una LSTM bidireccional de 64 unidades y un pooling global máximo, seguidos de una capa densa de 64 unidades y la capa de salida de 4 clases con softmax. La cabeza suma 435.012 pesos entrenables.

Para comentarios que superan las 32 subpalabras, `predict.py` aplica un troceado en segmentos solapados; si cualquiera de los segmentos se etiqueta como insulto, el comentario completo se marca como `Inappropriate`. El entrenamiento usó 25.444 comentarios del dataset publicado, del cual se eliminaron posteriormente 652 filas de insultos que contenían nombres propios o marcado. No se documenta el uso de RLHF, DPO ni técnicas de alineación adicionales. Las etiquetas operativas distinguen entre crítica dura al producto (clase `Negative`) e insulto a persona o tienda (`Inappropriate`).

## Capacidades
- Clasificación de comentarios de cliente en cuatro categorías: `Positive`, `Negative`, `Neutral` e `Inappropriate`, en árabe e inglés.
- Detección de lenguaje ofensivo dirigido a personas o a la tienda, con normalización de insultos en comentarios largos mediante segmentación solapada.
- Distinción entre crítica severa de producto (por ejemplo, "القماش زبالة") y ataque personal, que es una decisión de etiquetado explícita del modelo.
- Tratamiento de preguntas y opiniones mixtas bajo la etiqueta `Neutral`.
- Salida de probabilidades por clase (softmax), apta para aplicar un umbral de confianza operativo.
- Sin soporte documentado de tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio.
- Sin modo de razonamiento explícito ni etiquetas think.

## Casos de uso
- Moderación automática de reseñas en tiendas de abayas: el modelo filtra insultos a la tienda o a otros clientes con un pipeline de 4 clases, y solo envía a revisión humana los casos con confianza inferior al 60 %.
- Enrutamiento de atención al cliente: las reseñas `Negative` se escalan a soporte; las `Neutral` que contienen preguntas (por ejemplo, disponibilidad de talla) se derivan a ventas o FAQ.
- Análisis de sentimiento de producto a escala: agregar puntuaciones `Positive`/`Negative` por modelo de abaya y detectar caídas de satisfacción por lote o temporada.
- Monitorización de redes y catálogo: el pipeline preprocesa enlaces y menciones, de modo que puede aplicarse a comentarios importados de canales sociales sin limpieza manual previa.
- Priorización de incidencias logísticas: comentarios `Negative` que mencionan roturas o defectos se etiquetan para abrir tickets de devolución automáticos.
- Investigación sobre árabe dialectal en e-commerce: el modelo y el dataset `AlmarCode/abaya-comments` sirven como línea base reproducible para comparar clasificadores multietiqueta o de ofensividad en dominios de moda.
- Clasificación de incidencias en inglés y árabe con un único modelo: útil en tiendas con clientela mixta que publica reseñas en ambos idiomas.
- Precribado de conjuntos de datos: filtrar `Inappropriate` antes de destinar reseñas a modelos generativos o a análisis de opinión más costosos.

## Benchmarks y rendimiento

| Conjunto | Comentarios | Precisión (accuracy) |
|---|---|---|
| `test` (comentarios de tienda de abayas) | 160 | 91,9 % |
| `test_hard` (expresiones coloquiales más difíciles) | 80 | 80 % |

Detección de ofensividad agregada sobre ambos conjuntos: 58 de 60 comentarios `Inappropriate` detectados (falsos negativos: 2 de 60) y 4 de 180 comentarios no ofensivos rechazados erróneamente como `Inappropriate`. No se publican métricas por clase (precisión, recall, F1), matrices de confusión ni comparaciones con otros modelos.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la documentación. El encoder XLM-RoBERTa base congelado ronda los 278 millones de parámetros, por lo que la huella en FP32 es de aproximadamente 1,1 GB más activaciones de la LSTM, aunque el autor no publica medidas.
- GPU recomendadas: no disponibles. Al ser un modelo de ~0,3 B de parámetros, es viable tanto en GPU consumer (RTX 3060 en adelante) como en CPU para lotes de clasificación.
- Cabe en GPU consumer: probablemente sí según el tamaño de la parte base, pero no está verificado por el autor.
- Despliegue: el autor solo documenta ejecución local con `python predict.py` y `requirements.txt` (entorno Keras). No hay instrucciones para vLLM, llama.cpp, Ollama ni TGI, y no hay formato GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Abaya Comments Classifier (este modelo) | no disponible (cabeza: 435.012) | no disponible (segmentado a 32 word pieces) | 91,9 % en test (160), 80 % en test_hard (80) | other, con advertencia sobre el encoder base | Hugging Face, librería Keras |
| cardiffnlp/twitter-xlm-roberta-base-sentiment (base) | no disponible | no disponible | no evaluado en el dominio | no declara licencia en su página | Hugging Face, uso como encoder congelado |
| Clasificadores de sentimiento árabe de terceros | no disponible | no disponible | no disponibles en la información proporcionada | no disponible | no disponible |

La comparativa cuantitativa con alternativas del mismo tamaño o tarea no está disponible en la información proporcionada.

## Limitaciones y advertencias
- Los conjuntos de test son manuales, no proceden de clientes reales; el rendimiento en producción puede diferir del 91,9 % reportado.
- Errores documentados en expresiones coloquiales y en dobles negaciones (por ejemplo, "ما ندمت"), que bajan la precisión al 80 % en el conjunto difícil.
- Umbral operativo recomendado: revisar manualmente cualquier comentario con confianza inferior al 60 %.
- La licencia es `other` y la model card avisa de que `cardiffnlp/twitter-xlm-roberta-base-sentiment` no declara licencia; verificar antes de uso comercial.
- El pipeline trunca/segmenta a 32 subpalabras, lo que puede perder matiz en comentarios muy largos aunque el autor mitiga el caso de insultos con segmentación solapada.
- Sesgos: entrenado con comentarios de un dominio concreto (tienda de abayas), por lo que su comportamiento fuera de ese dominio no está medido. No se documentan sesgos demográficos ni evaluación por subgrupos.
- Riesgo de alucinación: no aplica como modelo generativo, pero sí de falsos positivos en `Inappropriate`: 4 de 180 comentarios no ofensivos fueron marcados erróneamente.
- Un solo idioma no europeo (árabe) y no se documentan variantes dialectales específicas más allá de un test "hard" de coloquial.
- Repositorio recién creado (0 descargas, 0 likes) y sin resultados de benchmarks independientes.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/AlmarCode/abaya-comments-classifier
- Dataset: https://huggingface.co/datasets/AlmarCode/abaya-comments
- Demo en Spaces: https://huggingface.co/spaces/Eng-Ali/arabic-sentiment-analysis
- Encoder base: https://huggingface.co/cardiffnlp/twitter-xlm-roberta-base-sentiment
