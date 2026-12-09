# fusion-world-model/gru_10m_f-sim

## Resumen

`gru_10m_f-sim` es un modelo neuronal recurrente de tipo GRU desarrollado por el colectivo fusion-world-model para modelar la evolucion temporal de plasmas de tokamak. Se trata de un emulador de simulador (recipe f) que aprende a reproducir la dinamica de un codigo de simulacion fisica a partir de datos experimentales y de bases de datos de confinamiento, con un presupuesto de parametros de 10 millones. No es un modelo de lenguaje: es un world model de series temporales orientado a la investigacion en fusion nuclear.

El modelo forma parte de un estudio mas amplio sobre world models de plasmas de tokamak. El checkpoint publicado como `final.pt` corresponde a la configuracion de indice 22 de las 40 que entreno la busqueda de hiperparametros del autor, seleccionada por la regla de seleccion del propio estudio (documentada en `selection.json`). La revision etiquetada como `paper` contiene el checkpoint exacto que se usa en la publicacion asociada.

Su relevancia es acotada pero especifica: proporciona a la comunidad de fusion un emulador ligero (0,1 GB de repositorio, 10M de parametros) que puede ejecutarse en hardware modesto y que hereda la licencia CC BY-SA 4.0 de los datos FAIR-MAST con los que fue entrenado. No dispone de model card convencional con especificaciones de contexto, idiomas ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GRU (2 capas, dropout 0.1, warmup de 4.000 pasos) |
| Parametros totales | 10M (presupuesto declarado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoints en PyTorch nativo) |
| Idiomas soportados | no aplica (modelo de series temporales, no de lenguaje) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | PyTorch (`.pt`) |

## Arquitectura y entrenamiento

La arquitectura es una red recurrente GRU de dos capas con dropout de 0.1 y un calentamiento (warmup) de 4.000 pasos durante el entrenamiento. El diseno corresponde al ganador del piloto de diseno del estudio, segun indica la model card. El modelo se entrena como emulador de simulador (recipe f), es decir, aprende a aproximar la salida de un codigo de simulacion de plasmas de tokamak a partir de las condiciones de entrada.

Los datos de entrenamiento se apoyan en un conjunto de fuentes fisicas de acceso publico, entre ellas FAIR-MAST (UKAEA), la base de datos internacional HDB5 de confinamiento H-mode, la base de perfiles multi-tokamak PR08 del ITPA, la Open Density Limit Database de Alcator C-Mod, la base de transiciones L-H de TCV, OpenSTEP (escenario SPP-001), SPARCPublic de Commonwealth Fusion Systems, las tablas de flujos QuaLiKiz QLKNN10D y QLKNN11D, y descripciones de maquina de ITER, MAST Upgrade, SPARC y STEP. No se detalla en la informacion disponible el numero de tokens ni la composicion exacta del dataset, ni si se emplearon tecnicas de RLHF o DPO (no aplicables en un modelo de regresion de series temporales).

Como innovacion destacable, el repositorio incluye tres checkpoints de la misma configuracion entrenados con semillas distintas (`final.pt`, `seed_1.pt`, `seed_2.pt`), lo que permite evaluar la varianza del entrenamiento. Ademas, `selection.json` documenta las puntuaciones de seleccion de las 40 configuraciones exploradas y `manifest.json` registra el SHA-256 de cada archivo.

## Capacidades

- Emulacion de la dinamica temporal de plasmas de tokamak a partir de condiciones de entrada.
- Prediccion de series temporales fisicas propias del confinamiento de plasma.
- Reproduccion aproximada de la salida de un simulador (recipe f) con coste computacional muy inferior.
- Entrenamiento reproducible: checkpoints con semillas alternativas y configuracion completa en `config.json`.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Exploracion rapida de escenarios de plasma: el modelo puede sustituir al simulador en barridos de parametros donde se requiere evaluar muchas configuraciones con bajo coste, gracias a sus 10M de parametros y su reducido tamano de checkpoint.
- Prototipado de control en tokamak: sirve como emulador ligero para probar lazos de control antes de validar contra el simulador completo o contra datos experimentales.
- Investigacion en world models cientificos: el repositorio documenta la receta de seleccion de hiperparametros (40 configuraciones, regla de seleccion en `selection.json`), lo que lo hace util como referencia metodologica reproducible.
- Estudio de incertidumbre del entrenamiento: los checkpoints `seed_1.pt` y `seed_2.pt` permiten medir la variabilidad entre semillas de la misma configuracion, algo relevante para evaluar la robustez del emulador.
- Docencia y divulgacion en fisica de plasmas: un modelo de 0,1 GB puede ejecutarse en portatiles y usarse en practicas para ilustrar la relacion entre datos experimentales y simulacion.
- Integracion en pipelines de analisis de datos de fusion: al ser un modelo PyTorch de pequeno tamano, puede incorporarse como componente de inferencia en flujos que procesen bases de datos como FAIR-MAST o HDB5, respetando la atribucion CC BY-SA 4.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 10M de parametros y pesos en precision nativa, el modelo ocupa del orden de decenas de MB en memoria (el repositorio completo es de 0,1 GB).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no requiere A100 ni H100.
- Cabe holgadamente en GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: PyTorch nativo (carga directa de los `.pt`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (emuladores GRU de plasmas de tokamak) ni sus especificaciones.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no procesa ni genera texto, por lo que no debe evaluarse con criterios de LLM.
- La model card no documenta sesgos, tasas de alucinacion ni metricas de error de prediccion; no es posible cuantificar su fidelidad frente al simulador con los datos disponibles.
- El nombre del repositorio se reutilizo: hasta el 17 de noviembre de 2026 pertenecia al GRU de diseno inicial, ya retirado; conviene verificar la revision (`paper`, commit `4149bb82...`) antes de citar resultados.
- La licencia CC BY-SA 4.0 obliga a atribuir y a compartir bajo la misma licencia cualquier obra derivada, lo que puede ser restrictivo para uso comercial cerrado.
- La atribucion debe incluir todas las fuentes de datos listadas en la model card (FAIR-MAST, HDB5, PR08, Open Density Limit Database, TCV, OpenSTEP, SPARCPublic, QLKNN, descripciones de maquina), cada una con sus citas y condiciones especificas.
- El checkpoint `final.pt` es una seleccion entre 40 configuraciones; su rendimiento fuera del conjunto de validacion del estudio no esta documentado.
- No se especifican limitaciones de contexto ni de idioma porque el modelo no opera sobre texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fusion-world-model/gru_10m_f-sim
- Revision `paper` (commit `4149bb82b4788786c5a822582bbfbe1bca7fe574`): https://huggingface.co/fusion-world-model/gru_10m_f-sim/tree/4149bb82b4788786c5a822582bbfbe1bca7fe574
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- FAIR-MAST (UKAEA), Jackson et al. 2025, IEEE Trans. Plasma Sci. 53, 2440: https://doi.org/10.1109/TPS.2025.3583419
- FAIR-MAST, Jackson et al. 2024, SoftwareX 27, 101869: https://doi.org/10.1016/j.softx.2024.101869
- HDB5, Verdoolaege et al. 2021, Nucl. Fusion 61, 076006: https://doi.org/10.1088/1741-4326/abdb91
- PR08, Roach et al. 2008, Nucl. Fusion 48, 125001: https://doi.org/10.1088/0029-5515/48/12/125001
- Open Density Limit Database (MIT PSFC): https://github.com/MIT-PSFC/open_density_limit_database
- TCV L-H transition database, Labit y Pau (2025): https://doi.org/10.5281/zenodo.14996664
- TCV, Labit et al., Plasma Phys. Control. Fusion (2025): https://doi.org/10.1088/1361-6587/adc8ce
- OpenSTEP, escenario SPP-001: https://doi.org/10.14468/07jt-s540
- SPARC, Creely et al., J. Plasma Phys. 86, 865860502 (2020): https://doi.org/10.1017/S0022377820001257
- QLKNN10D v1.0: https://doi.org/10.5281/zenodo.3497066
- QLKNN11D v1.0.0: https://doi.org/10.5281/zenodo.8017522
- QuaLiKiz, van de Plassche et al., Phys. Plasmas 27, 022310 (2020): https://doi.org/10.1063/1.5134126
