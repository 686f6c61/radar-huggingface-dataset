# MaulikS27/solar-fault-models

## Resumen

Solar fault models es un conjunto de modelos de visión por computador desarrollado por MaulikS27 (Maulik Savaliya) para detectar y priorizar fallos en fotografías de paneles solares, tanto en imagen visible como térmica. Se trata de un proyecto de estudio publicado en el repositorio `MaulikS27/solar-fault-models` de Hugging Face, con el código fuente disponible en GitHub, y cuyo propósito declarado es identificar defectos y ordenarlos por prioridad para que un técnico los confirme.

El modelo no es un modelo de lenguaje ni un transformer generativo: la información disponible no describe arquitectura, parámetros ni longitud de contexto, por lo que todos esos campos figuran como no disponibles. El repositorio ocupa 0,3 GB y se distribuye bajo licencia AGPL-3.0. Su relevancia radica en el nicho concreto del mantenimiento fotovoltaico: automatizar la triage de imágenes de inspección (drones, cámaras térmicas, electroluminiscencia) para priorizar las revisiones humanas.

La model card advierte explícitamente de que es un proyecto de estudio y de que un técnico debe confirmar cada resultado, lo que sitúa el modelo como herramienta de apoyo y no como sistema de decisión autónoma en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de visión por computador; la model card no especifica la arquitectura) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de visión, no de texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | No disponible (repositorio de 0,3 GB; no se detalla el formato) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura del modelo, el número de parámetros, el volumen de datos de entrenamiento ni si se empleó algún tipo de ajuste fino o RLHF. La model card únicamente describe la función: detectar fallos en fotografías de paneles solares y priorizarlos.

Sí se documentan las fuentes de datos utilizadas para las imágenes de ejemplo y para el entrenamiento de al menos un componente, el modelo de grietas (crack model), que aprendió del benchmark de electroluminiscencia (EL) de Pratt et al. (`TheMakiran/BenchmarkELimages`), el cual no tiene archivo de licencia. Las demás fuentes citadas son PVIS-10K (Zhang et al. 2026, CC BY 4.0), el Photovoltaic segmentation dataset de Kozák et al. 2025 (CC BY 4.0, arXiv:2501.14587), el Thermal PV Panel Detection and Fault Detection Dataset de Christakakis, Pechlivani y Dimou 2025 (CC BY 4.0), el sUAS Infrared Image Dataset de Schaefer 2026 (CC BY 4.0) e InfraredSolarModules de Raptor Maps (MIT).

## Capacidades

- Detección de fallos en fotografías de paneles solares en el espectro visible y en imagen térmica (infrarrojo).
- Detección específica de grietas (crack model) entrenado sobre imágenes de electroluminiscencia.
- Priorización de los fallos detectados: el modelo ordena los defectos según urgencia, no solo los localiza.
- Análisis de imágenes aéreas de tipo sUAS (drones de pequeño tamaño) e imágenes térmicas de módulos.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni multilingüismo.

## Casos de uso

- Inspección de plantas fotovoltaicas con drones: procesar lotes de imágenes aéreas visibles e infrarrojas para detectar módulos con puntos calientes o grietas y priorizar qué paneles requieren revisión presencial antes.
- Mantenimiento predictivo de parques solares: alimentar el modelo con capturas térmicas periódicas y usar el ranking de prioridad para planificar las rutas de los técnicos, reduciendo el tiempo dedicado a módulos sanos.
- Triage de imágenes de electroluminiscencia en laboratorio: aplicar el modelo de grietas a las capturas EL de módulos en ensayo para filtrar automáticamente las unidades con fisuras antes de la inspección manual.
- Apoyo a auditorías de calidad en fabricación: revisar imágenes de módulos recién producidos y señalar los defectos ordenados por gravedad para que el control de calidad humano se centre en los casos críticos.
- Documentación de activos en operaciones O&M: clasificar y etiquetar el estado de los paneles a partir de fotografías de campo, generando un registro priorizado de incidencias por instalación.
- Investigación y docencia en visión por computador aplicada a energía solar: el repositorio y el código en GitHub sirven como base reproducible para estudiar detección y priorización de defectos con datasets públicos (PVIS-10K, PVsegmentation, InfraredSolarModules).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repositorio ocupa 0,3 GB, lo que sugiere un modelo pequeño que previsiblemente cabe en GPUs de consumo, pero no se confirma en la información).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; por el tamaño del repositorio es plausible, pero no hay dato oficial.
- Opciones de despliegue: no se documentan (no se mencionan vLLM, llama.cpp, Ollama ni TGI; al no ser un modelo de lenguaje, estas herramientas no aplican directamente).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de detección de fallos en paneles solares ni datos de rendimiento que permitan una comparación.

## Limitaciones y advertencias

- Proyecto de estudio: la model card indica explícitamente que un técnico debe confirmar cada resultado; no debe usarse como sistema de decisión autónoma.
- El modelo de grietas se entrenó con el benchmark EL de Pratt et al., que carece de archivo de licencia; el autor recomienda usarlo solo para estudio.
- Licencia AGPL-3.0: impone obligaciones de copyleft y de publicación de código modificado en servicios en red; conviene revisar la compatibilidad con un uso comercial propietario.
- No se documentan sesgos, tasas de error, límites de resolución de imagen ni condiciones de captura soportadas.
- Riesgo de falsos positivos y falsos negativos no cuantificado: no hay métricas publicadas.
- No se especifican los formatos de imagen admitidos ni el rango térmico cubierto.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin señales de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/MaulikS27/solar-fault-models
- Código fuente: https://github.com/MaulikSavaliya27/solar-fault-prioritization
- Benchmark EL de Pratt et al.: https://github.com/TheMakiran/BenchmarkELimages
- PVIS-10K (Zhang et al. 2026): https://doi.org/10.5281/zenodo.23886365
- Photovoltaic segmentation dataset (Kozák et al. 2025): https://imr.ciirc.cvut.cz/Datasets/PVsegmentation
- Artículo asociado (arXiv:2501.14587): https://arxiv.org/abs/2501.14587
- Thermal PV Panel Detection and Fault Detection Dataset (Christakakis, Pechlivani y Dimou 2025): https://doi.org/10.5281/zenodo.16420123
- sUAS Infrared Image Dataset (Schaefer 2026): https://doi.org/10.5281/zenodo.20860870
- InfraredSolarModules (Raptor Maps): https://github.com/RaptorMaps/InfraredSolarModules/blob/master/LICENSE
