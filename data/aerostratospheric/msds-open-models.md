# aerostratospheric/msds-open-models

## Resumen

`aerostratospheric/msds-open-models` no es un modelo de lenguaje ni una red neuronal profunda: es una tarjeta índice publicada en Hugging Face que actúa como directorio de una familia de modelos tabulares basados en scikit-learn, orientados a meteorología, climatología de tornados y datos geoespaciales abiertos. Lo desarrolla Aerostratospheric / Midwest Stratospheric Data Systems, con sede en Casey, Illinois, y su función es enlazar a cuatro suites de modelos independientes (`uogw-scientific-suite`, `uogw-weather-forecast`, `uogw-tornado-trends` y `gir-open-tier-suite`), cada una de las cuales distribuye sus propios pesos en formato joblib junto con `config.json` y `metrics.json`.

El repositorio resuelve un problema de descubrimiento y trazabilidad: centraliza el mapa de modelos, las fechas de reentrenamiento previstas (en torno a las 12:00, 12:15, 12:30 y 20:00 UTC según la suite) y el estado de frescura de los datos asociados. La metadata del índice se alineó por última vez con el sello de entrenamiento del 18 de septiembre de 2026 y el paquete se retocó el 23 de septiembre de 2026 sin reentrenar pesos, un detalle relevante para quien evalúe la vigencia del artefacto.

Es relevante ahora porque ejemplifica un patrón creciente de publicación científica abierta en Hugging Face basada en modelos clásicos de machine learning (scikit-learn) en lugar de LLM, con licencia CC-BY-4.0, datos complementarios abiertos y un enfoque explícito en no ser autoridad oficial de pronóstico ni advertencia meteorológica. No hay arquitectura transformer, ni parámetros en el sentido habitual, ni ventana de contexto: la ficha siguiente adapta la estructura obligatoria a esa realidad y marca como no disponible todo lo que no aplica o no se documenta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelos tabulares de scikit-learn (clasificación tabular); el repositorio es un índice, no un checkpoint único |
| Parámetros totales | no disponible (no aplica a modelos sklearn; no se publica recuento) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada tabular, no secuencial) |
| Tipos de cuantización | no disponible (no aplica; pesos en joblib) |
| Idiomas soportados | en |
| Licencia | cc-by-4.0 |
| Formato de pesos | joblib (`models/*.joblib`), más `config.json` y `metrics.json` por suite |

## Arquitectura y entrenamiento

El repositorio índice no contiene un modelo entrenado. Cada suite enlazada distribuye uno o varios estimadores de scikit-learn serializados con joblib, cargados mediante `snapshot_download` y `joblib.load` a partir de la lista de cabeceras (`heads`) declarada en el `config.json` de cada suite. La pipeline declarada en el hub es `tabular-classification`, lo que sitúa la tarea en clasificación sobre features tabulares derivadas de datos meteorológicos y geoespaciales, no en generación de texto.

No se documentan en la información disponible el número de muestras de entrenamiento, la composición exacta de los datasets, ni si hubo ajuste fino, validación cruzada o calibración posterior. Los datasets asociados son `aerostratospheric/uogw` y `aerostratospheric/gir`, con complementarios citados como `casey-openmeteo-hourly` y `spc-tornado-history`. El índice registra una sincronización de los datasets `uogw` y `gir` el 2026-09-23T18:29:53Z y advierte de un hueco de ingesta en el dato de radiación (`gmc-800/latest.json`, todavía en 2026-09-16), lo que condiciona la frescura de cualquier reentrenamiento derivado.

## Capacidades

- Clasificación tabular sobre variables meteorológicas y geoespaciales, según la pipeline declarada.
- Cabeceras específicas por suite: anomalías, índice térmico, índice de calor, precipitación y estrés por calor en `uogw-scientific-suite`.
- Pronóstico superficial multi-horizonte para Casey y UOGW en `uogw-weather-forecast`.
- Climatología de tornados de SPC y análisis de tendencias del Medio Oeste en `uogw-tornado-trends`.
- Helpers de peligro público de nivel abierto en `gir-open-tier-suite`.
- Soporte de tool calling / function calling: no disponible (no es un modelo generativo).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no; el hub declara únicamente inglés.
- Capacidades especiales: no hay modo thinking, visión ni audio; el valor añadido es la organización por suites con metadata de frescura y reentrenamiento.

## Casos de uso

- Descubrimiento de modelos científicos abiertos: un investigador recorre el índice para localizar la suite adecuada (por ejemplo, `uogw-weather-forecast` para pronóstico superficial) antes de descargar pesos concretos, evitando buscar a ciegas entre repositorios.
- Reproducibilidad de pipelines meteorológicos: el patrón de carga documentado (`snapshot_download` + `config.json` + `joblib.load`) permite reconstruir la inferencia de una cabecera concreta de forma determinista en un entorno con scikit-learn fijado por versión.
- Docencia y aulas: el propio autor invita a classrooms al «atmospheric commons»; el índice sirve como punto de entrada para prácticas con datos abiertos de UOGW y GIR sin necesidad de infraestructura GPU.
- Auditoría de frescura de datos: el apartado de freshness permite a un equipo comprobar si los datasets y el overlay de la estación KILCASEY47 están al día antes de usar las predicciones en un análisis, detectando huecos de ingesta como el de radiación.
- Investigación climatológica de tornados: la suite `uogw-tornado-trends`, enlazada desde el índice, se usaría para estudiar tendencias del Medio Oeste a partir de la climatología de SPC, con la cautela de que no es autoridad oficial de avisos.
- Integración en cuadros de mando geoespaciales: al ser modelos sklearn ligeros y serializados en joblib, encajan en servicios backend de baja latencia que consumen features tabulares y devuelven clasificaciones, sin dependencia de GPUs.
- Trazabilidad de versiones en producción: el índice registra sellos de entrenamiento y fechas de retoque, lo que facilita fijar la versión de suite usada en un despliegue y documentar qué se actualizó y qué no.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El índice remite a los ficheros `metrics.json` de cada suite, pero no se incluyen cifras en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; los modelos sklearn se ejecutan en CPU y la memoria depende del tamaño del estimador joblib, no de VRAM.
- GPU recomendadas: no aplica; no se documenta soporte GPU para estas suites.
- Cabe en GPU de consumo: no aplica en el sentido habitual; el despliegue es en CPU.
- Opciones de despliegue: Python con scikit-learn y huggingface_hub (`snapshot_download` + `joblib.load`); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (índices de suites sklearn para meteorología abierta) con los que establecer una comparación de parámetros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- El repositorio es un índice de navegación, no un checkpoint: cargar pesos desde él directamente no es posible; hay que acudir a las suites enlazadas.
- No es autoridad oficial de pronóstico ni de avisos meteorológicos; el propio autor lo declara explícitamente y limita el alcance a ciencia abierta.
- El dato de radiación (`gmc-800/latest.json`) presenta un hueco de ingesta (2026-09-16 frente a la sincronización del 2026-09-23), lo que puede sesgar análisis que dependan de esa variable.
- Los pesos no se reentrenaron el 2026-09-23; ese retoque fue solo de metadata y `FRESHNESS.md`, por lo que la fecha de actualización del hub no refleja una mejora del modelo.
- Idioma limitado al inglés en la metadata del hub.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero exige citar adecuadamente; conviene revisar los términos de cada suite enlazada, que pueden diferir.
- Riesgo de alucinación: no aplica en el sentido de un LLM, pero sí existe riesgo de sobreinterpretar predicciones tabulares fuera de la distribución de entrenamiento, que no se documenta.
- Sesgos conocidos: no disponibles; la cobertura geográfica parece centrada en Casey, Illinois y el Medio Oeste estadounidense, lo que limita la extrapolación a otras regiones.
- El ecosistema depende de la versión de scikit-learn y de joblib; cambios de versión pueden romper la carga de los estimadores serializados.

## Enlaces

- Hugging Face (índice): https://huggingface.co/aerostratospheric/msds-open-models
- Suite científica UOGW: https://huggingface.co/aerostratospheric/uogw-scientific-suite
- Pronóstico meteorológico UOGW: https://huggingface.co/aerostratospheric/uogw-weather-forecast
- Tendencias de tornados UOGW: https://huggingface.co/aerostratospheric/uogw-tornado-trends
- Suite de nivel abierto GIR: https://huggingface.co/aerostratospheric/gir-open-tier-suite
- Dataset UOGW: https://huggingface.co/datasets/aerostratospheric/uogw
- Dataset GIR: https://huggingface.co/datasets/aerostratospheric/gir
- Dataset Casey OpenMeteo horario: https://huggingface.co/datasets/aerostratospheric/casey-openmeteo-hourly
- Dataset histórico de tornados SPC: https://huggingface.co/datasets/aerostratospheric/spc-tornado-history
- Sitio del editor: https://midwestsds.com
- Repositorio Git UOGW: https://github.com/Midwest-Stratospheric/Unified-Open-Global-Weather
- Overview para desarrolladores UOGW / xDataHub: https://midwestsds.com/contact/knowledgebase.php?article=93
- Marco de vuelos: https://midwestsds.com/contact/knowledgebase.php?article=94
- Data Hub en vivo: https://www.midwestsds.com/msds-data-hub.html
- Archivo de vuelos: https://www.midwestsds.com/flights.html
