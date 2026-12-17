# ecmwf/aifs-ens-2.0

## Resumen

AIFS ENS v2 es el sistema de predicción meteorológica probabilística basado en aprendizaje automático desarrollado por el Centro Europeo de Predicciones Meteorológicas a Plazo Medio (ECMWF). Forma parte de la familia AIFS (Artificial Intelligence Forecasting System) junto con AIFS Single v2, y se ejecuta de forma operativa generando un conjunto (ensemble) de 51 miembros con horizonte de 15 días y resolución temporal de 6 horas, cuatro veces al día (00, 06, 12 y 18 UTC).

El modelo emplea una arquitectura de tipo encoder-processor-decoder: un codificador y un decodificador basados en redes neuronales de grafos (GNN) combinados con un procesador transformer de ventana deslizante. La versión v2 introduce componentes nuevos respecto a v1: un componente de oleaje con 11 variables (las primeras predicciones operativas de oleaje basadas en datos de ECMWF), una variable de nieve adicional, predicción de trayectorias de ciclones tropicales, dos variables adicionales para armonizar con AIFS Single (vsw y cp), una representación mejorada de la estratosfera con niveles de presión a 10 hPa y una función de pérdida multi-escala que sustituye a la función afCRPS de v1.

Es relevante ahora porque supone la consolidación de un sistema de predicción probabilística puramente basado en datos en un entorno operativo real, con pesos publicados bajo licencia CC BY 4.0 y acceso gratuito a los datos de predicción a través de las plataformas de datos abiertos de ECMWF. El repositorio ocupa 2,6 GB y se distribuye a través de la librería Anemoi, el marco de código abierto co-desarrollado por ECMWF y los servicios meteorológicos nacionales europeos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-processor-decoder: GNN en codificador y decodificador, transformer de ventana deslizante como procesador |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de predicción meteorológica, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (etiqueta de idioma del repositorio) |
| Licencia | CC BY 4.0 para los pesos de inferencia; Apache 2.0 para el notebook de demostración y scripts |
| Formato de pesos | checkpoint de Anemoi (tamaño del repositorio: 2,6 GB) |

Especificaciones adicionales relevantes:

| Parametro | Valor |
|---|---|
| Resolución horizontal | ~31 km (componente atmosférico) |
| Resolución vertical | 14 niveles de presión: 10 (nuevo), 50, 100, 150, 200, 250, 300, 400, 500, 600, 700, 850, 925 y 1000 hPa |
| Miembros del ensemble | 51 |
| Horizonte de predicción | 15 días, con paso temporal de 6 horas |
| Frecuencia operativa | 4 ejecuciones diarias (00, 06, 12 y 18 UTC) |
| Componentes | Atmósfera, tierra, oleaje (11 variables) y ciclones tropicales |
| Librería | Anemoi |
| Pipeline | graph-ml |

## Arquitectura y entrenamiento

AIFS ENS v2 sigue un diseño modular encoder-processor-decoder. El codificador y el decodificador son redes neuronales de grafos que operan sobre una representación en grafo de la malla atmosférica, mientras que el procesador central es un transformer de ventana deslizante que propaga la información temporal entre pasos de predicción. El diseño admite varios niveles de paralelismo para entrenar con datos de entrada de alta resolución. En v2 se revisaron las características del grafo, utilizando más aristas en el decodificador.

Los cambios arquitectónicos y de entrenamiento respecto a AIFS ENS v1 incluyen: la sustitución de la función de pérdida afCRPS por una pérdida multi-escala (descrita en el artículo de 2025 sobre formulación de pérdida multi-escala para modelos probabilísticos con optimización de puntuaciones propias); la imposición del mismo acotado de variables que usa AIFS Single para mejorar la consistencia física; y un régimen de entrenamiento mejorado que emplea un año adicional de datos de entrenamiento respecto a v1. La documentación disponible no detalla el número exacto de tokens ni la composición completa del conjunto de datos de pre-entrenamiento (la model card se interrumpe en esa sección).

## Capacidades

- Predicción meteorológica global probabilística a medio plazo: ensemble de 51 miembros con horizonte de 15 días y paso de 6 horas.
- Predicción de oleaje: componente nuevo con 11 variables, primera predicción operativa de oleaje basada en datos de ECMWF.
- Predicción de trayectorias de ciclones tropicales.
- Variables atmosféricas en 14 niveles de presión, incluida la estratosfera a 10 hPa.
- Componente de tierra con variable de nieve adicional.
- Variables armonizadas con AIFS Single (vsw y cp).
- Velocidades verticales mejoradas: el parámetro W pasa de campo pronóstico a campo diagnóstico.
- Inferencia mediante `anemoi-inference`, con interfaz de línea de comandos (`anemoi-inference run inference.yaml`) y notebook de demostración.
- Acceso a datos de predicción operativos gratuitos a través de las plataformas de datos abiertos de ECMWF.
- No es un modelo de lenguaje: no tiene capacidades de generación de texto, tool calling, agentes ni razonamiento conversacional.

## Casos de uso

- Predicción operativa de fenómenos extremos: el ensemble de 51 miembros permite estimar la probabilidad de eventos como temporales, olas de calor o inundaciones, algo imposible con una predicción determinista única. Los servicios meteorológicos pueden usar la dispersión entre miembros para emitir alertas con incertidumbre cuantificada.
- Planificación de operaciones marítimas: el componente de oleaje con 11 variables permite anticipar altura y dirección de olas con 15 días de horizonte, útil para navieras, puertos y plataformas offshore que necesitan programar operaciones y rutas.
- Seguimiento de ciclones tropicales: la predicción de trayectorias permite a los servicios de protección civil y a las aerolíneas anticipar el impacto de ciclones con días de antelación, usando el ensemble para evaluar la probabilidad de cada trayectoria.
- Investigación en ciencias atmosféricas: los pesos publicados bajo CC BY 4.0 y la librería Anemoi permiten a grupos de investigación reproducir predicciones, evaluar el modelo frente a análisis de NWP y desarrollar variantes o mejoras sobre la arquitectura.
- Planificación energética: la predicción probabilística a 15 días de variables atmosféricas (viento, presión, nubosidad) es útil para estimar la generación renovable esperada y gestionar reservas en redes eléctricas.
- Evaluación y benchmarking de modelos meteorológicos de IA: al ser un sistema operativo con pesos abiertos, sirve como referencia para comparar nuevos modelos de predicción basados en datos frente a un estándar de ECMWF.
- Generación de escenarios para gestión de riesgos: los 51 miembros pueden alimentarse en modelos de impacto (hidrológicos, agrícolas, de seguros) para producir distribuciones de riesgo en lugar de escenarios únicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la habilidad de predicción de AIFS se evalúa comparando sus predicciones con análisis de predicción numérica del tiempo (NWP) y datos observacionales directos, pero no incluye tablas de métricas en el extracto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio de pesos ocupa 2,6 GB, lo que da una cota inferior del espacio de almacenamiento, pero el consumo de memoria en inferencia depende de la resolución del grafo y del número de miembros del ensemble.
- GPU recomendadas: no disponible. El modelo soporta varios niveles de paralelismo para entrenamiento con datos de alta resolución, lo que sugiere que la inferencia operativa se ejecuta en hardware de centro de datos, pero no se especifican modelos concretos.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: `anemoi-inference` (librería y CLI de ECMWF), ejecutable también con `uv run --extra inference anemoi-inference run inference.yaml`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Desarrollador | Tipo | Resolución | Horizonte | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| AIFS ENS v2 | ECMWF | Ensemble probabilístico (GNN + transformer) | ~31 km, 14 niveles | 15 días, 51 miembros | CC BY 4.0 (pesos) | Pesos en HF, datos operativos abiertos |
| AIFS ENS v1 | ECMWF | Ensemble probabilístico | ~31 km | 15 días | no disponible en la información | Sustituido por v2 |
| AIFS Single v2 | ECMWF | Predicción determinista | no disponible en la información | no disponible en la información | no disponible en la información | Pesos en HF (ecmwf/aifs-single-2.0) |

No se dispone de datos de modelos comparables de otros desarrolladores en la información proporcionada.

## Limitaciones y advertencias

- La model card del repositorio está incompleta en el extracto disponible: la sección de datos de entrenamiento se interrumpe y no se incluyen las secciones de evaluación, limitaciones conocidas ni especificaciones técnicas completas, por lo que pueden existir caveats documentados por ECMWF que no aparecen aquí.
- El modelo está diseñado exclusivamente para predicción meteorológica; no debe usarse para tareas de lenguaje natural ni como modelo generativo de texto.
- La etiqueta de idioma es únicamente "en", aunque en la práctica se trata de un modelo numérico sin componente lingüístico.
- Riesgo de alucinación en el sentido habitual de los modelos de lenguaje: no aplica, pero sí existe el riesgo de predicciones físicamente inconsistentes fuera de los regímenes cubiertos por los datos de entrenamiento; v2 impone el mismo acotado de variables que AIFS Single para mitigar incoherencias físicas.
- Licencia CC BY 4.0 para los pesos: permite uso comercial con atribución; el notebook de demostración y los scripts están bajo Apache 2.0.
- Los datos de predicción operativos se ofrecen gratuitamente a través de las plataformas de datos abiertos de ECMWF, pero el acceso y las condiciones deben verificarse en dichas plataformas.
- El modelo se actualiza y sustituye versiones anteriores (v2 reemplaza a v1 desde el 12 de mayo de 2026), por lo que pipelines de producción deben prever cambios de versión.
- No se dispone de información sobre sesgos, latencia en producción ni requisitos de hardware verificados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ecmwf/aifs-ens-2.0
- AIFS Single v2: https://huggingface.co/ecmwf/aifs-single-2.0
- AIFS ENS v1: https://huggingface.co/ecmwf/aifs-ens-1
- Documentación de Anemoi: https://anemoi.readthedocs.io/
- Repositorio anemoi-inference: https://github.com/ecmwf/anemoi-inference
- Artículo AIFS-CRPS (2024): https://arxiv.org/abs/2412.15832
- Artículo sobre pérdida multi-escala (2025): https://arxiv.org/abs/2506.10868
- Página de implementación de AIFS ENS v2: https://confluence.ecmwf.int/display/FCST/Implementation+of+AIFS+ENS+v2
- Datos abiertos de ECMWF: https://www.ecmwf.int/en/forecasts/datasets/open-data
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0.txt
- DOI del modelo: https://doi.org/10.57967/hf/8763
