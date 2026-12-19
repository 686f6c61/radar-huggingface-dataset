# abooka8/ATOM-BERT-Eco

## Resumen

ATOM-BERT-Eco es una versión cuantizada a INT8 del checkpoint de análisis de sentimiento SST-2 de JustMon1kAa, que a su vez deriva de prajjwal1/bert-tiny. Lo publica el usuario abooka8 como un grafo ONNX de 4,76 MB orientado a inferencia en CPU, con tokenizador y pesos empaquetados para funcionar sin conexión. El modelo clasifica reseñas cortas de películas en inglés en dos clases, NEGATIVE y POSITIVE, y no ha recibido entrenamiento adicional: el trabajo se centra íntegramente en la optimización del grafo.

La relevancia de esta ficha es acotada pero clara: se trata de un experimento de ingeniería de inferencia más que de un modelo nuevo. Sobre un Intel Core i7-12700H, el autor reporta un 37,4 % más de throughput en batch 1 y un 28,3 % menos de energía por reseña frente a una cuantización INT8 dinámica estándar, con una accuracy en SST-2 validation de 76,49 % en batch 1 y 76,72 % en batch 16. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y un tamaño declarado de 0,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder), 2 capas, 2 cabezas de atención por capa, dimensión oculta 128 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 96 tokens como máximo, incluyendo tokens especiales; padding a la derecha |
| Tipos de cuantizacion | INT8 dinámico (escalas por vector de palabra en embeddings, proyecciones QKV empaquetadas, operadores QAttention de ONNX Runtime); normalización de embeddings, residuales, no linealidades y cabeza clasificadora en coma flotante |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 17, operador `com.microsoft::QAttention`); grafo de 4,76 MB |
| Modelo base | JustMon1kAa/bert-tiny-sst2-homework (relación: quantized) |
| Pipeline | text-classification (sentiment-analysis) |
| Entradas | `input_ids`, `attention_mask`, `token_type_ids` en int64, forma [batch, sequence] |
| Salidas | logits de forma [batch, 2], con la clase negativa primero |

## Arquitectura y entrenamiento

El modelo es un BERT diminuto de dos capas encoder, dos cabezas de atención por capa y anchura oculta de 128, heredado de prajjwal1/bert-tiny y afinado previamente para SST-2 por JustMon1kAa. ATOM-BERT-Eco no realiza ningún entrenamiento adicional: su aportación es la reescritura del grafo ONNX. Cada vector de palabra tiene su propia escala INT8 y la búsqueda en la tabla de embeddings reconstruye solo los vectores solicitados. Las proyecciones de query, key y value se empaquetan juntas y se ejecutan con dos operadores cuantizados de atención de ONNX Runtime, mientras que las proyecciones densas usan productos matriciales INT8 dinámicos.

Hay una optimización estructural destacable: todos los tokens participan en las dos operaciones de atención, pero la última proyección de salida y el bloque feed-forward se aplican únicamente al token de clasificación, porque el pooler solo lee ese token. El autor seleccionó esta variante entre cinco candidatos evaluados sobre 100 ejemplos de entrenamiento, escogiendo la de menor energía mediana por reseña y mayor throughput mediano. Los datasets declarados en la model card son nyu-mll/glue y stanfordnlp/imdb; no se documenta el número de tokens de entrenamiento ni si hubo RLHF o DPO, ya que el modelo no se entrenó en este repositorio.

## Capacidades

- Clasificación de sentimiento binaria (NEGATIVE / POSITIVE) sobre reseñas de películas en inglés.
- Inferencia en CPU mediante ONNX Runtime, con tokenizador y pesos incluidos para uso offline.
- Procesamiento por lotes con agrupación por longitudes similares y restauración del orden de entrada.
- Soporte de batch size 1 para evaluación independiente de cada entrada y de valores como 16 para colas de reseñas.
- Ejecución con un único hilo de ONNX Runtime en las mediciones publicadas.
- No dispone de clase neutra, ni de capacidades de generación de texto, código, matemáticas, visión, audio, tool calling o razonamiento multi-paso.

## Casos de uso

- Moderación de reseñas de cine a escala: el grafo de 4,76 MB procesa 4.570 reseñas por segundo en batch 1 y 6.449 en batch 16 sobre un i7-12700H, lo que permite clasificar catálogos completos de opiniones en servidores sin GPU.
- Análisis de opiniones en plataformas de streaming: el modelo etiqueta comentarios cortos de usuarios en inglés y alimenta paneles de satisfacción, con la advertencia de que las puntuaciones softmax no están calibradas.
- Clasificación en el borde o en entornos sin red: al empaquetar tokenizador y pesos, puede desplegarse en equipos aislados o contenedores pequeños donde no se permite descargar modelos en tiempo de ejecución.
- Filtrado previo en pipelines de datos: como primera etapa para separar reseñas positivas y negativas antes de un modelo mayor, aprovechando el bajo consumo energético (2,600 mJ por reseña en batch 1).
- Evaluación de la cuantización en producción: sirve como referencia reproducible para comparar variantes INT8 frente a FP32 en un host concreto, con scripts de verificación y resultados crudos incluidos en el repositorio.
- Prototipado académico de eficiencia energética: el repositorio incluye mediciones RAPL, ventanas temporales y hashes que permiten reproducir experimentos de consumo por inferencia en CPU.
- Clasificación por lotes de reseñas de IMDb: el autor validó el grafo sobre las 25.000 reseñas de test con lotes ordenados por longitud de 16, obteniendo 70,80 % de accuracy y macro F1 de 0,7061.

## Benchmarks y rendimiento

Resultados en SST-2 validation (872 reseñas, entradas pretokenizadas, un hilo de ONNX Runtime, i7-12700H):

| Grafo | MB | Batch | Reseñas/s | CPU package W | mJ/reseña | Accuracy | Acuerdo con FP32 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Original FP32 | 17,59 | 1 | 2.478 | 12,85 | 5,174 | 76,38 % | 872/872 |
| INT8 dinámico estándar | 4,49 | 1 | 3.326 | 12,05 | 3,624 | 76,38 % | 868/872 |
| ATOM-BERT-Eco | 4,76 | 1 | 4.570 | 11,88 | 2,600 | 76,49 % | 869/872 |
| Original FP32 | 17,59 | 16 | 3.138 | 13,84 | 4,415 | 76,38 % | 872/872 |
| INT8 dinámico estándar | 4,49 | 16 | 4.688 | 13,19 | 2,806 | 76,49 % | 865/872 |
| ATOM-BERT-Eco | 4,76 | 16 | 6.449 | 13,57 | 2,112 | 76,72 % | 867/872 |

De texto bruto a etiqueta, el throughput de reseña única subió de 1.847 a 2.810 reseñas/s y la energía por reseña bajó de 7,358 a 4,734 mJ (35,7 % menos), incluyendo tokenización y postprocesado.

Transferencia independiente sobre las 25.000 reseñas de test de IMDb, con lotes de 16 ordenados por longitud:

| Grafo | Correctas | Accuracy | Macro F1 | Acuerdo con FP32 |
|---|---:|---:|---:|---:|
| Original FP32 | 17.670 | 70,68 % | 0,7047 | 100 % |
| INT8 dinámico estándar | 17.725 | 70,90 % | 0,7074 | 98,68 % |
| ATOM-BERT-Eco | 17.701 | 70,80 % | 0,7061 | 99,35 % |

23.288 reseñas de IMDb alcanzaron el límite de 96 tokens. El autor señala que las diferencias de accuracy son pequeñas y no demuestran una mejora general de calidad.

## Requisitos de hardware

- Inferencia exclusivamente en CPU con ONNX Runtime; CUDA es experimental y no hay configuración all-GPU soportada.
- El grafo ocupa 4,76 MB en disco, por lo que cabe en cualquier equipo con unos pocos megabytes de RAM libre.
- Las mediciones publicadas se hicieron en un Intel Core i7-12700H con un único hilo de inferencia y contador RAPL de CPU package en Windows.
- No se han publicado cifras de VRAM ni de rendimiento en GPU consumer como RTX 4090, ni en A100 o H100.
- Opciones de despliegue: ONNX Runtime CPU con el wrapper `predict.py` del repositorio. No se ha validado con Transformers AutoModel, lectores ONNX genéricos ni inferencia en navegador.
- Throughput medido: 4.570 reseñas/s en batch 1 y 6.449 reseñas/s en batch 16 sobre el host citado; 2.810 reseñas/s de extremo a extremo con tokenización incluida.
- Requiere Python 3.11 o 3.12 (Linux comprobado en 3.12).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Accuracy SST-2 | Licencia | Formato |
|---|---|---|---|---|---|
| ATOM-BERT-Eco | no disponible (BERT-tiny, 2 capas, oculto 128) | 96 tokens | 76,49 % (batch 1) / 76,72 % (batch 16) | MIT | ONNX INT8 (4,76 MB) |
| JustMon1kAa/bert-tiny-sst2-homework | no disponible | no disponible | no disponible | no disponible | checkpoint Transformers |
| prajjwal1/bert-tiny | no disponible | 512 tokens (estándar BERT) | no disponible | no disponible | safetensors / PyTorch |
| Grafo FP32 original del mismo checkpoint | no disponible | 96 tokens en la evaluación | 76,38 % | MIT (derivada) | ONNX FP32 (17,59 MB) |

La comparación directa más útil es contra el grafo FP32 original y contra la cuantización INT8 dinámica estándar, ambos medidos en el mismo host: Eco ocupa 279 KB más que el INT8 estándar pero ofrece un 37,4 % más de throughput en batch 1 y un 28,3 % menos de energía por reseña. No hay datos publicados para comparar con otros clasificadores de sentimiento de la misma categoría.

## Limitaciones y advertencias

- Diseñado solo para reseñas cortas de películas en inglés; otros idiomas y cambios de dominio pueden producir etiquetas incorrectas.
- No tiene clase neutra: el sarcasmo y el sentimiento mixto se fuerzan a una de las dos clases.
- Las puntuaciones son valores softmax sin calibrar, por lo que no deben interpretarse como probabilidades fiables.
- Las escalas INT8 dinámicas dependen del batch, así que los resultados pueden variar cerca del límite de decisión; se recomienda batch size 1 para evaluar entradas de forma independiente.
- Límite de 96 tokens con padding a la derecha; en IMDb, 23.288 de 25.000 reseñas alcanzaron ese tope y parte del contenido largo se omite.
- El modelo base tiene solo 2 capas y 128 de anchura oculta, con accuracy en torno al 70,8 % en IMDb: no es adecuado para decisiones consecuentes sobre personas.
- El grafo usa el operador propietario `com.microsoft::QAttention` de ONNX Runtime; no se ha validado con lectores ONNX genéricos, Transformers AutoModel ni inferencia en navegador.
- CUDA es experimental y no existe una configuración all-GPU soportada.
- Las cifras de energía provienen del contador RAPL de CPU package en Windows, incluyen actividad de fondo y excluyen otros componentes del sistema; caracterizan un único host con un solo hilo.
- La licencia MIT del repositorio no exime de comprobar los términos del modelo base y de los datasets utilizados (GLUE, IMDb).
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abooka8/ATOM-BERT-Eco
- Modelo base: https://huggingface.co/JustMon1kAa/bert-tiny-sst2-homework
- Modelo original: https://huggingface.co/prajjwal1/bert-tiny
- Dataset GLUE: https://huggingface.co/datasets/nyu-mll/glue
- Dataset IMDb: https://huggingface.co/datasets/stanfordnlp/imdb
- Resultados de pipeline completo: results/end_to_end.csv (en el repositorio)
- Resultados de la búsqueda de variantes: results/search.json (en el repositorio)
- Ventanas crudas de benchmark: results/rounds.csv (en el repositorio)
- Métricas y hashes: results/summary.json (en el repositorio)
- Resultados agregados de IMDb: results/imdb.json (en el repositorio)
- Pasos de reproducción: REPRODUCE.md (en el repositorio)
