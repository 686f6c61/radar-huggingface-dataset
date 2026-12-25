# mirzakhojayev/yambda-recsys

## Resumen

Yambda-recsys es un sistema de recomendación musical desarrollado por mirzakhojayev y entrenado sobre el conjunto de datos público Yambda-50M de Yandex Music, que contiene 10.000 usuarios, 934.000 pistas y alrededor de 47 millones de eventos. Resuelve el problema de ranking secuencial de pistas: dada la historia de escucha de un usuario, predice qué canciones tiene más probabilidad de reproducir (parcialmente o por completo) o de marcar como favoritas.

La arquitectura es híbrida en dos piezas: un encoder causal tipo transformer que lee las últimas 200 reproducciones del usuario y genera un vector de preferencias (76 millones de parámetros en total, aunque la red en sí ronda los 340.000 y el resto son vectores de pistas y artistas), y un scorer neuronal que combina ese vector con 24 señales de comportamiento, promediado sobre tres entrenamientos y mezclado con un modelo LightGBM (75% neuronal, 25% LightGBM). El contexto efectivo está fijado a 200 eventos de escucha.

Es relevante ahora porque publica resultados reproducibles bajo el protocolo del artículo de Yambda (arXiv:2505.22238) y muestra una mejora clara sobre LightGBM en el descubrimiento de música nueva (12% en NDCG@10), un caso donde los modelos basados solo en popularidad o en señales tabulares suelen quedarse cortos. El repositorio ocupa 0,3 GB y la inferencia requiere unos 6 GB de memoria.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal (encoder de escucha) + scorer neuronal con señales tabulares + LightGBM en mezcla |
| Parámetros totales | 76 millones en el encoder (red neuronal ≈ 340.000; el resto son embeddings de pistas y artistas); parámetros del scorer no disponibles |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Últimas 200 reproducciones del usuario |
| Tipos de cuantización | No disponible (pesos en safetensors sin cuantización publicada) |
| Idiomas soportados | No disponible (los IDs de pista y usuario son anónimos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors + modelos LightGBM en texto (`encoder.safetensors`, `scorer.safetensors`, `lgbm_played.txt`, `lgbm_liked.txt`) |

## Arquitectura y entrenamiento

El pipeline tiene tres etapas. Primero, un transformer causal pequeño procesa la secuencia de las últimas 200 reproducciones del usuario y produce un vector de gusto. Se entrenó con dos objetivos: predecir la siguiente pista que el usuario realmente escuchará y predecir si la completará. Segundo, la generación de candidatos combina pistas ya conocidas por el usuario, pistas populares, pistas de sus artistas favoritos y las 500 pistas no escuchadas más cercanas a su vector de gusto. Tercero, un scorer neuronal puntúa cada candidato usando la afinidad con el vector de gusto más 24 señales de comportamiento (frecuencia de escucha, recencia, etc.), promediando tres ejecuciones de entrenamiento y mezclando el resultado con LightGBM en proporción 75/25.

El entrenamiento respeta una separación temporal estricta: el encoder solo vio eventos anteriores al primer día usado para entrenar el scorer, y el scorer y LightGBM se entrenaron con los siete días previos al día de test. Se entrenó en GPU de portátil y la ejecución completa llevó unas dos horas. Como innovaciones destacables, la señalización de LightGBM incorpora dos de las 24 variables procedentes directamente del encoder; no se mencionan técnicas como decodificación especulativa ni atención lineal.

## Capacidades

- Recomendación secuencial de pistas musicales sobre el conjunto Yambda-50M, con ranking personalizado por usuario.
- Ranking orientado a dos objetivos distintos: Listen+ (al menos la mitad de la pista reproducida) y Like (me gusta).
- Modo "solo pistas nuevas" (`--new-only`) para priorizar descubrimiento de música no escuchada.
- Generación de candidatos por recuperación vectorial: 500 pistas no vistas más cercanas al vector de gusto.
- Combinación de señales neuronales y tabulares para afinar la puntuación final.
- Ejecución en CPU con aceleración opcional en GPU.
- Soporte específico para IDs anónimos de pista y usuario de Yambda.

## Casos de uso

- Descubrimiento de música en un servicio de streaming: el modo `--new-only` devuelve diez pistas nunca escuchadas por el usuario, ordenadas por probabilidad de Listen+, aprovechando que el modelo neuronal supera a LightGBM en un 12% en NDCG@10 para pistas nuevas.
- Predicción de finalización de escucha: el score de Listen+ permite filtrar candidatos para colas de reproducción donde se prioriza que el usuario complete las canciones.
- Generación de playlists personalizadas: combinando las pistas populares, de artistas favoritos y las recuperadas por vector de gusto se pueden construir listas mixtas con un ranking común.
- Recomendación de nuevos lanzamientos dentro del catálogo: para pistas con menos de tres reproducciones históricas el modelo las representa vía vector de artista, lo que permite recomendarlas aunque no tengan historial propio.
- Segmentación de usuarios por afinidad: el vector de gusto extraído de las últimas 200 escuchas sirve como representación compacta para clustering o búsqueda de vecinos, útil en estudios de audiencia.
- Investigación y benchmarking reproducible: el pipeline completo, el script `scripts/recommend.py` y la evaluación bajo el protocolo del artículo de Yambda permiten validar nuevas ideas de ranking sobre un split temporal fijo.
- Ranking por probabilidad de "me gusta": con `--target liked` el modelo puede priorizar pistas para secciones tipo "te va a gustar" o para notificaciones de recomendación.

## Benchmarks y rendimiento

Evaluación sobre el último día del conjunto (protocolo de Yambda). NDCG calculado como DCG total dividido por IDCG ideal total.

| Métrica (día de test) | DecayPop | LightGBM | Modelo neuronal | Mezcla |
|---|---|---|---|---|
| Listen+ @10 | 0,0260 | 0,2639 | 0,2594 | 0,2682 |
| Listen+ @100 | 0,0322 | 0,2782 | 0,2760 | 0,2825 |
| Listen+ solo pistas nuevas @10 | 0,0193 | 0,0636 | 0,0710 | 0,0718 |
| Listen+ solo pistas nuevas @100 | 0,0247 | 0,0839 | 0,0910 | 0,0917 |
| Like @10 | 0,0180 | 0,0404 | 0,0377 | 0,0436 |
| Like @100 | 0,0269 | 0,0637 | 0,0675 | 0,0711 |

Referencia del artículo de Yambda para Listen+ @10: el mejor baseline publicado (ItemKNN) alcanza 0,0781 y el mejor resultado encontrado en arXiv:2612.07549 llega a 0,1058. La diferencia respecto al 0,2682 aquí reportado se atribuye, según el autor, a que aproximadamente dos tercios de los objetivos Listen+ son pistas que el usuario ya había escuchado, por lo que gran parte de la ganancia procede de predecir reproducciones repetidas.

## Requisitos de hardware

- Memoria: unos 6 GB de RAM libres para ejecutar el pipeline completo (incluye dataset de 384 MB y modelos).
- GPU: opcional; el autor indica que se entrenó en GPU de portátil y que la inferencia funciona también en CPU. No se publican cifras de VRAM específicas.
- Cabe en GPU de consumo: sí, por el tamaño (0,3 GB de repo y 76 millones de parámetros en el encoder), aunque no se especifica un modelo concreto de tarjeta.
- Despliegue: no se menciona integración con vLLM, llama.cpp ni Ollama; el uso previsto es vía el script `scripts/recommend.py` del repositorio de GitHub.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / escala | Rendimiento Listen+ @10 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Yambda-recsys (este) | Transformer causal + scorer + LightGBM | 200 eventos; 76 M parámetros | 0,2682 (mezcla) | Apache 2.0 | Hugging Face + GitHub |
| ItemKNN (baseline Yambda) | Vecindad por ítems | No aplica | 0,0781 | Según artículo | Solo referencia en paper |
| Mejor resultado en arXiv:2612.07549 | No especificado | No especificado | 0,1058 | No disponible | No disponible |
| LightGBM (componente interno) | Boosting tabular con 24 señales | No aplica | 0,2639 | Apache 2.0 (componente) | Incluido en el repo |
| DecayPop (baseline popularidad) | Decaimiento temporal | No aplica | 0,0260 | No aplica | No aplica |

## Limitaciones y advertencias

- Solo funciona con datos de Yambda: los IDs de pista y usuario son anónimos, de modo que no puede recomendar canciones por nombre ni procesar listas de otras plataformas.
- Congelado en el tiempo: las pistas publicadas después del corte de entrenamiento son desconocidas; las que tienen menos de tres escuchas en el entrenamiento se describen únicamente por su artista.
- Evaluación limitada a un único día de test y a usuarios con historial previo en un solo servicio de streaming; no hay validación en otros dominios.
- El scorer de LightGBM no es independiente del encoder, ya que dos de sus 24 señales provienen del mismo.
- En Listen+ @10 el modelo neuronal solo está un 1,7% por detrás de LightGBM; la ganancia se obtiene al mezclar.
- En "Like" la mezcla supera a LightGBM de forma estadísticamente clara solo en @100, no en @10.
- Los puntajes exactos pueden variar ligeramente por empates en el orden de eventos del dataset; en una comprobación con 300 usuarios el 99% del top-10 se mantuvo.
- El modelo no expone etiquetas de contexto ni soporte multilingüe; la información de idiomas no está disponible.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse la atribución correspondiente.

## Enlaces

- Hugging Face: https://huggingface.co/mirzakhojayev/yambda-recsys
- Repositorio de código: https://github.com/Mirzakhojayev/yandex-yambda-recsys
- Dataset Yambda: https://huggingface.co/datasets/yandex/yambda
- Paper Yambda (Ploshkin et al., 2025): https://arxiv.org/abs/2505.22238
- Referencia adicional: https://arxiv.org/abs/2612.07549
