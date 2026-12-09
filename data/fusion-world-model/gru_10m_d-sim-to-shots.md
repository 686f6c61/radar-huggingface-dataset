# fusion-world-model/gru_10m_d-sim-to-shots

## Resumen

`gru_10m_d-sim-to-shots` es un modelo neuronal recurrente (GRU) desarrollado por el colectivo fusion-world-model para modelar la dinamica de plasmas de tokamak. No es un modelo de lenguaje: es un world model de series temporales entrenado sobre datos de fisica de plasmas de fusion, con un presupuesto de 10 millones de parametros. Su receta de entrenamiento combina un preentrenamiento sobre simulaciones (simulator pre-training) seguido de un ajuste sobre descargas reales de tokamak (shots), un esquema de transferencia simulacion-a-realidad habitual en el aprendizaje de dinamica de sistemas fisicos.

El modelo corresponde a la configuracion ganadora de una busqueda de 30 configuraciones (indice 19), con una arquitectura de 2 capas, dropout 0.1 y un calentamiento (warmup) de 4000 pasos. El repositorio incluye el checkpoint elegido (`final.pt`), dos replicas con semillas distintas (`seed_1.pt`, `seed_2.pt`) y los ficheros de configuracion y seleccion. Es relevante para la comunidad de fusion por su enfoque de world model aplicado a prediccion de dinamica de plasmas, un problema donde los datos experimentales son escasos y costosos y la simulacion actua como fuente de preentrenamiento.

El entrenamiento se apoya en un conjunto amplio de bases de datos publicas de fisica de plasmas (FAIR-MAST, HDB5, PR08, OpenSTEP, SPARCPublic, tablas QLKNN, entre otras), lo que condiciona su licencia y atribucion. El modelo esta liberado bajo CC BY-SA 4.0, la misma licencia que los datos FAIR-MAST de los que depende.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GRU (2 capas, dropout 0.1, warmup de 4000 pasos) |
| Parametros totales | 10M (presupuesto) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoints en PyTorch nativo) |
| Idiomas soportados | no aplica (modelo de series temporales de fisica) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | `.pt` (PyTorch) |

## Arquitectura y entrenamiento

El modelo es una red recurrente de tipo GRU de 2 capas con dropout 0.1 y un presupuesto de 10 millones de parametros. La configuracion elegida (indice 19 de 30 exploradas) se selecciono mediante una regla de seleccion documentada en `selection.json`. El entrenamiento emplea un calentamiento de 4000 pasos y una receta en dos fases: preentrenamiento sobre simulaciones de plasmas de tokamak y posterior ajuste sobre descargas reales (shots). Esta transferencia simulacion-a-realidad permite aprovechar la cobertura de la simulacion para compensar la escasez de datos experimentales.

Los datos de entrenamiento se apoyan en un conjunto de fuentes publicas de fisica de plasmas: FAIR-MAST (UKAEA), la base de datos de confinamiento HDB5, PR08 del ITPA, la Open Density Limit Database de Alcator C-Mod, la base de transiciones L-H de TCV, OpenSTEP (escenario SPP-001 de STEP), SPARCPublic de Commonwealth Fusion Systems, las tablas de flujos QuaLiKiz QLKNN10D y QLKNN11D, y descripciones de maquinas de ITER, MAST Upgrade, SPARC y STEP. No se documenta en la informacion disponible el numero de tokens ni la composicion exacta del dataset, ni si se empleo RLHF o DPO (no aplicable en sentido estricto a un modelo de series temporales).

## Capacidades

- Modelado y prediccion de la dinamica temporal de plasmas de tokamak (world model de series temporales).
- Preentrenamiento sobre simulacion con ajuste posterior a descargas reales (transferencia sim-to-real).
- Generacion de trayectorias futuras de estado del plasma a partir de condiciones iniciales, segun el uso habitual de un world model.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso en el sentido de un LLM.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Prediccion de la evolucion temporal de un plasma de tokamak: el modelo puede usarse como world model para anticipar la trayectoria del estado del plasma a partir de una condicion inicial, aprovechando su preentrenamiento en simulacion y su ajuste a shots reales.
- Control predictivo de escenarios de descarga: integrar las predicciones del modelo en un lazo de control para anticipar transiciones (por ejemplo, L-H) y ajustar actuadores con antelacion.
- Aumento de datos experimentales: usar el modelo como generador de trayectorias sinteticas plausibles para complementar datasets pequenos de descargas reales en tareas de aprendizaje posteriores.
- Estudio de extrapolacion entre maquinas: al haberse entrenado con descripciones de ITER, MAST Upgrade, SPARC y STEP, el modelo puede emplearse para explorar el comportamiento esperado en maquinas de las que se dispone de pocos datos.
- Deteccion temprana de perdida de confinamiento: comparar la prediccion del modelo con la evolucion observada para senalar desviaciones que precedan a una disrupcion o transicion.
- Investigacion en world models de sistemas fisicos: servir como linea base reproducible (checkpoints con semillas multiples y configuracion documentada) para comparar recetas sim-to-real en fisica de plasmas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida por el tamano de 10M de parametros; cabe holgadamente en cualquier GPU consumer (el repo completo ocupa 0.1 GB).
- GPU recomendadas: cualquier GPU moderna; no requiere A100 ni H100. Una RTX 4090 o incluso una GPU integrada son suficientes.
- Cabe en GPU consumer: si, en practicamente todas las disponibles actualmente.
- Opciones de despliegue: inferencia directa con PyTorch (los checkpoints son ficheros `.pt`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. En la informacion proporcionada no se identifican modelos comparables de world models de plasmas de tokamak con los que establecer una comparacion de parametros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- Modelo de dominio muy especifico (fisica de plasmas de tokamak); no es un modelo de lenguaje ni de proposito general.
- Riesgo de error de prediccion fuera de la distribucion de los datos de entrenamiento (maquinas o regimenes no representados).
- La calidad depende de la cobertura y calidad de las bases de datos publicas empleadas; no se documenta evaluacion cuantitativa en la informacion disponible.
- Licencia CC BY-SA 4.0: el uso comercial exige atribucion y compartir bajo la misma licencia las obras derivadas; ademas hay obligaciones de atribucion especificas de las fuentes de datos (FAIR-MAST, SPARCPublic, PR08, etc.).
- El nombre del repositorio cambio el 17 de noviembre de 2026: hasta esa fecha pertenecia al GRU de diseno inicial, ya eliminado. Verificar el commit o tag `paper` (commit `144267869fd58def19f6f4401a1385c2339fc8ca`) para reproducir el checkpoint del articulo.
- No se documentan sesgos en el sentido de sesgos sociales; el caveat principal es la fidelidad fisica y la generalizacion entre maquinas.

## Enlaces

- Hugging Face: https://huggingface.co/fusion-world-model/gru_10m_d-sim-to-shots
- Checkpoint del articulo (tag `paper`, commit `144267869fd58def19f6f4401a1385c2339fc8ca`): https://huggingface.co/fusion-world-model/gru_10m_d-sim-to-shots/tree/paper
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- FAIR-MAST (UKAEA): doi:10.1109/TPS.2025.3583419 y doi:10.1016/j.softx.2024.101869
- HDB5 (International Global H-Mode Confinement Database): doi:10.1088/1741-4326/abdb91
- PR08 (ITPA profile database): doi:10.1088/0029-5515/48/12/125001
- Open Density Limit Database (MIT PSFC): https://github.com/MIT-PSFC/open_density_limit_database
- TCV L-H transition database: doi:10.5281/zenodo.14996664 y doi:10.1088/1361-6587/adc8ce
- OpenSTEP (STEP SPP-001): doi:10.14468/07jt-s540
- SPARCPublic (Commonwealth Fusion Systems): Creely et al., J. Plasma Phys. 86, 865860502 (2020)
- QLKNN10D y QLKNN11D (QuaLiKiz): doi:10.5281/zenodo.3497066 y doi:10.5281/zenodo.8017522; doi:10.1063/1.5134126
