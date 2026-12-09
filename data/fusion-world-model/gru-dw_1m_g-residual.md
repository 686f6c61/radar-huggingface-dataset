# fusion-world-model/gru-dw_1m_g-residual

## Resumen

`gru-dw_1m_g-residual` es un modelo neuronal de tipo world model (modelo del mundo) entrenado para predecir la evolución temporal de plasmas de tokamak. Lo desarrolla el autor `fusion-world-model` y se publica bajo licencia CC BY-SA 4.0, heredada de los datos FAIR-MAST de UKAEA sobre los que se entrenó. No es un modelo de lenguaje: es un modelo de series temporales con arquitectura GRU de dos capas, dropout 0.1 y un presupuesto de aproximadamente 1 millón de parámetros, pensado para emular y corregir la dinámica de un plasma de fusión.

El modelo forma parte de una receta denominada "(g) emulator + correction": un emulador congelado (`emulator.pt`) que aporta la física aproximada y una corrección aprendida que refina la predicción. El checkpoint principal `final.pt` corresponde a la configuración número 10 de las 25 que se entrenaron en una búsqueda de hiperparámetros, seleccionada según la regla de selección del propio autor (registrada en `selection.json`).

Es relevante en el contexto de la investigación en fusión porque los world models ligeros permiten simular y controlar plasmas con un coste computacional muy inferior al de los códigos de transporte tradicionales, y porque su publicación reproducible (checkpoints por semilla, manifiesto con SHA-256, revisión etiquetada para el paper) facilita la replicación de resultados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GRU de 2 capas con dropout 0.1, dentro de una receta emulador + corrección |
| Parametros totales | Presupuesto de 1M (aproximadamente 1 millón) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de series temporales, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo numérico de series temporales) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | PyTorch (`.pt`), guardados por el código de entrenamiento |

## Arquitectura y entrenamiento

La arquitectura es una red recurrente GRU de dos capas con dropout 0.1 y un calentamiento (warmup) de 4.000 pasos. El diseño procede del piloto de diseño del autor, que resultó ganador. El modelo no se entrena de cero sobre la física: se apoya en un emulador congelado (`emulator.pt`) que se carga en tiempo de inferencia y sobre el que se aprende una corrección residual, de ahí el sufijo `g-residual` del nombre. El presupuesto de parámetros es de aproximadamente 1 millón, lo que lo sitúa en la categoría de modelos ultraligeros.

Los datos de entrenamiento proceden de bases de datos públicas de física de plasmas de tokamak, entre ellas FAIR-MAST (UKAEA), la base de confinamiento H-mode HDB5 (DB5.2.3), PR08 del ITPA, la Open Density Limit Database de Alcator C-Mod, la base de transición L-H de TCV, OpenSTEP (escenario SPP-001), SPARCPublic de Commonwealth Fusion Systems, las tablas de flujos QuaLiKiz QLKNN10D y QLKNN11D, y descripciones de máquina de ITER, MAST Upgrade, SPARC y STEP. La model card no detalla el número de tokens ni la composición exacta del dataset, ni si hubo RLHF o DPO (no aplica en este dominio). El repositorio incluye checkpoints por semilla (`seed_1.pt`, `seed_2.pt`) de la misma configuración para evaluar la variabilidad del entrenamiento.

## Capacidades

- Predicción de la evolución temporal de plasmas de tokamak mediante un world model recurrente.
- Emulación de la dinámica del plasma combinada con una corrección residual aprendida.
- Carga de un emulador congelado (`emulator.pt`) como componente del pipeline de inferencia.
- Reproducibilidad por semilla: checkpoints adicionales entrenados con distintas semillas.
- Registro de la selección de hiperparámetros mediante `selection.json`.
- Verificación de integridad de los archivos mediante `manifest.json` con SHA-256.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo numérico de series temporales, no un modelo de lenguaje.

## Casos de uso

- Simulación rápida de escenarios de plasma: el modelo predice la evolución temporal de variables del plasma con un coste muy inferior al de los códigos de transporte, útil para explorar espacios de parámetros antes de lanzar simulaciones completas.
- Control y planificación de descargas en tokamak: al ser un modelo ligero (aproximadamente 1M de parámetros), puede integrarse en bucles de control o en herramientas de planificación de escenarios donde la latencia importa.
- Estudio de transiciones L-H y límites de densidad: entrenado sobre bases como TCV L-H y la Open Density Limit Database, sirve para analizar estos regímenes en estudios comparativos.
- Validación cruzada entre máquinas: al incluir datos de MAST Upgrade, Alcator C-Mod, SPARC, STEP e ITER, permite estudiar la transferibilidad de la dinámica entre dispositivos.
- Reproducción de resultados de investigación: la revisión etiquetada `paper` y los checkpoints por semilla permiten replicar y auditar los resultados del artículo asociado.
- Prototipado de world models para fusión: sirve como base ligera para experimentar con la receta emulador + corrección antes de escalar a modelos mayores.
- Docencia y divulgación: su tamaño reducido y su licencia abierta facilitan su uso en cursos y demostraciones sobre modelado de plasmas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de error, comparativas numéricas ni tablas de rendimiento; solo describe la selección del checkpoint y los archivos del repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, inferior a 1 GB, dado el presupuesto de aproximadamente 1M de parámetros; no se dispone de cifras exactas.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no se especifican modelos concretos.
- Cabe en GPU consumer: sí, con amplio margen, aunque no se detallan modelos concretos.
- Opciones de despliegue: PyTorch (librería declarada); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La model card no identifica modelos comparables de la misma categoría (world models de plasmas de tokamak) ni ofrece métricas que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Modelo de dominio muy específico: solo predice dinámica de plasmas de tokamak; no es un modelo de lenguaje ni sirve para tareas generales.
- Dependencia del emulador congelado: la inferencia requiere cargar `emulator.pt`, por lo que el modelo no es autónomo.
- Datos de entrenamiento con licencias heterogéneas: aunque los pesos se publican bajo CC BY-SA 4.0, algunas fuentes (PR08, SPARCPublic) imponen condiciones de atribución específicas que deben respetarse.
- Licencia CC BY-SA 4.0: permite uso comercial con atribución y compartir igual, pero obliga a licenciar las obras derivadas bajo la misma licencia.
- Riesgo de extrapolación: al entrenarse sobre bases de datos de varios dispositivos, su fiabilidad fuera de los regímenes cubiertos no está documentada.
- Sin métricas publicadas: no hay benchmarks que permitan estimar el error de predicción ni comparar con alternativas.
- Idiomas: no aplica; el modelo no procesa texto.
- Sin información sobre sesgos ni alucinación en el sentido habitual, al no ser un modelo generativo de lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fusion-world-model/gru-dw_1m_g-residual
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- FAIR-MAST (UKAEA): Jackson et al. 2025, IEEE Trans. Plasma Sci. 53, 2440, doi:10.1109/TPS.2025.3583419; Jackson et al. 2024, SoftwareX 27, 101869, doi:10.1016/j.softx.2024.101869
- HDB5 (DB5.2.3): Verdoolaege et al. 2021, Nucl. Fusion 61, 076006, doi:10.1088/1741-4326/abdb91
- PR08 (ITPA): Roach et al. 2008, Nucl. Fusion 48, 125001, doi:10.1088/0029-5515/48/12/125001
- Open Density Limit Database (MIT PSFC): https://github.com/MIT-PSFC/open_density_limit_database
- TCV L-H transition database: Labit y Pau (2025), Zenodo doi:10.5281/zenodo.14996664; Labit et al., Plasma Phys. Control. Fusion (2025), doi:10.1088/1361-6587/adc8ce
- OpenSTEP (SPP-001): doi:10.14468/07jt-s540; Hudoba et al., Nucl. Fusion 64, 086055 (2024); Tholerus et al., Nucl. Fusion 64, 106030 (2024)
- SPARCPublic (Commonwealth Fusion Systems): Creely et al., J. Plasma Phys. 86, 865860502 (2020)
- QLKNN10D: Zenodo doi:10.5281/zenodo.3497066; QLKNN11D: Zenodo doi:10.5281/zenodo.8017522; van de Plassche et al., Phys. Plasmas 27, 022310 (2020), doi:10.1063/1.5134126
