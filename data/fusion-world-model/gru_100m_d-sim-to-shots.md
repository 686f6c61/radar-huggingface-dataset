# fusion-world-model/gru_100m_d-sim-to-shots

## Resumen

`gru_100m_d-sim-to-shots` es un modelo del mundo (world model) especializado en plasmas de tokamak, publicado por el usuario `fusion-world-model` en Hugging Face bajo licencia CC BY-SA 4.0. No se trata de un modelo de lenguaje: es una red recurrente (GRU) de 100 millones de parámetros entrenada para modelar la dinámica temporal de plasmas en reactores de fusión, con aplicaciones en control y predicción de escenarios de operación.

La receta de entrenamiento consta de dos fases: un preentrenamiento sobre datos de simulador (receta "d", simulador y después shots), seguido de ajuste con datos experimentales de descargas reales ("shots"). La arquitectura elegida es una GRU de 2 capas con dropout de 0,1 y un calentamiento (warmup) de 4.000 pasos, seleccionada entre 25 configuraciones evaluadas por una búsqueda automatizada.

El modelo es relevante para la comunidad de fusión por su enfoque de "world model": aprender una representación dinámica del plasma que permita simular y predecir su evolución, una pieza clave para el control en tiempo real de reactores como ITER, SPARC o STEP. El repositorio incluye el checkpoint principal (`final.pt`), dos réplicas con semillas distintas (`seed_1.pt`, `seed_2.pt`) y metadatos de configuración y selección.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | GRU (2 capas, dropout 0,1, warmup de 4.000 pasos) |
| Parámetros totales | 100M (presupuesto de parámetros) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No aplica (modelo de series temporales, no de lenguaje) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | PyTorch (`.pt`) |
| Tamaño del repositorio | 1,2 GB |
| Librería | PyTorch |
| Tarea | Modelado de series temporales de plasmas de tokamak |

## Arquitectura y entrenamiento

La arquitectura es una red neuronal recurrente de tipo GRU (Gated Recurrent Unit) con 2 capas y dropout de 0,1, entrenada con un calentamiento de 4.000 pasos. El presupuesto de parámetros es de 100 millones. Esta configuración fue la ganadora de una búsqueda que evaluó 25 configuraciones distintas, seleccionada según la regla de selección registrada en `selection.json`.

El entrenamiento sigue la receta (d): primero un preentrenamiento sobre datos de simulador y después un ajuste sobre descargas experimentales ("shots"). Los datos de entrenamiento se apoyan en múltiples fuentes de la comunidad de fusión, entre ellas FAIR-MAST (UKAEA), la base de datos HDB5 de confinamiento H-mode, PR08 del ITPA, la Open Density Limit Database de Alcator C-Mod, la base de datos de transición L-H de TCV, OpenSTEP (escenario SPP-001 de STEP), SPARCPublic de Commonwealth Fusion Systems, las tablas de flujo QLKNN10D y QLKNN11D de QuaLiKiz, y descripciones de máquinas de ITER, MAST Upgrade, SPARC y STEP. No se especifica el número de tokens ni la composición exacta del dataset.

## Capacidades

- Modelado y predicción de la evolución temporal de plasmas de tokamak.
- Simulación de dinámica de plasma aprendida (world model) a partir de estados previos.
- Preentrenamiento sobre simulador y ajuste sobre descargas experimentales reales.
- Representación de dinámicas multi-variable de series temporales de fusión.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso en el sentido de los LLM.
- No dispone de capacidades multilingües, visión ni audio.
- No dispone de modo "thinking" ni etiquetas think.

## Casos de uso

- Predicción de la evolución del plasma en tokamaks: el modelo puede anticipar la trayectoria temporal de variables de plasma a partir de un estado inicial, útil para sistemas de control predictivo en reactores experimentales.
- Control en tiempo real de descargas: integrado en bucles de control, permite estimar el estado futuro del plasma y ajustar actuadores antes de que se produzcan disrupciones.
- Exploración de escenarios de operación: sirve para simular configuraciones de plasma candidatas antes de ejecutarlas en la máquina, reduciendo el coste experimental.
- Transferencia simulador a experimento: gracias a su receta de preentrenamiento en simulador y ajuste en shots, puede adaptarse a nuevas máquinas con pocos datos experimentales.
- Análisis de transiciones de confinamiento: modela fenómenos como la transición L-H usando datos de TCV y otras bases de datos incluidas en el entrenamiento.
- Estudio de límites de densidad y disrupciones: apoyado en la Open Density Limit Database de Alcator C-Mod, puede emplearse para caracterizar regímenes operativos seguros.
- Investigación en world models para ciencia: sirve como base para estudiar técnicas de modelado aprendido de sistemas físicos complejos y su validación frente a simuladores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; con 100M de parámetros, la inferencia en FP32 requeriría aproximadamente 0,4 GB solo para pesos, más memoria para estados y batch.
- GPU recomendadas: no disponibles; por tamaño, cualquier GPU consumer moderna (RTX 3060 o superior) debería poder ejecutar el modelo.
- Cabe en GPU consumer: sí, previsiblemente, dado el tamaño de 100M de parámetros.
- Opciones de despliegue: PyTorch (formato nativo `.pt`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se proporcionan en la información modelos comparables de la misma categoría (world models de plasmas de tokamak con GRU de 100M).

## Limitaciones y advertencias

- Modelo especializado en plasmas de tokamak; no es un modelo de lenguaje ni sirve para tareas de NLP.
- No se documentan sesgos conocidos, pero al entrenarse con bases de datos de máquinas concretas (MAST, TCV, Alcator C-Mod, SPARC, STEP, ITER) puede tener un sesgo hacia esos regímenes y geometrías.
- Riesgo de alucinación en el sentido de predicciones no físicas fuera de la distribución de entrenamiento; no se documenta validación fuera de dominio.
- Limitaciones de contexto e idioma no aplicables, pero la ventana temporal de predicción no está especificada.
- Licencia CC BY-SA 4.0: permite uso comercial con atribución y compartir-alike; las obras derivadas deben distribuirse bajo la misma licencia.
- Requiere citar las fuentes de datos originales (FAIR-MAST, HDB5, PR08, Open Density Limit Database, TCV, OpenSTEP, SPARCPublic, QLKNN, descripciones de máquinas) según sus respectivas condiciones.
- El nombre del repositorio cambió el 17 de noviembre de 2026: hasta esa fecha pertenecía a la GRU de diseño inicial, ya eliminada; conviene verificar la revisión etiquetada `paper` (commit `8d6126457301efe44c0081a355972f83105f0415`) para reproducir resultados del artículo.
- Solo 29 descargas y 0 likes en el momento de la consulta: ecosistema de validación muy limitado.

## Enlaces

- Hugging Face: https://huggingface.co/fusion-world-model/gru_100m_d-sim-to-shots
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- FAIR-MAST (UKAEA): Jackson et al. 2025, IEEE Trans. Plasma Sci. 53, 2440, doi:10.1109/TPS.2025.3583419; Jackson et al. 2024, SoftwareX 27, 101869, doi:10.1016/j.softx.2024.101869
- HDB5 (International Global H-Mode Confinement Database): Verdoolaege et al. 2021, Nucl. Fusion 61, 076006, doi:10.1088/1741-4326/abdb91
- PR08 (ITPA profile database): Roach et al. 2008, Nucl. Fusion 48, 125001, doi:10.1088/0029-5515/48/12/125001
- Open Density Limit Database (Alcator C-Mod): https://github.com/MIT-PSFC/open_density_limit_database
- TCV L-H transition database: Labit and Pau (2025), Zenodo doi:10.5281/zenodo.14996664; Labit et al., Plasma Phys. Control. Fusion (2025), doi:10.1088/1361-6587/adc8ce
- OpenSTEP (STEP SPP-001): doi:10.14468/07jt-s540; Hudoba et al., Nucl. Fusion 64, 086055 (2024); Tholerus et al., Nucl. Fusion 64, 106030 (2024)
- SPARCPublic (Commonwealth Fusion Systems): Creely et al., J. Plasma Phys. 86, 865860502 (2020)
- QLKNN10D: Zenodo doi:10.5281/zenodo.3497066; QLKNN11D: Zenodo doi:10.5281/zenodo.8017522; van de Plassche et al., Phys. Plasmas 27, 022310 (2020), doi:10.1063/1.5134126
- ITER Physics Basis: Nucl. Fusion 39 (1999) 2137; Nucl. Fusion 47 (2007) S1
- MAST Upgrade: Nucl. Fusion 64 (2024), doi:10.1088/1741-4326/ad6011 y doi:10.1088/1741-4326/ad56a2
- SPARC: Creely et al., J. Plasma Phys. 86 (2020) 865860502; Phys. Plasmas 30 (2023) 090601
- STEP: Meyer and the STEP Team, Phil. Trans. R. Soc. A 382 (2024) 20230406; OpenSTEP doi:10.14468/07jt-s540
