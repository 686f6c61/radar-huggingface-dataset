# gridfm/genco-pf-contingency

## Resumen

GENCO PF Contingency es un artefacto de modelo e infraestructura de datos publicado por el proyecto gridfm para reproducir los experimentos de contingencias N-1 a N-20 sobre la red eléctrica Texas 2000-bus, correspondientes a las secciones 5.5.1 y 5.5.2 del artículo GENCO. No es un modelo de lenguaje: es un checkpoint de un modelo de aprendizaje automático orientado a flujo de potencias (power flow) y análisis de contingencias en sistemas eléctricos, acompañado de predicciones, residuos de bus DC y datos crudos en formato Parquet.

El repositorio contiene el checkpoint del artículo en `model/training_bs_16/` (con `best_model_state_dict.pt` y `normalizer_stats.pt`), los parámetros de entrenamiento en `mlflow/train/training_bs_16/`, y los resultados de evaluación en `mlflow/eval/test_<k>/` con `predictions.parquet` y `dc_bus_residuals.parquet` para cada nivel de contingencia. El tamaño del repositorio (218,6 GB) refleja principalmente los datos crudos de las redes de entrenamiento y prueba, no los pesos del modelo.

Su relevancia es acotada pero clara: sirve como referencia reproducible para investigadores que trabajen en aprendizaje automático aplicado a redes eléctricas, particularmente en la predicción de flujo de potencias bajo contingencias y en la reconstrucción de estados de red a partir de predicciones. La licencia Apache 2.0 facilita su reutilización, aunque la ausencia de una model card descriptiva limita la evaluación sin consultar el código y el artículo asociados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`best_model_state_dict.pt`, `normalizer_stats.pt`) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo. El checkpoint se distribuye como un `state_dict` de PyTorch junto con estadísticas de normalización (`normalizer_stats.pt`), lo que indica un pipeline de preprocesado con normalización de entradas y salidas. Los parámetros de entrenamiento se conservan en `mlflow/train/training_bs_16/`, lo que sugiere un tamaño de batch de 16 durante el entrenamiento, pero no se detalla el número de capas, tipo de bloque (transformer, GNN, MLP u otro) ni función de pérdida.

El dominio de entrenamiento es explícito: la red Texas 2000-bus con el caso `Texas2k_case1_2016summerpeak`. Los datos crudos por split se encuentran en `data/<split>/Texas2k_case1_2016summerpeak/raw/` en formato Parquet, y no existe directorio `processed/`, lo que implica que el preprocesado se realiza en los scripts del repositorio gridfm-graphkit. La evaluación cubre contingencias N-1 hasta N-20, y la sección 5.5.2 reconstruye `data/light/` a partir de las predicciones N-2 junto con las tablas de buses y ramas N-2.

## Capacidades

- Predicción de flujo de potencias (power flow) sobre la red Texas 2000-bus.
- Evaluación de contingencias N-1 a N-20, con predicciones y residuos de bus DC por nivel de contingencia.
- Generación de residuos DC por bus (`dc_bus_residuals.parquet`), útiles para analizar el error del modelo respecto al modelo DC de referencia.
- Reconstrucción de datos de red a partir de predicciones: la sección 5.5.2 reutiliza las predicciones N-2 y las tablas de buses y ramas para reconstruir `data/light/`.
- Reproducibilidad de experimentos mediante MLflow (parámetros de entrenamiento y artefactos de evaluación).
- No se documentan capacidades de generación de texto, código, matemáticas, visión, tool calling, agentes ni multilingüismo.

## Casos de uso

- Reproducción de resultados del artículo GENCO: cargar `model/training_bs_16/best_model_state_dict.pt` y `normalizer_stats.pt` con los scripts de `genco-paper-repro/scripts/contingency` para verificar las métricas de las secciones 5.5.1 y 5.5.2.
- Investigación en aprendizaje automático para redes eléctricas: usar el par predicciones/residuos DC como base para comparar nuevas arquitecturas sobre el mismo benchmark Texas 2000-bus.
- Análisis de contingencias N-k: los ficheros `mlflow/eval/test_<k>/predictions.parquet` permiten estudiar cómo degrada la predicción al aumentar k de 1 a 20 sin reentrenar.
- Desarrollo de pipelines de evaluación: los Parquet crudos por split permiten construir métricas propias (error de tensión, error de flujo en ramas) y contrastarlas con las predicciones publicadas.
- Reconstrucción de estados de red: el flujo de la sección 5.5.2 (predicciones N-2 más tablas de buses y ramas) sirve como plantilla para tareas de state estimation a partir de predicciones parciales.
- Docencia y formación: el conjunto de datos y checkpoints permite a estudiantes reproducir un experimento completo de ML aplicado a sistemas de potencia con datos reales de gran escala.
- Integración en herramientas de planificación: los residuos DC por bus pueden alimentar análisis de sensibilidad y estudios de seguridad operativa en entornos de simulación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del checkpoint no se indica y el repositorio (218,6 GB) incluye mayoritariamente datos, no pesos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: inferencia mediante PyTorch cargando el `state_dict`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos de lenguaje, no aplicables a este artefacto).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros modelos de la misma categoría (predicción de flujo de potencias en redes eléctricas) con los que establecer una comparación de parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- La model card no describe arquitectura, tamaño, hiperparámetros ni datos de entrenamiento más allá del caso Texas 2000-bus; evaluar el modelo sin consultar el artículo y los scripts es inviable.
- El modelo está especializado en una única red y un único caso (`Texas2k_case1_2016summerpeak`); no hay evidencia de generalización a otras topologías o condiciones estacionales.
- El repositorio es muy pesado (218,6 GB) por los datos crudos en Parquet; la descarga completa puede no ser necesaria si solo se buscan los pesos.
- No hay directorio `processed/`: cualquier uso requiere ejecutar el preprocesado de gridfm-graphkit, lo que añade dependencias de código externas.
- Riesgo de alucinación no aplica en el sentido habitual (no es un modelo generativo de lenguaje), pero sí existe riesgo de error de predicción fuera del rango de contingencias evaluadas (N-1 a N-20).
- No se documentan sesgos, limitaciones idiomáticas ni restricciones de uso comercial; la licencia Apache 2.0 permite uso comercial, pero la ausencia de garantías y de documentación de procedencia de los datos de red debe considerarse antes de producción.
- Los resultados de evaluación publicados son predicciones y residuos, no métricas agregadas; hay que calcularlas a partir de los Parquet.

## Enlaces

- Hugging Face: https://huggingface.co/gridfm/genco-pf-contingency
- Scripts y configuraciones: https://github.com/gridfm/gridfm-graphkit/tree/genco-paper-repro/scripts/contingency
- Guía GENCO §5.5.1: https://github.com/gridfm/gridfm-paper-genco/blob/main/repro_instructions/5.5.1_PF_on_texas_contingency.md
- Repositorio del artículo GENCO: https://github.com/gridfm/gridfm-paper-genco
