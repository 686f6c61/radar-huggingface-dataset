# fusion-world-model/gru-dw_10m_f-sim

## Resumen

`gru-dw_10m_f-sim` es un modelo neuronal de tipo world model (modelo del mundo) entrenado para emular el comportamiento de plasmas de tokamak. Lo desarrolla el proyecto fusion-world-model y se publica bajo licencia CC BY-SA 4.0. No es un modelo de lenguaje: es un emulador de series temporales que aprende la dinamica de un simulador de plasmas de fusion y permite sustituirlo en tareas de prediccion y control.

El modelo emplea una arquitectura recurrente GRU de 2 capas con dropout 0.1 y un calentamiento (warmup) de 4000 pasos, con un presupuesto de 10 millones de parametros. La receta (f) corresponde a un emulador de simulador (simulator emulator), es decir, aproxima las salidas de un simulador fisico de plasmas entrenado sobre datos derivados de FAIR-MAST y otras bases de datos de confinamiento y perfiles.

Es relevante para la comunidad de fusion porque los simuladores de transporte de plasma son computacionalmente caros y este tipo de emuladores permiten acelerar barridos de parametros, control en tiempo real y estudios de escenarios. El checkpoint de referencia del paper esta en la revision etiquetada `paper` (commit `4149bb82b4788786c5a822582bbfbe1bca7fe574`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GRU recurrente, 2 capas, dropout 0.1, warmup de 4000 pasos |
| Parametros totales | 10M (presupuesto declarado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de series temporales, no de lenguaje) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | PyTorch (`.pt`, checkpoints guardados por el codigo de entrenamiento) |

## Arquitectura y entrenamiento

La arquitectura es una red recurrente GRU de dos capas con dropout 0.1 y un calentamiento de 4000 pasos durante el entrenamiento. El modelo pertenece a la familia de world models de plasmas de tokamak y su receta (f) es un emulador de simulador: aprende a reproducir las salidas de un simulador fisico de transporte de plasma a partir de datos de entrenamiento.

El checkpoint `final.pt` corresponde a la configuracion de indice 22 de las 40 configuraciones evaluadas en la busqueda de hiperparametros; es la que la regla de seleccion del proyecto clasifica en primer lugar (las puntuaciones estan en `selection.json`). Los archivos `seed_1.pt` y `seed_2.pt` son la misma configuracion reentrenada con otra semilla. El entrenamiento se apoya en datos de FAIR-MAST (UKAEA), la base de datos HDB5 de confinamiento H-mode, PR08, la Open Density Limit Database de Alcator C-Mod, la base de datos de transicion L-H de TCV, OpenSTEP (escenario SPP-001), SPARCPublic (Commonwealth Fusion Systems), las tablas de flujos QLKNN10D y QLKNN11D, y descripciones de maquinas de ITER, MAST Upgrade, SPARC y STEP. No se detalla en la informacion disponible el numero de tokens ni la composicion exacta del dataset.

## Capacidades

- Emulacion de la dinamica de plasmas de tokamak como sustituto rapido de un simulador fisico.
- Prediccion de series temporales de variables de plasma a partir de condiciones iniciales y de control.
- Barrido de parametros y exploracion de escenarios con coste computacional reducido frente al simulador original.
- Entrenamiento reproducible: se publican checkpoints con distintas semillas para evaluar varianza.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso en el sentido de los LLM.
- Sin capacidades multilingues, de vision ni de audio.

## Casos de uso

- Emulacion rapida de transporte de plasma: sustituir el simulador fisico en barridos de parametros donde se necesitan miles de evaluaciones y el simulador completo es demasiado lento.
- Control en tiempo real: usar el emulador como modelo predictivo dentro de un lazo de control para anticipar la evolucion del plasma y ajustar actuadores.
- Estudio de escenarios de reactores: evaluar configuraciones de ITER, SPARC o STEP con el emulador antes de lanzar simulaciones completas.
- Generacion de datasets sinteticos: producir trayectorias de plasma etiquetadas para entrenar otros modelos o para aumentar datos escasos.
- Analisis de sensibilidad: cuantificar como cambian las salidas del plasma ante variaciones de parametros de entrada con coste bajo.
- Validacion cruzada de codigos de simulacion: comparar el emulador con el simulador de referencia para detectar discrepancias en regimenes concretos.
- Investigacion sobre world models: usar el modelo como banco de pruebas de arquitecturas recurrentes para dinamica de sistemas fisicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 10M de parametros en precision completa el modelo ocupa del orden de decenas de MB, y el repositorio completo pesa 0.1 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 o superior) es suficiente; tambien funciona en CPU.
- Cabe en cualquier GPU consumer y en la mayoria de entornos sin GPU.
- Opciones de despliegue: PyTorch nativo (carga directa de los `.pt`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; al ser una GRU de 10M de parametros se espera latencia de milisegundos por paso en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gru-dw_10m_f-sim | 10M | no disponible | Emulacion de plasmas de tokamak | CC BY-SA 4.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- Es un emulador de simulador, no un modelo fisico de primeros principios: su fidelidad esta acotada por el simulador y los datos de entrenamiento.
- Puede presentar error acumulado en predicciones de largo horizonte, tipico de modelos recurrentes.
- El dominio de validez queda restringido a los regimenes cubiertos por las bases de datos de entrenamiento (MAST, TCV, Alcator C-Mod, SPARC, STEP, ITER); fuera de ellos las predicciones no son fiables.
- La licencia CC BY-SA 4.0 impone atribucion y compartir igual: las obras derivadas deben distribuirse bajo la misma licencia, lo que puede condicionar su uso comercial.
- Requiere citar las fuentes de datos originales (FAIR-MAST, HDB5, PR08, entre otras) segun se detalla en la model card.
- No es un modelo de lenguaje: no debe emplearse para generacion de texto, codigo ni tareas conversacionales.
- No se documentan sesgos ni evaluaciones de robustez fuera del dominio de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/fusion-world-model/gru-dw_10m_f-sim
- Checkpoint del paper: revision `paper`, commit `4149bb82b4788786c5a822582bbfbe1bca7fe574`
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- FAIR-MAST (UKAEA): Jackson et al. 2025, IEEE Trans. Plasma Sci. 53, 2440, doi:10.1109/TPS.2025.3583419; Jackson et al. 2024, SoftwareX 27, 101869, doi:10.1016/j.softx.2024.101869
- HDB5: Verdoolaege et al. 2021, Nucl. Fusion 61, 076006, doi:10.1088/1741-4326/abdb91
- PR08: Roach et al. 2008, Nucl. Fusion 48, 125001, doi:10.1088/0029-5515/48/12/125001
- Open Density Limit Database: https://github.com/MIT-PSFC/open_density_limit_database
- TCV L-H transition database: Zenodo doi:10.5281/zenodo.14996664; Labit et al., Plasma Phys. Control. Fusion (2025), doi:10.1088/1361-6587/adc8ce
- OpenSTEP: doi:10.14468/07jt-s540
- SPARCPublic: Creely et al., J. Plasma Phys. 86, 865860502 (2020)
- QLKNN10D: Zenodo doi:10.5281/zenodo.3497066; QLKNN11D: doi:10.5281/zenodo.8017522; van de Plassche et al., Phys. Plasmas 27, 022310 (2020), doi:10.1063/1.5134126
