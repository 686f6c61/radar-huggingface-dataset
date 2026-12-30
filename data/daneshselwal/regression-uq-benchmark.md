# DaneshSelwal/Regression-UQ-Benchmark

## Resumen

Regression-UQ-Benchmark es un repositorio de Hugging Face publicado por DaneshSelwal que no contiene un modelo entrenado, sino un benchmark reproducible de cuantificación de incertidumbre (UQ) para regresión tabular. Según su model card, el paquete agrupa más de treinta métodos de UQ de cinco familias distintas aplicados sobre hasta nueve regresores tabulares ajustados (tuning mediante Optuna con validación cruzada de 5 particiones) y nueve conjuntos de datos de ingeniería y medio ambiente.

El objetivo es responder a preguntas de investigación concretas: si los intervalos basados en modelo alcanzan su cobertura nominal, si los métodos conformales mantienen cobertura válida en todos los modelos base y datasets, cuál de los métodos válidos produce los intervalos más estrechos y qué aportan políticas de cobertura aprendidas (ACP) o la incertidumbre de red única (HCM) frente a la predicción conformal. La evaluación se realiza con cobertura nominal del 90 % (α = 0,1) sobre un split fijo de entrenamiento y prueba, juzgando validez con un test binomial unilateral y midiendo también la agudeza (anchura) de los intervalos.

Es relevante para investigadores y desarrolladores porque los datasets de ingeniería y medio ambiente suelen ser pequeños (decenas a unos pocos cientos de puntos de prueba), heterogéneos y de colas pesadas, un régimen donde las comparativas publicadas sobre grandes colecciones de benchmarks no son representativas. El repositorio tiene un tamaño de 0,9 GB y se actualizó por última vez el 27 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo neuronal; es un benchmark de metodos de UQ sobre regresores tabulares (quantile regression, distribuciones predictivas parametricas y generativas, conformal split/CV/bootstrap/ponderado/online, politicas de cobertura aprendidas y HCM) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: regresion tabular) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT (indicada en el badge de la model card); no consta en los metadatos de Hugging Face |
| Formato de pesos | no disponible; el repositorio contiene notebooks, resultados en Excel y un fichero `best_params.pkl` |

## Arquitectura y entrenamiento

El repositorio no entrena una red neuronal única, sino que entrena diez regresores tabulares ajustados sobre nueve datasets (los badges indican "regressors 10" y "datasets 9", aunque el texto de la cabecera menciona "nine tuned regressors"). El ajuste de hiperparámetros se realiza con Optuna mediante validación cruzada de 5 particiones únicamente sobre el conjunto de entrenamiento, y los hiperparámetros resultantes se guardan en `best_params.pkl`, que consume el resto de notebooks. El conjunto de prueba se usa una sola vez, para evaluación, evitando fuga de información.

El pipeline consta de ocho notebooks: el notebook 1 genera los hiperparámetros; del 2 al 8 cubren quantile regression, distribuciones predictivas, CARD (difusión), conformal con MAPIE y PUNCC, conformal con NexCP/online/MFCS/COP y Adapti (el texto disponible se corta en este punto). Cada método fue verificado frente a su publicación original y, cuando existía, frente al código de referencia de los autores; las correcciones se marcan en el código con `# FIX <id>` y se documentan en `docs/CHANGELOG_FIXES.md` con el estado anterior, el motivo y el estado posterior.

## Capacidades

- Cuantificación de incertidumbre en regresión tabular de salida única mediante más de treinta métodos de cinco familias.
- Generación de intervalos de predicción con cobertura nominal del 90 % (α = 0,1); HCM informa intervalos gaussianos de 1σ, 2σ y 3σ.
- Evaluación de validez (cobertura dentro de la tolerancia muestral del 90 %, con test binomial unilateral sensible al tamaño de la muestra de prueba) y de agudeza (anchura del intervalo) sobre datos reservados.
- Predicción conformal split, por validación cruzada, bootstrap, ponderada y online, además de políticas de cobertura aprendidas (ACP) y métodos de red única (HCM).
- Distribuciones predictivas paramétricas y generativas, incluido un método de difusión (CARD).
- Portabilidad: cada nuevo dataset requiere solo cuatro ajustes (nombre de carpeta, nombres de ficheros, nombres de características y etiqueta del objetivo).
- Trazabilidad completa: cada notebook ejecutado, sus salidas en Excel y el identificador de ejecución en Kaggle se almacenan junto a los resultados.
- No es un modelo generativo de lenguaje: no tiene capacidades de texto, código, tool calling, agentes ni multilingüismo.

## Casos de uso

- Estimación de márgenes de diseño en ingeniería: el benchmark permite elegir el método de UQ que ofrece cobertura válida con los intervalos más estrechos para una variable de salida (resistencia, carga, deformación), de modo que el ingeniero pueda justificar el margen con una cobertura conocida en vez de un punto único.
- Decisiones regulatorias con incertidumbre explícita: en aplicaciones medioambientales donde la normativa exige intervalos de confianza, los métodos conformales del benchmark garantizan cobertura en muestras finitas bajo intercambiabilidad, con independencia del modelo base.
- Selección de método de UQ en datasets pequeños: el repositorio evalúa con test binomial unilateral, evitando penalizar injustamente a conjuntos de prueba de decenas o pocos cientos de puntos, lo que es directamente aplicable a estudios de campo con pocas observaciones.
- Evaluación comparativa de librerías conformales: integra MAPIE, PUNCC, NexCP, MFCS y COP en notebooks independientes, útil para equipos que quieran contrastar implementaciones antes de adoptar una en producción.
- Auditoría de modelos de regresión existentes: un equipo puede reutilizar el protocolo (5-fold CV para hiperparámetros, test reservado, cobertura al 90 %) para verificar si su modelo actual produce intervalos calibrados.
- Investigación reproducible: cada resultado numérico procede de un notebook ejecutado y registrado en Kaggle, lo que permite reproducir o refutar las conclusiones (RQ1–RQ4) y citar el trabajo mediante `CITATION.cff`.
- Prototipado con el paquete `reguq`: el repositorio menciona una librería `reguq` que los usuarios pueden emplear para aplicar los métodos fuera del benchmark.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numéricos en la información disponible. La model card describe el protocolo (cobertura nominal del 90 %, α = 0,1, validez con test binomial unilateral y agudeza en anchura) y afirma que todos los números se generan con notebooks ejecutados y registrados en Kaggle, pero los valores concretos no aparecen en el extracto proporcionado.

## Requisitos de hardware

- No se trata de un modelo de pesos, por lo que no hay requisitos de VRAM para inferencia de un modelo concreto.
- El badge de la model card indica "compute: Kaggle CPU": el benchmark está diseñado para ejecutarse en CPU en el entorno de Kaggle, sin GPU.
- El repositorio ocupa 0,9 GB en disco.
- Opciones de despliegue: ejecución de notebooks Jupyter/Python 3 localmente o en Kaggle. No aplican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Proyecto | Tipo | Métodos de UQ | Datasets | Licencia | Disponible |
|---|---|---|---|---|---|
| Regression-UQ-Benchmark | Benchmark tabular | Más de 30, de 5 familias | 9 de ingeniería y medio ambiente | MIT (según badge) | Hugging Face y GitHub |
| No se dispone de comparativas en la información proporcionada | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo listo para inferencia: es un benchmark y un conjunto de notebooks; no se ofrece pipeline, pesos ni licencia en los metadatos de Hugging Face (la licencia MIT solo consta en un badge de la model card).
- Alcance restringido a regresión tabular de salida única con un split fijo de entrenamiento/prueba por dataset; los resultados no son extrapolables a series temporales, clasificación ni salidas multivariantes.
- La cobertura nominal es fija en el 90 % (α = 0,1), salvo HCM, que informa intervalos gaussianos de 1σ, 2σ y 3σ; no hay cobertura empírica publicada en la información disponible.
- Los métodos conformales asumen intercambiabilidad; los datos de ingeniería y medio ambiente pueden presentar deriva distribucional que invalide esa hipótesis, y los métodos online solo la relajan.
- Las garantías de quantile regression y distribuciones predictivas dependen de que el modelo ajustado sea correcto.
- Los conjuntos de prueba son pequeños (decenas a unos pocos cientos de puntos), lo que limita la precisión de las estimaciones de cobertura y agudeza pese al test binomial.
- Existe discrepancia interna en la model card entre "nine tuned regressors" (texto) y "regressors 10" (badge); conviene verificarla antes de citar.
- Riesgo de código desactualizado: el repositorio se actualizó el 27/12/2026 bajo la versión v2.0.0 y existe un cambio de nombre previo (`Regression_Uncertainty_Quantification_Analysis`), con enlaces redirigidos.
- El texto de la model card extraída está truncado en el notebook 7 (Adapti), por lo que los pasos finales del pipeline no están documentados en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/DaneshSelwal/Regression-UQ-Benchmark
- Repositorio GitHub: https://github.com/DaneshSelwal/Regression-UQ-Benchmark
- Releases: https://github.com/DaneshSelwal/Regression-UQ-Benchmark/releases
- Registro de correcciones: docs/CHANGELOG_FIXES.md (dentro del repositorio)
- Citación: CITATION.cff (dentro del repositorio)
