# CXu0630/mtg-price-deep-gp

## Resumen

MTG price deep GP es un modelo de regresión tabular desarrollado por el usuario CXu0630 que predice un rango de precio del 80% (en USD) para una impresión concreta de una carta de Magic: The Gathering, entendiendo por impresión una carta en un set, tratamiento y acabado determinados. El modelo funciona tanto para cartas ya publicadas como para cartas hipotéticas o no lanzadas, y se presenta como una segunda opinión del modelo de valor razonable basado en árboles potenciados del mismo proyecto (Modelo A). Su relevancia radica en que combina información textual y visual de la carta con variables de suministro y mercado para producir intervalos calibrados, no solo estimaciones puntuales.

Arquitectura: un extractor de características ancho y profundo en PyTorch que proyecta cada entrada por separado y concatena los resultados en un embedding conjunto de 48 dimensiones, sobre el que se ajusta un proceso gaussiano variacional disperso (GPyTorch SVGP) con 750 puntos inductores y kernel RBF-ARD. El modelo tiene 1.055.645 parámetros reales según el archivo de safetensors y un tamaño de repositorio de 0,0 GB. No es un modelo de lenguaje: es un regresor tabular especializado, y su pipeline en Hugging Face es `tabular-regression`.

El proyecto es un trabajo de fan no oficial, no producido ni respaldado por Wizards of the Coast, y se distribuye bajo la licencia `wotc-fan-content`. La ficha se basa exclusivamente en la model card y en los metadatos disponibles; no se han publicado especificaciones de contexto, idiomas ni cuantizaciones porque no aplican a este tipo de modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Extractor de características ancho y profundo (MLP + embeddings categóricos + embeddings congelados de texto y arte) seguido de un proceso gaussiano variacional disperso (SVGP) con kernel RBF-ARD |
| Parametros totales | 1.055.645 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular, no secuencial) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo lingüístico; procesa texto de cartas en inglés mediante un encoder congelado) |
| Licencia | wotc-fan-content (otra; enlace a la política de contenido fan de Wizards of the Coast) |
| Formato de pesos | safetensors (model.safetensors), con config.json, preprocessor.json y archivos parquet auxiliares |
| Libreria | pytorch |
| Pipeline | tabular-regression |
| Puntos inductores del GP | 750 |
| Dimension del embedding conjunto | 48 |
| Encoder de texto | sentence-transformers/all-mpnet-base-v2 congelado (768 → 64) |
| Encoder de imagen | CLIP ViT-B/32-quickgelu con pesos openai en open_clip, sobre art_crop de Scryfall (512 → 64) |
| Descargas | 47 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo se compone de tres bloques. Primero, un extractor de características ancho y profundo que proyecta cada entrada de forma independiente y concatena las proyecciones en un embedding conjunto de 48 dimensiones: un embedding de texto oracle congelado de `all-mpnet-base-v2` reducido de 768 a 64 dimensiones, un embedding de arte congelado de CLIP ViT-B/32-quickgelu reducido de 512 a 64 dimensiones, un `nn.Embedding` por columna categórica (rareza, acabado, marco, artista, etc.) y un MLP sobre las entradas booleanas y numéricas del Modelo A (mecánicas, keywords, etiquetas top-N de texto oracle, arte y tipo, legalidades, rango EDHREC, tasas de aparición en sobres y suministro, detalle de coste de maná, historial de reimpresiones y antigüedad, y el nivel de precio del set). Segundo, un proceso gaussiano variacional disperso con 750 puntos inductores y kernel RBF-ARD sobre el embedding conjunto, con verosimilitud gaussiana, entrenado de extremo a extremo maximizando el ELBO contra `log(price_avg)`. Tercero, una calibración conformal de partición condicionada por grupo: el intervalo bruto `media ± 1.2816·desviación` recibe una corrección aditiva separada para cada bucket de precio predicho (`<$1`, `$1–10`, `$10–100`, `$100+`), ajustada sobre una partición de calibración reservada.

El entrenamiento utilizó sobremuestreo gradual del rango de 100 a 1000 USD para mejorar la cobertura en cartas caras. La partición de test se hizo por `oracle_id`, de modo que ninguna carta aparece simultáneamente en entrenamiento y test. El conjunto de test retenido contiene 14.639 impresiones. No se especifica en la información disponible el número total de tokens ni la composición completa del dataset de entrenamiento, más allá de las dos fuentes de datos citadas (`CXu0630/mtg-card-market-dataset` y `pcwoods/mtg-card-prices`). No se menciona RLHF ni DPO, ya que no es un modelo generativo.

## Capacidades

- Predicción de un rango de precio del 80% (USD) para una impresión de carta de Magic: The Gathering, con salida `price_low`, `price_mid` y `price_high`.
- Funciona tanto con cartas ya publicadas como con cartas hipotéticas o no lanzadas, usando `pull_rate_defaults.parquet` para rellenar las tasas de aparición esperadas por rareza y acabado.
- Procesa texto de reglas (texto oracle, tokens y resultados de meld) mediante el encoder congelado `all-mpnet-base-v2`.
- Procesa el arte de la carta mediante el encoder congelado CLIP ViT-B/32-quickgelu sobre el recorte `art_crop` de Scryfall.
- Integra variables de suministro y mercado: tamaño del set, tamaño del slot de rareza, productos que contienen la impresión, rango EDHREC, legalidades e historial de reimpresiones y antigüedad.
- Calibración conformal condicionada por grupo que corrige el intervalo según el bucket de precio predicho.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto: es un regresor tabular especializado.
- Capacidades multilingües: no disponible; el texto de las cartas se procesa en inglés mediante el encoder congelado.

## Casos de uso

- Valoración de colecciones personales: dado un listado de impresiones con sus atributos, el modelo devuelve un rango de precio calibrado al 80% que permite al coleccionista estimar el valor de su colección con una horquilla realista en lugar de una cifra puntual.
- Apoyo a la decisión de compra y venta en el mercado secundario: el intervalo `price_low`/`price_high` sirve para detectar anuncios fuera de rango y para fijar precios de venta con margen de seguridad, especialmente en el tramo de 1 a 100 USD, donde la cobertura calibrada es del 73,7% y 75,9% respectivamente.
- Evaluación de cartas no lanzadas o hipotéticas: al aceptar tasas de aparición por defecto y atributos de carta que aún no existe en un producto real, permite estimar el precio potencial de una impresión antes de su publicación y comparar escenarios de rareza y acabado.
- Segunda opinión frente a modelos de valor razonable basados en árboles: el proyecto lo concibe como complemento del Modelo A; un pipeline puede ejecutar ambos y usar la discrepancia entre estimaciones como señal de incertidumbre o de revisión manual.
- Investigación sobre precios de coleccionables: el modelo y sus métricas de cobertura por tramo de precio permiten estudiar cómo variables como el rango EDHREC (importancia de permutación del +95%), las tasas de aparición (+46%) y la antigüedad de la carta (+33%) influyen en el precio.
- Análisis de sensibilidad de atributos: al ser un modelo diferenciable con entradas explícitas, permite medir el efecto de cambiar rareza, acabado o nivel de precio del set sobre el rango predicho, útil para estudios de mercado o para contenido editorial.
- Filtrado y priorización en inventarios de tiendas: integrar el rango predicho en un sistema de gestión de stock para marcar impresiones cuyo precio de mercado se aleja del intervalo esperado y requieren revisión.

## Benchmarks y rendimiento

Resultados sobre la partición de test retenida (14.639 impresiones), dividida por `oracle_id`. MAE en escala logarítmica; la cobertura corresponde al intervalo calibrado del 80%.

| Precio real | n | MAE (log) | Cobertura 80% | Anchura media (log) |
|---|---|---|---|---|
| < 1 USD | 8.816 | 0,39 | 84,7% | 1,36 |
| 1–10 USD | 3.939 | 0,73 | 73,7% | 2,17 |
| 10–100 USD | 1.702 | 0,81 | 75,9% | 2,28 |
| 100+ USD | 182 | 0,99 | 71,4% | 2,44 |
| Global | 14.639 | 0,54 | 80,5% | 1,70 |

Comparación con el Modelo A (árboles potenciados) según la model card: MAE log de 0,43, cobertura del 80,0% global y 65,4% en el tramo de 100+ USD. El modelo deep GP tiene un error de punto medio mayor pero mejor cobertura en cartas caras; su ventaja procede de los intervalos calibrados, no de estimaciones puntuales más precisas. Cada modelo se evaluó sobre su propia partición retenida, por lo que la comparación es aproximada. Los números exactos están en `config.json` → `test_metrics`.

Importancia por permutación en test (aumento del MAE log al barajar un grupo): rango EDHREC +95%, tasas de aparición +46%, antigüedad de carta e impresión +33%, acabado +26%, nivel de precio del set +23% (+45% en cartas de 10+ USD). Los embeddings de texto y arte aportan +4% y +3%.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 1.055.645 parámetros y pesos en safetensors, el modelo es muy pequeño y cabe holgadamente en cualquier GPU consumer, pero los encoders congelados de texto (`all-mpnet-base-v2`, ~110 M de parámetros) y de imagen (CLIP ViT-B/32, ~150 M de parámetros) dominan el consumo y deben cargarse también en memoria.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para cargar los dos encoders congelados y el GP; una RTX 3060, RTX 4060 o superior es suficiente. Para lotes grandes de inferencia conviene una GPU con 12 GB o más (RTX 4070, RTX 4090, A100, H100), aunque el cuello de botella será el preprocesado y los encoders, no el GP.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPU consumer modernas; también puede ejecutarse en CPU para lotes pequeños, con mayor latencia.
- Opciones de despliegue: el repositorio incluye código de inferencia propio en `mtg_price_prediction/` (clase `DeepGPPredictor`); se usa con PyTorch, GPyTorch, safetensors, huggingface_hub, pandas y pyarrow. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo tabular.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MTG price deep GP (este modelo) | GP variacional disperso sobre embedding conjunto | 1.055.645 | no aplica | MAE log 0,54 global; cobertura 80,5%; 71,4% en 100+ USD | wotc-fan-content | Hugging Face, 47 descargas |
| Modelo A del mismo proyecto (árboles potenciados) | Gradient boosting sobre variables tabulares | no disponible | no aplica | MAE log 0,43 global; cobertura 80,0%; 65,4% en 100+ USD | no disponible | Referenciado en la model card, no publicado como modelo independiente |
| Alternativas públicas de predicción de precios de MTG | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos públicos comparables de predicción de precios de cartas de Magic con arquitectura y métricas documentadas.

## Limitaciones y advertencias

- El tramo de 100+ USD está infracubierto: la cobertura calibrada es del 71,4%, por debajo del 80% nominal, y el MAE log asciende a 0,99. Las predicciones en cartas caras deben tratarse con cautela adicional.
- El error de punto medio es mayor que el del Modelo A (0,54 frente a 0,43 en MAE log); la ventaja del modelo está en la calibración de intervalos, no en la precisión puntual.
- La comparación con el Modelo A es aproximada porque cada modelo se evaluó sobre su propia partición retenida.
- Riesgo de alucinación: no aplica en el sentido generativo, pero el modelo puede producir intervalos mal calibrados para impresiones con atributos atípicos, categorías no vistas (mapeadas a `__unk__`) o valores numéricos imputados con la mediana.
- Dependencia de datos externos: requiere construir `features_df`, `text_emb` e `image_emb` con el pipeline del proyecto, además de `set_prices.parquet` y la fecha de referencia para las variables de antigüedad; un uso incorrecto de estas entradas degrada la predicción sin aviso.
- El texto de las cartas se procesa en inglés mediante un encoder congelado; no hay soporte documentado para otros idiomas.
- Restricciones de licencia: la licencia `wotc-fan-content` remite a la política de contenido fan de Wizards of the Coast; es un proyecto de fan no oficial, no producido ni respaldado por Wizards of the Coast, y el uso comercial está sujeto a dicha política.
- Magic: The Gathering es una marca registrada de Wizards of the Coast, LLC.
- El modelo tiene 47 descargas y 0 likes; su validación externa es muy limitada.
- No se documentan sesgos demográficos ni de otro tipo, pero al depender de datos de mercado históricos puede reproducir sesgos de precios pasados y de la composición del dataset de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CXu0630/mtg-price-deep-gp
- Código fuente, pipeline de entrenamiento y documento de diseño: https://github.com/CXu0630/mtg_price_prediction
- Dataset de mercado de cartas: https://huggingface.co/datasets/CXu0630/mtg-card-market-dataset
- Dataset de precios de cartas: https://huggingface.co/datasets/pcwoods/mtg-card-prices
- Política de contenido fan de Wizards of the Coast: https://company.wizards.com/en/legal/fancontentpolicy
- Encoder de texto: https://huggingface.co/sentence-transformers/all-mpnet-base-v2
- Pesos CLIP ViT-B/32-quickgelu (open_clip): no disponible como enlace directo en la información proporcionada
- GPyTorch: no disponible como enlace en la información proporcionada
