# mark000071/World_model_ship_traj_pred_Framework

## Resumen

MARIS-Sim v2 es un framework de simulacion maritima en bucle cerrado (estilo WOSAC) construido sobre datos AIS de cuatro jurisdicciones: DMA, NOAA y Noruega como aguas abiertas, y Piraeus como puerto zero-shot. El repositorio `mark000071/World_model_ship_traj_pred_Framework` en Hugging Face contiene los pesos y ficheros de resultados del benchmark: modelos world model de prediccion de trayectorias de buques, forecasters de trayectoria y el nuevo metodo MARLIN con SeaPO.

El modelo principal es SMART-ship, un world model autoregresivo de tipo next-token con 6,5M de parametros (tambien hay controles de capacidad de 1,3M y 27,5M en v1), entrenado con behaviour cloning sobre aproximadamente 299k escenas del long track. El benchmark se divide en dos pistas: long track (contexto de 11 min, rollout cerrado de 60 min, pasos de 60 s) y short track (10 min a 10 min, pasos de 20 s).

Su relevancia radica en que propone una metrica de realismo en bucle cerrado para simulacion multi-buque y publica una comparativa sistematica frente a 14 forecasters (GRU, Social-Env-SDF, EqMotion, EnvShip-DR, HELM, HELM-MoG y otros), ademas del metodo MARLIN (SMART-ship + atlas de carriles maritimos + decodificacion coast-feasible + SeaPO) que mejora a los baselines en realismo en las cuatro jurisdicciones. El repo ocupa 5,8 GB y se publica bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World model next-token over k-disk motion tokens (SMART-ship); MARLIN añade atlas de carriles maritimos y 33 sondas en marco de rumbo con proyeccion de inicializacion cero |
| Parametros totales | 6,5M (modelo principal SMART-ship v2; controles de 1,3M y v1 hasta 27,5M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Long track: 11 min de contexto a 60 s; short track: 10 min de contexto a 20 s |
| Tipos de cuantizacion | No disponible (se distribuyen checkpoints en `model.pt`, sin cuantizaciones publicadas) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje natural; opera sobre tokens de movimiento k-disk) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch `.pt` (`model.pt` por checkpoint); vocabularies en `.pt`; ficheros auxiliares `.npy` (EqMotion `mode_prior.npy`) y `.npz` (EnvShip-DR-MM `anchors.npz`) |

## Arquitectura y entrenamiento

SMART-ship es un world model autoregresivo que predice el siguiente token de movimiento sobre un vocabulario de tokens k-disk: para el long track (pasos de 60 s) y v1 usa `vocab_s1.pt`, y para el short track (pasos de 20 s) usa `vocab_v2s.pt`. Las escenas combinan buques evaluados con buques de contexto reproducidos del log, de ahi el enfoque multi-agente. El modelo principal de 6,5M se entrena con behaviour cloning sobre DMA, NOAA y Noruega (aproximadamente 299k escenas del long track), con estudios de semilla (seeds 1 y 2, desviacion estandar en test <= 0,002 en aguas abiertas y 0,006 en Piraeus). Existen controles de capacidad (1,3M) y un modelo marginal donde cada buque solo atiende a si mismo.

Sobre la base SMART-ship se publica el metodo MARLIN: un atlas de carriles maritimos extraido de AIS del periodo de entrenamiento (celdas de 0,5 km, histograma de rumbo, densidad, proporcion de estacionarios, velocidad), leido mediante 33 sondas en marco de rumbo con proyeccion de inicializacion cero, decodificacion con factibilidad de costa y fine-tuning en bucle cerrado SeaPO con recompensa de realismo leave-one-out por buque y anclajes KL + BC. Tambien se publica TideFlow, un backbone de flow-matching con y sin atlas. El benchmark incluye CAT-K (supervision en bucle cerrado con K = 32) y 14 forecasters convertidos a world models en bucle cerrado (FC-WM) con cabeza de token y behaviour cloning por paso.

## Capacidades

- Prediccion de trayectorias de buques en bucle cerrado multi-agente (rollout de 60 min en long track y 10 min en short track).
- Simulacion realista de buques de contexto reproducidos del log AIS.
- Evaluacion zero-shot en un puerto no visto (Piraeus) frente a aguas abiertas (DMA, NOAA, Noruega).
- Generacion de trayectorias coast-feasible mediante decodificacion restringida en MARLIN.
- Modelado de comportamiento maritimo con atributos del atlas: rumbo, densidad de trafico, proporcion de buques estacionarios y velocidad.
- Metrica de realismo en bucle cerrado (meta-metrica) y analisis C2ST (classifier two-sample test) para distinguir trayectorias reales de simuladas.
- Fine-tuning en bucle cerrado mediante CAT-K y SeaPO (recompensa de realismo leave-one-out).
- Evaluacion reproducible con checksums SHA-256 y resultados por escena (sin posiciones ni identificadores de buque).

## Casos de uso

- Simulacion de trafico maritimo en bucle cerrado para evaluar algoritmos de planificacion de rutas: el modelo genera trayectorias realistas de buques de contexto hasta 60 min, lo que permite probar planificadores frente a trafico sintetico coherente con AIS real.
- Generacion de escenarios sinteticos para entrenamiento de modelos de prediccion de trayectorias: los rollouts de MARLIN y SMART-ship sirven como datos aumentados sobre DMA, NOAA y Noruega, con evaluacion zero-shot en Piraeus.
- Evaluacion de sistemas de evitacion de colisiones en puertos: el short track (pasos de 20 s, ventana de 10 min) reproduce maniobras de corto alcance en un puerto no visto como Piraeus, util para validar sistemas de alerta temprana.
- Analisis de densidad y rutas en corredores maritimos: el atlas de carriles (celdas de 0,5 km con histogramas de rumbo y velocidad) permite consultar patrones de trafico y alimentar estudios de capacidad portuaria o gestion de espacios maritimos.
- Benchmarking reproducible de world models maritimos: el repositorio incluye 14 forecasters retrenados en v2, controles de ablacion (cabeza gaussiana, BC solo en t0, backbone congelado) y estudios de semilla, lo que permite comparar metodos con la misma configuracion y checksums verificables.
- Validacion de metodologias de simulacion en bucle cerrado: la metrica de realismo y el analisis C2ST permiten cuantificar el gap entre replay del log (ground truth) y el maximo del estimador, util para justificar decisiones de diseno en simuladores de trafico.
- Investigacion en metodos de flow-matching aplicados a series de trayectorias: los checkpoints TideFlow (con y sin atlas) permiten comparar backbones generativos frente al enfoque autoregresivo de tokens.

## Benchmarks y rendimiento

Los resultados publicados en la model card se refieren a la meta-metrica de realismo en test del long track (DMA / NOAA / Noruega / Piraeus zero-shot):

| Metodo | DMA | NOAA | Noruega | Piraeus (zero-shot) |
|---|---|---|---|---|
| MARLIN (long track) | 0,7363 | 0,7725 | 0,7908 | 0,6775 |
| SMART-ship + CAT-K + coast (mejor baseline) | 0,7268 | 0,7659 | 0,7844 | 0,6741 |
| MARLIN (short track) | 0,8152 | 0,8570 | 0,8506 | 0,7361 |
| Mejor baseline short track | 0,8118 | 0,8522 | 0,8473 | 0,7356 |

La diferencia en Piraeus en el short track no es estadisticamente significativa segun la model card. El repositorio incluye todas las JSON de resultados por escena (Track S/C/D, barridos de ruido y temperatura, C2ST, semillas y analisis de revision) junto con `results/v2_gt_bound.json`, que compara el replay del log con el maximo del estimador en todas las escenas de test.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 6,5M de parametros el modelo principal es muy pequeno; la VRAM dominante proviene del tamano del lote y del numero de buques simulados por escena, no del modelo. Los pesos en precision completa de 6,5M de parametros ocupan decenas de MB (no disponible el desglose exacto de la model card).
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano de parametros, cualquier GPU consumer moderna (por ejemplo RTX 3060 o superior) deberia poder ejecutar el modelo; el cuello de botella real es el bucle de simulacion con muchos buques y pasos (60 min a 60 s en long track).
- Cabe en consumer GPU: si, por el tamano del modelo (6,5M parametros), aunque la model card no declare requisitos explicitos.
- Opciones de despliegue: el codigo se ejecuta con `./run.sh` y modulos Python (`methods.marlin`, `methods.probe`, `methods.tideflow`), con scripts de reproduccion en `Kun-Methods-world-models/REPRODUCE.md`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no disponible).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MARIS-Sim v2 (SMART-ship / MARLIN) | 6,5M (controles 1,3M y v1 hasta 27,5M) | 11 min a 60 s (long) / 10 min a 20 s (short) | Apache 2.0 | Pesos en Hugging Face, codigo en GitHub |
| Forecasters v2 (GRU, Social-Env-SDF, EqMotion, EnvShip-DR, HELM, HELM-MoG, 14 en total) | No disponible | Mismas pistas v2 | No indicada en la model card | Retrenados en el mismo repositorio |
| FC-WM (forecasters convertidos en world models en bucle cerrado) | Igual que el forecaster base | Mismas pistas v2 | No indicada en la model card | Incluidos en el mismo repositorio |
| TideFlow (flow-matching backbone, con y sin atlas) | No disponible | Mismas pistas v2 | No indicada en la model card | Incluido en `checkpoints/methods/tf_*` |

## Limitaciones y advertencias

- Es un benchmark de simulacion especifico de dominio maritimo: no es un modelo de lenguaje, de vision ni usable para tareas generales de texto, codigo o razonamiento.
- Los resultados son sobre AIS de tres jurisdicciones de aguas abiertas y un puerto zero-shot (Piraeus); el rendimiento en otros puertos o entornos no esta caracterizado.
- En short track, la ventaja de MARLIN sobre el mejor baseline en Piraeus no es estadisticamente significativa.
- Los atlas de carriles maritimos no estan subidos al repositorio (derivados de AIS): deben reconstruirse con `./run.sh -m methods.marlin.route_atlas`, lo que exige disponer de las escenas procesadas.
- Los resultados JSON contienen solo metrica por escena, sin posiciones ni identificadores de buque; para reproducir tablas completas hacen falta los datos de origen.
- Algunos checkpoints v1 solo incluyen el ultimo epoch (por ejemplo `s7m_region`).
- Determinados componentes auxiliares (`mode_prior.npy`, `anchors.npz`) son necesarios junto a `model.pt` para que los forecasters EqMotion y EnvShip-DR-MM carguen correctamente.
- Licencia Apache 2.0 permite uso comercial sin restricciones adicionales declaradas, aunque el autor no detalla condiciones especificas de atribucion en la model card.
- Los resultados de benchmarks con datos de benchmark de la busqueda web no estan relacionados con este modelo (corresponden a otra entidad); solo se toman los datos del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mark000071/World_model_ship_traj_pred_Framework
- Codigo, documentacion y resultados: https://github.com/mark000071/World_model_ship_traj_pred_Framework
- Guia de reproduccion: `Kun-Methods-world-models/REPRODUCE.md` (incluida en el repositorio)
- Subconjunto oficial sin leakage: `Kun-Methods-world-models/results_dev/official_subset.md`
