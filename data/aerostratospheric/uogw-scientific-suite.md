# aerostratospheric/uogw-scientific-suite

## Resumen

UOGW Scientific Suite es un conjunto de modelos de clasificación tabular publicados por Aerostratospheric (operado por Midwest Stratospheric Data Systems, una entidad sin ánimo de lucro de Illinois) bajo el identificador `aerostratospheric/uogw-scientific-suite`. El paquete se orienta a tareas atmosféricas y meteorológicas: detección de anomalías, cálculo de índice de calor y clasificación tabular sobre datos de observación, con etiquetas que lo vinculan a los datasets `aerostratospheric/uogw` y `aerostratospheric/gir`.

No es un modelo de lenguaje ni una red neuronal profunda: la librería declarada es `sklearn` y el formato de artefactos es `joblib`, lo que indica modelos clásicos de scikit-learn serializados. El repositorio ocupa 0,3 GB y se reentrena automáticamente cada día mediante GitHub Actions a partir del paquete UOGW en vivo y del archivo histórico de anomalías UOGW de GIR. Su relevancia es acotada pero clara: ofrece un pipeline reproducible de cribado científico con licencia CC-BY-4.0 y pesos descargables, sin dependencia de infraestructura GPU.

El autor declara explícitamente que el uso previsto es "research screening only", es decir, cribado para investigación, y no un producto oficial de pronóstico o de alertas meteorológicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelos clásicos de scikit-learn (clasificación tabular); familia concreta de estimadores no disponible |
| Parametros totales | No disponible (no es una red neuronal; el tamaño se mide por artefactos joblib) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (entrada tabular por filas; número de características no disponible) |
| Tipos de cuantizacion | No aplica (artefactos joblib de scikit-learn) |
| Idiomas soportados | Inglés (`en`) en metadatos y documentación; los datos son variables físicas numéricas |
| Licencia | CC-BY-4.0 |
| Formato de pesos | joblib (serialización de scikit-learn); tamaño del repositorio 0,3 GB |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna más allá de la librería (`sklearn`) y de la tarea declarada (`tabular-classification`). No se especifica si se trata de un único estimador o de una suite de varios modelos entrenados para sub-tareas distintas (anomalías, índice de calor, clasificación atmosférica), ni qué algoritmo concreto se emplea en cada uno. Tampoco se documentan hiperparámetros, número de características de entrada, tamaño del conjunto de entrenamiento ni proceso de validación.

El entrenamiento es completamente automatizado: un flujo de GitHub Actions reentrena el paquete a diario a partir del paquete UOGW en vivo y del archivo histórico de anomalías UOGW de GIR. La última ejecución registrada en la model card es del 2026-12-30T18:47:53Z. Las métricas de la última validación se publican en el archivo `metrics.json` del repositorio, pero sus valores no están incluidos en la información disponible. No se menciona uso de RLHF, DPO ni ningún otro método de alineación, algo coherente con modelos tabulares de scikit-learn.

## Capacidades

- Clasificación tabular supervisada sobre variables atmosféricas y meteorológicas.
- Detección de anomalías en series y registros UOGW (etiqueta `anomaly-detection`).
- Cálculo o clasificación asociada al índice de calor (etiqueta `heat-index`).
- Integración directa con el ecosistema scikit-learn: carga mediante `joblib`, uso de `predict`/`predict_proba` y compatibilidad con pipelines de Python.
- Consumo de datos de los repositorios `aerostratospheric/uogw` y `aerostratospheric/gir`.
- Actualización diaria automática de los artefactos sin intervención manual.
- No dispone de generación de texto, razonamiento, código, visión, audio, tool calling, capacidades de agente ni modo de pensamiento; no es un modelo de lenguaje.

## Casos de uso

- Cribado de anomalías atmosféricas en investigación: cargar los artefactos joblib y aplicar el clasificador sobre nuevas observaciones para señalar registros atípicos antes de un análisis más profundo, aprovechando que el modelo se reentrena a diario con datos en vivo.
- Monitorización de episodios de calor: usar la componente de índice de calor para clasificar condiciones térmicas en estaciones o rejillas y priorizar casos extremos en estudios de exposición.
- Validación de pipelines de datos meteorológicos: integrar el modelo en un test de regresión que compruebe que los datos ingeridos producen distribuciones de predicción coherentes con el histórico de GIR.
- Reproducibilidad científica: al publicarse los pesos bajo CC-BY-4.0 y reentrenarse de forma determinista desde GitHub Actions, permite reproducir experimentos de clasificación atmosférica en entornos sin GPU.
- Prototipado rápido en notebooks: al ser modelos scikit-learn serializados en joblib, se pueden evaluar en minutos sobre tablas CSV o Parquet sin infraestructura de inferencia dedicada.
- Docencia y formación en ciencia de datos aplicada: sirve como ejemplo completo de ciclo de vida MLOps (entrenamiento automatizado, publicación en Hugging Face, versionado diario) con datos científicos reales.
- Comparación de baselines: actúa como referencia clásica frente a modelos más complejos en tareas de clasificación tabular atmosférica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a `metrics.json` para las puntuaciones de la última validación, pero dichos valores no aparecen en el material proporcionado, por lo que no se reproducen cifras.

## Requisitos de hardware

- VRAM: no aplica; son modelos de scikit-learn y la inferencia se ejecuta en CPU.
- GPU recomendadas: no se requiere GPU. Cualquier CPU moderna es suficiente para el tamaño de artefacto manejado (repositorio de 0,3 GB).
- Cabe en cualquier equipo de consumo: portátil, estación de trabajo o contenedor con poca memoria; la memoria RAM necesaria depende del tamaño de los datos de entrada, no de los pesos.
- Opciones de despliegue: carga directa con `joblib` en Python, integración en servicios FastAPI/Flask, ejecución en lotes dentro de pipelines de datos o notebooks. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que no son modelos de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aerostratospheric/uogw-scientific-suite | Suite tabular scikit-learn (joblib) | No aplica | No aplica | CC-BY-4.0 | Hugging Face, 0 descargas, 1 like |
| aerostratospheric/gir-open-tier-suite | Suite hermana del mismo autor | No disponible | No disponible | No disponible | Hugging Face |
| Modelos tabulares de scikit-learn en la comunidad (p. ej. clasificadores atmosféricos) | Clásicos | No aplica | No aplica | Variables | No disponible |

No se dispone de datos verificables de terceros con los que establecer una comparación cuantitativa; la única alternativa identificada y documentada es el repositorio hermano `aerostratospheric/gir-open-tier-suite`, del mismo autor, cuyas especificaciones no aparecen en la información disponible.

## Limitaciones y advertencias

- Uso previsto limitado: el propio autor indica "Research screening only — not an official forecast or warning product". No debe emplearse para emitir alertas meteorológicas ni como fuente de decisiones operativas.
- Sin transparencia sobre arquitectura: no se documentan los estimadores concretos, las variables de entrada ni los hiperparámetros, lo que dificulta auditar el comportamiento del modelo.
- Sin métricas publicadas en la ficha: las puntuaciones de validación están en `metrics.json`, fuera del material disponible, así que no es posible evaluar su rendimiento a priori.
- Sesgos y cobertura geográfica: los datos provienen de UOGW y del archivo de GIR; la distribución geográfica y temporal no está documentada, por lo que la generalización fuera de esas coberturas es desconocida.
- Riesgo de falso positivo/negativo en detección de anomalías: sin métricas ni umbrales documentados, el uso en producción requeriría recalibración propia.
- Licencia CC-BY-4.0: permite uso comercial, pero exige atribución al autor (Aerostratospheric / MSDS) y a la fuente de datos.
- Reentrenamiento diario: los artefactos cambian cada día, lo que puede introducir variabilidad entre versiones; conviene fijar un commit o revisión concreta para reproducibilidad.
- Idioma: la documentación está en inglés y el modelo consume variables numéricas; no hay soporte multilingüe ni de texto libre.
- Adopción mínima: 0 descargas y 1 like en el momento de la consulta, sin evidencias de uso comunitario ni soporte más allá del repositorio del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aerostratospheric/uogw-scientific-suite
- Repositorio hermano: https://huggingface.co/aerostratospheric/gir-open-tier-suite
- Código fuente (UOGW): https://github.com/Midwest-Stratospheric/Unified-Open-Global-Weather
- Organización GitHub: https://github.com/Midwest-Stratospheric
- Organización en Hugging Face: https://huggingface.co/aerostratospheric
- Web del autor (Aerostratospheric): https://www.midwestsds.com/
- Sobre el autor: https://midwestsds.com/about.html
- xDataHub: https://midwestsds.com/msds-data-hub.html
- Página GIR: https://midwestsds.com/aerostratospheric-defense-gir.html
- Contacto: https://midwestsds.com/contact/
