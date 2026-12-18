# hsdeveloper/dev-salary-estimator-model

## Resumen

`hsdeveloper/dev-salary-estimator-model` es un modelo de regresión tabular desarrollado por el usuario hsdeveloper que estima el salario anual de un desarrollador (en USD, niveles de 2026) a partir de las respuestas de la encuesta anual de Stack Overflow Developer Survey. El problema que resuelve es la estimación de compensación con incertidumbre cuantificada: además de la predicción puntual, devuelve un intervalo que cubre el 90 % de desarrolladores similares.

Técnicamente no es un modelo de lenguaje ni una red neuronal profunda, sino un conjunto de árboles de decisión potenciados por gradiente (LightGBM) empaquetado en un único fichero `model.joblib` junto con el preprocesamiento (`TreePreprocessor`) y las listas de respuestas del formulario web. El punto de interés es su enfoque de regresión por cuantiles conformalizada, calibrada sobre datos de 2026 que no se usaron en el entrenamiento, con una cobertura empírica del 88-91 % en el retrotest de los años 2020 a 2026.

El repositorio tiene un tamaño declarado de 0.0 GB, sin descargas ni likes en el momento de la consulta, y está pensado para servirse a través del código del proyecto asociado (`salary_intel.serve.load_bundle`) en lugar de mediante APIs estándar de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gradient boosted decision trees (LightGBM), regresión tabular |
| Parametros totales | No disponible (499 árboles en el modelo puntual; 5 modelos cuantílicos adicionales) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada tabular, no secuencial) |
| Tipos de cuantizacion | No aplica (no es un modelo de pesos de red neuronal) |
| Idiomas soportados | No disponible (entrada tabular; el formulario web está en inglés) |
| Licencia | ODbL (Open Database License) |
| Formato de pesos | `model.joblib` (pickle de Python con objetos de pandas y scikit-learn) |

## Arquitectura y entrenamiento

El modelo puntual es un LightGBM "plano" de 499 árboles, reentrenado sobre todas las ediciones de la encuesta de 2011 a 2026. Los hiperparámetros se seleccionaron validando sobre 2026 mientras se entrenaba con 2011-2025, obteniendo un RMSE de validación de 0.663 sobre el logaritmo del salario. El intervalo del 90 % se construye con regresión por cuantiles conformalizada: dos modelos LightGBM cuantílicos (percentiles 5 y 95) entrenados con 2011-2025 y calibrados sobre las respuestas de 2026, que no vieron durante el entrenamiento. El retrotest año a año entre 2020 y 2026 reporta una cobertura del 88-91 %.

El paquete incluye también el preprocesamiento ajustado (`TreePreprocessor`) y las listas de respuestas que alimentan el formulario web. No hay información sobre número de muestras, composición exacta del dataset ni técnicas de regularización más allá de lo indicado. La carga requiere las versiones de librería fijadas en `requirements-serve.txt` del repositorio, ya que se serializan objetos de pandas y scikit-learn; el propio autor advierte de cargar únicamente ficheros pickle de confianza.

## Capacidades

- Predicción puntual de salario anual en USD (niveles de 2026) a partir de respuestas tabulares de la encuesta de Stack Overflow.
- Estimación de intervalo de predicción con cobertura nominal del 90 % mediante regresión por cuantiles conformalizada.
- Preprocesamiento integrado de variables categóricas y numéricas del formulario (`TreePreprocessor`).
- Inclusión de las listas de opciones válidas del formulario web para validar entradas.
- No soporta generación de texto, razonamiento, código, matemáticas ni visión.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües declaradas; el formulario está en inglés.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Herramienta pública de orientación salarial: el modelo alimenta el formulario web del proyecto `dev-salary-intelligence`, donde un desarrollador introduce sus respuestas de la encuesta y obtiene una estimación con rango del 90 %, útil para contextualizar ofertas.
- Análisis interno de compensación en empresas tecnológicas: se pueden pasar perfiles agregados (años de experiencia, país, rol, tecnologías) para obtener bandas salariales de referencia antes de definir políticas de retribución.
- Estudios de mercado para recruiters: estimar el salario esperado de un perfil concreto a partir de variables de la encuesta y comparar con la oferta actual, usando el intervalo como medida de dispersión.
- Investigación sobre brechas salariales: al ser un modelo tabular reproducible sobre datos públicos de Stack Overflow, permite analizar qué variables (país, tipo de empleo, tamaño de empresa, tecnologías) tienen mayor peso en la predicción.
- Validación de datos de encuestas: el intervalo conformalizado sirve para detectar respuestas atípicas o inconsistentes en nuevas ediciones de la encuesta comparando el salario declarado con el rango predicho.
- Educación y divulgación: el paquete incluye el preprocesamiento y las listas de respuestas, lo que facilita reproducir el flujo completo en talleres de machine learning tabular con datos reales.
- Integración en pipelines de análisis de RRHH: al cargarse con `salary_intel.serve.load_bundle`, puede invocarse desde scripts de Python para generar informes periódicos de bandas salariales por rol y región.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| RMSE de validación sobre log(salario), entrenando 2011-2025 y validando 2026 | 0.663 |
| Cobertura del intervalo del 90 % en retrotest 2020-2026 | 88-91 % |
| Número de árboles del modelo puntual | 499 |

No se han publicado resultados de benchmarks adicionales (por ejemplo, comparación con otros modelos de regresión tabular) en la información disponible.

## Requisitos de hardware

- Inferencia en CPU: el modelo es un conjunto de 499 árboles LightGBM más dos modelos cuantílicos; cabe holgadamente en memoria RAM convencional (el repositorio declara 0.0 GB, aunque el tamaño real del `model.joblib` no se detalla).
- No requiere GPU; puede ejecutarse en cualquier máquina con Python y las dependencias de `requirements-serve.txt`.
- No es adecuado para despliegue con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- El despliegue previsto es mediante el código del proyecto (`salary_intel.serve.load_bundle`) o como servicio HTTP propio envolviendo esa función.
- Latencia y throughput estimados: no disponibles; para un modelo LightGBM de este tamaño se espera latencia de milisegundos por petición en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de estimación salarial tabular con intervalos conformalizados sobre la encuesta de Stack Overflow. Como referencia genérica de la misma categoría (regresión tabular con gradient boosting) podrían citarse implementaciones estándar de LightGBM o XGBoost, pero sin datos de rendimiento comparables publicados para esta tarea concreta.

## Limitaciones y advertencias

- Los salarios son nominales, no ajustados por inflación; las comparaciones entre años deben interpretarse con cautela.
- Los encuestados de Stack Overflow no son una muestra aleatoria de desarrolladores, por lo que las predicciones heredan el sesgo de autoselección de la encuesta.
- El modelo es una estimación, no asesoramiento salarial; no debe usarse como única fuente para decisiones de contratación o negociación.
- La licencia ODbL impone obligaciones de atribución y compartir-al-igual sobre la base de datos derivada; conviene revisar su compatibilidad con el uso comercial previsto.
- El artefacto es un pickle de Python con objetos de pandas y scikit-learn; requiere las versiones exactas de `requirements-serve.txt` y solo debe cargarse desde fuentes de confianza.
- No hay información sobre sesgos específicos por país, género u otras variables demográficas más allá de la advertencia general sobre la muestra.
- El repositorio no declara idiomas soportados ni documentación adicional sobre el esquema exacto de entrada más allá de las listas del formulario.

## Enlaces

- Hugging Face: https://huggingface.co/hsdeveloper/dev-salary-estimator-model
- Repositorio del proyecto: https://github.com/hsdeveloper6/dev-salary-intelligence
- Stack Overflow Developer Survey: https://survey.stackoverflow.co/
- Licencia ODbL: https://opendatacommons.org/licenses/odbl/1-0/
