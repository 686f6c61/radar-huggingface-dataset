# fusion-world-model/gru_100m_f-sim

## Resumen

gru_100m_f-sim es un modelo neuronal recurrente (GRU) entrenado como emulador de simulador para plasmas de tokamak, es decir, un "world model" que aprende la dinamica temporal de descargas de plasma en maquinas de fusion. Lo desarrolla el colectivo fusion-world-model y se publica bajo licencia CC BY-SA 4.0, la misma que los datos FAIR-MAST de UKAEA sobre los que se apoya el entrenamiento. No es un modelo de lenguaje: no procesa ni genera texto, sino series temporales de variables fisicas del plasma.

El modelo parte de un presupuesto de 100 millones de parametros y una arquitectura GRU de dos capas con dropout 0.1 y un calentamiento de 4000 pasos. Su receta se denomina "(f) simulator emulator": el modelo imita el comportamiento de un simulador fisico de referencia, lo que permite sustituir costosas integraciones numericas por inferencia neuronal rapida en tareas de control, exploracion de escenarios y analisis de datos experimentales.

La relevancia actual es acotada pero clara: los emuladores neuronales de tokamaks se usan para acelerar estudios de diseno de reactores (ITER, SPARC, STEP, MAST Upgrade) y para desarrollar controladores en tiempo real. El repositorio incluye el checkpoint elegido (`final.pt`), dos replicas con semillas distintas, la configuracion de entrenamiento y el registro de seleccion, lo que facilita la reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GRU (2 capas, dropout 0.1, warmup de 4000 pasos) |
| Parametros totales | 100M (presupuesto declarado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de series temporales, no de texto) |
| Tipos de cuantizacion | no disponible (checkpoints PyTorch sin cuantizacion publicada) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | PyTorch (`.pt`) |

## Arquitectura y entrenamiento

La arquitectura es una red recurrente de tipo GRU de dos capas con dropout 0.1 y un calentamiento de 4000 pasos durante el entrenamiento. Segun la model card, el checkpoint `final.pt` corresponde a la configuracion de indice 24 de las 35 configuraciones exploradas en una busqueda de hiperparametros, seleccionada por la regla de seleccion del propio estudio (los puntajes estan en `selection.json`). Los ficheros `seed_1.pt` y `seed_2.pt` son la misma configuracion reentrenada con otras semillas, lo que permite estimar la varianza del entrenamiento.

Los datos de entrenamiento se apoyan en una larga lista de fuentes de fisica de plasmas: FAIR-MAST (UKAEA, CC BY-SA 4.0), la base de datos de confinamiento H-mode HDB5, la base de perfiles multi-tokamak PR08 del ITPA, la Open Density Limit Database de Alcator C-Mod, la base de transiciones L-H de TCV, el escenario SPP-001 de OpenSTEP, los datos de referencia de SPARC de Commonwealth Fusion Systems, las tablas de flujo de QuaLiKiz QLKNN10D y QLKNN11D, y descripciones de maquina de ITER, MAST Upgrade, SPARC y STEP. No se indica en la informacion disponible el numero exacto de tokens ni la composicion cuantitativa del dataset, ni si hubo etapas de RLHF o DPO (no aplicables a este tipo de modelo).

## Capacidades

- Emulacion de la dinamica temporal de plasmas de tokamak a partir de series de variables fisicas.
- Sustitucion de simuladores fisicos costosos por inferencia neuronal en bucles de exploracion y optimizacion.
- Modelado de escenarios de confinamiento H-mode y transiciones L-H.
- Prediccion de perfiles y flujos de transporte en regimes cubiertos por las bases de datos de entrenamiento.
- Generacion de trayectorias sinteticas para aumento de datos y analisis de sensibilidad.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso en el sentido de los LLM.
- No tiene capacidades multilingues, de vision ni de audio.
- No dispone de modo "thinking" ni etiquetas think.

## Casos de uso

- Diseno de escenarios de reactores: el modelo permite explorar rapidamente combinaciones de parametros de plasma (densidad, corriente, campo magnetico) sin ejecutar el simulador completo en cada iteracion, acelerando estudios de punto de operacion para ITER, SPARC o STEP.
- Control en tiempo real: al ser una GRU de 100M de parametros, la inferencia es ligera y puede integrarse en bucles de control que requieran predicciones de estado del plasma con latencia de milisegundos.
- Aumento de datos experimentales: las trayectorias sinteticas generadas pueden complementar bases de datos escasas como las de TCV o Alcator C-Mod para entrenar otros modelos o para analisis estadisticos.
- Analisis de sensibilidad e incertidumbre: las replicas con semillas distintas (`seed_1.pt`, `seed_2.pt`) permiten estimar la variabilidad del emulador ante cambios en las condiciones iniciales, util para cuantificar incertidumbre en predicciones.
- Validacion cruzada de codigos de simulacion: comparar las predicciones del emulador con el simulador de referencia ayuda a detectar discrepancias en regimenes poco representados en los datos.
- Investigacion en world models: el modelo sirve como caso de estudio de emulacion de sistemas fisicos complejos con arquitecturas recurrentes, comparable a otros emuladores neuronales de tokamaks.
- Formacion y divulgacion: al ser un checkpoint pequeno (1.2 GB de repositorio) y con licencia abierta, es adecuado para cursos y tutoriales sobre emulacion de plasmas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de error, R², latencia ni comparaciones cuantitativas con el simulador de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; con 100M de parametros en precision completa (FP32) el modelo ocupa aproximadamente 0.4 GB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 3060 o superior es mas que suficiente. Para lotes grandes o entrenamiento, una A100 o H100 acelera el proceso.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas (GTX 1060 en adelante).
- Opciones de despliegue: al ser un checkpoint PyTorch puro, se puede servir con TorchServe, FastAPI o un script de inferencia directo. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gru_100m_f-sim | 100M | no aplica (series temporales) | no disponible | CC BY-SA 4.0 | Hugging Face |
| Emuladores QLKNN (QuaLiKiz) | no disponible | no aplica | no disponible | CC BY 4.0 | Zenodo |
| Simulador de referencia (receta f) | no aplica | no aplica | no disponible | depende del codigo | no disponible |

No se dispone de datos cuantitativos para una comparacion rigurosa con alternativas. Los emuladores QLKNN son el referente mas cercano en la literatura de emulacion de transporte en tokamaks, pero no se han publicado metricas comparativas en la informacion disponible.

## Limitaciones y advertencias

- El modelo es un emulador: su fidelidad esta acotada al simulador y a los datos de entrenamiento; fuera del dominio cubierto (regimenes, maquinas o parametros no representados) las predicciones pueden ser poco fiables.
- Riesgo de extrapolacion incorrecta: al no incluir mecanismos de incertidumbre explicita, no es posible detectar automaticamente cuando la prediccion cae fuera de distribucion.
- Sesgos de datos: las bases de datos de entrenamiento estan sesgadas hacia las maquinas y regimenes mejor documentados (H-mode, MAST, SPARC, TCV), lo que puede infrarrepresentar otros escenarios.
- Licencia CC BY-SA 4.0: permite uso comercial, pero obliga a atribuir y a compartir las obras derivadas bajo la misma licencia. Hay que revisar las condiciones de cada fuente de datos citada, ya que algunas (PR08) no tienen licencia formal y otras (SPARCPublic) exigen reconocimiento especifico.
- No es un modelo de lenguaje: no debe evaluarse con benchmarks de texto ni usarse para tareas de NLP.
- La model card advierte de que el nombre del repositorio cambio el 17 de noviembre de 2026 y que el checkpoint del paper es la revision etiquetada `paper` (commit `81975745c375e2eb21409473595dc55ce2d7ae36`); usar `main` directamente puede no corresponder al checkpoint publicado en el articulo.
- El repositorio tiene solo 29 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/fusion-world-model/gru_100m_f-sim
- Revision del paper: commit `81975745c375e2eb21409473595dc55ce2d7ae36` (tag `paper`)
- FAIR-MAST (UKAEA): Jackson et al. 2025, IEEE Trans. Plasma Sci. 53, 2440, doi:10.1109/TPS.2025.3583419; Jackson et al. 2024, SoftwareX 27, 101869, doi:10.1016/j.softx.2024.101869
- HDB5: Verdoolaege et al. 2021, Nucl. Fusion 61, 076006, doi:10.1088/1741-4326/abdb91
- PR08: Roach et al. 2008, Nucl. Fusion 48, 125001, doi:10.1088/0029-5515/48/12/125001
- Open Density Limit Database: https://github.com/MIT-PSFC/open_density_limit_database
- TCV L-H: Labit y Pau 2025, Zenodo doi:10.5281/zenodo.14996664; Labit et al. 2025, doi:10.1088/1361-6587/adc8ce
- OpenSTEP: doi:10.14468/07jt-s540; Hudoba et al. 2024, Nucl. Fusion 64, 086055; Tholerus et al. 2024, Nucl. Fusion 64, 106030
- SPARCPublic: Creely et al. 2020, J. Plasma Phys. 86, 865860502
- QLKNN10D: Zenodo doi:10.5281/zenodo.3497066; QLKNN11D: Zenodo doi:10.5281/zenodo.8017522; van de Plassche et al. 2020, Phys. Plasmas 27, 022310, doi:10.1063/1.5134126
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
