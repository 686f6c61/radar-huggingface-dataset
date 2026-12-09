# fusion-world-model/gru-dw_100m_d-sim-to-shots

## Resumen

`gru-dw_100m_d-sim-to-shots` es un modelo del mundo (world model) para plasmas de tokamak desarrollado por el colectivo fusion-world-model. Se trata de una red recurrente GRU de 100 millones de parametros disenada para predecir la evolucion temporal de variables de plasma en reactores de fusion, un problema de series temporales cientificas de alta dimensionalidad. El modelo se entrena en dos fases: primero sobre datos generados por un simulador (recipe d) y despues sobre descargas experimentales reales, una estrategia de preentrenamiento y ajuste que busca transferir el conocimiento fisico del simulador a la prediccion de disparos reales.

El checkpoint publicado corresponde a la configuracion de indice 10 de las 25 exploradas en una busqueda de hiperparametros; la configuracion ganadora emplea 2 capas, dropout de 0.1 y un calentamiento de 4000 pasos. El repositorio incluye el checkpoint final, dos replicas con semillas distintas (`seed_1.pt`, `seed_2.pt`), la configuracion de entrenamiento y los registros de seleccion y manifiesto. La relevancia actual radica en que los modelos del mundo aplicados a tokamaks pueden acelerar el diseno de escenarios y el control de plasma, un campo donde los datos experimentales son escasos y costosos de obtener.

El modelo se distribuye bajo licencia CC BY-SA 4.0, la misma que el dataset FAIR-MAST sobre el que se entrena, y esta implementado en PyTorch. No es un modelo de lenguaje: no procesa texto ni dispone de tokenizador, sino que opera sobre tensores de series temporales de diagnostico de plasma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GRU (2 capas, dropout 0.1, warmup de 4000 pasos) |
| Parametros totales | 100M (presupuesto declarado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | PyTorch (`.pt`) |

## Arquitectura y entrenamiento

La arquitectura es una red neuronal recurrente de tipo GRU con dos capas y dropout de 0.1, con un presupuesto de 100 millones de parametros. El entrenamiento sigue la receta (d): preentrenamiento sobre datos de simulador y ajuste posterior sobre disparos experimentales reales de tokamak. La configuracion incluye un calentamiento de 4000 pasos, lo que sugiere un regimen de learning rate con warmup lineal previo a la fase de decaimiento. El checkpoint publicado es el que la regla de seleccion de la busqueda de hiperparametros clasifica en primera posicion entre 25 configuraciones entrenadas; los ficheros `seed_1.pt` y `seed_2.pt` replican la misma configuracion con semillas de entrenamiento distintas para evaluar la varianza.

Los datos de entrenamiento proceden de un conjunto de fuentes cientificas de acceso publico, entre ellas FAIR-MAST (UKAEA), la base de datos de confinamiento HDB5 (DB5.2.3), PR08 del ITPA, la Open Density Limit Database de Alcator C-Mod, la base de datos de transicion L-H de TCV, OpenSTEP (escenario SPP-001), SPARCPublic de Commonwealth Fusion Systems, las tablas de flujos QuaLiKiz QLKNN10D y QLKNN11D, y descripciones de maquinas de ITER, MAST Upgrade, SPARC y STEP. No se especifica en la informacion disponible el numero total de tokens ni la composicion exacta del dataset. No se menciona el uso de RLHF ni DPO, algo esperable en un modelo de series temporales cientificas.

## Capacidades

- Prediccion de series temporales de variables de plasma en tokamaks (evolucion temporal de perfiles y parametros de descarga).
- Modelado del mundo fisico: simulacion aprendida de la dinamica del plasma para escenarios de reactor.
- Transferencia simulador a experimento: el preentrenamiento en simulador permite ajustar con menos datos experimentales.
- Generacion de trayectorias de escenarios de plasma para diseno y planificacion.
- Evaluacion de estabilidad y confinamiento a partir de estados iniciales y condiciones de contorno.
- Reproducibilidad mediante multiples semillas de entrenamiento (`final.pt`, `seed_1.pt`, `seed_2.pt`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues; no es un modelo de lenguaje.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Diseno de escenarios de tokamak: el modelo predice la evolucion temporal del plasma bajo una configuracion de actuadores dada, permitiendo explorar escenarios antes de ejecutarlos en la maquina y reducir el numero de disparos necesarios.
- Preentrenamiento y ajuste con datos limitados: al partir de un preentrenamiento en simulador, puede ajustarse con pocos disparos experimentales, util en instalaciones con tiempo de haz limitado como MAST Upgrade o TCV.
- Control predictivo de plasma: la prediccion a corto plazo de variables de plasma puede integrarse en lazos de control para anticipar perdidas de confinamiento o disrupciones.
- Validacion de codigos de simulacion: comparar las trayectorias predichas por el modelo del mundo con las de simuladores fisicos (por ejemplo, los asociados a las tablas QuaLiKiz) para detectar discrepancias.
- Estudios de extrapolacion a reactores: usar las descripciones de ITER, SPARC y STEP incluidas en el entrenamiento para evaluar el comportamiento esperado en maquinas de nueva generacion.
- Investigacion en modelos del mundo cientificos: servir como referencia reproducible (multiples semillas, seleccion documentada, manifiesto con SHA-256) para estudiar tecnicas de preentrenamiento simulador-a-real en dominios cientificos.
- Analisis de sensibilidad y robustez: entrenar y comparar las replicas con semillas distintas para cuantificar la incertidumbre del modelo en la prediccion de descargas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: un modelo de 100M de parametros en precision completa (fp32) ocupa aproximadamente 400 MB de pesos; en fp16, unos 200 MB. El repo completo pesa 1.2 GB por incluir varios checkpoints.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de memoria libre es suficiente para inferencia; una RTX 3060, RTX 4090, A100 o H100 funcionan sin problema. Para entrenamiento o ajuste conviene una GPU con 16 GB o mas.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4070, RTX 4090, entre otras.
- Opciones de despliegue: al ser un checkpoint PyTorch puro (`.pt`) sin integracion en frameworks de servido, el despliegue se realiza cargando el estado con `torch.load` en un script propio. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (modelos del mundo para plasmas de tokamak) ni datos de rendimiento que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Dominio muy restringido: solo modela plasmas de tokamak; no es util para otras tareas de series temporales ni para texto.
- Datos de entrenamiento limitados: las bases de datos de fusion son escasas y heterogeneas, lo que puede limitar la generalizacion a maquinas o regimenes poco representados.
- Riesgo de extrapolacion incorrecta fuera del rango de condiciones cubiertas por los datos (por ejemplo, escenarios de reactores futuros como ITER o STEP, que solo aparecen como descripciones de maquina).
- Sin benchmarks publicados en la informacion disponible: no se puede evaluar su precision frente a alternativas.
- Licencia CC BY-SA 4.0: permite uso comercial, pero obliga a atribuir y a compartir las obras derivadas bajo la misma licencia, lo que puede ser restrictivo para productos propietarios.
- Atribuciones obligatorias: el uso de los pesos exige citar y reconocer las fuentes de datos listadas en la model card (FAIR-MAST, HDB5, PR08, Alcator C-Mod, TCV, OpenSTEP, SPARC, QLKNN, entre otras), algunas con condiciones especificas de reconocimiento.
- Sin tokenizador ni pipeline estandar: requiere integracion manual en el codigo de inferencia.
- El nombre del repositorio reutiliza un identificador anterior (GRU de diseno inicial retirado); conviene fijar la revision `paper` (commit `8d6126457301efe44c0081a355972f83105f0415`) para reproducir resultados del articulo.
- No se documentan sesgos en el sentido de modelos de lenguaje, pero si posibles sesgos de cobertura derivados de la sobrerrepresentacion de ciertas maquinas en las bases de datos.

## Enlaces

- Hugging Face: https://huggingface.co/fusion-world-model/gru-dw_100m_d-sim-to-shots
- Revision `paper`: commit `8d6126457301efe44c0081a355972f83105f0415` en el mismo repositorio
- FAIR-MAST (UKAEA): Jackson et al. 2025, IEEE Trans. Plasma Sci. 53, 2440 (doi:10.1109/TPS.2025.3583419); Jackson et al. 2024, SoftwareX 27, 101869 (doi:10.1016/j.softx.2024.101869)
- HDB5 (DB5.2.3): Verdoolaege et al. 2021, Nucl. Fusion 61, 076006 (doi:10.1088/1741-4326/abdb91)
- PR08 (ITPA): Roach et al. 2008, Nucl. Fusion 48, 125001 (doi:10.1088/0029-5515/48/12/125001)
- Open Density Limit Database (Alcator C-Mod): https://github.com/MIT-PSFC/open_density_limit_database
- TCV L-H transition database: Labit and Pau (2025), Zenodo doi:10.5281/zenodo.14996664; Labit et al., Plasma Phys. Control. Fusion (2025), doi:10.1088/1361-6587/adc8ce
- OpenSTEP (SPP-001): doi:10.14468/07jt-s540; Hudoba et al., Nucl. Fusion 64, 086055 (2024); Tholerus et al., Nucl. Fusion 64, 106030 (2024)
- SPARCPublic (Commonwealth Fusion Systems): Creely et al., J. Plasma Phys. 86, 865860502 (2020)
- QLKNN10D: Zenodo doi:10.5281/zenodo.3497066; QLKNN11D: Zenodo doi:10.5281/zenodo.8017522; van de Plassche et al., Phys. Plasmas 27, 022310 (2020), doi:10.1063/1.5134126
- Descripciones de maquinas: ITER Physics Basis, Nucl. Fusion 39 (1999) 2137 y Nucl. Fusion 47 (2007) S1; MAST Upgrade, Nucl. Fusion 64 (2024), doi:10.1088/1741-4326/ad6011 y doi:10.1088/1741-4326/ad56a2; SPARC, Creely et al., J. Plasma Phys. 86 (2020) 865860502 y Phys. Plasmas 30 (2023) 090601; STEP, Meyer and the STEP Team, Phil. Trans. R. Soc. A 382 (2024) 20230406
