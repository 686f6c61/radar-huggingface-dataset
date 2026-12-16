# NatLabRockies/routee-powertrain-model-library

## Resumen

RouteE-Powertrain Model Library es una coleccion de 282 modelos de regresion tabular entrenados para predecir el consumo de energia de vehiculos a nivel de enlace viario (mesoscopicos). Dado un conjunto de condiciones de conduccion (velocidad, pendiente de la carretera, angulo de giro, distancia, etc.), cada modelo estima la energia consumida por una configuracion vehicular concreta al recorrer ese enlace. La libreria la mantiene el National Laboratory of the Rockies (anteriormente NREL) y es el catalogo de modelos que da soporte a la libreria `routee-powertrain` y al motor de rutas `routee-compass`.

El catalogo cubre 74 configuraciones de vehiculo de 25 fabricantes y cinco familias de tren motriz: combustion interna (ICE), hibridos (HEV), electricos (BEV), hibridos enchufables (PHEV, en modos charge-depleting y charge-sustaining) y una clase generica de vehiculos pesados Class-8. Los modelos se distribuyen en dos formatos: 266 bosques aleatorios exportados a ONNX y 16 estimadores probabilisticos NGBoost en joblib. El repositorio ocupa 0,7 GB y se distribuye bajo licencia BSD-3-Clause.

Su relevancia practica radica en que permite calcular rutas conscientes del consumo energetico y estimar autonomia o emisiones sin ejecutar simulaciones fisicas detalladas, con latencia de inferencia muy baja al tratarse de modelos tabulares. No es un modelo de lenguaje: es un componente de inferencia numerica para planificacion de movilidad y analisis de transporte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bosque aleatorio (Random Forest) y NGBoost (regresion probabilistica); modelos tabulares, no redes neuronales |
| Parametros totales | no disponible (no aplica; modelos tabulares) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada tabular por enlace viario) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponible (no aplica; modelo numerico) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX (266 modelos) y joblib (16 modelos NGBoost) |
| Numero de modelos | 282 |
| Configuraciones de vehiculo | 74 configuraciones, 25 fabricantes |
| Trenes motrices | ICE, HEV, BEV, PHEV (charge-depleting y charge-sustaining), Class-8 heavy duty generico |
| Tamano del repositorio | 0,7 GB |
| Libreria de carga | `routee-powertrain` (Python) |
| Pipeline | tabular-regression |

## Arquitectura y entrenamiento

Cada modelo es un regresor tabular entrenado sobre datos de consumo energetico por enlace viario. La mayoria (266) son bosques aleatorios exportados a ONNX; los 16 restantes son estimadores NGBoost que aportan prediccion probabilistica (distribucion de la energia consumida, no solo un valor puntual). Las entradas son caracteristicas del enlace como distancia, velocidad, pendiente, angulo de giro y otras variables de conduccion, con unidades definidas en el contrato de entrada de cada modelo. La salida es el consumo energetico en la unidad objetivo del vehiculo (por ejemplo, kWh para BEV, gge o gde para ICE, galones para el vehiculo Class-8).

El entrenamiento se realizo en julio de 2024 para la mayoria de configuraciones ICE listadas, y el catalogo se versiona mediante rutas jerarquicas `v2/<make>/<vehicle_slug>/<year>/<config_slug>/v<N>/`, donde cada configuracion corresponde a una combinacion de arquitectura, variante y hash del conjunto de caracteristicas. Cada modelo incluye un `metadata.json` con contrato de entrada, errores, procedencia y digest, y el repositorio publica un `index.json` como catalogo legible por maquina. No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de regularizacion especificas mas alla de las propias del bosque aleatorio y de NGBoost.

Un caveat relevante de gobernanza del modelo: en agosto de 2026 se publicaron 414 modelos (`rf_base_...` y `cnn_base_...`) que fueron retirados posteriormente porque los modelos de gasolina, hibridos y PHEV en modo charge-sustaining apenas respondian a la pendiente de la carretera, y los modelos CNN fallaban en enlaces de varias millas. Se recomienda fijar la revision `2f40c45c37411b4e7c8b2400fccefddebd52fd7f` si se necesita reproducir el comportamiento anterior.

## Capacidades

- Prediccion de consumo energetico por enlace viario para vehiculos ICE, HEV, BEV, PHEV (ambos modos) y Class-8 pesado generico.
- Regresion tabular determinista (Random Forest en ONNX) y regresion probabilistica (NGBoost en joblib) para obtener incertidumbre en la prediccion.
- Integracion con motores de rutas como `routee-compass` para calcular rutas conscientes de la energia consumida.
- Carga de modelos mediante la libreria `routee-powertrain` con resolucion automatica de version (ultima por defecto) y cache compartida de Hugging Face para cargas offline.
- Contrato de entrada autodescriptivo: `print(model)` muestra todas las caracteristicas con sus unidades, la columna de distancia, el objetivo y el metodo de prediccion.
- No soporta generacion de texto, razonamiento, codigo, vision, audio, tool calling ni agentes: es un componente numerico especializado.

## Casos de uso

- Planificacion de rutas conscientes del consumo: un motor de rutas como `routee-compass` consulta el modelo por cada enlace candidato para estimar la energia total de una ruta y elegir la de menor consumo, algo especialmente util en flotas electricas donde la autonomia es una restriccion dura.
- Estimacion de autonomia de vehiculos electricos: usando los modelos BEV, se puede simular el consumo de un trayecto real con pendientes y velocidades variables para predecir si un vehiculo completa el recorrido con la carga disponible.
- Analisis de flotas y comparacion de trenes motrices: al disponer de modelos para ICE, HEV, BEV y PHEV de un mismo fabricante o categoria, se pueden comparar consumos energeticos y emisiones entre configuraciones sobre los mismos enlaces.
- Evaluacion de infraestructura viaria: estimar el impacto energetico de cambios en la red (nuevas pendientes, limites de velocidad, trazados alternativos) simulando el consumo de una flota representativa sobre los enlaces modificados.
- Planificacion de red de recarga: combinando los modelos BEV con datos de rutas y traficos, se pueden identificar corredores donde la energia necesaria excede la autonomia tipica y priorizar ubicaciones de puntos de recarga.
- Analisis de incertidumbre en politica de transporte: los modelos NGBoost permiten obtener intervalos de confianza sobre el consumo, utiles para estudios donde la variabilidad de la conduccion importa mas que la prediccion puntual.
- Integracion en pipelines de simulacion de movilidad: al ser modelos ONNX ligeros, se pueden ejecutar en lote sobre millones de enlaces sin necesidad de GPU, integrandose en estudios de demanda y emisiones a escala regional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de error (MAE, RMSE, R2) ni comparaciones cuantitativas con otros modelos de consumo energetico.

## Requisitos de hardware

- VRAM: no aplica; son modelos tabulares ONNX y joblib que se ejecutan en CPU. El repositorio completo ocupa 0,7 GB en disco, pero cada modelo individual es de tamano reducido.
- GPU recomendadas: no se requiere GPU. Cualquier CPU moderna es suficiente; la inferencia de bosques aleatorios en ONNX es eficiente en CPU.
- Cabe en cualquier equipo consumer: si, incluidos portatiles y entornos sin GPU.
- Opciones de despliegue: la libreria oficial `routee-powertrain` (instalable con `pip install routee.powertrain`), que descarga los modelos via `huggingface_hub` al cache compartido de HF. Tambien es posible cargar los ficheros ONNX directamente con `onnxruntime` o los joblib con `joblib`/`scikit-learn` si se necesita un despliegue independiente.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por la naturaleza de los modelos (bosques aleatorios tabulares) se espera baja latencia por prediccion, pero no se aportan cifras.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (librerias de prediccion de consumo energetico vehicular mesoscopico) con datos de parametros, contexto o rendimiento que permitan una comparativa rigurosa.

## Limitaciones y advertencias

- Los modelos de agosto de 2026 fueron retirados por defectos conocidos: los modelos de gasolina, hibridos y PHEV charge-sustaining apenas respondian a la pendiente de la carretera, y los CNN fallaban en enlaces de varias millas. Si se usa la version actual, conviene validar el comportamiento frente a pendientes.
- Los modelos estan entrenados para condiciones de enlace viario mesoscopicas; extrapolar a condiciones de conduccion muy distintas (trafico congestionado, temperaturas extremas, estilos de conduccion agresivos) puede degradar la precision.
- La cobertura es limitada a 74 configuraciones de vehiculo de 25 fabricantes; vehiculos fuera del catalogo no tienen modelo propio y requeririan aproximaciones con el Class-8 generico o con un vehiculo similar.
- La prediccion es puntual en los modelos Random Forest y solo los 16 modelos NGBoost aportan incertidumbre; para analisis de riesgo conviene usar estos ultimos cuando esten disponibles para el vehiculo objetivo.
- La licencia BSD-3-Clause permite uso comercial con atribucion y sin endoso; revisar los terminos completos antes de redistribuir.
- No hay informacion sobre sesgos del dataset de entrenamiento (por ejemplo, sesgo geografico hacia rutas de EE. UU. o condiciones climaticas concretas), por lo que la validez fuera de ese contexto no esta garantizada.
- El modelo no es un modelo de lenguaje ni genera texto; cualquier expectativa de capacidades conversacionales o de razonamiento es incorrecta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/NatLabRockies/routee-powertrain-model-library
- Repositorio GitHub de routee-powertrain: https://github.com/NatLabRockies/routee-powertrain
- Repositorio GitHub de routee-compass: https://github.com/NREL/routee-compass
- Documentacion de migracion desde los modelos de agosto de 2026: https://natlabrockies.github.io/routee-powertrain/migrating_from_v1.html#moving-off-the-august-2026-models
