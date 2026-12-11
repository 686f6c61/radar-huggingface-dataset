# LordZeee/lulc-change-hazard-kpi

## Resumen

LULC change hazard, KPI-Ukraine es un conjunto de modelos de árboles potenciados (XGBoost) que estiman, celda a celda y a 30 m de resolución, la probabilidad de que la cobertura del suelo en Ucrania cambie en los tres años siguientes. Lo desarrolla el autor LordZeee como componente del proyecto DT4LC (IPT-MMDA), y se publica como un único artefacto JSON (`lulc_hazard.json`, formato `dt4lc-lulc-hazard/2`) que el propio proyecto descarga en su primer uso. No es un modelo de lenguaje ni un transformer: es un modelo geoespacial tabular especializado.

El modelo resuelve un problema concreto de monitorización del territorio: dado el mapa de cobertura KPI-Ukraine en un año de origen t0, predecir qué celdas tienen más probabilidad de transitar entre clases (Crop, Grass, Tree, Built, Water, Wetland, Bare) tres años después, y generar además un mapa de pronóstico de la cobertura futura. Se sirven cinco peligros de cambio (cualquier cambio, crecimiento de superficie construida, pérdida de arbolado, expansión de cultivos y ganancia de arbolado), cada uno con su propio modelo y su propia escala de ranking.

Su relevancia es de nicho pero clara: ofrece un pipeline reproducible y evaluado con backtest fuera de muestra (leave-oblast-out) sobre 300 ventanas nacionales, con AUC entre 0,782 y 0,989 según el peligro, y una licencia permisiva CC BY 4.0. El dominio está restringido a Ucrania y el runner rechaza áreas fuera del bounding box 22–40,5° E / 44–52,5° N o mayores de 400 km².

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Árboles potenciados XGBoost (un modelo por clase de origen, con corrección de prior) |
| Parametros totales | no disponible (el bundle es un JSON de 0,1 GB; no se publica recuento de árboles ni de nodos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular por celda; vecindades de 3, 7 y 15 celdas) |
| Tipos de cuantizacion | no disponible (no se documentan cuantizaciones; el artefacto es un JSON de modelos) |
| Idiomas soportados | no aplica (no procesa texto; etiquetas de clase en inglés: Crop, Grass, Tree, Built, Water, Wetland, Bare) |
| Licencia | CC BY 4.0 |
| Formato de pesos | JSON propietario del proyecto (`dt4lc-lulc-hazard/2`, versión `2026-11-08`) |

## Arquitectura y entrenamiento

El modelo es un ensemble de clasificadores XGBoost, uno por cada clase de cobertura de origen, que predicen la distribución de probabilidad sobre las clases de destino tres años después, con una corrección de prior aplicada a la salida. Las entradas se calculan íntegramente en Google Earth Engine sobre una rejilla UTM de 30 m (EPSG:32636, origen fijo): la clase KPI-Ukraine en t0 (mapa de 10 m remuestreado a 30 m por moda 3×3), la proporción de cada clase en vecindades de 3, 7 y 15 celdas, variables de terreno del DEM Copernicus GLO-30 (release `GLO30_2024_1`: elevación, pendiente y orientación) y el embedding satelital anual AlphaEarth de 64 bandas (`GOOGLE/SATELLITE_EMBEDDING/V1/ANNUAL`).

El backtest se ajustó sobre el cambio 2018–2021 y se evaluó sobre 2021–2024 con validación leave-oblast-out, en 300 ventanas nacionales y con ponderación de diseño. El modelo servido se reajustó sobre el par 2021–2024 con 491.214 celdas. Los años de origen parten de 2017. El mapa de pronóstico no es puramente generativo: toma la magnitud de cada cambio de la tendencia trienal más reciente en un cuadrado de 12 km alrededor del área y la coloca donde las probabilidades del modelo son más altas.

## Capacidades

- Predicción de probabilidad de cambio de cobertura del suelo por celda de 30 m y horizonte de tres años.
- Cinco peligros servidos: cualquier cambio, crecimiento de superficie construida, pérdida de arbolado, expansión de cultivos y ganancia de arbolado.
- Generación de un mapa de pronóstico de cobertura del suelo a tres años.
- Salida en rangos percentiles (no probabilidades calibradas) frente a las celdas de las ventanas de muestra nacionales de 2025, con niveles High (top 5 %), Elevated (top 10 %) y Moderate (top 15 %).
- Integración con Google Earth Engine para el cálculo de features; solo requiere credenciales de Earth Engine y el asset público `projects/poetic-centaur-266514/assets/kpi_ukraine_lc`.
- Empaquetado como un único fichero JSON descargable, consumible por el proyecto DT4LC.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Planificación territorial y seguimiento de la reconstrucción: identificar celdas con alta probabilidad de transición a Built para priorizar inspecciones sobre el terreno, teniendo en cuenta que el AUC de este peligro es 0,989 pero la tasa observada es solo del 0,19 %.
- Monitorización de pérdida de arbolado: usar el ranking del peligro Tree cover loss (AUC 0,858 frente a 0,739 del baseline block Markov) para orientar campañas de verificación forestal en óblasts concretos.
- Detección temprana de expansión agrícola: el peligro Cropland expansion (Grass a Crop, AUC 0,782, tasa observada 14,16 %) permite señalar zonas candidatas a conversión de pastizales en cultivo.
- Evaluación de riesgo de cambio de uso del suelo en estudios ambientales: combinar los rankings de los cinco peligros como capas de entrada en evaluaciones de impacto, recordando que las escalas son independientes y no suman.
- Pronóstico de cobertura futura para modelos hidrológicos o de erosión: el mapa de pronóstico a tres años (figura de mérito 0,210 frente a 0,058 de colocación aleatoria) sirve como escenario de entrada en simulaciones que necesiten una capa LULC futura plausible.
- Investigación reproducible en teledetección: el backtest documentado, el formato abierto del bundle y la licencia CC BY 4.0 facilitan replicar o comparar metodologías de predicción de cambio de cobertura en otras regiones.
- Análisis de ganancia de arbolado: el peligro Tree cover gain (Crop o Grass a Tree, AUC 0,977) es útil para monitorizar programas de reforestación y restauración.

## Benchmarks y rendimiento

Backtest sobre el cambio 2021–2024, leave-oblast-out, 300 ventanas nacionales, ponderación de diseño:

| Peligro | AUC | Baseline (block Markov) AUC | Tasa observada |
|---|---|---|---|
| Cualquier cambio | 0,867 | 0,827 | 4,61 % |
| Crecimiento de superficie construida | 0,989 | 0,931 | 0,19 % |
| Pérdida de arbolado | 0,858 | 0,739 | 2,82 % |
| Expansión de cultivos | 0,782 | 0,688 | 14,16 % |
| Ganancia de arbolado | 0,977 | 0,948 | 1,22 % |

Mapa de pronóstico a tres años: figura de mérito 0,210, frente a 0,058 de colocación aleatoria y 0,109 del baseline block Markov.

## Requisitos de hardware

- No requiere GPU: la inferencia es XGBoost sobre un JSON de 0,1 GB, ejecutable en CPU.
- El coste computacional dominante no es la inferencia sino el cálculo de features en Google Earth Engine (mapa KPI-Ukraine, DEM Copernicus GLO-30 y embedding AlphaEarth de 64 bandas), que depende de las cuotas y credenciales de Earth Engine.
- Memoria RAM: no documentada; el tamaño del artefacto (0,1 GB) sugiere requisitos modestos, pero no se publican cifras oficiales.
- Límite operativo del runner: rechaza áreas fuera del dominio de Ucrania y áreas mayores de 400 km².
- Opciones de despliegue: a través del proyecto DT4LC (`models/lulc-change-hazard` y `models/lulc-forecast`), que descarga el repositorio en el primer uso. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Cobertura | Evaluación publicada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LULC change hazard, KPI-Ukraine | XGBoost por clase, 5 peligros | Ucrania, 30 m | AUC 0,782–0,989; FoM 0,210 | CC BY 4.0 | Hugging Face + DT4LC |
| Baseline block Markov (referencia interna) | Modelo de transición espacial | Ucrania, 30 m | AUC 0,688–0,948; FoM 0,109 | no disponible | Referencia en la model card |
| Otros modelos de cambio LULC | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos de terceros comparables en la documentación proporcionada; la única comparación documentada es contra el baseline block Markov del propio proyecto.

## Limitaciones y advertencias

- El nivel de probabilidad no se traslada a un periodo nuevo: solo es válido el orden de las celdas. Deben usarse los rangos, no las probabilidades brutas.
- Una gran área de alto riesgo de un cambio raro no implica que vaya a cambiar: en el backtest solo el 0,19 % de cultivo, pastizal, arbolado y suelo desnudo pasó a construido en toda Ucrania.
- El crecimiento de superficie construida refleja dónde los mapas KPI-Ukraine añaden clase Built, lo que no prueba construcción nueva: puede incluir reetiquetado además de relleno urbano.
- El mapa de origen servido (KPI 2025) está clasificado de forma distinta al periodo 2016–2024, y el backtest no cubre un inicio en 2025; los niveles de riesgo solo son válidos para un inicio en 2025.
- Los peligros se solapan y cada uno se rankea en su propia escala, por lo que sus áreas de alto riesgo no son sumables.
- El peligro de abandono de cultivo (Crop a Grass) está en el bundle pero no se sirve porque no superó su comprobación.
- Una comprobación de crecimiento de superficie construida falló (el score en el corte High, 0,045 %, queda por debajo de la tasa observada, 0,19 %) y se eximió después del resultado como decisión de producto; queda registrada como fallida.
- Entrenado y validado solo en Ucrania; el runner rechaza áreas fuera del dominio y mayores de 400 km².
- Los mapas KPI-Ukraine contienen artefactos propios (por ejemplo, bosque nuevo registrado solo en el mapa de 2024) de los que el modelo aprende.
- No es un modelo de lenguaje: no admite prompts, tool calling ni generación de texto, y no debe evaluarse con benchmarks tipo MMLU o HumanEval.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LordZeee/lulc-change-hazard-kpi
- Proyecto DT4LC: https://github.com/IPT-MMDA/DT4LC-project
- Asset KPI-Ukraine en Earth Engine: `projects/poetic-centaur-266514/assets/kpi_ukraine_lc`
- Embedding AlphaEarth: `GOOGLE/SATELLITE_EMBEDDING/V1/ANNUAL`
- DEM Copernicus GLO-30: release `GLO30_2024_1`
