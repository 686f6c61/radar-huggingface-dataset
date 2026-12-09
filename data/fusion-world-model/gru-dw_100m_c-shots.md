# fusion-world-model/gru-dw_100m_c-shots

## Resumen

`gru-dw_100m_c-shots` es un checkpoint de un modelo de mundo (world model) para plasmas de tokamak, desarrollado por el usuario `fusion-world-model`. No es un modelo de lenguaje: es un modelo de series temporales basado en una red GRU de 2 capas con dropout 0,1, un presupuesto de 100 millones de parámetros y un calentamiento (warmup) de 4000 pasos, entrenado con la receta "(c) shots only" sobre bases de datos de física de plasmas de fusión. Su propósito es predecir la evolución temporal de variables de plasma en dispositivos tokamak, una tarea central para el control y la planificación de experimentos en fusión por confinamiento magnético.

El repositorio contiene el checkpoint elegido (`final.pt`), dos réplicas entrenadas con semillas distintas (`seed_1.pt`, `seed_2.pt`), la configuración de entrenamiento (`config.json`), el registro del proceso de selección (`selection.json`) y un manifiesto con hashes SHA-256. El checkpoint de referencia del artículo asociado está etiquetado con el tag `paper` (commit `f51b3fedb4f1a4ac49b5ed06df74091d5f78eec6`). El modelo se distribuye bajo licencia CC BY-SA 4.0, heredada de los datos FAIR-MAST sobre los que fue entrenado.

La relevancia de este checkpoint es acotada y especializada: se enmarca en la investigación sobre modelos de mundo aplicados a tokamaks y no está pensado para uso general. Con 30 descargas y 0 likes en el momento de la consulta, es un artefacto de investigación más que un modelo de producción. No se dispone de información sobre idiomas, pipeline ni benchmarks en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GRU (2 capas, dropout 0,1, warmup de 4000 pasos) |
| Parametros totales | 100M (presupuesto) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de series temporales, no de lenguaje) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | PyTorch (`.pt`) |

## Arquitectura y entrenamiento

La arquitectura es una red neuronal recurrente de tipo GRU con 2 capas, dropout de 0,1 y un calentamiento de 4000 pasos durante el entrenamiento. El presupuesto de parámetros es de 100 millones. La configuración concreta corresponde al índice 6 de las 25 configuraciones exploradas en una búsqueda, seleccionada por la regla de selección del propio proceso de búsqueda (los scores están en `selection.json`). El modelo se entrenó con la receta "(c) shots only", que según la model card restringe los datos de entrenamiento a disparos (shots) de plasma.

Los datos de entrenamiento provienen de varias bases de datos de física de plasmas: FAIR-MAST (UKAEA), la International Global H-Mode Confinement Database (HDB5, DB5.2.3), el release público de 2008 de la ITPA multi-tokamak profile database (PR08), la Open Density Limit Database de Alcator C-Mod y la base de datos de transición L-H de TCV. No se especifica el número de tokens ni la composición exacta del dataset. No se menciona RLHF, DPO ni ninguna innovación de decodificación; se trata de un modelo de series temporales entrenado de forma supervisada sobre datos experimentales de tokamak.

## Capacidades

- Predicción de la evolución temporal de variables de plasma en tokamaks (modelo de mundo sobre series temporales).
- Modelado de dinámica de confinamiento y transiciones (los datos incluyen la transición L-H de TCV y la base de confinamiento H-mode).
- Uso como componente en pipelines de investigación de fusión: simulación, planificación de experimentos o control predictivo.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso en el sentido de los LLM.
- No tiene capacidades multilingües (no procesa texto).
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Predicción de la evolución temporal de perfiles de plasma: el modelo puede usarse para anticipar la trayectoria de variables de plasma a partir de un estado inicial, aprovechando su entrenamiento sobre bases de datos multi-tokamak (HDB5, PR08, FAIR-MAST).
- Planificación de escenarios experimentales: dado que modela la dinámica de confinamiento, puede integrarse en herramientas que evalúen la viabilidad de configuraciones de disparo antes de ejecutarlas en el tokamak.
- Estudio de transiciones L-H: el modelo se entrenó con la base de datos de transición L-H de TCV, por lo que es adecuado para analizar la dinámica de esta transición en un entorno de investigación.
- Control predictivo en investigación: puede servir como modelo interno en lazos de control predictivo basado en modelo (MPC) para experimentos de fusión, siempre en un contexto de laboratorio.
- Análisis de límites de densidad: con datos de la Open Density Limit Database de Alcator C-Mod, puede emplearse para estudiar el comportamiento cerca del límite de densidad.
- Reproducibilidad de investigación: los checkpoints `seed_1.pt` y `seed_2.pt` permiten evaluar la variabilidad entre semillas de entrenamiento y reproducir los resultados del artículo asociado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 100M de parámetros, en FP32 ocuparía aproximadamente 400 MB de pesos, pero no se confirma el formato de inferencia.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: probablemente sí por tamaño de parámetros, pero no se confirma en la información disponible.
- Opciones de despliegue: no se documentan; los checkpoints son archivos PyTorch (`.pt`) guardados por el código de entrenamiento, por lo que requieren cargarse con PyTorch y el código del proyecto.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (modelos de mundo para plasmas de tokamak) con los que establecer una comparación de parámetros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- Modelo de investigación especializado: no es un modelo de lenguaje ni de propósito general; su uso fuera del dominio de física de plasmas de tokamak no está justificado.
- Sesgos en los datos: el entrenamiento se apoya en bases de datos experimentales concretas (FAIR-MAST, HDB5, PR08, Alcator C-Mod, TCV); el modelo puede no generalizar a otros tokamaks o regímenes no representados.
- Riesgo de extrapolación incorrecta: al ser un modelo de mundo aprendido, sus predicciones fuera de la distribución de entrenamiento pueden ser poco fiables; no se documentan métricas de error.
- Licencia CC BY-SA 4.0: permite uso comercial con atribución y compartir igual, pero obliga a licenciar las obras derivadas bajo la misma licencia; hay que revisar las condiciones de atribución de cada fuente de datos (FAIR-MAST, HDB5, PR08, etc.).
- PR08 no tiene licencia formal: se distribuye "as is" con obligación de citar; conviene verificar las condiciones antes de un uso en producción.
- Sin información sobre cuantización, contexto ni benchmarks: no se puede evaluar su idoneidad para producción sin trabajo adicional de validación.
- Fecha de creación y actualización en 2026 y nombre reutilizado: la model card indica que hasta el 17 de noviembre de 2026 el nombre pertenecía a un GRU de diseño inicial ya eliminado; conviene fijar el commit o tag `paper` para reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/fusion-world-model/gru-dw_100m_c-shots
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- FAIR-MAST (UKAEA), Jackson et al. 2025, IEEE Trans. Plasma Sci. 53, 2440: doi:10.1109/TPS.2025.3583419
- Jackson et al. 2024, SoftwareX 27, 101869: doi:10.1016/j.softx.2024.101869
- HDB5, Verdoolaege et al. 2021, Nucl. Fusion 61, 076006: doi:10.1088/1741-4326/abdb91
- PR08, Roach et al. 2008, Nucl. Fusion 48, 125001: doi:10.1088/0029-5515/48/12/125001
- Open Density Limit Database (Alcator C-Mod): https://github.com/MIT-PSFC/open_density_limit_database
- TCV L-H transition database, Labit y Pau (2025), Zenodo: doi:10.5281/zenodo.14996664
- Labit et al., Plasma Phys. Control. Fusion (2025): doi:10.1088/1361-6587/adc8ce
