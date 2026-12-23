# khoraiss/superlig-poisson-dixon-coles

## Resumen

`superlig-poisson-dixon-coles` es un modelo estadistico clasico, no una red neuronal: se trata de un par de regresiones de Poisson (GLM) con regularizacion, ajustadas con scikit-learn y combinadas con la correccion de covarianza de marcadores bajos de Dixon-Coles (`rho = 0.0665`). Lo desarrolla el usuario `khoraiss` y predice el marcador exacto y las probabilidades 1X2 de partidos de la Super Lig turca a partir de identificadores de equipo local y visitante.

El modelo se entrena sobre 1.572 partidos de cinco temporadas (2022-23 a 2026-27) con 30 clubes, aplicando ponderacion temporal exponencial (semivida de 180 dias) y multiplicadores progresivos por temporada para dar mas peso a los encuentros recientes. Genera goles esperados (`lambda_H`, `lambda_A`), una matriz conjunta de probabilidades de 8x8, rankings Top-K de marcadores y probabilidades de resultado.

Su relevancia practica no esta en el rendimiento predictivo (la precision exacta de marcador es del 6,67% y la de 1X2 del 32,06%), sino en su ligereza y portabilidad: el repo ocupa 0,0 GB y exporta los pesos a un JSON sin dependencias, lo que permite inferencia en Python, JavaScript, Rust o Go sin framework de machine learning. Es un ejemplo de pipeline tabular reproducible con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Doble GLM Poisson (`PoissonRegressor` de scikit-learn) con factor de covarianza Dixon-Coles |
| Parametros totales | 2N + 1 features (61 features para N = 30 clubes); pesos exportados en JSON |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular; entrada = equipo local + equipo visitante) |
| Tipos de cuantizacion | no disponible (pesos en coma flotante JSON y joblib) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | joblib (`artifacts/score_predictor.joblib`) y JSON portable (`artifacts/model_weights.json`) |

## Arquitectura y entrenamiento

El modelo codifica los equipos con indicadores one-hot de ataque y defensa mas un intercepto explicito de ventaja local, resultando en `2N + 1` features para `N = 30` clubes. Se ajustan dos regresiones de Poisson independientes (goles del local y del visitante) con `PoissonRegressor` de scikit-learn. Sobre esas dos intensidades se aplica el factor `tau(x, y; lambda_H, lambda_A, rho)` de Dixon-Coles, estimado por maxima verosimilitud con L-BFGS-B sobre los cuatro marcadores bajos `{0-0, 0-1, 1-0, 1-1}`, que corrige la independencia supuesta entre goles locales y visitantes en resultados cerrados.

El entrenamiento usa 1.572 partidos de la Super Lig turca en cinco temporadas (2022-2027) con 30 clubes. La ponderacion temporal combina una semivida exponencial de 180 dias con multiplicadores progresivos por temporada (2022-23: 0,15; 2023-24: 0,35; 2024-25: 0,90; 2025-26: 2,50; 2026-27: 6,00), de modo que los partidos recientes dominan el ajuste. No se indica uso de RLHF, DPO ni tecnicas de aprendizaje profundo; es un ajuste estadistico clasico con regularizacion.

## Capacidades

- Prediccion de goles esperados (`lambda_H`, `lambda_A`) para un emparejamiento local-visitante.
- Generacion de una matriz conjunta de probabilidades de marcador de 8x8, normalizada.
- Ranking Top-K de marcadores mas probables.
- Calculo de probabilidades de resultado 1X2 (victoria local, empate, victoria visitante).
- Inferencia sin dependencias mediante el JSON de pesos exportado (Python, JavaScript, Rust, Go).
- Verificacion de integridad con `SHA256SUMS.txt`.
- No soporta generacion de texto, codigo, vision, audio, tool calling ni razonamiento multi-paso: es un modelo tabular de regresion.

## Casos de uso

- Prediccion de marcador en directo para apps de futbol: el modelo devuelve la matriz 8x8 y el marcador mas probable para cualquier emparejamiento de la Super Lig, integrable en una API ligera gracias al JSON portable.
- Modelos de probabilidad 1X2 para analisis prepartido: las probabilidades de local, empate y visitante sirven como entrada para comparativas de cuotas o estudios de eficiencia de mercado.
- Simulacion de jornadas y ligas: muestreando de la matriz conjunta se pueden simular clasificaciones y escenarios de temporada con un coste computacional minimo.
- Backtesting de estrategias de apuestas o analisis cuantitativo: la precision 1X2 del 32,06% y la Top-3 de marcador del 27,62% permiten evaluar el valor predictivo frente a modelos de mercado.
- Educacion y prototipado de modelos Dixon-Coles: el codigo y los artefactos sirven como referencia reproducible para ensenar GLM de Poisson y correccion de covarianza en marcadores bajos.
- Integracion en paneles de analitica deportiva: el pipeline de scikit-learn se puede reentrenar con nuevos partidos manteniendo la ponderacion temporal por semivida.

## Benchmarks y rendimiento

Resultados publicados en `artifacts/model_metadata.json`:

| Metrica | Valor |
|---|---|
| Partidos de entrenamiento | 1.572 (5 temporadas, 30 clubes) |
| Devianza de Poisson media (local) | 1,1724 |
| Devianza de Poisson media (visitante) | 1,3784 |
| Dixon-Coles `rho` | 0,0665 |
| Precision de marcador exacto | 6,67% |
| Precision Top-3 de marcador | 27,62% |
| Precision de resultado 1X2 | 32,06% |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo es tabular y los pesos ocupan kilobytes en JSON/joblib.
- GPU recomendadas: ninguna; la inferencia es puramente CPU.
- Cabe en cualquier consumer GPU o incluso en CPU de gama baja; el repo ocupa 0,0 GB.
- Opciones de despliegue: inferencia directa con scikit-learn (joblib) o con el JSON portable sin dependencias; tambien desplegable como Hugging Face Space (`khoraiss/superlig-score-predictor`).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por la naturaleza del calculo (exponenciales y factoriales sobre una matriz 8x8) se espera una latencia muy baja, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `khoraiss/superlig-poisson-dixon-coles` | GLM Poisson + Dixon-Coles (scikit-learn) | 61 features (30 clubes) | no aplica | 1X2 32,06%; exacto 6,67% | MIT | Hugging Face, repo de 0,0 GB |
| Modelos Dixon-Coles clasicos en literatura | GLM Poisson + Dixon-Coles | variable segun liga | no aplica | no disponible | no disponible | publicaciones academicas, sin repo unico |
| Modelos de prediccion de futbol basados en ML (p. ej. gradient boosting) | Arboles/GBM | no disponible | no aplica | no disponible | variable | no disponible en la informacion proporcionada |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Precision predictiva baja: 6,67% de marcador exacto y 32,06% de 1X2, coherente con la dificultad intrinseca de predecir resultados de futbol, pero insuficiente para decisiones de alto riesgo sin validacion adicional.
- Cobertura limitada a la Super Lig turca y a 30 clubes de las temporadas 2022-2027; equipos ascendidos o fuera de ese conjunto no tienen parametros.
- El modelo no generaliza a otras ligas ni a competiciones europeas sin reentrenamiento.
- La ponderacion temporal fuerte hacia la temporada 2026-27 puede sobreajustar a los partidos mas recientes y degradar la estimacion de equipos con pocos encuentros.
- No se han documentado sesgos especificos, pero el ajuste depende de la calidad y exhaustividad del dataset `khoraiss/turkish-super-league-matches`.
- Riesgo de alucinacion no aplica (no es un modelo generativo), pero si de sobreconfianza en probabilidades extremas si los equipos no estan bien representados en el entrenamiento.
- Licencia MIT: permite uso comercial y modificacion con atribucion; no hay restricciones adicionales conocidas.
- El modelo no modela factores externos como lesiones, sanciones, clima o motivacion; solo identidad de los equipos y ventaja local.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/khoraiss/superlig-poisson-dixon-coles
- Space interactivo: https://huggingface.co/spaces/khoraiss/superlig-score-predictor
- Dataset de entrenamiento: https://huggingface.co/datasets/khoraiss/turkish-super-league-matches
