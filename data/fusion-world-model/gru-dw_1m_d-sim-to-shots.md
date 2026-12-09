# fusion-world-model/gru-dw_1m_d-sim-to-shots

## Resumen

`gru-dw_1m_d-sim-to-shots` es un checkpoint de un modelo del mundo (world model) para plasmas de tokamak, desarrollado por el colectivo `fusion-world-model`. No es un modelo de lenguaje: es una red recurrente GRU de presupuesto de 1 millón de parámetros entrenada sobre series temporales de física de plasmas de fusión. Su objetivo es aprender la dinámica de descargas de tokamak y predecir su evolución, lo que resulta relevante para el control y la planificación de experimentos en máquinas como MAST Upgrade, SPARC, ITER o STEP.

El modelo se entrena en dos fases: primero una pre-primera fase sobre datos de simulador (receta "d", "simulator pre-training") y después un ajuste sobre descargas reales ("shots"). La configuración publicada (`final.pt`) corresponde a la de índice 19 de las 30 configuraciones exploradas en una búsqueda de hiperparámetros, seleccionada según la regla de selección del propio estudio; el repositorio incluye además dos réplicas con semillas de entrenamiento distintas (`seed_1.pt`, `seed_2.pt`).

El checkpoint de referencia del artículo es la revisión etiquetada `paper` (commit `d000f37d11805a2887eb88c36390fa429e622182`). El repositorio tiene un tamaño de 0.0 GB (checkpoints de 1M de parámetros, del orden de unos pocos MB), 28 descargas y 0 likes en el momento de la consulta. La licencia es CC BY-SA 4.0, heredada de los datos FAIR-MAST sobre los que se entrenó.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GRU (red neuronal recurrente con compuertas) |
| Parametros totales | 1M (presupuesto declarado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de series temporales, no de lenguaje) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | PyTorch (`.pt`) |

## Arquitectura y entrenamiento

La arquitectura es una GRU de 2 capas con dropout 0.1 y un calentamiento (warmup) de 4.000 pasos, según la configuración ganadora del piloto de diseño. El presupuesto de parámetros es de 1 millón, lo que la sitúa en la categoría de modelos muy pequeños, adecuados para inferencia rápida y despliegue en CPU. No se dispone de información sobre la longitud de secuencia, el número de tokens de entrenamiento ni la dimensión oculta.

El entrenamiento sigue la receta (d): pre-entrenamiento sobre datos de simulador y posterior ajuste sobre descargas reales de tokamak. La selección del checkpoint final se realizó mediante una regla de selección documentada en `selection.json`, que puntúa las 30 configuraciones exploradas. Los datos de entrenamiento se apoyan en múltiples fuentes de acceso público, entre ellas FAIR-MAST (UKAEA), HDB5 (base de datos internacional de confinamiento H), PR08 (base de perfiles multi-tokamak del ITPA), la Open Density Limit Database (Alcator C-Mod), la base de transiciones L-H de TCV, OpenSTEP (escenario SPP-001 de STEP), SPARC (Commonwealth Fusion Systems), las tablas de flujos QuaLiKiz QLKNN10D/QLKNN11D y descripciones de máquina de ITER, MAST Upgrade, SPARC y STEP. No se documenta el uso de RLHF/DPO ni de decodificación especulativa, dado que no es un modelo generativo de texto.

## Capacidades

- Predicción de la evolución temporal de variables de plasma en tokamaks a partir de un estado inicial y una secuencia de entradas.
- Modelado de dinámica de confinamiento, transiciones L-H y límites de densidad, apoyado en las bases de datos de entrenamiento.
- Pre-entrenamiento sobre simulador que permite generalizar a máquinas y escenarios no vistos con ajuste posterior sobre descargas reales.
- Inferencia de muy bajo coste computacional (1M de parámetros), apta para bucles de control en tiempo real.
- Reproducibilidad: el repositorio incluye réplicas con semillas distintas y un manifiesto con SHA-256 de cada fichero.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Control predictivo de descargas en tokamak: el modelo puede integrarse en un bucle de control para anticipar la evolución de variables de plasma a corto plazo y ajustar actuadores antes de que se alcancen límites operativos, gracias a su coste de inferencia mínimo.
- Planificación de escenarios experimentales: permite simular de forma rápida la respuesta de un plasma a distintas trayectorias de actuadores antes de proponer un experimento en máquina real, reduciendo el tiempo de disparo.
- Estudio de transiciones L-H: el ajuste sobre la base de TCV permite analizar condiciones de transición y comparar con predicciones del simulador.
- Análisis de límites de densidad: apoyado en la Open Density Limit Database (Alcator C-Mod), útil para evaluar márgenes operativos en escenarios de alta densidad.
- Pre-entrenamiento transferible: la receta simulador-a-descargas sirve como punto de partida para ajustar el modelo a nuevas máquinas (SPARC, STEP, MAST Upgrade) con pocos datos reales.
- Reproducción de resultados de investigación: el checkpoint `paper` y las réplicas con semillas permiten verificar la variabilidad del entrenamiento y reproducir las conclusiones del artículo.
- Docencia y prototipado: al ser un modelo de 1M de parámetros, se puede ejecutar en CPU y usar como ejemplo didáctico de modelado de series temporales físicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; un checkpoint de 1M de parámetros en fp32 ocupa aproximadamente 4 MB, por lo que cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se requiere GPU dedicada; cualquier GPU NVIDIA (GTX 1060 o superior) o CPU moderna es suficiente. Para lotes grandes, una RTX 4090 o A100 no aportan ventaja significativa por el reducido tamaño.
- Cabe en GPU consumer: sí, en cualquier modelo, incluidos portátiles y sistemas embebidos.
- Opciones de despliegue: PyTorch nativo (carga directa de los `.pt`); no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles; por el tamaño, se espera latencia de microsegundos a milisegundos por paso en CPU, pero no se han publicado medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gru-dw_1m_d-sim-to-shots | 1M | no disponible | World model de plasma (GRU) | CC BY-SA 4.0 | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de world models de tokamak en la documentación proporcionada.

## Limitaciones y advertencias

- Modelo específico de dominio: solo es válido para dinámica de plasmas de tokamak; no es un modelo de lenguaje ni un modelo generativo de propósito general.
- Riesgo de extrapolación: al entrenarse sobre un conjunto acotado de máquinas y escenarios, las predicciones fuera de la distribución de entrenamiento pueden ser poco fiables.
- Sesgos de datos: las bases de datos subyacentes (FAIR-MAST, HDB5, PR08, SPARC, etc.) tienen coberturas y sesgos propios de cada máquina y campaña experimental.
- Licencia CC BY-SA 4.0: permite uso comercial, pero obliga a atribución y a compartir bajo la misma licencia las obras derivadas; además, los datos de origen imponen requisitos de cita específicos (FAIR-MAST, SPARC, PR08, etc.) que deben respetarse.
- Reproducibilidad: el autor advierte de que el nombre del repositorio cambió y de que hasta el 17 de noviembre de 2026 perteneció a un GRU de diseño inicial ya retirado; conviene fijar el commit `paper` para reproducir resultados.
- No se documentan métricas de error, intervalos de confianza ni validación externa, por lo que no es posible evaluar su precisión sin consultar el artículo asociado.
- No apto para producción crítica sin validación previa contra datos reales de la máquina objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/fusion-world-model/gru-dw_1m_d-sim-to-shots
- Revisión `paper`: commit `d000f37d11805a2887eb88c36390fa429e622182`
- FAIR-MAST (UKAEA): Jackson et al. 2025, IEEE Trans. Plasma Sci. 53, 2440, doi:10.1109/TPS.2025.3583419; Jackson et al. 2024, SoftwareX 27, 101869, doi:10.1016/j.softx.2024.101869
- HDB5: Verdoolaege et al. 2021, Nucl. Fusion 61, 076006, doi:10.1088/1741-4326/abdb91
- PR08: Roach et al. 2008, Nucl. Fusion 48, 125001, doi:10.1088/0029-5515/48/12/125001
- Open Density Limit Database: https://github.com/MIT-PSFC/open_density_limit_database
- TCV L-H transition database: Labit y Pau (2025), Zenodo doi:10.5281/zenodo.14996664; Labit et al., Plasma Phys. Control. Fusion (2025), doi:10.1088/1361-6587/adc8ce
- OpenSTEP: Brown et al. (2025), doi:10.14468/07jt-s540; Hudoba et al., Nucl. Fusion 64, 086055 (2024); Tholerus et al., Nucl. Fusion 64, 106030 (2024)
- SPARC: Creely et al., J. Plasma Phys. 86, 865860502 (2020); Phys. Plasmas 30 (2023) 090601
- QLKNN10D/QLKNN11D: Zenodo doi:10.5281/zenodo.3497066 y doi:10.5281/zenodo.8017522; van de Plassche et al., Phys. Plasmas 27, 022310 (2020), doi:10.1063/1.5134126
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
