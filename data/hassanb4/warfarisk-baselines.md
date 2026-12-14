# HassanB4/warfarisk-baselines

## Resumen

WarfaRisk baselines es un conjunto de tres modelos de referencia (baselines) de regresión tabular para la predicción de la dosis semanal estable de warfarina, un anticoagulante con un margen terapéutico estrecho. Lo desarrolla un equipo de la Universidad Alfaisal (Riad) en colaboración con varias instituciones sanitarias saudíes, y se publica como artefacto de investigación asociado al artículo *Beyond Mean Absolute Error: Ancestry-Stratified Calibration and Explainability for Warfarin Dosing Models* en el *Journal of Personalized Medicine*.

No es un modelo de lenguaje ni una red neuronal: son tres estimadores clásicos implementados con scikit-learn y una ecuación farmacogenética publicada. Sirven como suelo de rendimiento del proyecto: ningún modelo posterior se considera una mejora si no supera la ecuación del IWPC (MAE 9,177 mg/semana). El repositorio incluye una regresión lineal solo clínica serializada en joblib y la ecuación del IWPC implementada como función Python.

Su relevancia es metodológica: fija una línea base reproducible sobre la cohorte IWPC-6256 (n=6.037 tras limpieza, n_test=1.207, partición 80/20 a nivel de paciente con semilla 20260725) y hace explícito que ninguno de los tres baselines alcanza el umbral de aceptabilidad clínica del IWPC (PW20 = 0,50).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelos tabulares clásicos: predictor de mediana, regresión lineal OLS y ecuación farmacogenética del IWPC (raíz cuadrada de dosis) |
| Parametros totales | No disponible (no aplica; modelos no neuronales) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (entrada tabular de features clínicas y genéticas) |
| Tipos de cuantizacion | No aplica (no hay pesos cuantizables; artefacto joblib) |
| Idiomas soportados | Inglés (documentación y etiquetas de features) |
| Licencia | Apache-2.0 |
| Formato de pesos | joblib (estimador de scikit-learn) y función Python para la ecuación del IWPC |

## Arquitectura y entrenamiento

Los tres baselines son de naturaleza distinta. El primero es un predictor trivial que devuelve siempre la mediana de dosis del pliegue de entrenamiento. El segundo es una regresión lineal por mínimos cuadrados ordinarios sobre features exclusivamente clínicas (edad, peso, altura, indicación, comorbilidades y comedicaciones), sin información genética. El tercero es la ecuación farmacogenética publicada por el IWPC (*N Engl J Med* 2009;360:753-64), implementada a mano como función Python, y es el único que incorpora genotipo (CYP2C9 y VKORC1).

El entrenamiento se realizó sobre la cohorte IWPC-6256 con una partición 80/20 a nivel de identificador de paciente (no de fila), semilla 20260725, con 4.830 muestras de entrenamiento y 1.207 de test. El preprocesamiento se ajustó únicamente sobre el pliegue de entrenamiento y se superó una auditoría de fuga de datos de 11 comprobaciones. Los coeficientes de la ecuación del IWPC se transcribieron de la forma pública ampliamente citada (la misma que usan calculadoras como warfarindosing.org) y no se verificaron directamente contra la tabla 2 del artículo original.

## Capacidades

- Predicción de dosis semanal estable de warfarina en mg/semana a partir de variables clínicas y, en el caso de la ecuación del IWPC, también genéticas.
- Regresión tabular sobre datos estructurados con valores ausentes tratados en el preprocesamiento.
- Aportación de una línea base cuantitativa reproducible para comparar modelos posteriores del proyecto.
- Implementación de referencia de la ecuación farmacogenética del IWPC como función Python reutilizable.
- Serialización y carga del estimador lineal mediante joblib para integración en pipelines de Python.
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Evaluación comparativa de modelos de dosificación: la ecuación del IWPC con MAE 9,177 y R² 0,413 actúa como umbral objetivo que cualquier modelo nuevo debe superar en la cohorte IWPC-6256.
- Investigación en farmacogenómica: permite reproducir el análisis del artículo y comparar el efecto de añadir genotipo CYP2C9 y VKORC1 frente a un modelo solo clínico (MAE 10,860 frente a 9,177).
- Docencia y formación en bioinformática clínica: los tres modelos ilustran con datos reales la diferencia entre un baseline trivial, un modelo clínico y una ecuación farmacogenética validada.
- Auditoría de pipelines de machine learning sanitario: la partición a nivel de paciente, el ajuste de preprocesamiento solo en entrenamiento y las 11 comprobaciones de fuga sirven como plantilla de buenas prácticas.
- Desarrollo de herramientas de apoyo a la decisión: la ecuación implementada en Python puede integrarse en prototipos de calculadora de dosis para investigación, nunca para uso clínico directo.
- Análisis de calibración por ascendencia: los baselines permiten estudiar cómo varía el error entre subgrupos, aunque la codificación de etiquetas de pacientes negros y afroamericanos en IWPC-6256 está repartida en tres etiquetas solapadas.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre IWPC-6256 (n_test=1.207):

| Baseline | MAE (mg/semana) | R² | PW20 |
|---|---|---|---|
| Mediana ingenua de dosis | 12,339 | -0,048 | 0,342 |
| Regresión lineal solo clínica | 10,860 | 0,222 | 0,354 |
| Ecuación farmacogenética publicada del IWPC | 9,177 | 0,413 | 0,429 |

PW20 es la proporción de predicciones dentro del 20 % de la dosis real. El umbral de aceptabilidad clínica del IWPC es 0,50 y ninguno de los tres baselines lo alcanza.

## Requisitos de hardware

- No requiere GPU: la inferencia es una multiplicación de matrices o una evaluación de fórmula en CPU.
- VRAM estimada: 0 GB; el artefacto joblib ocupa unos pocos kilobytes.
- Cualquier CPU moderna es suficiente; no se publican cifras de latencia ni throughput.
- Despliegue mediante Python con scikit-learn y joblib, o mediante la función Python de la ecuación del IWPC incluida en el repositorio de código.
- No aplica soporte de vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.

## Comparativa con modelos similares

| Modelo | Tipo | Cohorte | MAE (mg/semana) | R² | Licencia |
|---|---|---|---|---|---|
| warfarisk-baselines (IWPC) | Ecuación farmacogenética | IWPC-6256 | 9,177 | 0,413 | Apache-2.0 |
| warfarisk-autogluon-6256 | AutoML tabular | IWPC-6256 | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha |
| warfarisk-autogluon-1780 | AutoML tabular | Segunda cohorte | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha |

Los dos modelos AutoML del mismo proyecto se citan en la model card como alternativas del pipeline, pero sus métricas no se detallan en la información disponible.

## Limitaciones y advertencias

- Artefacto de investigación: no ha sido evaluado de forma prospectiva y carece de estatus regulatorio; no debe usarse en decisiones clínicas.
- Los coeficientes de la ecuación del IWPC no se verificaron contra la tabla 2 del artículo original, solo contra la forma pública ampliamente citada.
- Evaluado únicamente sobre IWPC-6256; existe una segunda cohorte tratada en otro repositorio del proyecto.
- La cohorte IWPC-6256 reparte a los pacientes negros y afroamericanos en tres etiquetas solapadas, lo que afecta a la interpretación de resultados por subgrupo.
- Ninguno de los baselines alcanza el umbral PW20 de 0,50 del IWPC, por lo que su utilidad clínica directa es nula.
- Riesgo de sesgo por composición de la cohorte y por las variables clínicas disponibles, que no cubren todos los factores que modulan la dosis de warfarina.
- La licencia Apache-2.0 cubre el artefacto y el código, pero no los datos del IWPC, que no se redistribuyen.
- Solo cargar archivos joblib de repositorios de confianza, dado que la deserialización puede ejecutar código arbitrario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HassanB4/warfarisk-baselines
- Repositorio de código: https://github.com/HasanBGit/WarfaRisk
- Implementación de los baselines: https://github.com/HasanBGit/WarfaRisk/blob/main/src/warfarisk/phase1_baselines.py
- Instrucciones de obtención de datos: https://github.com/HasanBGit/WarfaRisk/blob/main/data/DATA.md
- Colección del proyecto en Hugging Face: https://huggingface.co/collections/HassanB4/beyond-mae-ancestry-stratified-warfarin-dose-prediction-6a79b7f715e8533e72db4b4e
- Modelo AutoML sobre IWPC-6256: https://huggingface.co/HassanB4/warfarisk-autogluon-6256
- Modelo AutoML sobre la segunda cohorte: https://huggingface.co/HassanB4/warfarisk-autogluon-1780
- Artículo: https://doi.org/10.3390/jpm16100531
- PharmGKB: https://www.pharmgkb.org/
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
