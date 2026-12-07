# burcuuysal/primer-v2-zorlanma

## Resumen

Primer v2 "Zorlanma" es un modelo de clasificación tabular de tipo regresión logística, desarrollado por Burcu Uysal en el contexto de un proyecto educativo. Su función es predecir la probabilidad de que un jugador se atasque en las dos decisiones siguientes dentro de un juego narrativo, de modo que la aplicación pueda adaptar la experiencia (por ejemplo, retirando la presión de tiempo o mostrando pistas). El modelo no procesa texto ni imágenes: recibe un vector de siete características numéricas y devuelve una probabilidad entre 0 y 1.

Técnicamente es un clasificador lineal muy pequeño, exportado a ONNX, con normalización StandardScaler incorporada en los pesos. Se entrenó sobre un conjunto de datos mayoritariamente sintético (3.420 de 3.455 filas), lo que condiciona fuertemente su comportamiento real. No es un modelo de lenguaje ni un transformer: es una pieza de lógica de juego empaquetada como artefacto ONNX.

Su relevancia es limitada fuera del contexto del proyecto, pero resulta interesante como caso documentado de buenas prácticas de honestidad metodológica: la model card expone explícitamente que los umbrales de aceptación no se cumplen sobre datos reales y que el umbral de decisión se ajustó después de observar los resultados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresión logística (scikit-learn) con StandardScaler absorbido en los pesos, exportada a ONNX |
| Parametros totales | 8 (7 coeficientes + 1 término independiente); no disponible el recuento exacto en la model card |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada tabular de 7 características) |
| Tipos de cuantizacion | No disponible; el artefacto distribuido es ONNX en float32 |
| Idiomas soportados | No disponible (no procesa lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | ONNX (`model.onnx`); entrada `girdi` de forma `[N, 7]` float32, salida `p` de forma `[N, 1]` |

## Arquitectura y entrenamiento

El modelo es una regresión logística estándar de scikit-learn. La estandarización de características (StandardScaler) se ha plegado dentro de los coeficientes, de forma que el cliente ONNX solo necesita enviar el vector de siete características en el orden y con los nombres definidos en `config.json`. El contrato de entrada es estricto: nombre y orden de las columnas deben respetarse tal cual.

El entrenamiento se realizó sobre `data/oturmas.csv` (3.455 filas), compuesto por 180 sesiones sintéticas (3.420 filas) generadas con semilla 2026 y solo 5 sesiones reales (35 filas, aproximadamente el 1 % del total). La partición de test fue del 25 % por sesión con `random_state=42`, resultando en 881 filas, de las cuales cerca del 96 % son sintéticas. No se documenta uso de RLHF, DPO ni técnicas de aumento más allá del generador sintético. La innovación destacable no es técnica sino metodológica: la model card documenta el ajuste del umbral de decisión de 0,50 a 0,40 tras observar que el umbral original no superaba la puerta de evaluación (recall 0,636), priorizando no perder jugadores que se atascan.

## Capacidades

- Clasificación binaria tabular: predice la probabilidad `p` de que un jugador se atasque en las dos decisiones siguientes.
- Umbralización integrada en la lógica de juego: `p ≥ 0,60` activa modo asistido (sin presión de tiempo, pistas, narración más profunda); `p < 0,30` activa narración breve.
- Inferencia ONNX ligera, apta para ejecución en el cliente o en servidores de bajos recursos.
- Entrada de siete características numéricas con contrato definido en `config.json`.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües.
- Sin modo de razonamiento explícito ni generación de texto.

## Casos de uso

- Ajuste dinámico de dificultad en un juego narrativo: el modelo recibe las siete características de la sesión y decide si conviene retirar la presión de tiempo o mostrar pistas, mejorando la experiencia sin intervención manual.
- Sistema de pistas contextuales: cuando `p ≥ 0,60`, el motor de juego puede desplegar ayudas narrativas adicionales para evitar el abandono del jugador.
- Telemetría de juego en tiempo real: integrado como paso de inferencia ONNX dentro del bucle del juego, con coste computacional despreciable.
- Prototipado educativo de pipelines de machine learning: sirve como ejemplo completo de entrenamiento, exportación a ONNX, validación y despliegue con contrato de entrada documentado.
- Investigación sobre honestidad metodológica: la model card y el repositorio documentan el desajuste entre métricas sintéticas y reales, útil como caso de estudio en cursos de evaluación de modelos.
- Filtro previo en sistemas de recomendación de contenido: la probabilidad de atasco puede alimentar heurísticas de recomendación de escenas o niveles, siempre dentro del dominio específico del juego.
- No es adecuado para evaluación de personas, decisiones sobre menores ni perfilado con datos personales.

## Benchmarks y rendimiento

| Métrica | Valor (test, 881 filas, ~96 % sintéticas) | Umbral de aceptación |
|---|---|---|
| Recall (zorlandi=1) | 0,7328 | ≥ 0,70 |
| F1 (zorlandi=1) | 0,6977 | ≥ 0,65 |
| ROC-AUC | 0,7818 | ≥ 0,75 |
| Diferencia máxima ONNX–sklearn | 1,3e-07 | < 1e-4 |

Validación externa sobre las 35 filas reales (5 sesiones, 8 positivas):

| Medición | Recall | Precision | F1 | ROC-AUC |
|---|---|---|---|---|
| Versión previa (solo sintética, commit `7e2b1e0`) | 0,375 | 0,750 | 0,500 | 0,741 |
| Receta actual, validación leave-one-session-out | 0,250 | 0,667 | 0,364 | 0,727 |
| Umbrales de aceptación (spec.md) | ≥ 0,70 | — | ≥ 0,65 | ≥ 0,75 |

Los umbrales de aceptación no se cumplen sobre datos reales. El modelo es conservador: marca como "atascado" solo el 9 % de las filas reales cuando la tasa real de positivos es del 23 %.

## Requisitos de hardware

- VRAM estimada: despreciable; el artefacto ONNX ocupa una fracción de megabyte (el repositorio completo mide 0,0 GB).
- GPU recomendadas: ninguna necesaria; ejecuta en CPU sin problema.
- Cabe en cualquier GPU de consumo e incluso en dispositivos móviles o navegador mediante ONNX Runtime Web.
- Opciones de despliegue: ONNX Runtime (Python, C++, JS, móvil), integración directa en el cliente del juego, o servicio HTTP ligero.
- Latencia y throughput: no disponibles de forma explícita; por la naturaleza lineal del modelo, la inferencia es del orden de microsegundos por muestra en CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Primer v2 "Zorlanma" | Regresión logística ONNX | 8 | No aplica | MIT | Hugging Face |
| Clasificadores tabulares de scikit-learn (LogisticRegression, RandomForest) | Modelos lineales / árboles | Depende del dataset | No aplica | BSD-3 | scikit-learn |
| XGBoost / LightGBM | Gradient boosting | Depende del dataset | No aplica | Apache 2.0 | Repositorios oficiales |
| Modelos ONNX tabulares genéricos | Variable | Variable | No aplica | Variable | Hugging Face |

No se dispone de comparativas publicadas con alternativas específicas en la información proporcionada.

## Limitaciones y advertencias

- Los umbrales de aceptación no se cumplen sobre datos reales; la puerta de evaluación se superó principalmente sobre datos sintéticos.
- El generador sintético incorpora supuestos del autor (por ejemplo, que el clic nervioso equivale a atascarse), lo que sesga la distribución de positivos (43-55 % sintético frente a 23 % real).
- Solo 5 sesiones reales y 8 filas positivas reales: muestra insuficiente para conclusiones firmes; se recomienda reentrenar con más datos reales.
- Diseñado exclusivamente para las 8 escenas y 3 niveles de este juego concreto; no generaliza a otros dominios.
- La regresión logística es lineal y no captura interacciones entre características (por ejemplo, duración × nivel).
- Muestra pequeña: el test de 881 filas es ~96 % sintético y las métricas pueden variar varios puntos.
- No debe usarse para evaluar la capacidad, el éxito o la idoneidad laboral de una persona.
- No debe usarse para tomar decisiones sobre menores o grupos sensibles; su único fin es ajustar narración y pistas dentro del juego.
- No debe combinarse con identidad ni datos personales para perfilado.
- Aunque la licencia es MIT, los consumidores deben fijar el commit en la URL de descarga en lugar de usar `main`, según indica la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/burcuuysal/primer-v2-zorlanma
- Repositorio de la aplicación: https://github.com/BurcuUysal/primer-v2
- Descarga fijada por commit: https://huggingface.co/burcuuysal/primer-v2-zorlanma/resolve/<commit>/model.onnx
- No se han encontrado papers, blogs ni demos adicionales en la información disponible.
