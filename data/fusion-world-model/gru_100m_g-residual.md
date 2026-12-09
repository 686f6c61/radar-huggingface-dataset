# fusion-world-model/gru_100m_g-residual

## Resumen

`gru_100m_g-residual` es un modelo neuronal recurrente (GRU) de 100 millones de parámetros entrenado como emulador de plasmas de tokamak dentro de un "world model" de fusión. Lo desarrolla el proyecto fusion-world-model y resuelve un problema concreto: predecir la evolución temporal de un plasma de tokamak combinando un emulador físico congelado con un módulo de corrección aprendido. No es un modelo de lenguaje: es un modelo de series temporales científicas orientado a simulación y control de reactores de fusión.

El checkpoint publicado corresponde a la receta "(g) emulator + correction": el modelo carga un emulador preentrenado y congelado (`emulator.pt`) y aprende la corrección residual sobre él. La configuración elegida (`final.pt`) es la de índice 6 entre 25 configuraciones exploradas, seleccionada por la regla de selección del propio search. Se acompañan dos réplicas con semillas de entrenamiento distintas (`seed_1.pt`, `seed_2.pt`) y un checkpoint etiquetado `paper` que es el que respalda la publicación.

Es relevante ahora porque la fusión por confinamiento magnético depende de controladores predictivos que operen a escalas de tiempo cortas, y este tipo de emuladores sustituyen a códigos de transporte numérico mucho más costosos. El repositorio es pequeño (1,2 GB) y la licencia es compartible, lo que facilita su reutilización en investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GRU (red neuronal recurrente con compuertas), 2 capas, dropout 0.1 |
| Parametros totales | 100M (presupuesto declarado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoints en PyTorch nativo) |
| Idiomas soportados | no aplica (modelo de series temporales, no linguistico) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | `.pt` (checkpoints de PyTorch) |

## Arquitectura y entrenamiento

El modelo es una GRU de dos capas con dropout 0.1 y un calentamiento (warmup) de 4000 pasos, dentro de un presupuesto de 100M parámetros. La receta "(g) emulator + correction" implica que el modelo no aprende la dinámica del plasma desde cero: carga un emulador congelado (`emulator.pt`) y aprende una corrección residual sobre sus predicciones. Esta arquitectura híbrida reduce el coste de entrenamiento y ancla la predicción a la física ya capturada por el emulador.

Los datos de entrenamiento provienen de bases de datos públicas de tokamaks: FAIR-MAST (UKAEA), HDB5 (base internacional de confinamiento H-mode), PR08 (perfiles multi-tokamak del ITPA), la Open Density Limit Database de Alcator C-Mod, la base de transiciones L-H de TCV, OpenSTEP (escenario SPP-001), SPARCPublic de Commonwealth Fusion Systems y las tablas de flujos QuaLiKiz QLKNN10D y QLKNN11D. No se especifica en la información disponible el número de tokens ni la composición exacta del dataset, ni si hubo RLHF o DPO (no aplica en un modelo de regresión). La selección del checkpoint se hizo por puntuaciones de selección registradas en `selection.json`.

## Capacidades

- Predicción de la evolución temporal de plasmas de tokamak como emulador de transporte.
- Corrección residual sobre un emulador físico congelado, mejorando la fidelidad de la simulación.
- Modelado de series temporales multivariantes de alta dimensionalidad propias de diagnósticos de plasma.
- Reproducibilidad mediante semillas alternativas (`seed_1.pt`, `seed_2.pt`).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni agentes.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo de razonamiento explícito, visión ni audio.

## Casos de uso

- Control predictivo de descargas en tokamak: el modelo predice la evolución del plasma a corto plazo y permite al controlador anticipar inestabilidades antes de que se desarrollen, usando el emulador congelado como base física.
- Sustitución de códigos de transporte en barridos de parámetros: al ser un emulador de 100M parámetros, permite explorar configuraciones de plasma en minutos en lugar de horas de simulación numérica.
- Validación de escenarios en reactores en diseño (ITER, SPARC, STEP): el modelo se entrenó con descripciones de máquina de estos dispositivos y puede usarse para estudiar escenarios operativos antes de su construcción.
- Estudio de transiciones L-H: la inclusión de la base de TCV permite analizar la transición de confinamiento de bajo a alto rendimiento en condiciones controladas.
- Análisis de límite de densidad: con datos de Alcator C-Mod, el modelo puede apoyar estudios sobre el límite operativo de densidad en escenarios de alto confinamiento.
- Investigación sobre modelos del mundo en dominios científicos: sirve como caso de estudio de arquitecturas híbridas emulador + corrección aplicadas a sistemas físicos complejos.
- Reproducción de resultados académicos: el checkpoint etiquetado `paper` permite reproducir exactamente los resultados de la publicación asociada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4-0,8 GB en precisión nativa (100M parámetros en fp32), sin contar el emulador congelado que se carga adicionalmente.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; no requiere aceleradores de datacenter.
- Cabe en GPU de consumo: sí, en cualquier tarjeta moderna (RTX 3060, RTX 4060, RTX 4090, etc.).
- Opciones de despliegue: al ser un modelo PyTorch puro sin soporte en vLLM, llama.cpp, Ollama o TGI, el despliegue se realiza cargando los checkpoints con PyTorch directamente.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gru_100m_g-residual | 100M | no disponible | Emulación de plasmas de tokamak | CC BY-SA 4.0 | Hugging Face |
| Emulador QLKNN (QuaLiKiz) | no disponible | no disponible | Flujos turbulentos en plasma | CC BY 4.0 | Zenodo |
| Emuladores de transporte basados en MLP | variable | no disponible | Perfiles de plasma | variable | Repositorios académicos |

No se dispone de una comparativa cuantitativa con alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Modelo de dominio muy específico: no es un modelo de lenguaje y no puede usarse para tareas de NLP, código o conversación.
- Dependencia del emulador congelado: el checkpoint requiere `emulator.pt` para funcionar; no es autocontenido.
- Sesgos de datos: el rendimiento está condicionado por las bases de datos de entrenamiento (mayoritariamente tokamaks occidentales: MAST, Alcator C-Mod, TCV, SPARC, STEP), lo que puede limitar la generalización a otras máquinas.
- Riesgo de extrapolación: al ser un emulador, puede producir predicciones poco fiables fuera del régimen de operación cubierto por los datos de entrenamiento.
- Licencia CC BY-SA 4.0: permite uso comercial pero exige atribución y compartir las obras derivadas bajo la misma licencia, lo que puede ser restrictivo para productos propietarios.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente a alternativas en la información disponible.
- Fecha de creación futura (2026-11-16): el repositorio es muy reciente y con pocas descargas (30), lo que implica escasa validación por la comunidad.
- Sin garantías: los datos de PR08 se proporcionan "as is" y sin licencia formal, lo que añade incertidumbre legal sobre su uso derivado.

## Enlaces

- Hugging Face: https://huggingface.co/fusion-world-model/gru_100m_g-residual
- FAIR-MAST (UKAEA): https://fair-mast.github.io/ (servicio citado en la model card)
- Jackson et al. 2025, IEEE Trans. Plasma Sci. 53, 2440: https://doi.org/10.1109/TPS.2025.3583419
- Jackson et al. 2024, SoftwareX 27, 101869: https://doi.org/10.1016/j.softx.2024.101869
- HDB5 (Verdoolaege et al. 2021, Nucl. Fusion 61, 076006): https://doi.org/10.1088/1741-4326/abdb91
- PR08 (Roach et al. 2008, Nucl. Fusion 48, 125001): https://doi.org/10.1088/0029-5515/48/12/125001
- Open Density Limit Database (MIT PSFC): https://github.com/MIT-PSFC/open_density_limit_database
- TCV L-H transition database (Labit y Pau 2025): https://doi.org/10.5281/zenodo.14996664
- OpenSTEP (STEP SPP-001): https://doi.org/10.14468/07jt-s540
- SPARC (Creely et al. 2020, J. Plasma Phys. 86, 865860502): https://doi.org/10.1017/S0022377820001025
- QLKNN10D: https://doi.org/10.5281/zenodo.3497066
- QLKNN11D: https://doi.org/10.5281/zenodo.8017522
- van de Plassche et al. 2020, Phys. Plasmas 27, 022310: https://doi.org/10.1063/1.5134126
