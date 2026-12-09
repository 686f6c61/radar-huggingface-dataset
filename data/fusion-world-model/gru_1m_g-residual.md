# fusion-world-model/gru_1m_g-residual

## Resumen

`gru_1m_g-residual` es un modelo neuronal de tipo world model (modelo del mundo) entrenado para emular la dinamica de plasmas de tokamak. Lo publica el autor `fusion-world-model` en Hugging Face y forma parte de un conjunto de recetas de emulacion de transporte en reactores de fusion. El modelo no es un modelo de lenguaje: es una red recurrente GRU que predice la evolucion temporal de variables del plasma, apoyandose en un emulador congelado (`emulator.pt`) que actua como referencia fisica.

La arquitectura es una GRU de dos capas con dropout 0.1 y un presupuesto de 1M de parametros, entrenada con un calentamiento (warmup) de 4.000 pasos. La receta (g) combina el emulador con una correccion residual aprendida, de ahi el sufijo `g-residual` del nombre. El checkpoint principal `final.pt` corresponde a la configuracion de indice 10 entre las 25 que exploro la busqueda de hiperparametros del autor, seleccionada por la regla de seleccion documentada en `selection.json`.

Es relevante para investigadores en fusion por confinamiento magnetico porque sustituye, en tareas de prediccion de perfiles y limites de confinamiento, a simulaciones de transporte mucho mas costosas. Su interes practico esta en la velocidad de inferencia y en la posibilidad de integrarlo en bucles de control o de diseno de escenarios. El modelo esta publicado bajo licencia CC BY-SA 4.0 y sus pesos son ficheros PyTorch (`.pt`), no safetensors ni GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GRU (2 capas, dropout 0.1, warmup de 4.000 pasos) con correccion residual sobre emulador congelado |
| Parametros totales | 1M (presupuesto declarado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de series temporales, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (no es un modelo de lenguaje) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | PyTorch (`.pt`) |

## Arquitectura y entrenamiento

El modelo es una red recurrente GRU de dos capas con dropout 0.1 y un calentamiento de 4.000 pasos, con un presupuesto de 1M de parametros. La receta (g) del autor combina un emulador congelado (`emulator.pt`, que el modelo carga en inferencia) con una correccion residual aprendida por la GRU. Es decir, la red no predice el estado del plasma desde cero, sino que aprende a corregir la salida del emulador fisico. Este esquema de residual learning sobre un emulador es la innovacion tecnica principal del checkpoint.

El autor documento una busqueda de 25 configuraciones; `final.pt` es la configuracion de indice 10, la mejor segun la regla de seleccion recogida en `selection.json`. Los checkpoints `seed_1.pt` y `seed_2.pt` son la misma configuracion reentrenada con otras semillas, lo que permite estimar la varianza del entrenamiento. El modelo se entreno sobre datos de fusion publicos: FAIR-MAST (UKAEA), HDB5/DB5.2.3, PR08, la Open Density Limit Database de Alcator C-Mod, la base de transiciones L-H de TCV, OpenSTEP (SPP-001), SPARCPublic (CFS), las tablas de flujos QuaLiKiz QLKNN10D y QLKNN11D, y descripciones de maquina de ITER, MAST Upgrade, SPARC y STEP. No se detalla el numero de tokens ni la composicion exacta del dataset en la informacion disponible.

## Capacidades

- Prediccion de la evolucion temporal de variables de plasma de tokamak (perfiles, limites de confinamiento) condicionada por parametros de descarga.
- Emulacion con correccion residual: parte de la salida del emulador congelado y aprende la desviacion respecto a la referencia.
- Reproducibilidad de semillas: los checkpoints `seed_1.pt` y `seed_2.pt` permiten evaluar la dispersion entre entrenamientos.
- Integracion en pipelines de PyTorch: los pesos son ficheros `.pt` cargables con la libreria estandar.
- No soporta tool calling, function calling, agentes, vision, audio ni capacidades multilingues: no es un modelo de lenguaje.
- No dispone de modo de razonamiento explicito ni de etiquetas think.

## Casos de uso

- Emulacion rapida de transporte en tokamak: sustituir simulaciones de transporte costosas por la GRU corregida en estudios de sensibilidad de escenarios, aprovechando el bajo coste de inferencia de un modelo de 1M de parametros.
- Diseno de escenarios en reactores tipo ITER, SPARC o STEP: evaluar rapidamente configuraciones de plasma candidatas antes de lanzar simulaciones de alta fidelidad.
- Control en bucle: usar el modelo como predictor a corto plazo dentro de un controlador que ajuste parametros de descarga, gracias a su latencia baja.
- Estudio de limites de densidad y transiciones L-H: emplear el modelo para explorar el espacio de parametros alrededor de las bases de datos de Alcator C-Mod y TCV.
- Validacion cruzada de emuladores: comparar la salida del emulador congelado con la correccion aprendida para detectar regimenes donde el emulador falla.
- Reproducibilidad de experimentos: reentrenar con `seed_1.pt` y `seed_2.pt` para cuantificar la incertidumbre del modelo en publicaciones.
- Prototipado en investigacion: punto de partida para quien quiera extender la receta (g) a otras maquinas o regimenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, inferior a 1 GB, dado el presupuesto de 1M de parametros y el emulador congelado que carga.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 o superior) es suficiente; tambien funciona en CPU.
- Cabe en cualquier GPU consumer y en la mayoria de entornos CPU.
- Opciones de despliegue: PyTorch nativo (carga directa de `.pt`); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera latencia de milisegundos en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gru_1m_g-residual | 1M | no aplica | Emulacion de plasmas de tokamak | CC BY-SA 4.0 | Hugging Face |
| Emuladores QLKNN (QLKNN10D/11D) | no disponible | no aplica | Flujos de transporte QuaLiKiz | CC BY 4.0 | Zenodo |
| Emulador congelado (`emulator.pt`) | no disponible | no aplica | Referencia fisica del propio modelo | CC BY-SA 4.0 | Incluido en el repo |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en plasmas de tokamak y en las maquinas cubiertas por sus datos de entrenamiento (FAIR-MAST, Alcator C-Mod, TCV, SPARC, STEP, ITER, MAST Upgrade); extrapolar a otras maquinas o regimenes no validados es arriesgado.
- No es un modelo de lenguaje: no genera texto, no responde a prompts y no soporta tool calling ni agentes.
- Riesgo de alucinacion en el sentido de predicciones fisicamente inconsistentes fuera de la distribucion de entrenamiento; la correccion residual puede amplificar errores del emulador si este falla.
- La licencia CC BY-SA 4.0 exige atribucion y compartir igual: el uso comercial es posible pero obliga a liberar obras derivadas bajo la misma licencia, lo que puede ser incompatible con productos propietarios.
- El nombre del repositorio cambio el 17 de noviembre de 2026: hasta esa fecha designaba un GRU de diseno inicial ya eliminado. Verificar el commit o tag `paper` (`28ca8347813f42abe805cbaa07acee1e54719669`) para reproducir resultados del articulo.
- Los datos de entrenamiento incluyen fuentes con condiciones de atribucion especificas (SPARCPublic exige mencion a Commonwealth Fusion Systems; PR08 no tiene licencia formal pero exige citacion); conviene revisar cada una antes de publicar.
- No hay informacion sobre sesgos, idiomas ni contexto porque no aplican a este tipo de modelo.

## Enlaces

- Hugging Face: https://huggingface.co/fusion-world-model/gru_1m_g-residual
- Checkpoint del paper (tag `paper`, commit `28ca8347813f42abe805cbaa07acee1e54719669`): https://huggingface.co/fusion-world-model/gru_1m_g-residual/tree/paper
- FAIR-MAST (UKAEA): Jackson et al. 2025, IEEE Trans. Plasma Sci. 53, 2440, doi:10.1109/TPS.2025.3583419
- FAIR-MAST software: Jackson et al. 2024, SoftwareX 27, 101869, doi:10.1016/j.softx.2024.101869
- HDB5 (DB5.2.3): Verdoolaege et al. 2021, Nucl. Fusion 61, 076006, doi:10.1088/1741-4326/abdb91
- PR08: Roach et al. 2008, Nucl. Fusion 48, 125001, doi:10.1088/0029-5515/48/12/125001
- Open Density Limit Database (Alcator C-Mod): https://github.com/MIT-PSFC/open_density_limit_database
- TCV L-H transition database: Labit y Pau (2025), Zenodo doi:10.5281/zenodo.14996664; Labit et al., Plasma Phys. Control. Fusion (2025), doi:10.1088/1361-6587/adc8ce
- OpenSTEP (SPP-001): doi:10.14468/07jt-s540; Hudoba et al., Nucl. Fusion 64, 086055 (2024); Tholerus et al., Nucl. Fusion 64, 106030 (2024)
- SPARCPublic (CFS): Creely et al., J. Plasma Phys. 86, 865860502 (2020)
- QLKNN10D: Zenodo doi:10.5281/zenodo.3497066
- QLKNN11D: Zenodo doi:10.5281/zenodo.8017522; van de Plassche et al., Phys. Plasmas 27, 022310 (2020), doi:10.1063/1.5134126
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
