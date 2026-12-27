# MMohamedAlZawqari/arabic-hotel-sentiment-bigru

## Resumen

`arabic-hotel-sentiment-bigru` es un clasificador binario de sentimiento para resenas de hoteles en arabe, desarrollado por MMohamedAlZawqari y publicado en Hugging Face. El modelo toma un texto en arabe (tanto arabe estandar moderno como dialectos) y lo etiqueta como positivo o negativo. Se trata de un modelo pequeno, de 2.614.433 parametros entrenables, construido sobre una arquitectura recurrente BiGRU con embeddings de 100 dimensiones y un vocabulario de 25.000 tokens.

El modelo se entrena sobre una version limpia del HARD (Hotel Arabic Reviews Dataset), con 103.362 resenas procedentes de Booking.com y un reparto estratificado 80/10/10. La relevancia practica reside en su coste de inferencia minimo (apto para CPU) y en unas metricas de test elevadas: 95,02 % de accuracy y F1, con un ROC-AUC de 0,9858 sobre 10.337 resenas de test.

Es un modelo de nicho, con 0 descargas y 1 like en el momento de la consulta, orientado a tareas de analisis de opinion en el dominio hotelero en arabe, no a proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BiGRU (red neuronal recurrente bidireccional) con pooling mean + max |
| Parametros totales | 2.614.433 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens (longitud maxima de resena durante el entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | arabe (ar), incluidos dialectos segun la model card |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria PyTorch) |

## Arquitectura y entrenamiento

La arquitectura es una red recurrente bidireccional con la siguiente secuencia: `Embedding(25.000 x 100) -> Dropout(0.3) -> BiGRU(96 x 2) -> Mean + Max Pooling -> Dropout(0.5) -> Linear(1)`. El vocabulario de 25.000 palabras se construyo unicamente con los datos de entrenamiento, y la entrada se trunca a 128 palabras. La salida es un unico logit lineal, lo que implica una tarea binaria con funcion de perdida Binary Cross-Entropy.

El entrenamiento usa AdamW (learning rate 0,002, weight decay 0,01), batch de 128, gradient clipping de 1,0, scheduler ReduceLROnPlateau y early stopping con paciencia de 3 epocas segun la perdida de validacion. La mejor epoca fue la 4 (perdida de validacion 0,1394, accuracy de validacion 95,27 %); en la epoca 5 la perdida de validacion subio a 0,1461, por lo que se restauraron los pesos de la epoca 4. No se emplearon tecnicas de RLHF ni DPO: es un entrenamiento supervisado clasico sobre etiquetas derivadas de la puntuacion por estrellas.

El dataset de origen es HARD (105.698 resenas de Booking.com). Tras eliminar resenas demasiado cortas (menos de dos palabras), etiquetas contradictorias y duplicados, quedan 103.362 ejemplos, balanceados al 50,2 % negativo y 49,8 % positivo. Las etiquetas se derivan de las estrellas: 1 y 2 estrellas se consideran negativas y 4 y 5 positivas; no hay resenas de 3 estrellas. El preprocesado elimina enlaces, correos, diacriticos y tatwil, normaliza variantes de letras arabes y conserva las palabras vacias para no perder la negacion.

## Capacidades

- Clasificacion binaria de sentimiento (positivo o negativo) sobre texto en arabe.
- Procesamiento de resenas de hoteles escritas en arabe estandar y en dialectos.
- Manejo de negacion en frases, gracias a la conservacion de palabras vacias como "لا" o "لم".
- Entrada truncada a 128 palabras, adecuada para resenas de longitud media (la media del dataset es de 23,97 palabras).
- Inferencia rapida y ligera sobre CPU.
- No dispone de generacion de texto, razonamiento multi-paso, tool calling, capacidades de agente, vision ni audio.
- No soporta otros idiomas distintos del arabe (los caracteres no arabes y las cifras se descartan en el preprocesado).

## Casos de uso

- Analisis de opinion masivo de resenas de Booking.com: clasificar lotes de miles de resenas en positivas y negativas para construir un panel de satisfaccion por hotel. El coste computacional es minimo al tener solo 2,6 millones de parametros.
- Monitorizacion en tiempo casi real de la reputacion de una cadena hotelera: puntuar nuevas resenas a medida que llegan mediante un servicio HTTP que ejecuta el modelo en CPU.
- Enrutado de quejas a atencion al cliente: marcar automaticamente las resenas negativas para revision humana prioritaria y detectar focos de problemas.
- Etiquetado previo para entrenar modelos mayores: usar este clasificador como generador de pseudo-etiquetas con las resenas mas seguras (confianza alta) y asi ampliar datasets de sentimiento en arabe.
- Filtro de calidad de comentarios en una plataforma: descartar o marcar resenas con sentimiento polar muy claro antes de pasarlas a un pipeline de moderacion humana.
- Analitica comparativa regional: agrupar resenas por ciudad o region y comparar la proporcion de opiniones negativas entre destinos o temporadas a lo largo del tiempo.

## Benchmarks y rendimiento

Los datos publicados corresponden a la evaluacion del propio autor sobre el conjunto de test (10.337 resenas):

| Metrica | Valor |
|---|---|
| Accuracy | 95,02 % |
| Precision macro | 95,02 % |
| Recall macro | 95,02 % |
| F1 macro | 95,02 % |
| ROC-AUC | 0,9858 |
| Perdida en test | 0,1458 |
| F1 clase negativa | 95,00 % |
| F1 clase positiva | 95,03 % |

Matriz de confusion en test: 4.897 verdaderos negativos, 295 falsos positivos, 220 falsos negativos y 4.925 verdaderos positivos.

Comparacion interna publicada por el autor frente a un RNN bidireccional simple (datos de validacion):

| Modelo | Perdida | Accuracy |
|---|---:|---:|
| RNN bidireccional simple | 0,1577 | 94,43 % |
| BiGRU | 0,1394 | 95,27 % |

No se han publicado comparaciones con otros modelos externos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: practicamente nula. Con 2,6 millones de parametros, los pesos en float32 ocupan aproximadamente 10,5 MB; la inferencia puede ejecutarse en CPU sin GPU.
- GPU recomendadas: ninguna imprescindible. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) sirve, pero no aporta ventajas frente a CPU para un modelo de este tamano.
- Cabe holgadamente en cualquier GPU consumer y en dispositivos de borde o Raspberry Pi.
- Opciones de despliegue: PyTorch directamente, TorchScript o exportacion a ONNX; tambien es posible convertir a otros formatos, aunque la model card no documenta compatibilidad con llama.cpp, vLLM ni Ollama.
- Latencia y throughput: no disponibles de forma oficial. Por su tamano, en CPU una inferencia individual debe situarse en el orden de milisegundos, pero no hay datos medidos publicados.

## Comparativa con modelos similares

No se dispone de comparaciones cuantitativas publicadas con otros modelos en la informacion proporcionada. Como referencia generica para clasificacion de sentimiento en arabe existen alternativas como los modelos basados en BERT arabe (`aubmindlab/bert-base-arabertv2`, `CAMeL-Lab/bert-base-arabic-camelbert-msa`), que tienen decenas o cientos de millones de parametros y mayor huella de VRAM, frente a los 2,6 millones de esta BiGRU.

| Modelo | Parametros | Contexto | Licencia | Formatos |
|---|---|---|---|---|
| arabic-hotel-sentiment-bigru | 2,61 M | 128 tokens | no disponible | safetensors |
| Modelos BERT arabes de proposito general | no disponible | 512 tokens tipicamente | variable | safetensors, ONNX, GGUF en algunas variantes |
| no disponible | no disponible | no disponible | no disponible | no disponible |

La falta de benchmarks cruzados publicados impide afirmar que este modelo sea superior o inferior a los BERT arabes en otras tareas; solo hay evidencia de rendimiento interno en el dominio de resenas hoteleras.

## Limitaciones y advertencias

- Entrenado exclusivamente con resenas de hoteles; su rendimiento fuera de ese dominio no esta evaluado.
- No existe clase neutra: las opiniones mixtas (donde el modelo, segun el ejemplo publicado, baja su confianza al 55 %) y la ironia son fuentes de error documentadas.
- El preprocesado descarta numeros, emoticonos y texto no arabe, perdiendo informacion que en algunos casos puede ser relevante para el sentimiento.
- Solo soporta arabe; cualquier texto en otro idioma se recortara a caracteres arabes, resultando en predicciones sin significado.
- Entrada limitada a 128 palabras: resenas mas largas se truncan y pierden informacion.
- Riesgo de sesgo en la etiquetacion por estrellas: las resenas de 1 y 2 siempre se consideran negativas y las de 4 y 5 positivas, aunque el texto no sea tan polar.
- Licencia no disponible: no se puede asumir su uso comercial sin consultar al autor primero.
- El modelo tiene muy pocas descargas y likes; no hay evidencia de uso en produccion ni de auditorias externas.
- La discrepancia entre accuracy de entrenamiento (96,96 %) y test (95,02 %) es de 1,94 puntos porcentuales, razonable pero indica un margen de ajuste residual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MMohamedAlZawqari/arabic-hotel-sentiment-bigru
- Demo (Space): https://huggingface.co/spaces/MMohamedAlZawqari/arabic-hotel-sentiment-demo
- Dataset original sin limpiar: https://huggingface.co/datasets/MMohamedAlZawqari/arabic-hotel-reviews-raw
- Dataset limpio: https://huggingface.co/datasets/MMohamedAlZawqari/arabic-hotel-reviews-clean
- Dataset HARD original: https://huggingface.co/datasets/Elnagara/hard
- GitHub del autor: https://github.com/mohamqa
- Perfil del autor en Hugging Face: https://huggingface.co/MMohamedAlZawqari
- Paper de referencia del HARD: Elnagar, Khalifa y Einea, "Hotel Arabic-reviews dataset construction for sentiment analysis applications", Intelligent Natural Language Processing: Trends and Applications, Springer, 2018, pp. 35-52.
