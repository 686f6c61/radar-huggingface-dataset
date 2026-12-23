# Bauxitiego/uplift-modeling

## Resumen

`Bauxitiego/uplift-modeling` es un repositorio de Hugging Face que publica dos modelos de inferencia causal (uplift modeling) entrenados para estimar el efecto heterogeneo de un tratamiento publicitario sobre usuarios individuales. Lo desarrolla el usuario Bauxitiego y se apoya en el dataset Criteo Uplift (13.979.592 filas de un experimento publicitario aleatorizado). El objetivo es predecir el efecto causal individual (uplift) de mostrar un anuncio, y no simplemente la probabilidad de conversion.

Se publican dos de los cuatro metodos comparados en el proyecto: un S-learner basado en XGBoost (linea base) y un causal forest de `econml`, que fue el unico que mejoro al S-learner en ambos outcomes (visitas y conversiones). El repositorio tiene un tamano de 0,0 GB y no incluye pesos en formato de red neuronal ni safetensors: son artefactos de `scikit-learn`/`xgboost`/`econml` guardados como JSON y `joblib`.

Es relevante porque ejemplifica un caso practico de causal machine learning aplicado a marketing, con comparacion cuantitativa mediante el coeficiente Qini y con el codigo completo disponible en GitHub. No es un modelo de lenguaje ni un transformer: es un conjunto de estimadores tabulares para efectos de tratamiento heterogeneos (HTE).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | S-learner (XGBoost) y causal forest (`econml`) |
| Parametros totales | no disponible (modelos de arboles tabulares, no redes neuronales) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada tabular, no secuencial) |
| Tipos de cuantizacion | no disponible (no aplica a arboles; no se publican versiones cuantizadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 (codigo y pesos); el dataset Criteo tiene sus propios terminos |
| Formato de pesos | JSON de XGBoost (`model.json`) y `joblib` para el causal forest |

## Arquitectura y entrenamiento

El S-learner es un unico `XGBRegressor` que recibe las features del usuario junto con una variable binaria de tratamiento; el efecto causal individual se estima como la diferencia entre la prediccion con tratamiento=1 y con tratamiento=0. El causal forest es un estimador de bosque causal de `econml` que particiona el espacio de features para detectar heterogeneidad en el efecto del tratamiento. Ambos se entrenaron con el dataset Criteo Uplift, con un split de 3 millones de filas para entrenamiento y 1 millon para test, identico para todos los metodos comparados.

El proyecto comparo cuatro metodos (S-learner, causal forest, T-learner y X-learner), de los cuales solo se publican los dos primeros. El S-learner se entreno en 4 segundos; el causal forest requirio entre 500 y 700 segundos. Los metodos no son nuevos: el S-learner sigue a Kunzel et al. (2019) y el causal forest a Athey y Wager (2019). Cada carpeta incluye un `metadata.json` con el tamano del split, la semilla y la lista de features.

## Capacidades

- Estimacion del efecto causal individual (uplift) de un tratamiento binario sobre un usuario.
- Prediccion de dos outcomes: visitas y conversiones.
- Ranking de usuarios por propension a responder al anuncio (util para segmentacion y targeting).
- Inferencia con modelos tabulares entrenados con XGBoost y `econml`.
- Carga del S-learner mediante `XGBRegressor.load_model("model.json")`.
- Carga del causal forest mediante `joblib.load(...)` y prediccion con `cf.predict(X).flatten()`.
- No soporta generacion de texto, codigo, vision, tool calling, agentes ni capacidades multilingues (no es un modelo de lenguaje).

## Casos de uso

- Segmentacion publicitaria: ordenar usuarios por uplift estimado para dirigir el presupuesto a quienes responden al anuncio y no a quienes ya convertiran igualmente. El S-learner permite un scoring rapido (entrenamiento de 4 s) y el causal forest mejora el ranking.
- Optimizacion de campanas de retargeting: usar el uplift de conversion para priorizar usuarios con mayor efecto causal positivo, reduciendo gasto en usuarios insensibles al anuncio.
- Diseno de experimentos A/B: emplear el modelo como referencia para estimar efectos heterogeneos y detectar subgrupos con respuesta diferencial al tratamiento.
- Analisis de sensibilidad por segmento: el causal forest particiona el espacio de features y permite identificar que caracteristicas del usuario moderan el efecto del anuncio.
- Evaluacion de politicas de asignacion: comparar la politica basada en uplift frente a random targeting usando el coeficiente Qini como metrica de decision.
- Educacion y prototipado en causal inference: el repositorio sirve como ejemplo reproducible de S-learner y causal forest sobre un dataset publico de 13,9 millones de filas, con codigo en GitHub.
- Baseline para modelos de HTE mas complejos: el S-learner actua como referencia rapida antes de invertir en metodos mas costosos como el causal forest (500-700 s de entrenamiento).

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos con el coeficiente Qini (mayor es mejor):

| Metodo | Visit | Conversion |
|---|---|---|
| S-learner | 2938.00 | 337.96 |
| Causal forest | 2991.39 | 350.78 |
| Random targeting | 188.69 | -7.78 |

El causal forest supera al S-learner en un 1,8 % en visitas y un 3,8 % en conversiones. El entrenamiento del causal forest tardo entre 500 s y 700 s, frente a 4 s del S-learner. No se publican otros benchmarks (AUC, AUUC, MMLU, HumanEval, GSM8K, etc.) porque no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM: no aplica; son modelos de arboles tabulares que se ejecutan en CPU. No se especifica huella de memoria en la informacion disponible.
- GPU recomendadas: no disponible; no se requiere GPU para inferencia ni para el S-learner. El causal forest de `econml` puede aprovechar CPU multinucleo.
- Cabe en cualquier equipo consumer: si, al ser modelos tabulares de arboles; no se indica un minimo de RAM, aunque el dataset completo de entrenamiento (13,9 millones de filas) requiere memoria proporcional.
- Opciones de despliegue: carga directa con `xgboost` (`XGBRegressor.load_model`) y `joblib` para el causal forest; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican).
- Latencia y throughput: no disponibles; solo se indica el tiempo de entrenamiento (4 s para el S-learner, 500-700 s para el causal forest).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento (Qini visit) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Bauxitiego S-learner | S-learner (XGBoost) | no disponible | no aplica | 2938.00 | Apache 2.0 | Hugging Face |
| Bauxitiego causal forest | Causal forest (`econml`) | no disponible | no aplica | 2991.39 | Apache 2.0 | Hugging Face |
| T-learner (mismo proyecto) | T-learner | no disponible | no aplica | no publicado (no incluido) | no disponible | no disponible |
| X-learner (mismo proyecto) | X-learner | no disponible | no aplica | no publicado (no incluido) | no disponible | no disponible |

No se dispone de comparativas con modelos externos de uplift modeling en la informacion proporcionada.

## Limitaciones y advertencias

- Solo se uso un dataset (Criteo Uplift) y un unico split de entrenamiento y test; no se calcularon intervalos de confianza.
- La diferencia entre S-learner y causal forest es pequena y podria cambiar con otro split, segun el propio autor.
- Los metodos no son novedosos: S-learner (Kunzel et al., 2019) y causal forest (Athey y Wager, 2019).
- Los archivos `joblib` pueden ejecutar codigo al cargarse; solo deben abrirse si la fuente es de confianza.
- El dataset Criteo no se incluye en el repositorio y tiene sus propios terminos de uso, distintos de la licencia Apache 2.0 del codigo y los pesos.
- No se publican T-learner ni X-learner, por lo que no se puede reproducir la comparativa completa de cuatro metodos solo con este repositorio.
- El modelo no es un LLM: no tiene capacidades de generacion de texto, vision, tool calling ni multilingues.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Bauxitiego/uplift-modeling
- GitHub del proyecto: https://github.com/Bauxitiego/uplift-modeling
- Dataset Criteo Uplift: https://huggingface.co/datasets/criteo/criteo-uplift
