# FFFLAX/real-estate-catboost-regressor

## Resumen

`real-estate-catboost-regressor` es un modelo de regresion tabular basado en CatBoost, publicado por el usuario FFFLAX en Hugging Face. Su proposito es predecir el precio de inmuebles (en rublos, RUB) en la region de Volgogrado (Rusia), a partir de variables tabulares como tipo de vivienda, superficie, planta, año de construccion y coordenadas geograficas. No es un modelo de lenguaje ni tiene arquitectura de red neuronal: se trata de un ensamblado de arboles de decision con gradient boosting, serializado con joblib y de tamano inferior a 2 MB.

El interes practico del modelo reside en su reducido consumo de recursos y su baja latencia (~32,41 ms por inferencia), que lo hacen util para escenarios de tasacion inmobiliaria automatizada en entornos con recursos limitados. El autor reporta un R² en torno a 0,86-0,88 y un error porcentual medio ponderado (WMAPE) del 12,87 % sobre el conjunto de entrenamiento.

Se distribuye bajo licencia MIT, con el modelo entrenado sobre 2.729 muestras del dataset `FFFLAX/real-estate-price-dataset`. No dispone de informacion sobre soporte multilingue, ya que se trata de un modelo tabular.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gradient boosting de arboles de decision (CatBoost) |
| Parametros totales | No aplica (modelo tabular basado en arboles); tamano del repositorio inferior a 2 MB |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (no es un modelo de secuencia) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo tabular) |
| Licencia | MIT |
| Formato de pesos | `model.joblib` (serializacion de joblib) |

## Arquitectura y entrenamiento

El modelo emplea el algoritmo CatBoost, un metodo de gradient boosting sobre arboles de decision especialmente disenado para datos tabulares con variables categoricas. La configuracion declarada en la model card es: `iterations=5000`, `depth=5`, `learning_rate=0.07`, `subsample=1.0` y `rsm=1.0`. Se trata, por tanto, de un ensamblado de 5.000 arboles de profundidad 5 entrenado sin submuestreo de filas ni de columnas.

El entrenamiento se realizo sobre el dataset `FFFLAX/real-estate-price-dataset`, con 2.729 muestras correspondientes a la region de Volgogrado (Rusia). Las variables de entrada incluyen tanto caracteristicas numericas (`rooms_count`, `total_area`, `kitchen_area`, `floor`, `floors_total`, `build_year`, `lat`, `lng`, `photos_count`, `area_per_room`, `floor_ratio`, `dist_to_center`) como categoricas (`flat_type`, `category`, `material_type`, `sale_type`, `account_type`) y booleanas (`is_complete`, `is_apartments`, `from_developer`, `has_3d_tour`, `is_premium`, `has_garage`, `is_first_floor`, `is_last_floor`). La model card incluye un grafico de valores SHAP con las variables mas influyentes, aunque no se detalla su ranking numerico.

## Capacidades

- Regresion tabular para prediccion de precios de inmuebles en rublos (RUB).
- Manejo nativo de variables categoricas de alta cardinalidad mediante CatBoost.
- Inferencia de baja latencia (~32,41 ms).
- Entrada basada en un DataFrame de pandas con 26 columnas documentadas (tipo de vivienda, superficies, plantas, año, coordenadas, etc.).
- No dispone de generacion de texto, razonamiento simbolico, codigo, matematicas, vision ni audio.
- No dispone de soporte de tool calling, agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingues, al ser un modelo numerico/tabular.
- No dispone de modo de razonamiento ni funcionalidades especiales adicionales.

## Casos de uso

- Tasacion automatica de viviendas en Volgogrado: el modelo predice el precio en rublos a partir de las caracteristicas del inmueble, adecuado para portales inmobiliarios que necesitan una estimacion instantanea (latencia de ~32 ms) sin infraestructura GPU.
- Validacion de anuncios en marketplaces: comparar el precio publicado por el vendedor frente a la prediccion del modelo para detectar anuncios sospechosos o fuera de mercado, gracias a su baja huella de memoria (<2 MB).
- Integracion en APIs de valoracion: al estar serializado en `model.joblib` y cargarse con joblib, puede desplegarse en un microservicio de Python sin dependencias de CUDA ni de frameworks de inferencia pesados.
- Analisis de sensibilidad para inversores: usar el esquema de entrada documentado (superficie, planta, distancia al centro, tipo de material) para evaluar como cambia el precio estimado al modificar variables clave.
- Modelo base para comparativas en proyectos de AutoML: por su licencia MIT y su simplicidad, sirve como referencia de partida frente a modelos mas complejos en tareas de regresion inmobiliaria.
- Prototipado y docencia: el ejemplo de uso de la model card permite reproducir un flujo completo de descarga, carga y prediccion con `pip install huggingface_hub joblib sklearn catboost pandas`, util para ensenar pipelines de ML tabular.
- Filtrado previo en pipelines de datos: eliminar o priorizar registros atipicos antes de procesos costosos (por ejemplo, entrenamiento de modelos mayores) usando la prediccion como señal de plausibilidad.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card:

| Metrica | Valor |
|---|---|
| R² | ~0,86 - 0,88 |
| WMAPE | ~12,87 % |
| MAE | 914.024 RUB |
| RMSE | 1.535.932 RUB |
| Latencia de inferencia | ~32,41 ms |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 0 GB; el modelo es CPU-only y su tamano es inferior a 2 MB.
- GPU recomendadas: no se requiere GPU; funciona en cualquier CPU.
- Cabe en cualquier equipo, incluidos portatiles y entornos contenedorizados sin acelerador.
- Opciones de despliegue: carga directa con `joblib.load` desde `huggingface_hub.hf_hub_download`; tambien puede servirse mediante un microservicio de Python (FastAPI, Flask) o integrarse en pipelines de scikit-learn. No aplica despliegue con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia: ~32,41 ms por inferencia segun el autor; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| FFFLAX/real-estate-catboost-regressor | CatBoost (arboles, boosting) | No aplica (<2 MB) | No aplica | R² ~0,86-0,88 | MIT | Hugging Face |
| Modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre modelos alternativos de regresion inmobiliaria comparables en la busqueda proporcionada.

## Limitaciones y advertencias

- Entrenado con solo 2.729 muestras y circunscrito a la region de Volgogrado (Rusia); la generalizacion a otras ciudades o paises no esta garantizada.
- Predicciones en rublos (RUB): el modelo no incorpora informacion macroeconomica ni inflacion, por lo que su validez temporal puede degradarse.
- Riesgo de sobreajuste con las 5.000 iteraciones y 2.729 muestras; las metricas reportadas corresponden segun la model card al conjunto de entrenamiento, sin validacion externa documentada.
- Sensibilidad a valores atipicos o categorias no vistas durante el entrenamiento en las variables categoricas.
- No es un modelo linguistico: no soporta prompts, texto libre, tool calling ni agentes.
- Licencia MIT: permite uso comercial sin restricciones significativas, pero no incluye garantias ni soporte del autor.
- El autor no documenta sesgos ni analisis de equidad; la model card solo menciona SHAP como apoyo interpretativo.
- Sin informacion sobre el esquema de nulables o codificacion exacta de categorias mas alla del ejemplo publicado.

## Enlaces

- Hugging Face: https://huggingface.co/FFFLAX/real-estate-catboost-regressor
- Dataset referenciado: `FFFLAX/real-estate-price-dataset` (referencia mencionada en la model card; no se proporciona URL directa)
- No se encontraron otros enlaces (papers, blogs, repositorios ni demos) en la informacion disponible.
