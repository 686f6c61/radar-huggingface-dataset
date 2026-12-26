# khoraiss/superlig-poisson-dixon-coles

## Resumen

`khoraiss/superlig-poisson-dixon-coles` es un modelo estadístico de regresión tabular desarrollado por el usuario khoraiss para predecir marcadores de partidos de la Superliga turca (Turkish Süper Lig). No es una red neuronal ni un modelo de lenguaje: se trata de un GLM doble de Poisson regularizado (`PoissonRegressor` de scikit-learn) combinado con la corrección de covarianza para marcadores bajos de Dixon-Coles, con un parámetro `rho = 0,0665` estimado por máxima verosimilitud con el optimizador L-BFGS-B.

El modelo se entrenó sobre 1.572 partidos de cinco temporadas (2022-2027) y 30 clubes, usando ponderación exponencial por antigüedad (vida media de 180 días) y multiplicadores progresivos por temporada. Genera goles esperados (`lambda_H`, `lambda_A`), una matriz conjunta de probabilidades de marcador exacto de 8x8, rankings Top-K de marcadores y probabilidades de resultado 1X2.

Su relevancia práctica radica en que los artefactos son extremadamente ligeros y portables: además del pipeline serializado en `joblib`, incluye una exportación de pesos en JSON sin dependencias, utilizable en Python, JavaScript, Rust o Go. Con 28 descargas y 0 me gusta en el momento de la consulta, es un proyecto pequeño y reciente (creado el 23 de diciembre de 2026), orientado a analítica deportiva más que a producción de gran escala.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLM doble de Poisson regularizado (`PoissonRegressor`) con corrección Dixon-Coles |
| Parametros totales | 61 características para 30 clubes (`2N + 1`): indicadores one-hot de ataque y defensa más intercepto de ventaja local; número de coeficientes del modelo no disponible explícitamente |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo tabular, no secuencial) |
| Tipos de cuantizacion | no disponible (no aplica; artefactos `joblib` y JSON de pesos) |
| Idiomas soportados | no disponible (no aplica; sin capacidades de texto libre) |
| Licencia | MIT |
| Formato de pesos | `sklearn_model.joblib`, `artifacts/score_predictor.joblib` y `artifacts/model_weights.json` (exportación portable sin dependencias) |

## Arquitectura y entrenamiento

El modelo codifica cada partido con indicadores one-hot de ataque y defensa para cada club, más un intercepto explícito de ventaja local, lo que da `2N + 1` características con `N = 30` clubes. Sobre esa representación se ajusta un `PoissonRegressor` regularizado de scikit-learn, con dos componentes independientes para los goles del equipo local y del visitante. Posteriormente se aplica el factor `tau(x, y; lambda_H, lambda_A, rho)` de Dixon-Coles sobre los resultados de marcador bajo `{0-0, 0-1, 1-0, 1-1}`, estimado por máxima verosimilitud con L-BFGS-B y con un valor resultante de `rho = 0,0665`.

El entrenamiento usa 1.572 partidos de la Superliga turca repartidos en cinco temporadas (2022-23 a 2026-27) y 30 clubes, con ponderación por recencia: decaimiento exponencial con vida media de 180 días combinado con multiplicadores progresivos por temporada (`2022-23: 0,15`, `2023-24: 0,35`, `2024-25: 0,90`, `2025-26: 2,50`, `2026-27: 6,00`). No se documenta el uso de RLHF, DPO ni técnicas de ajuste por preferencias, algo esperable en un modelo estadístico de este tipo. La innovación técnica destacable es la portabilidad: el JSON de pesos permite replicar la inferencia exacta (incluido el cálculo de `tau` y la normalización de la matriz 8x8) sin dependencias de Python.

## Capacidades

- Predicción de goles esperados (xG) para equipo local y visitante (`lambda_H`, `lambda_A`) a partir de los nombres de los dos equipos.
- Generación de una matriz conjunta de probabilidades de marcador exacto de 8x8, normalizada tras aplicar el factor Dixon-Coles.
- Ranking Top-K de marcadores más probables y probabilidades de resultado 1X2 (victoria local, empate, victoria visitante).
- Inferencia en modo tabular puro: no es un modelo de lenguaje, por lo que no genera texto libre, no razona y no ejecuta tool calling ni agentes.
- Sin capacidades multilingües, de visión, audio ni modo de razonamiento explícito.
- Serialización doble: pipeline `scikit-learn` en `joblib` y exportación JSON sin dependencias para inferencia en Python, JavaScript, Rust o Go.
- Verificación de integridad mediante `SHA256SUMS.txt`.

## Casos de uso

- Predicción de marcadores en directo para aplicaciones de apuestas o fantasy: el modelo devuelve la matriz 8x8 completa y probabilidades 1X2, suficiente para alimentar mercados de resultado exacto y hándicap.
- Análisis previo de jornada en medios deportivos: dado el par de equipos, se obtienen xG y marcador más probable en milisegundos, apto para generar fichas automáticas de previa.
- Simulación de liga y proyecciones de clasificación: recombinar `lambda_H` y `lambda_A` de los 30 clubes permite ejecutar simulaciones Monte Carlo de la temporada para estimar probabilidades de título o descenso.
- Cuantificación de ventaja local: el intercepto de ventaja local explícito permite aislar y comparar el efecto de jugar en casa frente a fuera entre clubes y temporadas.
- Integración en servicios web ligeros: el JSON de pesos se puede portar a JavaScript o Go sin runtime de Python, útil para un backend que atienda predicciones con baja latencia y huella mínima.
- Investigación sobre modelos de Poisson y Dixon-Coles: el repositorio incluye los pesos y el pipeline reproducibles, sirviendo como referencia para comparar implementaciones propias con el mismo conjunto de datos (`khoraiss/turkish-super-league-matches`).
- Ajuste de cotas de apuestas internas o alertas de valor esperado: comparar las probabilidades 1X2 del modelo con cuotas de mercado es un flujo directo sobre la salida del modelo.

## Benchmarks y rendimiento

Resultados publicados en `artifacts/model_metadata.json` recogidos en la model card:

| Metrica | Valor |
|---|---|
| Partidos entrenados | 1.572 (5 temporadas, 30 clubes) |
| Desviación Poisson media local | 1,1724 |
| Desviación Poisson media visitante | 1,3784 |
| `rho` Dixon-Coles | 0,0665 |
| Precisión de marcador exacto | 6,67 % |
| Precisión Top-3 de marcador | 27,62 % |
| Precisión de resultado 1X2 | 32,06 % |

No se han publicado comparativas frente a otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido habitual; el modelo es un GLM tabular de 61 características y el peso en disco del repositorio es de 0,0 GB.
- GPU recomendadas: ninguna; la inferencia es viable en CPU.
- Cabe en GPU de consumo: sí, cualquiera, aunque no es necesario GPU; también se ejecuta en CPU única y en entornos embebidos.
- Opciones de despliegue: `scikit-learn` con `joblib` (Python), servicios ligeros con el JSON de pesos en Python, JavaScript, Rust o Go, y el Space interactivo publicado por el autor.
- Latencia y throughput estimados: no disponibles. La inferencia consiste en exponenciaciones, factoriales y sumas sobre matrices 8x8, por lo que es de milisegundos o menos, aunque no se publica medición.

## Comparativa con modelos similares

| Modelo | Tipo | Datos de entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|
| `khoraiss/superlig-poisson-dixon-coles` | GLM de Poisson doble con Dixon-Coles | 1.572 partidos de la Superliga turca, 5 temporadas | MIT | Hugging Face, `joblib` y JSON |
| Implementaciones de Dixon-Coles en R (paquete `regista` o similares) | GLM de Poisson con corrección Dixon-Coles | Configurable | Variable según el proyecto | CRAN o repositorios de código |
| Modelos de predicción por ensamblado de árboles (gradient boosting) | Árboles sobre características de partido | Variable | Variable | No evaluado junto a este modelo |

No se dispone de resultados comparativos publicados frente a estas alternativas en la información disponible.

## Limitaciones y advertencias

- Es un modelo estadístico tabular, no un modelo de lenguaje: no entiende texto libre, no admite preguntas y no puede usarse fuera del formato de par `(local, visitante)` de la liga entrenada.
- Precisión modesta en marcador exacto (6,67 %) y en 1X2 (32,06 %), coherente con la dificultad real de la tarea, pero insuficiente para decisiones de alto riesgo sin calibración propia.
- Cobertura limitada a la Superliga turca y a los 30 clubes y cinco temporadas del entrenamiento; cualquier equipo fuera de ese listado no tiene representación en `team_to_idx`.
- La ponderación agresiva de temporadas recientes (multiplicador 6,00 para 2026-27) hace que los equipos con pocos partidos recientes tengan estimaciones inestables.
- El `rho` de Dixon-Coles y los coeficientes se ajustaron con los datos disponibles; no se reportan intervalos de confianza ni validación cruzada.
- La licencia MIT permite uso comercial sin restricciones, pero no hay garantía de exactitud ni soporte del autor.
- No se documentan sesgos conocidos ni riesgos de alucinación en el sentido de modelos generativos; el riesgo principal es de calibración y de sobreajuste temporal.
- Proyecto con ámbito reducido (28 descargas, 0 me gusta, creado el 23 de diciembre de 2026): conviene revisar su mantenimiento antes de integrarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/khoraiss/superlig-poisson-dixon-coles
- Space interactivo de predicción: https://huggingface.co/spaces/khoraiss/superlig-score-predictor
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/khoraiss/turkish-super-league-matches
