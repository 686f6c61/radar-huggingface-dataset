# Byeong-gu/HanjariNova-OF3-gp-v0.1-alpha

## Resumen

HanjariNova-OF3-gp-v0.1-alpha es un checkpoint de pesos especializado en complejos GPCR-ligando, obtenido mediante ajuste fino (fine-tuning) de OpenFold3, un modelo de prediccion de estructura de proteinas basado en difusion. Lo publica el usuario Byeong-gu bajo licencia Apache 2.0 y se distribuye como un diccionario de estados aplanado con pesos EMA (4.890 tensores, ~2,13 GB) que puede pasarse directamente a `run_openfold predict --inference_ckpt_path` sin desempaquetado adicional.

El modelo resuelve un problema concreto del descubrimiento de farmacos: predecir la pose de union de ligandos en receptores acoplados a proteina G (GPCR), incluyendo agonistas ortostericos, antagonistas de baja homologia y moduladores alostericos exploratorios. Parte del linaje `HanjariNova-OF3-v0.1-alpha` (`stage1_ep485.ckpt`) y se ajusta con el checkpoint `999-1000.ckpt`.

Es relevante ahora porque la version es una alpha temprana (v0.1-alpha) que mejora las metricas de pTM, ipTM, RMSD de carbonos alfa y nnRMSD del ligando frente a OpenFold3 oficial en los tres objetivos GPCR evaluados, con descarga directa sin gating y licencia permisiva para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | OpenFold3 (modelo de prediccion de estructura de proteinas basado en difusion; detalles internos no disponibles) |
| Parametros totales | no disponible (checkpoint de 4.890 tensores, ~2,13 GB en `ema.params`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica a prediccion estructural) |
| Tipos de cuantizacion | no disponible (pesos en punto flotante, formato `.pt`; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch `.pt` plano (state dict de EMA, `hanjarinova_of3_gp_v0.1_alpha.pt`) |

## Arquitectura y entrenamiento

La arquitectura corresponde a OpenFold3, un predictor de estructura de proteinas y complejos proteina-ligando basado en difusion, segun la libreria declarada (`openfold3`) y el pipeline de inferencia (`run_openfold predict --num_diffusion_samples`). La model card no detalla la configuracion interna de capas, dimensiones ni el numero de parametros totales, por lo que esos datos figuran como no disponibles.

El entrenamiento parte de dos etapas: primero el checkpoint `HanjariNova-OF3-v0.1-alpha` (`stage1_ep485.ckpt`) y despues un ajuste fino especifico sobre GPCR que produce el checkpoint `999-1000.ckpt` en formato EMA aplanado. No se documenta el numero de tokens, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO (no aplicables en este dominio). La innovacion practica destacable es el empaquetado en `ema.params` con 4.890 tensores y ~2,13 GB, que permite cargar los pesos directamente en la CLI de OpenFold3 sin desempaquetar checkpoints intermedios.

## Capacidades

- Prediccion de estructura de complejos proteina-ligando en receptores acoplados a proteina G (GPCR).
- Prediccion de poses de agonistas ortostericos con precision de ligando (nnRMSD medio de 1,12 A en el objetivo 36QE/5YM).
- Colocacion de antagonistas de baja homologia (objetivo 23QA/A1EPG, CCR8, similitud de 5-meros 0,043).
- Exploracion de poses de union de moduladores alostericos (objetivo 9W7R/A1EYT, AT1R).
- Generacion de multiples muestras por objetivo mediante decodificacion por difusion (`--num_diffusion_samples 5`).
- Uso de servidor MSA (`--use_msa_server true`, compatible con ColabFold MSA Server).
- Ejecucion automatizada mediante CLI (`hf download` y `run_openfold predict`), apta para flujos agenticos.
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision ni tool calling al estilo de modelos de lenguaje; su interfaz es el pipeline de OpenFold3.

## Casos de uso

- Cribado virtual estructura-ligando en GPCR: se ejecuta `run_openfold predict` con un `query.json` que contenga la secuencia del receptor y el ligando candidato, generando varias muestras de difusion y seleccionando las de menor nnRMSD para priorizar compuestos.
- Priorizacion de antagonistas en receptores con baja homologia: el modelo reduce el nnRMSD medio del ligando de 4,25 A (OpenFold3 oficial) a 3,52 A en el objetivo CCR8, lo que permite descartar poses mal colocadas antes de sintesis o ensayos.
- Exploracion de sitios alostericos: aunque la varianza entre muestras es alta (nnRMSD minimo de 2,45 A frente a media de 18,12 A), la mejor muestra es util para proponer hipotesis de pose que luego se validan experimentalmente.
- Integracion en pipelines automaticos de descubrimiento de farmacos: la descarga sin gating y la CLI permiten scriptear la inferencia en entornos de laboratorio seco sin gestion de tokens.
- Comparacion de checkpoints: al compartir la misma interfaz que OpenFold3 oficial y el modelo base general, permite ejecutar el mismo `query.json` con distintos pesos y contrastar pTM, ipTM y RMSD.
- Docencia e investigacion en biologia estructural: el coste de descarga (~2,13 GB) y la licencia Apache 2.0 facilitan su reproduccion en entornos academicos.

## Benchmarks y rendimiento

Evaluado con semilla 42, 5 muestras de difusion y ColabFold MSA Server sobre 3 complejos GPCR-ligando; todos los modelos reportados obtuvieron `has_clash = 0.0`.

| Objetivo | Modelo | pTM (media) | ipTM (min-max) | CA RMSD (A) | Lig nnRMSD (media / min, A) | Centroide lig (media / min, A) |
|---|---|---:|---:|---:|---:|---:|
| Agonista ortosterico (36QE/5YM) | OpenFold3 oficial (`base1`) | 0,554 | 0,946-0,948 | 2,31 | 1,25 / 1,13 | 1,87 / 1,70 |
| Agonista ortosterico (36QE/5YM) | `base2` (`stage1_ep485`) | 0,557 | 0,949-0,951 | 2,24 | 1,23 / 1,13 | 1,78 / 1,69 |
| Agonista ortosterico (36QE/5YM) | **`gp_v0.1_alpha`** | **0,577** | **0,966-0,968** | **2,19** | **1,12 / 1,03** | 1,70 / 1,53 |
| Antagonista baja homologia (23QA/A1EPG) | OpenFold3 oficial (`base1`) | 0,789 | 0,743-0,844 | 6,38 | 4,25 / 3,89 | 6,84 / 6,22 |
| Antagonista baja homologia (23QA/A1EPG) | `base2` (`stage1_ep485`) | 0,809 | 0,779-0,867 | 6,40 | 4,39 / 4,10 | 6,81 / 6,32 |
| Antagonista baja homologia (23QA/A1EPG) | **`gp_v0.1_alpha`** | **0,853** | **0,819-0,928** | **6,30** | **3,52 / 2,43** | **4,45 / 2,02** |
| Modulador alosterico (9W7R/A1EYT) | OpenFold3 oficial (`base1`) | 0,854 | 0,792-0,816 | 1,67 | 18,40 / 17,98 | 20,87 / 20,51 |
| Modulador alosterico (9W7R/A1EYT) | `base2` (`stage1_ep485`) | 0,862 | 0,805-0,835 | 1,66 | 18,67 / 16,63 | 21,09 / 19,02 |
| Modulador alosterico (9W7R/A1EYT) | **`gp_v0.1_alpha`** | **0,919** | **0,846-0,863** | **1,63** | **18,12 / 2,45** | **20,28 / 5,63** |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El checkpoint pesa ~2,13 GB en punto flotante; la memoria total dependera del pipeline de difusion y del tamano del complejo (290-302 carbonos alfa y 23-33 atomos de ligando en los benchmarks).
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: CLI de OpenFold3 (`run_openfold predict`), descarga con `hf download` o `huggingface-cli download`. No se documentan vLLM, llama.cpp, Ollama ni TGI por no ser modelos de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | pTM (36QE) | pTM (23QA) | pTM (9W7R) | Licencia |
|---|---|---|---|---|---|---|
| HanjariNova-OF3-gp-v0.1-alpha | no disponible (~2,13 GB) | no aplica | 0,577 | 0,853 | 0,919 | Apache 2.0 |
| OpenFold3 oficial (`base1`) | no disponible | no aplica | 0,554 | 0,789 | 0,854 | no disponible en esta ficha |
| `HanjariNova-OF3-v0.1-alpha` (`stage1_ep485`) | no disponible | no aplica | 0,557 | 0,809 | 0,862 | no disponible en esta ficha |

Para orientacion general se recomienda usar este checkpoint en objetivos GPCR y el modelo general `HanjariNova-OF3-v0.1-alpha` en blancos no-GPCR, segun indica el propio autor.

## Limitaciones y advertencias

- La evaluacion se limita a 3 objetivos GPCR representativos (semilla 42, 5 muestras por objetivo); no constituye una evaluacion exhaustiva sobre PDB completo.
- En el modulador alosterico (9W7R) la mejor muestra alcanzo 2,45 A de nnRMSD, pero la media de las 5 muestras fue de 18,12 A, lo que indica alta varianza entre muestras en sitios alostericos dificiles.
- Los valores de la tabla se midieron sobre `999-1000.ckpt`; el archivo `.pt` distribuido contiene los pesos EMA aplanados y solo se paso una prueba de humo (smoke test).
- El modelo es una version alpha (v0.1-alpha) con 0 descargas y 0 likes en el momento de la consulta; no hay señales de validacion independiente.
- Al ser un predictor de estructura, puede generar poses plausibles pero incorrectas; se recomienda contrastar con OpenFold3 oficial y con controles estructurales o experimentales independientes.
- La licencia Apache 2.0 permite uso comercial con atribucion y distribucion de avisos, pero no se documentan garantias adicionales.
- No se proporcionan datos de sesgos, idiomas ni alucinacion en el sentido de modelos de lenguaje (no aplicables).

## Enlaces

- Hugging Face: https://huggingface.co/Byeong-gu/HanjariNova-OF3-gp-v0.1-alpha
- Web del proyecto: https://hanjarifold.com
- Web alternativa del proyecto: https://hanjarifold.net
