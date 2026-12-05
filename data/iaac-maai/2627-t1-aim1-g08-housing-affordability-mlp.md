# iaac-maai/2627-t1-aim1-g08-housing-affordability-mlp

## Resumen

El modelo `iaac-maai/2627-t1-aim1-g08-housing-affordability-mlp` es un perceptrón multicapa (MLP) de muy pequeno tamano desarrollado por el equipo Group 8 (Akshat Dayal, Bhavini Manot, Bo De Roeck) en el marco del curso AI Methods I del programa IAAC MaAI 2026/27. Su tarea es la regresion tabular: pronosticar el cambio interanual del indice de asequibilidad de la vivienda de un pais a partir de 17 indicadores de vivienda y renta conocidos en el ano en curso. La salida es un unico numero que, tras desestandarizar, se suma al logaritmo de la asequibilidad actual para obtener el valor del ano siguiente.

La arquitectura es deliberadamente minima: `Linear(26, 32)` → ReLU → Dropout(0.2) → `Linear(32, 32)` → ReLU → Dropout(0.2) → `Linear(32, 1)`, con un total de 1.953 parametros entrenables. Se entreno desde cero sobre datos de 26 paises entre 1977 y 2009, con un conjunto de test reservado para los anos 2015-2024. El modelo se publica como contraparte neuronal del pronosticador Ridge del mismo equipo, y su interes radica en que sirve como ejemplo docente de comparacion rigurosa entre un modelo lineal y una red neuronal en un problema tabular de baja dimensionalidad.

La relevancia practica es acotada pero clara: ofrece una estimacion de alerta temprana a un ano vista para analistas de politicas de vivienda, con un error medio absoluto de 3,22 puntos de indice en el test, ligeramente mejor que el baseline ingenuo (3,74) y practicamente empatado con el Ridge (3,28). No esta pensado para produccion a gran escala ni para decisiones de inversion, sino como herramienta exploratoria y como caso de estudio metodologico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP: `Linear(26, 32)` → ReLU → Dropout(0.2) → `Linear(32, 32)` → ReLU → Dropout(0.2) → `Linear(32, 1)` |
| Parametros totales | 1.953 (todos entrenables) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (regresion tabular, una fila por pais-ano) |
| Tipos de cuantizacion | no disponible (no se documentan cuantizaciones; el `state_dict` pesa 10 kB) |
| Idiomas soportados | no disponible (no procesa texto libre; las entradas son 17 columnas numericas y una ordinal) |
| Licencia | MIT |
| Formato de pesos | `model.pt` (PyTorch `state_dict`) + `scaler.joblib` (diccionario con `preprocess`, `columns`, `target_mean`, `target_std`) |

## Arquitectura y entrenamiento

La red es un MLP de tres capas densas con activacion ReLU y dropout del 20 % entre capas ocultas. La entrada son 26 numeros obtenidos al aplicar un `ColumnTransformer` de scikit-learn (imputacion por mediana y escalado estandar para las variables numericas, codificacion ordinal 0-5 para la decada) sobre las 17 columnas originales: `year`, `decade`, `affordability`, `real_house_price_index`, `real_personal_disposable_income`, `real_hpi_change_pct` y el resto de indicadores de vivienda y renta. La salida es un unico valor estandarizado `z` que representa el cambio de `log10(affordability)`; la prediccion final se reconstruye como `10 ** (log10(affordability) + z × target_std + target_mean)`.

El entrenamiento se realizo desde cero sobre 26 paises en el periodo 1977-2009, con los anos 2015-2024 reservados como test y usados una sola vez. No se documenta el numero exacto de tokens ni de epocas, ni el uso de RLHF, DPO o tecnicas de alineacion (no aplicables a este tipo de modelo). La innovacion tecnica destacable es la formulacion del objetivo como prediccion del **cambio** en escala logaritmica, en lugar del nivel absoluto, lo que estabiliza el aprendizaje y evita que el modelo colapse hacia la media del nivel. El pipeline completo esta disponible en el repositorio de GitHub del equipo.

## Capacidades

- Regresion tabular supervisada: pronostico del cambio interanual del indice de asequibilidad de la vivienda para un pais.
- Entrada de 17 indicadores (ano, decada, asequibilidad, indice de precios reales, renta disponible real, variacion del HPI real, etc.) preprocesados a 26 features.
- Salida escalar interpretable como variacion porcentual implicita del indice de asequibilidad.
- Capacidad de alerta temprana a un ano vista, antes de la publicacion de estadisticas oficiales.
- Exploracion de escenarios what-if (por ejemplo, aceleracion del crecimiento de precios) modificando las entradas.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni generacion de texto.
- No tiene capacidades multilingues: no procesa lenguaje natural.
- No dispone de modo de razonamiento explicito ni etiquetas think.

## Casos de uso

- Alerta temprana de asequibilidad para analistas de politicas de vivienda: dado un pais y un ano, el modelo devuelve una estimacion del indice de asequibilidad del ano siguiente, util para anticipar tensiones antes de que se publiquen las estadisticas oficiales. Es adecuado porque su error medio (3,22 puntos) es inferior al del baseline ingenuo.
- Triangulacion con modelos lineales: usar el MLP junto al Ridge del mismo equipo y al baseline "el ano que viene igual que este"; cuando los tres discrepan, el analista revisa manualmente el caso. Apropiado porque el modelo empata con Ridge y no lo supera de forma clara.
- Analisis de escenarios what-if: modificar entradas como `real_hpi_change_pct` o `real_personal_disposable_income` para observar como cambia la prediccion de asequibilidad. Util en informes de sensibilidad para responsables politicos.
- Docencia y comparacion metodologica: ejemplo de como una red neuronal pequena se compara con un modelo lineal en un problema tabular de baja dimensionalidad, con test reservado y metricas reproducibles (MAE, R² en escala log, porcentaje dentro de ±5 %).
- Estudio de fases de mercado: combinado con el clustering de regimenes del mismo equipo (crecimiento asequible, boom de precios, meseta cara, correccion), permite identificar en que fase falla mas el pronostico (por ejemplo, en 2023 con datos de 2022, o en el boom pandemico de Canada en 2021).
- Filtro previo en pipelines de analisis macroeconomico: generar una primera estimacion por pais y ano para priorizar que casos requieren analisis detallado con modelos mas complejos o datos mas recientes.

## Benchmarks y rendimiento

Resultados en el conjunto de test (anos 2015-2024, usado una sola vez):

| Modelo | MAE (puntos de indice) | R² (escala log) | Dentro de ±5 % |
|---|---|---|---|
| Baseline: proximo ano = este ano | 3,74 | 0,770 | 75,4 % |
| Ridge del mismo equipo | 3,28 | 0,826 | 83,1 % |
| **Este modelo (MLP)** | **3,22** | **0,827** | 81,2 % |

El MLP obtiene el MAE mas bajo pero queda por detras del Ridge en porcentaje de pronosticos dentro de ±5 %. Los mayores errores se concentran en los pronosticos de 2023 realizados con datos de 2022 y en el boom pandemico de Canada en 2021, es decir, en puntos de giro que las entradas no permiten anticipar.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB; el `state_dict` pesa 10 kB y el modelo completo cabe en cualquier dispositivo.
- GPU recomendadas: no requiere GPU; funciona en CPU sin penalizacion perceptible.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, integradas) y en CPU de portatil.
- Opciones de despliegue: inferencia directa con PyTorch (`torch.load` del `state_dict`) y scikit-learn/joblib para el preprocesador; no aplica vLLM, llama.cpp, Ollama ni TGI porque no es un modelo generativo.
- Latencia y throughput: no disponibles de forma oficial; por el tamano (1.953 parametros) la inferencia es del orden de microsegundos a milisegundos por fila en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MAE test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este MLP | 1.953 | no aplica | 3,22 | MIT | Hugging Face |
| Ridge del mismo equipo (`iaac-maai/day2-group8-affordability`) | no disponible | no aplica | 3,28 | no disponible en la informacion | Hugging Face |
| Baseline "proximo ano = este ano" | 0 | no aplica | 3,74 | no aplica | trivial |

No se dispone de comparacion con otros modelos de regresion tabular de referencia (XGBoost, LightGBM, Random Forest) en la informacion proporcionada.

## Limitaciones y advertencias

- Solo cubre los 26 paises presentes en el entrenamiento; no generaliza a otros paises, ciudades ni regiones.
- Solo pronostica un ano hacia delante; no es valido para horizontes mayores.
- No permite comparar ni ordenar niveles de asequibilidad entre paises, porque las entradas son indices con base 2024 = 100 por pais.
- No apto para decisiones de inversion ni para decisiones sobre hogares o propiedades individuales.
- Falla en puntos de giro por shocks no observables en las entradas (subidas de tipos, pandemias): extrapola inercia y no anticipa correcciones.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de predicciones erroneas presentadas con apariencia de precision; debe usarse junto a baselines y al Ridge.
- Sesgos potenciales derivados de la composicion del dataset (26 paises, 1977-2009) y de la imputacion por mediana para valores faltantes.
- Licencia MIT: permite uso comercial y modificacion con atribucion, pero el modelo es un trabajo academico sin garantias de mantenimiento.
- Dependencias de versiones concretas (torch 2.14.1, scikit-learn 1.9.1, pandas 3.0.6, numpy 2.5.3, joblib 1.6.0, Python 3.12) que pueden afectar a la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iaac-maai/2627-t1-aim1-g08-housing-affordability-mlp
- Repositorio GitHub del pipeline completo: https://github.com/iaac-maai/Group08_Day04_AI-Methods
- Ridge forecaster del mismo equipo: https://huggingface.co/iaac-maai/day2-group8-affordability
- Limpieza y exploracion de datos (Day 1): https://github.com/iaac-maai/Group8-day1-assignment
- Clustering de regimenes de mercado de vivienda (Day 3): https://huggingface.co/datasets/iaac-maai/day3-group8-housing-market-regimes
- Figura de comparacion en test: https://huggingface.co/iaac-maai/day4-group8-affordability-mlp/resolve/main/06_test_comparison.png
- Figura de prediccion vs real y distribucion de errores: https://huggingface.co/iaac-maai/day4-group8-affordability-mlp/resolve/main/07_predicted_vs_actual.png
