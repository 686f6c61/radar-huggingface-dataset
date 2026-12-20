# NatLabRockies/routee-powertrain-model-library

## Resumen

RouteE-Powertrain Model Library es un catálogo de modelos de regresión tabular para predecir el consumo energético de vehículos a nivel de enlace viario (link-level). Lo mantiene el National Laboratory of the Rockies (NREL) y lo consume la librería `routee-powertrain`, que a su vez alimenta motores de enrutamiento como `routee-compass` para calcular rutas con criterio energético.

El repositorio incluye 280 modelos entrenados que cubren 72 configuraciones de vehículo de 24 marcas, abarcando trenes motrices ICE, HEV, BEV, PHEV (en modo charge-depleting y charge-sustaining) y una categoría genérica de vehículos pesados Class-8. No es un modelo de lenguaje: son estimadores tabulares (random forest en formato ONNX y NGBoost probabilístico en joblib) que reciben variables como distancia, velocidad, pendiente de la vía o ángulo de giro y devuelven el consumo energético estimado.

Su relevancia radica en que permite a planificadores de rutas y herramientas de análisis de movilidad estimar consumo y emisiones con modelos preentrenados listos para usar, sin necesidad de entrenar desde cero ni de disponer de datos de telemetría propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Random forest (264 modelos, ONNX) y NGBoost probabilístico (16 modelos, joblib) |
| Parametros totales | No disponible (no son redes neuronales; el tamaño del repo es de 0,7 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelos tabulares, no secuenciales) |
| Tipos de cuantizacion | No aplica; los modelos se distribuyen en ONNX y joblib |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX y joblib |
| Pipeline | tabular-regression |
| Libreria | routee-powertrain |
| Cobertura del catalogo | 280 modelos, 72 configuraciones de vehiculo, 24 marcas |
| Trenes motrices | ICE, HEV, BEV, PHEV (charge-depleting y charge-sustaining), Class-8 heavy duty generico |
| Entradas tipicas | distance (millas), speed_mph, grade_percent, turn angle y otras features del contrato del modelo |
| Salida | Consumo energetico (kWh, gde/gge segun tren motriz) |

## Arquitectura y entrenamiento

Los modelos son estimadores de regresión tabular entrenados sobre condiciones de conducción a nivel de enlace. La mayoría son random forests exportados a ONNX (264 modelos), mientras que 16 emplean NGBoost para proporcionar predicciones probabilísticas. Cada modelo tiene un contrato de entrada documentado en su `metadata.json` (features, unidades, columna de distancia, target y método de predicción).

El catálogo está organizado por rutas jerárquicas `v2/<make>/<vehicle_slug>/<year>/<config_slug>/v<N>/`, donde el `config_slug` codifica la arquitectura, la variante y un hash del conjunto de features. Los PHEV disponen de dos modelos separados (charge-depleting y charge-sustaining) más una entrada compuesta que referencia ambos. En agosto de 2026 se retiraron 414 modelos publicados ese mismo mes (`rf_base_...` y `cnn_base_...`) porque los modelos de gasolina, híbridos y PHEV charge-sustaining apenas respondían a la pendiente de la vía y los CNN fallaban en enlaces de varias millas; se restauraron los modelos anteriores. Para seguir usando los retirados hay que fijar la revisión del repositorio con `ROUTEE_HF_REVISION=2f40c45c37411b4e7c8b2400fccefddebd52fd7f`.

## Capacidades

- Predicción de consumo energético de vehículos a nivel de enlace viario a partir de condiciones de conducción (velocidad, pendiente, distancia, ángulo de giro, etc.).
- Cobertura de múltiples trenes motrices: ICE (gasolina, diésel), HEV, BEV, PHEV en modo charge-depleting y charge-sustaining, y Class-8 heavy duty genérico.
- Predicciones deterministas (random forest) y probabilísticas (NGBoost).
- Catálogo consultable mediante `pt.query_available_models(make=..., model=...)` y carga con `pt.load_model(...)`.
- Integración directa con motores de enrutamiento como `routee-compass` para cálculo de rutas energéticamente óptimas.
- Descarga vía `huggingface_hub` con caché compartida, lo que permite cargas repetidas sin conexión.
- No dispone de capacidades de generación de texto, visión, tool calling ni razonamiento multi-paso; no es un modelo de lenguaje.

## Casos de uso

- Planificación de rutas energéticamente óptimas: un motor como `routee-compass` consulta los modelos en cada enlace del grafo para estimar el consumo y seleccionar el itinerario de menor gasto energético. Es adecuado porque los modelos están entrenados específicamente para condiciones de enlace y cubren los principales trenes motrices.
- Análisis de flotas y electrificación: estimar el consumo de vehículos ICE, HEV, BEV y PHEV sobre los mismos recorridos para comparar costes operativos y decidir qué vehículos sustituir. La cobertura de 72 configuraciones y 24 marcas permite modelar flotas heterogéneas.
- Simulación de movilidad urbana y regional: alimentar simuladores de tráfico con predicciones de consumo por enlace para evaluar políticas de movilidad o escenarios de infraestructura.
- Estimación de emisiones y huella de carbono: convertir el consumo predicho (kWh, gde, gge) en emisiones para informes de sostenibilidad o cumplimiento normativo.
- Enrutamiento de vehículos pesados: usar los modelos Class-8 genéricos para estimar consumo en rutas de transporte de mercancías donde la pendiente y la velocidad tienen un impacto elevado.
- Investigación en eficiencia energética: disponer de modelos preentrenados y versionados (con hashes de configuración y digests) para reproducir experimentos sin entrenar desde cero.
- Integración en plataformas de telemática: estimar consumo en trayectos registrados por GPS cuando no se dispone de lecturas directas del vehículo, usando las features de enlace derivadas del trazado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; son modelos tabulares (random forest y NGBoost) que se ejecutan en CPU. El repositorio completo ocupa 0,7 GB, pero cada modelo individual es mucho más pequeño.
- GPU recomendadas: no se requiere GPU; la inferencia en CPU es suficiente y habitual en pipelines de enrutamiento.
- Cabe en cualquier equipo consumer: sí, incluso en portátiles sin GPU dedicada, dado que la inferencia es tabular y ligera.
- Opciones de despliegue: la librería `routee-powertrain` (instalable con `pip install routee.powertrain`) carga los modelos desde el caché de Hugging Face; los modelos ONNX pueden servirse con ONNX Runtime y los joblib con el ecosistema scikit-learn/NGBoost.
- Latencia y throughput: no disponibles en la información proporcionada; al ser modelos tabulares, la latencia por predicción es típicamente baja, pero no hay cifras publicadas en la model card.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (catálogos de modelos tabulares para consumo energético de vehículos a nivel de enlace).

## Limitaciones y advertencias

- Los modelos de agosto de 2026 fueron retirados por fallos conocidos: los de gasolina, híbridos y PHEV charge-sustaining apenas respondían a la pendiente de la vía, y los CNN fallaban en enlaces de varias millas. Si se usan, hay que fijar la revisión indicada en la model card.
- Son modelos tabulares, no de lenguaje: no admiten prompts, generación de texto ni razonamiento; cualquier expectativa de ese tipo es incorrecta.
- La cobertura se limita a las 72 configuraciones de vehículo incluidas; vehículos fuera del catálogo requerirán entrenar un modelo propio o usar la categoría genérica Class-8.
- Las predicciones dependen de la calidad y unidades de las features de entrada (millas, mph, porcentaje de pendiente); introducir unidades incorrectas produce resultados erróneos.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí existe riesgo de extrapolación: condiciones de conducción fuera del dominio de entrenamiento pueden degradar la precisión.
- La licencia BSD-3-Clause permite uso comercial con atribución y sin endoso; conviene revisar los términos completos antes de redistribuir.
- Los PHEV requieren cargar explícitamente el modelo de modo charge-depleting o charge-sustaining; la entrada compuesta solo contiene metadatos y no predice por sí misma.

## Enlaces

- Hugging Face: https://huggingface.co/NatLabRockies/routee-powertrain-model-library
- Repositorio routee-powertrain: https://github.com/NatLabRockies/routee-powertrain
- Motor de enrutamiento routee-compass: https://github.com/NREL/routee-compass
- Guía de migración desde los modelos de agosto de 2026: https://natlabrockies.github.io/routee-powertrain/migrating_from_v1.html#moving-off-the-august-2026-models
