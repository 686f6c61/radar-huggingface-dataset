# islemhu/two-tower-recommender-algeria

## Resumen

El two-tower-recommender-algeria es un modelo de recomendación neuronal de arquitectura de dos torres (two-tower) desarrollado por Islem Hammadou, estudiante de M2 de Inteligencia Artificial en la Universidad Yahia Fares de Médéa (Argelia). Su función es puntuar la probabilidad de que un usuario disfrute de un lugar turístico argelino, y actúa como la etapa de recomendación dentro de un planificador de viajes basado en agentes de IA. Es un modelo muy pequeño, de aproximadamente 117.000 parámetros, pensado para un dominio geográfico y de negocio muy concreto.

El modelo se entrena sobre interacciones reales de usuarios argelinos, concretamente el conjunto de datos DuksMaps de reseñas (201 usuarios, 366 lugares y 9 wilayas). Cada lugar y cada usuario se representan como un vector de 390 dimensiones que combina codificaciones one-hot de cinco categorías (historia, cultura, naturaleza, arquitectura y comida), el nivel de precio y un embedding multilingüe de 384 dimensiones de la descripción del lugar generado con paraphrase-multilingual-MiniLM-L12-v2.

Su relevancia es acotada pero ilustrativa: demuestra cómo un modelo de recomendación compacto y entrenado con datos locales puede integrarse en un sistema agéntico de planificación de viajes. No es un modelo de lenguaje generativo, sino un componente de ranking que produce puntuaciones de afinidad usuario-lugar y devuelve un top-k de recomendaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Two-tower (dos torres densas con similitud coseno y escala aprendible) |
| Parametros totales | Aproximadamente 117.000 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de contexto; entrada fija de 390 dimensiones) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Árabe, dariya, francés e inglés (solo en las descripciones de lugar usadas para el embedding; el modelo no genera texto) |
| Licencia | MIT |
| Formato de pesos | Checkpoint PyTorch (`recommender.pth`) |

## Arquitectura y entrenamiento

Cada torre recibe un vector de 390 dimensiones y aplica una capa densa de 128 unidades con activación ReLU, seguida de dropout de 0,2, una capa densa de 64 unidades y una normalización L2. La puntuación final se calcula como el producto de una escala aprendible por el coseno entre el vector de usuario y el de ítem; la escala es necesaria porque el coseno por sí solo limita la salida de la sigmoide a 0,73. El perfil de usuario se construye como la media de los vectores de los lugares que ha marcado como favoritos; para usuarios nuevos se usa un prototipo generado a partir de sus intereses y presupuesto declarados.

El entrenamiento emplea una pérdida full-softmax sobre el conjunto de ítems, elegida frente a la entropía cruzada binaria (BCE) con negativos muestreados tras comparar el NDCG@10 de validación. El optimizador es Adam con tasa de aprendizaje 1e-3 y decaimiento de peso 1e-4. Los datos de interacción provienen del conjunto DuksMaps (201 usuarios, 366 lugares, 9 wilayas), con licencia MIT según el cargador original en Kaggle. Los pesos y el código se publican también bajo licencia MIT.

## Capacidades

- Puntuación de afinidad usuario-lugar mediante similitud coseno en un espacio latente compartido.
- Generación de rankings top-k de lugares turísticos para un usuario dado.
- Construcción de perfiles de usuario a partir de lugares favoritos (media de vectores) o de intereses y presupuesto declarados (prototipo para usuarios nuevos).
- Manejo de descripciones multilingües (árabe, dariya, francés, inglés) gracias al embedding de Sentence Transformers.
- Integración como componente de recomendación dentro de un planificador de viajes agéntico.
- No soporta tool calling, function calling, razonamiento multi-paso ni generación de texto.

## Casos de uso

- Recomendación de lugares en un planificador de viajes: el modelo puntúa los 366 lugares candidatos para un usuario y devuelve el top-10, que el sistema agéntico usa para construir el itinerario. Es su uso previsto original.
- Arranque en frío de usuarios nuevos: cuando no hay historial de favoritos, se genera un prototipo a partir de los intereses y el presupuesto declarados y se puntúa con él, lo que permite ofrecer recomendaciones desde la primera sesión.
- Personalización de catálogos turísticos regionales: un operador puede reordenar su oferta de lugares por afinidad estimada con cada visitante, usando las cinco categorías y el nivel de precio como señales.
- Segmentación de audiencias por categoría: al inspeccionar los vectores de usuario se pueden agrupar perfiles con preferencias similares (por ejemplo, historia frente a naturaleza) para campañas de marketing.
- Filtrado previo en pipelines de búsqueda: dado su coste computacional mínimo, puede actuar como primera etapa de ranking antes de un reordenador más costoso.
- Evaluación comparativa de estrategias de recomendación: sirve como referencia reproducible (semillas fijas, métricas NDCG@10 y Recall@10) para comparar con líneas base de popularidad o similitud de contenido.

## Benchmarks y rendimiento

Evaluación sobre los likes de test de 201 usuarios, media sobre 5 semillas:

| Modelo | NDCG@10 | Recall@10 |
|---|---|---|
| Two-tower, pérdida softmax | 0,148 ± 0,015 | 0,260 ± 0,032 |
| Two-tower, pérdida BCE | 0,114 ± 0,009 | 0,204 ± 0,020 |
| Popularidad | 0,138 | 0,229 |
| Coseno de contenido (solo embeddings) | 0,051 | 0,109 |
| Aleatorio | 0,028 | 0,055 |

Las pruebas de bootstrap emparejado indican que el two-tower con softmax supera al coseno de contenido en +0,097 NDCG@10 (IC 95 % [0,053; 0,140], p < 0,001), pero no muestra una diferencia significativa frente a la línea base de popularidad (+0,009 NDCG@10, IC [−0,024; 0,042], p = 0,60) en este conjunto de datos tan pequeño.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el modelo tiene unos 117.000 parámetros y los pesos ocupan menos de 1 MB.
- GPU recomendadas: no requiere GPU; funciona en CPU sin problema. Cualquier GPU consumer (por ejemplo, GTX 1650 o superior) es más que suficiente.
- Cabe en cualquier GPU consumer y también en entornos sin GPU.
- Opciones de despliegue: PyTorch nativo mediante el módulo `model.py` del repositorio; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles de forma explícita; por el tamaño, la puntuación de todos los ítems para un usuario es prácticamente instantánea en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Métrica principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| two-tower-recommender-algeria | ~117.000 | Vector de 390 dim | NDCG@10 0,148 | MIT | Hugging Face |
| Línea base de popularidad (misma evaluación) | 0 | No aplica | NDCG@10 0,138 | No aplica | Referencia interna |
| Coseno de contenido con MiniLM (misma evaluación) | No disponible | Embedding de 384 dim | NDCG@10 0,051 | MIT (MiniLM) | Hugging Face |
| Two-tower con BCE (misma evaluación) | ~117.000 | Vector de 390 dim | NDCG@10 0,114 | MIT | Referencia interna |

No se dispone de comparación con otros modelos de recomendación publicados de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El conjunto de datos es muy pequeño (201 usuarios, 366 lugares, 9 wilayas), por lo que la ventaja frente a la línea base de popularidad no es estadísticamente significativa; el modelo puede no generalizar a otros usuarios o regiones.
- El dominio está restringido al turismo en Argelia; no es un recomendador de propósito general.
- No genera texto ni razona; solo produce puntuaciones de afinidad. Cualquier uso generativo requiere combinarlo con un modelo de lenguaje.
- El perfil de usuario se construye a partir de favoritos o de un prototipo declarado; si esas señales son escasas o sesgadas, la calidad de la recomendación se degrada.
- Riesgo de sesgo derivado de los datos de DuksMaps: la distribución de usuarios y lugares puede sobrerrepresentar ciertas wilayas o categorías.
- Licencia MIT tanto para pesos como para código, lo que permite uso comercial; sin embargo, conviene verificar la licencia del conjunto de datos DuksMaps en su origen en Kaggle.
- No se documentan evaluaciones fuera del conjunto de test interno ni pruebas de robustez ante descripciones de lugar atípicas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/islemhu/two-tower-recommender-algeria
- Repositorio del planificador de viajes: https://github.com/hammadouislem/agentic_ai_trip_planner
- Conjunto de datos DuksMaps en Kaggle: https://www.kaggle.com/datasets/aymenkhellaf/duksmaps-dataset
- Embedding paraphrase-multilingual-MiniLM-L12-v2: https://huggingface.co/sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2
