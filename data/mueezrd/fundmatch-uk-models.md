# mueezrd/fundmatch-uk-models

## Resumen

FundMatch UK models es una coleccion de artefactos de aprendizaje automatico clasico, no un modelo de lenguaje neuronal. La publica el usuario mueezrd como parte de un proyecto academico (asignatura CS5079) que alimenta una aplicacion Streamlit llamada FundMatch UK, orientada a emparejar proyectos de investigacion con financiadores britanicos y a estimar rangos de financiacion. El repositorio agrupa cuatro componentes serializados con joblib y almacenados en formato Parquet: un clasificador de financiadores, un recuperador de proyectos similares, metadatos de resultados de busqueda y un modelo de regresion por cuantiles para el rango de financiacion.

Tecnicamente se apoya en scikit-learn 1.9.1 y en tecnicas de recuperacion de informacion basadas en TF-IDF, sin transformers ni arquitecturas de atencion. El corpus de entrenamiento procede de UKRI Gateway to Research (gtr.ukri.org), recopilado por el equipo del proyecto. El repositorio ocupa 0,3 GB y no registra descargas ni interacciones en el momento de la consulta.

Su relevancia es limitada fuera del contexto del proyecto: no es un modelo generativo, no soporta conversacion ni tool calling, y su licencia figura como "other" con la advertencia explicita de que el autor no esta afiliado ni respaldado por UKRI. Resulta util como referencia de pipeline de NLP clasico aplicado a datos de financiacion publica, pero no como modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TF-IDF + regresion logistica (clasificador); TF-IDF para recuperacion; regresion por cuantiles con boosting y recalibracion CQR asimetrica (rango de financiacion) |
| Parametros totales | no disponible (modelos estadisticos, no redes neuronales) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (TF-IDF con vocabulario de 100.000 terminos en el recuperador) |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | no disponible (presumiblemente ingles, por el corpus UKRI, sin confirmacion en la model card) |
| Licencia | other |
| Formato de pesos | joblib (`.joblib`) y Parquet (`.parquet`) |

## Arquitectura y entrenamiento

El repositorio contiene cuatro artefactos independientes. El clasificador de financiadores combina vectorizacion TF-IDF con regresion logistica. El recuperador de proyectos similares usa TF-IDF con un vocabulario de 100.000 terminos calculado sobre todos los proyectos. Los metadatos de resultados (titulos, financiadores, anos, importes y enlaces a GtR) se guardan en `search_meta.parquet`. El modelo de rango de financiacion emplea cinco cuantiles con boosting sobre caracteristicas de metadatos y texto, mas una recalibracion mediante CQR (conformalized quantile regression) asimetrica y un ajuste por desplazamiento sobre el ano 2024.

El entrenamiento se realizo sobre registros de proyectos del UKRI Gateway to Research recopilados por el equipo. La model card no detalla el numero de muestras, la composicion del dataset, el proceso de validacion ni si hubo ajuste fino adicional. Todos los artefactos se generaron con scikit-learn 1.9.1 y deben cargarse con esa misma version para evitar incompatibilidades de serializacion. Las cifras de evaluacion que justifican cada eleccion se encuentran en `models/deployment.json`, no reproducidas en el README.

## Capacidades

- Clasificacion de texto para asignar un proyecto a un financiador (TF-IDF + regresion logistica).
- Recuperacion de proyectos similares mediante similitud TF-IDF sobre un vocabulario de 100.000 terminos.
- Devolucion de metadatos asociados a cada resultado: titulo, financiador, ano, importe y enlace a GtR.
- Estimacion de rango de financiacion mediante regresion por cuantiles con calibracion conformal.
- Ajuste explicito al cambio distribucional del ano 2024 en la prediccion de importes.
- No soporta generacion de texto, razonamiento, codigo, vision, audio, tool calling ni agentes.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Clasificacion de propuestas academicas por financiador: dado el texto de un proyecto, el clasificador TF-IDF + regresion logistica devuelve el financiador mas probable dentro del ecosistema UKRI, util para orientar solicitudes.
- Busqueda de proyectos similares: el recuperador TF-IDF permite localizar proyectos previos con texto parecido, apoyando la revision de literatura gris o la identificacion de antecedentes financiados.
- Estimacion de presupuesto solicitado: el modelo de cuantiles devuelve un intervalo de financiacion esperado a partir de metadatos y texto, con recalibracion CQR para mayor cobertura empirica.
- Integracion en la app Streamlit FundMatch UK: los cuatro artefactos estan pensados para cargarse directamente en esa aplicacion y servir sus pantallas de clasificacion, busqueda y prediccion.
- Analisis exploratorio de financiacion publica britanica: los metadatos en Parquet permiten agregar importes por financiador, ano o area tematica sin volver a consultar GtR.
- Prototipado rapido de pipelines de NLP clasico: sirve como plantilla reproducible (scikit-learn 1.9.1, joblib, Parquet) para proyectos docentes con requisitos de computo minimos.
- Demostracion de calibracion conformal: el componente de rango de financiacion ilustra el uso de CQR asimetrica con ajuste por desplazamiento temporal en un caso real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a `models/deployment.json` para las cifras de evaluacion, pero no las reproduce en el README.

## Requisitos de hardware

- Inferencia en CPU: los modelos TF-IDF y de regresion logistica no requieren GPU; un equipo convencional con varios GB de RAM es suficiente.
- VRAM estimada: no aplica (no hay componentes neuronales).
- GPU recomendadas: ninguna; no se obtiene ventaja del uso de A100, H100 ni RTX 4090.
- Despliegue: carga directa con joblib en Python y scikit-learn 1.9.1, servido a traves de Streamlit u otro framework web.
- Latencia y throughput: no disponibles; dependen del tamano del vocabulario TF-IDF y del hardware, pero previsiblemente en el orden de milisegundos por consulta en CPU.
- Almacenamiento: el repositorio completo ocupa 0,3 GB, incluyendo el vocabulario de 100.000 terminos y los metadatos Parquet.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FundMatch UK models | TF-IDF + regresion logistica / cuantiles | no disponible | no aplica | other | Hugging Face, 0 descargas |
| TF-IDF + LinearSVC (scikit-learn) | Clasificacion de texto clasica | no disponible | no aplica | BSD-3 | Incluido en scikit-learn |
| Sentence-BERT (p. ej. all-MiniLM-L6-v2) | Recuperacion semantica densa | ~22 M | 256-512 tokens | Apache 2.0 | Hugging Face, ampliamente usado |
| XGBoost / LightGBM con quantile objective | Regresion por cuantiles | no disponible | no aplica | Apache 2.0 / MIT | Repositorios oficiales |

La comparativa es orientativa: FundMatch UK models esta especializado en el dominio UKRI y no es directamente intercambiable con recuperadores densos ni con LLM generativos.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no soporta conversacion ni tool calling.
- Entrenado exclusivamente con datos de UKRI Gateway to Research; el dominio y el idioma estan acotados a ese corpus.
- La licencia "other" no especifica condiciones de uso comercial; la model card indica que se aplican los terminos de uso de la fuente y que falta anadir el credito requerido.
- El autor declara no estar afiliado ni respaldado por UKRI; no debe presentarse como herramienta oficial.
- Dependencia estricta de scikit-learn 1.9.1: otras versiones pueden fallar al deserializar los `.joblib`.
- Riesgo de deriva temporal: el modelo de financiacion incluye un ajuste explicito para 2024, pero no hay garantia de validez para anos posteriores.
- Sin datos publicos de evaluacion en la model card; las metricas solo estan en `deployment.json` y no son verificables desde el README.
- Cero descargas y cero likes: no hay evidencia de uso externo ni de validacion por terceros.
- Riesgo de sesgo por composicion del corpus UKRI (areas tematicas, financiadores y periodos sobrerrepresentados), no cuantificado en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mueezrd/fundmatch-uk-models
- UKRI Gateway to Research (fuente de datos): https://gtr.ukri.org
- scikit-learn (version requerida 1.9.1): https://scikit-learn.org
- Streamlit (framework de la app): https://streamlit.io
