# Brettapps/anz-gallops-win-prob-lgbm

## Resumen

ANZ Gallops Win Probability es un modelo de clasificación binaria basado en LightGBM que estima la probabilidad de victoria de cada participante en carreras de caballos purasangre (gallops) de Australia y Nueva Zelanda. Lo desarrolla el usuario Brettapps y se publica en Hugging Face con la etiqueta de herramienta generada mediante ML Intern. No es un modelo de lenguaje ni una red neuronal profunda: es un modelo de gradient boosting sobre datos tabulares.

El modelo resuelve un problema concreto de predicción probabilística: dado un conjunto de corredores en una misma carrera, devuelve una probabilidad calibrada de ganar para cada uno, normalizada de forma que la suma de probabilidades dentro de la carrera sea exactamente 1. Su relevancia radica en que, según la model card, iguala o supera ligeramente al mercado pre-carrera de Betfair en log loss a nivel de carrera (1,777 frente a 1,779) y en tasa de acierto del top-2 (56,7 % frente a 56,4 %), usando únicamente información disponible antes de la salida.

El entrenamiento se realizó con 657.198 corredores repartidos en 67.109 carreras (enero de 2023 a mayo de 2026), con validación en junio-agosto de 2026 y test en septiembre-noviembre de 2026 (4.841 carreras y 47.244 corredores). El modelo final tiene 81 iteraciones de boosting y se distribuye como un booster de LightGBM en formato de texto plano, acompañado de ficheros JSON y CSV con la lista de características, las métricas y la tabla de calibración.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LightGBM (gradient boosted decision trees), clasificador binario |
| Parámetros totales | No aplica (modelo basado en árboles; 81 iteraciones de boosting) |
| Parámetros activos | No aplica |
| Longitud de contexto | No aplica (modelo tabular, una fila por corredor) |
| Tipos de cuantización | No aplica |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | Booster de LightGBM en texto plano (`model.txt`) |

## Arquitectura y entrenamiento

El modelo es un clasificador binario de LightGBM entrenado con 81 rondas de boosting, early stopping con paciencia de 100 y tasa de aprendizaje de 0,05. Las probabilidades crudas de cada corredor se renormalizan dentro de cada carrera para que sumen 1, lo que convierte la salida en una distribución de probabilidad sobre el conjunto de participantes.

Las características son exclusivamente pre-carrera: precios emparejados de Betfair antes del inicio (último, mínimo, máximo y media ponderada), volumen pre-play, mejor back y lay en el momento programado de salida, porcentajes de mercado de back y lay, y contexto de carrera (hipódromo, estado, distancia, tipo de carrera, tamaño del campo, número TAB, mes y fin de semana). No se emplea ninguna información posterior a la salida ni in-play como característica; `WIN_BSP` y los precios in-play se usan únicamente como líneas base de evaluación. El conjunto de entrenamiento abarca de enero de 2023 a mayo de 2026 (657.198 corredores en 67.109 carreras), la validación de junio a agosto de 2026 y el test de septiembre a noviembre de 2026 (4.841 carreras y 47.244 corredores, estrictamente posterior a todos los datos de entrenamiento). Los datos derivan de los CSV mensuales públicos de Betfair ANZ Thoroughbred.

## Capacidades

- Predicción de probabilidad de victoria por corredor en carreras de purasangre de Australia y Nueva Zelanda.
- Normalización automática de probabilidades dentro de una carrera (suma 1 por carrera).
- Calibración de probabilidades prácticamente perfecta según la model card: los corredores con probabilidad predicha en [0,50, 1,00) ganaron el 59,7 % de las veces frente al 59,8 % predicho.
- Manejo de variables categóricas nativas (hipódromo, tipo de carrera y estado como dtype `category` de pandas).
- No soporta generación de texto, razonamiento, código, visión, tool calling ni agentes, al no ser un modelo de lenguaje.
- No dispone de capacidades multilingües.

## Casos de uso

- Valoración previa de carreras en Australia y Nueva Zelanda: introducir una fila por corredor con las características de `features.json`, predecir con el booster y normalizar para obtener probabilidades de victoria comparables entre participantes.
- Comparación frente a cuotas del mercado: usar la probabilidad del modelo como referencia independiente frente a los precios pre-carrera de Betfair para detectar discrepancias potenciales.
- Investigación sobre eficiencia de mercados: emplear las métricas publicadas (log loss, Brier, tasa de acierto del top-2) como línea base reproducible en estudios de mercados de apuestas hípicas.
- Construcción de rankings de corredores: ordenar los participantes de una carrera por probabilidad predicha para generar un top-N (top-1, top-2, etc.) con una tasa de acierto documentada.
- Integración en pipelines de análisis tabular: al ser un booster de LightGBM en texto plano, se carga con `lightgbm` en Python y se combina con pandas sin infraestructura de GPU.
- Extensión con características de forma: la model card propone como siguiente paso añadir instantáneas de la API FormFav (barrera, peso, jockey, entrenador y estadísticas de carrera) para enriquecer las predicciones.
- Evaluación de calibración: usar `calibration.csv` para auditar la fiabilidad de las probabilidades en distintos rangos antes de desplegar cualquier sistema que dependa de ellas.

## Benchmarks y rendimiento

Resultados en el conjunto de test reservado (septiembre-noviembre de 2026; 4.841 carreras y 47.244 corredores), según la model card:

| Métrica | Modelo | Mercado pre-carrera (mejor back a la salida) | BSP final |
|---|---|---|---|
| Log loss a nivel de carrera (menor es mejor) | 1,777 | 1,779 | 1,768 |
| Tasa de acierto del top-1 (mayor es mejor) | 35,7 % | 35,9 % | 36,1 % |
| Top-2 contiene al ganador (mayor es mejor) | 56,7 % | 56,4 % | 57,0 % |
| Brier por corredor (menor es mejor) | 0,079 | No disponible | No disponible |

La model card señala que el modelo supera ligeramente al mercado pre-carrera en log loss y en tasa de acierto del top-2, mientras que el BSP final supera al modelo en todas las métricas, algo esperado porque incorpora información hasta el instante de la salida.

## Requisitos de hardware

- VRAM: no aplica; es un modelo de árboles que se ejecuta en CPU.
- GPU recomendadas: no aplica; no requiere GPU.
- Cabe en cualquier equipo consumer: el booster de 81 iteraciones con un número reducido de características se ejecuta en CPU en milisegundos por carrera.
- Opciones de despliegue: biblioteca `lightgbm` en Python (carga directa de `model.txt` con `lgb.Booster(model_file=...)`); también es posible exportarlo a otros runtimes de LightGBM (C++, R) o servirlo tras una API propia.
- Latencia y throughput: no disponible de forma explícita en la información proporcionada; por la naturaleza del modelo (81 árboles sobre decenas de filas por carrera), la inferencia es del orden de milisegundos.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Métrica principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ANZ Gallops Win Probability (LightGBM) | Gradient boosting tabular | Precios y contexto pre-carrera | Log loss de carrera 1,777 | No disponible | Hugging Face |
| Mercado pre-carrera Betfair (mejor back a la salida) | Referencia de mercado | Precios de mercado | Log loss de carrera 1,779 | No aplica | Línea base del propio estudio |
| BSP final de Betfair | Referencia de mercado | Precios hasta la salida | Log loss de carrera 1,768 | No aplica | Línea base del propio estudio |

No se dispone de información sobre otros modelos públicos comparables de probabilidad de victoria en carreras ANZ en la documentación proporcionada.

## Limitaciones y advertencias

- El modelo es puramente guiado por el mercado: los datos de origen no incluyen líneas de forma, barrera, peso llevado, jockey ni entrenador, por lo que aprende únicamente de precios de mercado y contexto de carrera.
- Las probabilidades son estimaciones y no constituyen asesoramiento de apuestas; la model card advierte de que el mercado es extremadamente eficiente y que una pequeña ventaja en log loss no implica rentabilidad.
- La licencia no está indicada, por lo que el uso comercial queda sin aclarar y debe consultarse con el autor antes de cualquier despliegue productivo.
- No se especifican sesgos conocidos ni cobertura más allá de carreras de purasangre de Australia y Nueva Zelanda.
- El modelo está entrenado con datos de 2023 a 2026; su validez fuera de ese periodo o en otras jurisdicciones no está documentada.
- No es un modelo de lenguaje: no admite prompts, texto libre ni instrucciones; requiere construir manualmente el DataFrame de características con las columnas de `features.json`.
- Riesgo de alucinación: no aplica en el sentido habitual, pero sí existe riesgo de sobreajuste a las condiciones de mercado del periodo de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Brettapps/anz-gallops-win-prob-lgbm
- Dataset procesado: https://huggingface.co/datasets/Brettapps/anz-gallops-races-2023-2026
- Datos de origen Betfair ANZ Thoroughbred: https://betfair-datascientists.github.io
- Herramienta ML Intern: https://hf.co/chat?mode=ml-intern
- Prompt de ejemplo para predecir carreras: https://hf.co/chat?mode=ml-intern&prompt=Use%20Brettapps%2Fanz-gallops-win-prob-lgbm%20to%20predict%20win%20probabilities%20for%20today%27s%20Australian%20meetings
- Prompt de ejemplo para extender con FormFav: https://hf.co/chat?mode=ml-intern&prompt=Extend%20Brettapps%2Fanz-gallops-win-prob-lgbm%20with%20FormFav%20form%20features%20(barrier%2C%20weight%2C%20jockey%2C%20trainer)
