# Aishaaaaaahdiei3u/thawq-model

## Resumen
Thawq (ذوق) es un clasificador binario de sentimiento para reseñas de restaurantes en árabe, desarrollado por el usuario Aishaaaaaahdiei3u. Asigna a cada texto árabe una etiqueta de satisfecho (1) o insatisfecho (0). No es un modelo de lenguaje generativo, sino un pipeline clásico de limpieza de texto, gestión de negaciones, vectorización TF-IDF (hasta 8000 palabras y bigramas) y una red neuronal densa con una capa oculta de 32 neuronas.

Su relevancia es práctica: con un artefacto de solo 2,4 MB logra una precisión de 0,897 en 7049 reseñas de prueba y 0,884 específicamente en reseñas de restaurantes, frente a 0,634 de la línea base trivial. En la comparación contra un BERT árabe ligero (`bert-mini-arabic`, 11,8 MB), la precisión global fue muy similar (0,891 frente a 0,900), por lo que el autor priorizó el modelo simple por tamaño y velocidad.

Está pensado para aplicaciones de análisis de reputación y satisfacción de clientes en árabe (restaurantes y entregas a domicilio), con licencia MIT y descargas nulas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal densa (perceptrón multicapa) sobre características TF-IDF; no es un transformer |
| Parametros totales | No disponible (artefacto de 2,4 MB; vocabulario de hasta 8000 términos y bigramas y una capa oculta de 32 neuronas) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada procesada como bolsa de términos TF-IDF |
| Tipos de cuantizacion | No aplica (pesos en `model.json` con numpy) |
| Idiomas soportados | Árabe (ar) |
| Licencia | MIT |
| Formato de pesos | JSON (`model.json`); código de inferencia en Python (`predict.py`) |

## Arquitectura y entrenamiento
El pipeline consta de tres etapas: limpieza del texto árabe, normalización de la negación (por ejemplo, «مو حلو» se transforma en «لا_حلو») y vectorización TF-IDF con un máximo de 8000 palabras y bigramas. Sobre esas características se entrena una red neuronal con una única capa oculta de 32 neuronas que produce la clasificación binaria.

Los datos provienen de dos fuentes: Talabat (conjunto de reseñas de entregas, 2025, CC BY 4.0) y RES.csv de ElSahar y El-Beltagy (2015), que se usó en entrenamiento pero no se redistribuye por tener licencia no especificada. Se añadieron 320 frases negativas cortas generadas por código, únicamente al conjunto de entrenamiento y excluidas del conjunto de prueba, para mejorar el tratamiento de la negación. El conjunto de prueba alcanza las 7049 reseñas. No se documenta el número total de tokens ni el tamaño del conjunto de entrenamiento. La comparación con `bert-mini-arabic` se realizó entrenando en Kaggle con GPU T4 sobre los mismos datos, con un reparto 80/10/10 que reentrenó el modelo simple y explica las ligeras diferencias entre tablas.

## Capacidades
- Clasificación binaria de sentimiento (satisfecho/insatisfecho) en reseñas árabes de restaurantes y servicios de entrega.
- Manejo explícito de negaciones mediante la normalización de expresiones negativas antes de la vectorización.
- Extracción de características con TF-IDF sobre palabras y bigramas (hasta 8000 términos).
- Inferencia muy ligera: solo requiere numpy y el archivo `model.json`.
- No soporta generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling, agentes ni razonamiento multi-paso.
- Sin capacidades multilingües: solo árabe.

## Casos de uso
- Monitorización de reputación de restaurantes: procesar en lote las reseñas de un local y obtener la proporción de satisfacción por establecimiento para detectar caídas de calidad.
- Análisis de opiniones en plataformas de entrega a domicilio: clasificar las reseñas de Talabat y similares para medir la satisfacción del reparto y de la comida por separado.
- Enrutamiento de incidencias en atención al cliente: marcar automáticamente la reseña insatisfecha (etiqueta 0) para que pase a un equipo de soporte o a un gestor humano.
- Paneles de control para cadenas de restauración: agregar las etiquetas por sucursal, ciudad o franja horaria y alimentar informes periódicos.
- Investigación sobre sentimiento árabe: usar el modelo como baseline económico y reproducir la comparación con `bert-mini-arabic` a partir del notebook `Thawq.ipynb`.
- Filtrado previo antes de modelos generativos: clasificar una gran cantidad de reseñas en un servidor CPU y reservar los modelos más costosos para casos ambiguos o de baja confianza.
- Despliegue en dispositivos con recursos limitados: al ocupar 2,4 MB, se puede integrar en microservicios o aplicaciones móviles sin GPU.

## Benchmarks y rendimiento

Resultados del modelo simple sobre 7049 reseñas de prueba:

| Métrica | Valor |
|---|---|
| Precisión global | 0,897 |
| Precisión en reseñas de restaurantes (RES) | 0,884 |
| Precisión en reseñas de entrega (Talabat) | 0,902 |
| Macro F1 | 0,889 |
| Línea base trivial (predecir siempre la clase mayoritaria) | 0,634 |

Comparación con `bert-mini-arabic` sobre 3525 reseñas no vistas en entrenamiento (modelo simple reentrenado con reparto 80/10/10):

| Prueba | Modelo simple | BERT ligero |
|---|---|---|
| Precisión general | 0,891 | 0,900 |
| Reseñas de restaurantes | 0,879 | 0,872 |
| Reseñas de entrega | 0,897 | 0,912 |
| Reseñas con negación | 0,878 | 0,867 |
| Tamaño del archivo | 2,4 MB | 11,8 MB |

## Requisitos de hardware
- Inferencia íntegra en CPU; no requiere GPU.
- VRAM estimada: 0 GB. Memoria RAM mínima del orden de decenas de megabytes, incluyendo el vocabulario TF-IDF y los pesos.
- Cabe en cualquier GPU de consumo; no se aprovecha de ella.
- Despliegue mediante Python y numpy con `predict.py`, o reimplementando el pipeline TF-IDF más red neural en el lenguaje que se prefiera.
- No compatible con vLLM, llama.cpp, Ollama ni TGI, al no ser un transformer.
- Latencia y throughput: no se publican cifras; por tamaño y arquitectura caben estimaciones del orden de milisegundos por inferencia en CPU, sin datos medidos disponibles.
- También se puede probar desde la interfaz web de Hugging Face Spaces enlazada en la ficha.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Thawq (este modelo) | No disponible (artefacto 2,4 MB) | No aplica (TF-IDF) | 0,897 (7049 pruebas) | MIT | Hugging Face, `model.json` y `predict.py` |
| `bert-mini-arabic` | No disponible (artefacto 11,8 MB) | No disponible | 0,900 general / 0,872 restaurantes (3525 pruebas) | No disponible en la información | Comparado en la ficha del autor |
| Alternativas comparables de clasificación de sentimiento árabe | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- Puede fallar con ironía y con reseñas de sentimiento mixto (quejas y elogios en el mismo texto).
- Las negaciones con palabras poco representadas en los datos, como el ejemplo «المشاوي مو طرية», presentan mayor riesgo de error.
- Cobertura limitada de dialectos árabes poco presentes en el conjunto de entrenamiento.
- No es un modelo generativo: no produce texto ni explica sus decisiones; solo devuelve una etiqueta.
- La licencia del conjunto RES.csv no está especificada, por lo que su redistribución no es segura; los pesos publicados tienen licencia MIT.
- No se han publicado resultados de sesgos ni evaluaciones de robustez fuera del dominio de restaurantes y entregas.
- Sin datos de calibración de probabilidades ni umbrales recomendados; la salida binaria debe validarse en producción con datos propios.
- Creado y actualizado el 25 de diciembre de 2026, sin descargas ni valoraciones en el momento de la consulta; se recomienda evaluación propia antes de uso comercial.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Aishaaaaaahdiei3u/thawq-model
- Dataset de reseñas: https://huggingface.co/datasets/Aishaaaaaahdiei3u/thawq-reviews
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Aishaaaaaahdiei3u/thawq
- Dataset Talabat (Mendeley): https://data.mendeley.com/datasets/gpg5s6g8s7/2
- Repositorio con RES.csv: https://github.com/hadyelsahar/large-arabic-sentiment-analysis-resouces
