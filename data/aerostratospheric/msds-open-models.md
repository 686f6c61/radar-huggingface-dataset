# aerostratospheric/msds-open-models

## Resumen

`aerostratospheric/msds-open-models` no es un checkpoint único, sino una tarjeta índice (hub index) publicada por Aerostratospheric / Midwest Stratospheric Data Systems (Casey, Illinois) que apunta a un conjunto de modelos tabulares de scikit-learn orientados a meteorología, datos geoespaciales y clasificación de riesgos atmosféricos. El repositorio actúa como superficie de navegación: los pesos reales (`models/*.joblib`), el `config.json` y las métricas (`metrics.json`) se descargan de los repositorios de cada suite enlazada.

El índice cubre cuatro suites: `uogw-scientific-suite` (anomalías, índice térmico, precipitación, estrés térmico), `uogw-weather-forecast` (pronóstico superficial multic horizonte), `uogw-tornado-trends` (climatología SPC y tendencias del Medio Oeste) y `gir-open-tier-suite` (helpers públicos de peligro en nivel abierto). La metadata se alineó con el sello de entrenamiento del 18 de septiembre de 2026 y se retocó el 23 de septiembre de 2026 sin reentrenar pesos.

Es relevante como ejemplo de publicación de modelos científicos ligeros bajo licencia CC-BY-4.0 con datasets abiertos asociados (`uogw`, `gir`, `casey-openmeteo-hourly`, `spc-tornado-history`), aunque su naturaleza de índice y su escala (50 descargas, 0 likes) indican un proyecto incipiente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelos tabulares de scikit-learn (no se especifica el estimador concreto de cada cabeza; los artefactos son ficheros `.joblib`) |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; entrada tabular) |
| Tipos de cuantizacion | No aplica (artefactos `.joblib` de scikit-learn) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | `.joblib` (scikit-learn), acompañado de `config.json` y `metrics.json` |

## Arquitectura y entrenamiento

El hub no define una arquitectura neuronal sino un conjunto de cabezas de clasificación tabular implementadas con scikit-learn, empaquetadas como ficheros `.joblib`. Cada suite enlazada expone su propio `config.json` con la lista de `heads` y un `metrics.json` con las métricas de evaluación. El repositorio índice no incluye pesos propios: es una capa de metadatos y documentación.

El entrenamiento se realizó sobre datasets abiertos publicados por el mismo autor: `aerostratospheric/uogw` (Unified Open Global Weather) y `aerostratospheric/gir`, además de `casey-openmeteo-hourly` y `spc-tornado-history`. La metadata del índice se alineó con el sello de entrenamiento del 18 de septiembre de 2026 y se retocó el 23 de septiembre de 2026 (sincronización Lewis), sin reentrenamiento de pesos en esa fecha. No se documentan volúmenes de datos, composición del dataset, ni procesos de ajuste fino tipo RLHF/DPO, que no aplican a este tipo de modelos.

## Capacidades

- Clasificación tabular sobre variables meteorológicas y geoespaciales (`pipeline_tag: tabular-classification`).
- Detección de anomalías y cálculo de índices térmicos, de calor y de estrés térmico (suite `uogw-scientific-suite`).
- Pronóstico superficial multic horizonte para Casey y estaciones UOGW (suite `uogw-weather-forecast`).
- Investigación de climatología de tornados SPC y tendencias del Medio Oeste (suite `uogw-tornado-trends`).
- Helpers públicos de evaluación de peligro en nivel abierto (suite `gir-open-tier-suite`).
- No soporta generación de texto, tool calling, agentes, visión ni capacidades multimodales: es un conjunto de modelos predictivos tabulares.
- Idioma de la documentación y los datasets: inglés.

## Casos de uso

- Clasificación de condiciones meteorológicas adversas: cargar una cabeza de `uogw-scientific-suite` con `joblib.load` y aplicarla sobre registros tabulares horarios de estaciones UOGW para etiquetar eventos de estrés térmico o anomalías.
- Pronóstico operativo de corto plazo en estaciones locales: usar las cabezas de `uogw-weather-forecast` para generar predicciones superficiales multic horizonte sobre datos de `casey-openmeteo-hourly`, útil en cuadros de mando de observatorios ciudadanos.
- Análisis de tendencias de tornados: aplicar `uogw-tornado-trends` sobre el histórico `spc-tornado-history` para estudiar la evolución de la frecuencia e intensidad en el Medio Oeste estadounidense.
- Evaluación de peligro en nivel abierto: integrar `gir-open-tier-suite` en pipelines de alerta temprana para entornos educativos o de investigación, sin acceso a datos clasificados.
- Educación y divulgación: usar el índice como punto de entrada reproducible para cursos que enseñen flujos de trabajo con scikit-learn y datasets meteorológicos abiertos.
- Prototipado de investigación geoespacial: combinar los datasets `uogw` y `gir` con las cabezas de clasificación para experimentos de etiquetado automático de eventos atmosféricos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Cada suite enlazada incluye su propio `metrics.json` con métricas de evaluación, pero los valores concretos no aparecen en la tarjeta índice.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en sentido estricto; al tratarse de modelos tabulares de scikit-learn basados en `.joblib`, la inferencia se ejecuta en CPU y el consumo de memoria depende del tamaño del artefacto y del estimador concreto (no documentado).
- GPU recomendadas: no necesarias; los modelos de scikit-learn se ejecutan típicamente en CPU. No se documentan requisitos de GPU.
- Cabe en GPU consumer: no aplica; el despliegue habitual es en CPU.
- Opciones de despliegue: carga directa con `huggingface_hub.snapshot_download` + `joblib.load` como muestra la tarjeta; no se documentan servidores de inferencia tipo vLLM, TGI, Ollama ni llama.cpp.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | `aerostratospheric/msds-open-models` | Suites enlazadas (`uogw-*`, `gir-*`) | Modelos meteorológicos neuronales (p. ej. GraphCast, Pangu-Weather) |
|---|---|---|---|
| Naturaleza | Índice / hub card | Modelos tabulares scikit-learn | Modelos neuronales de reanálisis y pronóstico global |
| Parámetros | No disponible (índice) | No disponible | Cientos de millones a miles de millones |
| Contexto / entrada | Tabular | Tabular | Rejillas lat-lon y series temporales |
| Licencia | CC-BY-4.0 | CC-BY-4.0 | Variable (investigación o propietaria) |
| Disponibilidad | Hugging Face (50 descargas, 0 likes) | Hugging Face | Mayoritariamente publicado con código y pesos |

No se dispone de comparaciones cuantitativas con alternativas porque no hay métricas publicadas en la información proporcionada.

## Limitaciones y advertencias

- El repositorio es un índice, no un checkpoint cargable; los pesos deben descargarse de los repositorios de cada suite.
- No es una autoridad oficial de pronóstico ni de alertas meteorológicas: la propia tarjeta indica explícitamente que no debe tratarse como tal.
- Restringido a nivel abierto GIR: no usar como sustituto de herramientas clasificadas o militares; el autor declara que nunca ofrece acceso clasificado.
- Los datos pueden estar desactualizados: la tarjeta señala un hueco de ingesta en el flujo de radiación (`gmc-800/latest.json` con fecha 2026-09-16, no en vivo).
- No se documentan sesgos, tasas de alucinación ni límites de idioma más allá del inglés; al ser modelos de clasificación tabular, no aplican los fenómenos de alucinación de LLMs, pero sí el riesgo de degradación por distribución de datos distinta a la de entrenamiento.
- La licencia CC-BY-4.0 permite uso comercial con atribución; verificar que los datasets fuente incluidos en `uogw`/`gir` mantengan la misma licencia.
- Proyecto con muy poca tracción (50 descargas, 0 likes) y sin benchmarks publicados; cualquier uso en producción requiere evaluación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aerostratospheric/msds-open-models
- Suite científica: https://huggingface.co/aerostratospheric/uogw-scientific-suite
- Suite de pronóstico: https://huggingface.co/aerostratospheric/uogw-weather-forecast
- Suite de tornados: https://huggingface.co/aerostratospheric/uogw-tornado-trends
- Suite GIR abierta: https://huggingface.co/aerostratospheric/gir-open-tier-suite
- Dataset UOGW: https://huggingface.co/datasets/aerostratospheric/uogw
- Dataset GIR: https://huggingface.co/datasets/aerostratospheric/gir
- Dataset `casey-openmeteo-hourly`: https://huggingface.co/datasets/aerostratospheric/casey-openmeteo-hourly
- Dataset `spc-tornado-history`: https://huggingface.co/datasets/aerostratospheric/spc-tornado-history
- Sitio del autor: https://www.aerostratospheric.com
- Repositorio UOGW en GitHub: https://github.com/Midwest-Stratospheric/Unified-Open-Global-Weather
- Knowledge base (overview xDataHub): https://www.aerostratospheric.com/contact/knowledgebase.php?article=93
- Knowledge base (flights framing): https://www.aerostratospheric.com/contact/knowledgebase.php?article=94
- Live Data Hub: https://www.aerostratospheric.com/msds-data-hub.html
- Archivo de vuelos: https://www.aerostratospheric.com/flights.html
