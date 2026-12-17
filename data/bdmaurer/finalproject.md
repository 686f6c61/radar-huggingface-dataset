# bdmaurer/FinalProject

## Resumen

`bdmaurer/FinalProject` es un proyecto educativo de ciencia de datos que implementa un modelo de clasificación tabular para predecir el resultado de partidos de la NFL. No es un modelo de lenguaje ni una red neuronal: se trata de un pipeline de scikit-learn formado por imputación por mediana, estandarización y una regresión logística con regularización L2, serializado con joblib. El objetivo de predicción es la probabilidad condicional de que el equipo local gane, dado que el partido no termina en empate.

El proyecto forma parte de un trabajo mayor denominado NFL Bet Lab, que aspira a combinar un asistente basado en LLM, investigación automatizada, un modelo predictivo y un registro de resultados de apuestas simuladas. Este repositorio cubre únicamente el componente de línea base predictiva. Los datos provienen de los conjuntos públicos de nflverse (calendarios, resultados y estadísticas semanales por equipo) correspondientes a las temporadas 2009-2025.

Su relevancia es limitada fuera del ámbito formativo: se publica como ejemplo reproducible de buenas prácticas de evaluación temporal (división cronológica train/validación/test, prevención de fuga de datos mediante desplazamiento de estadísticas rodantes) y no como un artefacto listo para producción. El repositorio ocupa 0.0 GB y no consta que se haya subido un modelo entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresión logística L2 (pipeline scikit-learn: imputación por mediana + estandarización + LogisticRegression) |
| Parametros totales | 5 coeficientes más el término independiente (5 características de entrada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo tabular, sin ventana de contexto) |
| Tipos de cuantizacion | No aplica (pesos en coma flotante de precisión estándar de scikit-learn) |
| Idiomas soportados | Inglés (etiqueta `en`; el modelo no procesa texto) |
| Licencia | No disponible |
| Formato de pesos | joblib (serialización de pipeline de scikit-learn) |

## Arquitectura y entrenamiento

El modelo es una regresión logística binaria que estima P(local gana | el partido no acaba en empate). Las cinco características de entrada son: diferencia de margen de anotación medio en los últimos cinco partidos, diferencia de yardas de pase medias en los últimos cinco partidos, diferencia de yardas de carrera medias en los últimos cinco partidos, diferencia de días de descanso entre local y visitante, e indicador de sede local (partido en casa frente a sede neutral). Los historiales se arrastran entre temporadas y, cuando hay menos de cinco partidos previos, se usa el historial disponible.

El entrenamiento sigue una división cronológica: 2010-2021 para ajustar parámetros y preprocesado, 2022-2023 para seleccionar la fuerza de regularización (se comparan C = 0.1, 1 y 10 eligiendo el menor log loss de validación) y 2024-2025 como conjunto de test. La temporada 2009 se usa solo como contexto histórico. Para evitar fuga de datos, las estadísticas rodantes se desplazan un partido antes de promediar, de modo que el partido objetivo no contribuye a sus propias características; la imputación y el escalado se ajustan únicamente sobre el conjunto de entrenamiento. No hay RLHF, DPO ni entrenamiento por refuerzo: es un ajuste supervisado clásico sobre datos tabulares.

## Capacidades

- Clasificación binaria tabular: estima la probabilidad de victoria del equipo local condicionada a que no haya empate.
- Interpretabilidad: los coeficientes de la regresión logística permiten explicar la contribución de cada característica a la probabilidad predicha (sin implicar causalidad).
- Evaluación probabilística: el pipeline reporta accuracy con umbral 0.50, Brier score, log loss y matriz de confusión, comparados contra una línea base constante (tasa de victoria local del entrenamiento).
- Reproducibilidad: el cuaderno registra URL de descarga, marcas temporales y hashes SHA-256 de los datos de nflverse.
- No soporta generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes, modo de pensamiento ni capacidades multilingües.

## Casos de uso

- Análisis exploratorio educativo de datos deportivos: el cuaderno permite a estudiantes reproducir un flujo completo de adquisición, limpieza, ingeniería de características y evaluación temporal sobre datos públicos de la NFL.
- Línea base para comparación de modelos: cualquier modelo más complejo (gradient boosting, redes neuronales, modelos secuenciales) puede medirse contra esta regresión logística con las mismas métricas y la misma división cronológica.
- Predicción de resultado de partidos en un cuaderno local: dado un calendario de partidos, el pipeline calcula P(victoria local) usando las cinco características descritas, útil para ejercicios de forecasting deportivo.
- Estudio de prevención de fuga de datos: el proyecto ilustra cómo desplazar estadísticas rodantes y ajustar preprocesado solo en entrenamiento, patrón aplicable a otros dominios con series temporales tabulares.
- Integración como componente de un sistema mayor de análisis de apuestas simuladas: el repositorio se concibe como una pieza del proyecto NFL Bet Lab, donde alimentaría un registro de resultados de apuestas de papel (paper betting).
- Docencia de métricas probabilísticas: sirve para comparar accuracy, Brier score y log loss frente a una línea base constante y discutir por qué batir una línea base no implica ventaja sobre las cuotas de las casas de apuestas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La propia model card indica explícitamente que los resultados numéricos aún no están incluidos en el README y que deben obtenerse ejecutando el cuaderno `NFL_Prediction_Project.ipynb` en Google Colab con runtime de CPU por defecto.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; es un modelo tabular de scikit-learn que se ejecuta en CPU.
- GPU recomendadas: ninguna; el cuaderno está pensado para el runtime de CPU por defecto de Google Colab.
- Cabe en cualquier equipo consumer: el pipeline (joblib) ocupa kilobytes y las cinco características se calculan con pandas/numpy.
- Opciones de despliegue: ejecución directa en Python con scikit-learn y joblib; no hay soporte de vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles; al ser una regresión logística de cinco variables, la inferencia es prácticamente instantánea por partido, pero no se han publicado mediciones.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables de la misma categoría (clasificación tabular de resultados deportivos) en la información disponible.

## Limitaciones y advertencias

- Es una línea base educativa, no un sistema de apuestas en producción; la model card lo advierte de forma explícita.
- Las predicciones son condicionales a que el partido no termine en empate; no son probabilidades incondicionales de victoria ni un modelo completo de liquidación de apuestas.
- No incluye informes de lesiones, cambios de alineación, meteorología ni contexto a nivel de jugador.
- Los promedios de cinco partidos pueden pasar por alto diferencias importantes de emparejamiento.
- Los datos históricos pueden contener correcciones posteriores a los partidos originales.
- Las marcas temporales de cuotas históricas y los precios ejecutables no están cubiertos por el modelo.
- La evaluación es secuencial prepartido: los partidos de validación o test pueden usar estadísticas de partidos anteriores del mismo periodo, aunque los parámetros ajustados no cambian.
- Batir una línea base constante no demuestra ventaja frente a las cuotas de las casas de apuestas.
- Licencia no disponible: no se puede confirmar si se permite uso comercial; además, los datos de nflverse tienen sus propios términos y requisitos de atribución.
- Riesgo de alucinación: no aplica (no genera texto), pero sí hay riesgo de sobreinterpretar los coeficientes como relaciones causales.
- El repositorio no contiene un artefacto entrenado subido; los resultados solo existen al ejecutar el cuaderno.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bdmaurer/FinalProject
- Calendarios y resultados de nflverse: https://github.com/nflverse/nfldata/blob/master/data/games.csv
- Estadísticas semanales por equipo (release): https://github.com/nflverse/nflverse-data/releases/tag/stats_team
- Documentación de `load_team_stats`: https://nflreadr.nflverse.com/reference/load_team_stats.html
