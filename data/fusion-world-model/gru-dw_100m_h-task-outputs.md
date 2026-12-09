# fusion-world-model/gru-dw_100m_h-task-outputs

## Resumen

`gru-dw_100m_h-task-outputs` es un world model de plasmas de tokamak desarrollado por el usuario fusion-world-model y publicado en Hugging Face. No es un modelo de lenguaje: es un modelo de series temporales basado en una red GRU (gated recurrent unit) de 2 capas con dropout 0,1 y un presupuesto de 100 millones de parametros, entrenado para predecir la evolucion de plasmas en reactores de fusion. El repositorio contiene los checkpoints de una receta concreta, la receta (h) "reward-only", que corresponde a los outputs de la tarea.

El modelo se enmarca en el contexto de la investigacion en fusion nuclear, donde la prediccion fiable de la dinamica del plasma es clave para el control en tiempo real de tokamaks como MAST, JET o Alcator C-Mod. La relevancia actual del artefacto es doble: por un lado, proporciona un checkpoint reproducible con seleccion documentada entre 25 configuraciones entrenadas; por otro, su licencia CC BY-SA 4.0 y la trazabilidad de las fuentes de datos lo hacen directamente reutilizable en investigacion abierta.

El repositorio (1,2 GB) incluye el checkpoint elegido, dos replicas con semillas de entrenamiento distintas, la configuracion de entrenamiento, el registro de seleccion y un manifiesto con hashes SHA-256. La etiqueta `paper` identifica el commit exacto del checkpoint usado en la publicacion asociada. No se dispone de informacion sobre arquitectura detallada, contexto temporal ni idiomas, por lo que varios campos de la ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GRU (gated recurrent unit), 2 capas, dropout 0,1 |
| Parametros totales | 100M (presupuesto declarado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de series temporales, no linguistico) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | PyTorch (`.pt`), guardados por el codigo de entrenamiento |
| Libreria | PyTorch |
| Tamano del repositorio | 1,2 GB |
| Dominio | Plasmas de tokamak (fusion nuclear) |
| Receta | (h) reward-only, task outputs |
| Semillas incluidas | `final.pt`, `seed_1.pt`, `seed_2.pt` |
| Warmup de entrenamiento | 4.000 pasos |
| Configuraciones exploradas en la busqueda | 25 |

## Arquitectura y entrenamiento

La arquitectura es una red recurrente GRU de dos capas con dropout de 0,1, dimensionada a un presupuesto de 100 millones de parametros. Segun la model card, esta configuracion es la "ganadora del diseno piloto" del autor, e incluye un calentamiento (warmup) de 4.000 pasos. No se especifica la dimension oculta, el numero de pasos temporales de entrada, ni si hay capas densas de salida adicionales; estos datos no estan disponibles en la informacion proporcionada.

El entrenamiento sigue la receta (h) "reward-only", orientada a los outputs de la tarea. El checkpoint `final.pt` corresponde a la configuracion de indice 6 de las 25 configuraciones entrenadas durante la busqueda, seleccionada por la regla de seleccion del propio autor; los scores de esa seleccion se guardan en `selection.json`. Las replicas `seed_1.pt` y `seed_2.pt` reentrenan la misma configuracion con semillas distintas, lo que permite evaluar la varianza del entrenamiento. No se documenta el numero de tokens ni la composicion exacta del dataset, aunque la seccion de atribucion enumera las fuentes: FAIR-MAST (UKAEA), HDB5 (International Global H-Mode Confinement Database), PR08 (ITPA multi-tokamak profile database), la Open Density Limit Database de Alcator C-Mod y la base de datos de transicion L-H de TCV. No se menciona RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Prediccion de series temporales de plasmas de tokamak: modela la evolucion dinamica del plasma a partir de datos experimentales de multiples dispositivos.
- Modelado de world model: aprende la dinamica subyacente del sistema para predecir estados futuros, no solo ajustar trayectorias observadas.
- Generalizacion entre dispositivos: el entrenamiento combina datos de MAST, JET, Alcator C-Mod y TCV, lo que sugiere capacidad de transferencia entre tokamaks.
- Reproducibilidad: incluye replicas con semillas distintas para cuantificar la incertidumbre del entrenamiento.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso en el sentido de los LLM.
- No tiene capacidades multilingues, de vision ni de audio.
- No dispone de modo "thinking" ni etiquetas think.

## Casos de uso

- Control predictivo de plasma en tokamaks: el modelo puede usarse como componente de un lazo de control que anticipe la evolucion del plasma unos pasos ahead, permitiendo ajustar campos magneticos o inyeccion de gas antes de que se produzcan disrupciones.
- Prediccion de transiciones de confinamiento (L-H): entrenado con la base de datos de TCV, puede emplearse para anticipar el momento de la transicion y ajustar la potencia de calentamiento auxiliar.
- Estimacion de limites de densidad: a partir de la Open Density Limit Database de Alcator C-Mod, el modelo puede predecir el limite de densidad operacional y ayudar a evitar apagados por radiacion.
- Escalado entre dispositivos: al combinar datos de varios tokamaks, sirve para estudiar la extrapolacion de escenarios de MAST o TCV a maquinas mayores como ITER o DEMO.
- Generacion de escenarios sinteticos: el world model puede producir trayectorias plausibles de plasma para aumentar datasets de entrenamiento de otros controladores o para analisis de sensibilidad.
- Validacion de modelos fisicos: comparar las predicciones del GRU con simulaciones basadas en ecuaciones (por ejemplo, transporte neoclasico) para identificar desviaciones y refinar modelos teoricos.
- Reproducibilidad de investigacion: los checkpoints con semillas y el manifiesto SHA-256 permiten replicar exactamente los resultados del paper asociado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: un modelo de 100M de parametros en precision FP32 ocupa aproximadamente 400 MB de pesos; en FP16, unos 200 MB. La VRAM total depende de la longitud de secuencia y del tamano de batch, no disponible.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente para inferencia dado el tamano reducido; para entrenamiento o busquedas de hiperparametros se recomienda A100 o H100.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con al menos 2-4 GB de VRAM para inferencia por lotes pequenos.
- Opciones de despliegue: el modelo se distribuye como ficheros PyTorch (`.pt`) cargables con `torch.load`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a LLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros world models de tokamak comparables ni datos de rendimiento que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Modelo de dominio muy especifico: solo es aplicable a plasmas de tokamak; no sirve para tareas de lenguaje, vision ni proposito general.
- Datos de entrenamiento limitados a las bases de datos citadas; la generalizacion a tokamaks no representados en el dataset (por ejemplo, ITER) no esta validada.
- No se documenta la longitud de contexto temporal ni el horizonte de prediccion, lo que limita la evaluacion de su utilidad en control en tiempo real.
- Riesgo de alucinacion en el sentido de predicciones fisicamente inconsistentes fuera de la distribucion de entrenamiento; no hay metricas publicadas de error en la informacion disponible.
- Licencia CC BY-SA 4.0: permite uso comercial, pero obliga a atribucion y a compartir bajo la misma licencia las obras derivadas, lo que puede ser restrictivo para productos propietarios.
- Parte de los datos de entrenamiento (PR08) no tiene licencia formal y se proporciona "as is", lo que introduce incertidumbre legal sobre la redistribucion de derivados.
- El repositorio reutiliza el nombre de un diseno GRU anterior eliminado; conviene fijar el commit o el tag `paper` para garantizar reproducibilidad.
- No hay informacion sobre sesgos, pero al entrenarse con datos experimentales de dispositivos concretos puede heredar sesgos de esos entornos (rangos de parametros, regimenes operativos).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fusion-world-model/gru-dw_100m_h-task-outputs
- Checkpoint del paper (tag `paper`, commit `0875544131275e18d1d837f5577fdea382c8ee37`): https://huggingface.co/fusion-world-model/gru-dw_100m_h-task-outputs/tree/paper
- FAIR-MAST (UKAEA): Jackson et al. 2025, IEEE Trans. Plasma Sci. 53, 2440, doi:10.1109/TPS.2025.3583419
- FAIR-MAST software: Jackson et al. 2024, SoftwareX 27, 101869, doi:10.1016/j.softx.2024.101869
- HDB5 (International Global H-Mode Confinement Database): Verdoolaege et al. 2021, Nucl. Fusion 61, 076006, doi:10.1088/1741-4326/abdb91
- PR08 (ITPA multi-tokamak profile database): Roach et al. 2008, Nucl. Fusion 48, 125001, doi:10.1088/0029-5515/48/12/125001
- Open Density Limit Database (Alcator C-Mod): https://github.com/MIT-PSFC/open_density_limit_database
- TCV L-H transition database: Labit y Pau (2025), Zenodo doi:10.5281/zenodo.14996664; Labit et al., Plasma Phys. Control. Fusion (2025), doi:10.1088/1361-6587/adc8ce
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
