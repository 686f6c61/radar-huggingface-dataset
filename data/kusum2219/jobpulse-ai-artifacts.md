# Kusum2219/JobPulse-AI-Artifacts

## Resumen

JobPulse AI — ML Artifacts es un repositorio de artefactos de machine learning publicado por el usuario Kusum2219 en Hugging Face. No contiene un modelo de lenguaje ni una red neuronal profunda, sino el conjunto de modelos y datos procesados que alimentan JobPulse AI, una plataforma de inteligencia de carrera orientada al analisis de roles profesionales, la identificacion de brechas de habilidades y la exploracion de la demanda historica de competencias en el mercado laboral de TI.

El componente principal es un clasificador de roles laborales basado en regresion logistica sobre caracteristicas TF-IDF, acompanado de un binarizador de habilidades, un vectorizador TF-IDF, nombres de clusters de carrera y perfiles de habilidades por carrera, todos serializados en formato pickle. El repositorio tambien incluye datos procesados: un fichero Parquet con ofertas agrupadas en clusters y un CSV con la demanda historica de habilidades.

Su relevancia es limitada pero concreta: sirve como ejemplo reproducible de un pipeline clasico de scikit-learn aplicado a datos de ofertas de empleo, con metricas declaradas por el autor (accuracy del 74,09% y macro F1 de 0,7325) obtenidas sobre etiquetas generadas por reglas, no verificadas de forma independiente. El tamano total del repositorio es de 0,1 GB y la licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline clasico de scikit-learn: vectorizador TF-IDF + regresion logistica (no es un transformer ni una red neuronal) |
| Parametros totales | No disponible (los modelos son clasicos; el numero de coeficientes depende del vocabulario TF-IDF y no se publica) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (no aplica a un clasificador TF-IDF) |
| Tipos de cuantizacion | No disponible (artefactos pickle de scikit-learn; no se distribuyen pesos cuantizados) |
| Idiomas soportados | No disponible (la model card no declara idiomas; los datos provienen de un dataset de ofertas de TI en ingles segun el titulo del dataset) |
| Licencia | MIT |
| Formato de pesos | Pickle (.pkl) para modelos y vectorizadores; Parquet (.parquet) y CSV (.csv) para datos |

## Arquitectura y entrenamiento

El repositorio no contiene una arquitectura de aprendizaje profundo. Se compone de cinco artefactos serializados con pickle: un vectorizador TF-IDF (`tfidf_vectorizer.pkl`), un clasificador de roles laborales basado en regresion logistica (`job_role_model.pkl`), un binarizador de habilidades (`skill_binarizer.pkl`), los nombres de clusters de carrera (`cluster_names.pkl`) y los perfiles de habilidades por carrera (`career_skill_profiles.pkl`). El flujo tipico es: vectorizar el texto de la oferta con TF-IDF, clasificar el rol con la regresion logistica y transformar las habilidades detectadas con el binarizador para construir perfiles por cluster.

Los datos de entrenamiento provienen de un dataset denominado IT Job Dataset 2023–2025, con 27.665 registros brutos, 18.678 registros limpios y 16.494 registros con habilidades reconocidas. La model card indica que las etiquetas de rol se generaron mediante reglas, por lo que las metricas reportadas reflejan el ajuste al etiquetado sintetico y no el rendimiento frente a anotaciones humanas independientes. No se documenta el uso de tecnicas como RLHF, DPO ni aumentacion de datos, ni se detalla la composicion exacta del dataset ni el procedimiento de clustering empleado para generar `jobs_clustered.parquet` y `historical_skill_demand.csv`.

## Capacidades

- Clasificacion de ofertas de empleo en roles laborales de TI mediante regresion logistica sobre caracteristicas TF-IDF.
- Extraccion y binarizacion de habilidades a partir del texto de las ofertas.
- Agrupacion de ofertas en clusters de carrera (los nombres de cluster se distribuyen en `cluster_names.pkl`).
- Generacion de perfiles de habilidades por carrera a partir de los clusters y las habilidades detectadas.
- Analisis de demanda historica de habilidades mediante el CSV `historical_skill_demand.csv`.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, audio ni tool calling: no es un modelo generativo.
- No dispone de modo de pensamiento ni de capacidades de agente.
- Soporte multilingue no disponible.

## Casos de uso

- Clasificacion automatica de ofertas de empleo: el clasificador de regresion logistica asigna un rol a cada oferta a partir de su texto TF-IDF, adecuado para ingesta por lotes de portales de empleo donde la latencia no es critica y el vocabulario esta acotado al dominio de TI.
- Analisis de brechas de habilidades: combinando el binarizador de habilidades con los perfiles por carrera se puede comparar el conjunto de habilidades de un candidato con el perfil de su rol objetivo y listar las carencias.
- Estudios de demanda historica: el fichero `historical_skill_demand.csv` permite trazar la evolucion de la demanda de habilidades entre 2023 y 2025 para informes de mercado o decisiones de formacion.
- Segmentacion de ofertas por cluster: los nombres de cluster y el Parquet `jobs_clustered.parquet` sirven para agrupar ofertas en familias de carrera y alimentar dashboards de analitica laboral.
- Prototipado de productos de orientacion profesional: al ser artefactos ligeros de scikit-learn, se integran facilmente en un backend Python para validar un producto de career intelligence antes de invertir en modelos mas complejos.
- Docencia y aprendizaje: el repositorio es un ejemplo completo y reproducible de pipeline TF-IDF + regresion logistica + clustering con licencia MIT, util en cursos de NLP clasico y analitica de datos.

## Benchmarks y rendimiento

Las unicas metricas publicadas por el autor en la model card son las siguientes, evaluadas sobre el split de test del proyecto con etiquetas de rol generadas por reglas:

| Metrica | Valor |
|---|---|
| Accuracy | 74,09% |
| Macro F1-score | 0,7325 |
| Weighted F1-score | 0,7306 |

La propia model card advierte de que estos resultados no representan una precision verificada de forma independiente en el mundo real. No se han publicado resultados de benchmarks en la informacion disponible para comparar con modelos de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; los artefactos son modelos clasicos de scikit-learn y se ejecutan en CPU, sin necesidad de GPU.
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente para la inferencia.
- Cabe en GPU consumer: si, aunque no es necesario; el repositorio completo ocupa 0,1 GB.
- Opciones de despliegue: carga directa con Python y scikit-learn mediante pickle; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no tratarse de un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles; dependeran del tamano del vocabulario TF-IDF y del volumen de ofertas a clasificar.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (clasificadores de roles laborales basados en scikit-learn publicados como artefactos).

## Limitaciones y advertencias

- Las etiquetas de entrenamiento se generaron mediante reglas, por lo que las metricas reportadas (accuracy 74,09%, macro F1 0,7325) miden el ajuste al etiquetado sintetico y no la precision real frente a anotaciones humanas.
- Los modelos son clasicos (TF-IDF + regresion logistica): no comprenden contexto largo, no razonan y no generan texto.
- Riesgo de sesgo derivado del dataset IT Job Dataset 2023–2025: la composicion, la procedencia geografica y la cobertura de roles no estan documentadas, lo que puede sesgar las predicciones hacia los roles y habilidades mas representados.
- El rendimiento fuera del dominio de TI o con vocabulario distinto al del entrenamiento sera previsiblemente bajo.
- La licencia MIT permite uso comercial, pero la model card restringe explicitamente el proposito a investigacion, aprendizaje e integracion con el backend de JobPulse AI.
- Los artefactos se distribuyen en pickle: solo deben cargarse ficheros de confianza y en un entorno Python y scikit-learn compatible, por el riesgo de ejecucion de codigo arbitrario inherente a este formato.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, y no se ha publicado documentacion sobre versiones de scikit-learn requeridas ni sobre el procedimiento de clustering.

## Enlaces

- Hugging Face: https://huggingface.co/Kusum2219/JobPulse-AI-Artifacts
- Codigo fuente en GitHub: https://github.com/Kusum2219/JobPulse-AI
