# mileswang/dvb-fovea-grounding

## Resumen

DVB-Fovea es un framework de inferencia *training-free* para *grounding* de interfaces graficas (GUI) de escritorio en resoluciones altas (2K-5K), publicado por el usuario mileswang en Hugging Face bajo licencia MIT. No es un modelo de pesos unicos, sino un pipeline que orquesta varios modelos de vision-lenguaje (VLM) existentes —Indeed-UI-8B, Qwen3.8-27B, Holo1.5-3B y Qwen3.5-9B— combinando barridos foveales a resolucion nativa 1:1 con un mecanismo de consenso espacial no parametrico.

El problema que aborda es el *grounding* preciso de elementos de interfaz en capturas de pantalla 4K/5K, donde los modelos monoliticos pierden exactitud al reescalar la imagen. La propuesta combina un VLM "macro" que localiza la region de interes con especialistas GUI que hacen un recorte foveal a resolucion nativa, y fusiona las propuestas mediante un kernel espacial (radio R=20 px) que se ejecuta en CPU en menos de 1 ms.

Su relevancia actual radica en que alcanza un 80,52 % de exactitud micro-promedio en el benchmark oficial completo ScreenSpot-Pro (1.273/1.581 tareas, error mediano de 3,8 px) usando solo hardware de consumo (una RTX 4090 de 24 GB y un Mac Mini de 24 GB), superando a sistemas de hasta 235B parametros activos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Framework de inferencia multi-modelo (ensemble de VLM + consenso espacial); no es un modelo unico |
| Parametros totales | No disponible (depende de los modelos orquestados: Indeed-UI-8B, Qwen3.8-27B, Holo1.5-3B, Qwen3.5-9B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16 (Indeed-UI-8B, Holo1.5-3B), Q4_K_M (Qwen3.8-27B), 4-bit MLX (Qwen3.5-9B) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | No aplica: el repositorio distribuye codigo, scripts y predicciones, no pesos propios |

## Arquitectura y entrenamiento

DVB-Fovea no entrena ningun modelo: es un pipeline de inferencia *training-free*. La arquitectura encadena dos etapas. Primero, un VLM macro (Qwen3.8-27B en Q4_K_M o Indeed-UI-8B en bf16) procesa una vista general de la captura reescalada a 2560-3072 px para producir una propuesta inicial de coordenadas. Despues, un conjunto de especialistas GUI (Indeed-UI-8B, Holo1.5-3B, Qwen3.5-9B) recibe un recorte foveal a resolucion nativa 1:1 (36 % o 50 % del area de la pantalla) centrado en la propuesta previa y refina la localizacion.

La segunda innovacion es el *Cross-Model Foveal Saccade*: el recorte foveal que se pasa a Holo1.5-3B se centra en la prediccion del VLM macro (Qwen3.8-27B), no en la suya propia, lo que eleva la exactitud de Holo1.5-3B del 58,76 % al 63,00 %. Sobre las 9 propuestas generadas por los distintos modelos y escalas se aplica un *Spatial Kernel Consensus* no parametrico con radio R=20 px que calcula el centroide ponderado del cluster con mayor soporte; se ejecuta en CPU en menos de 1 ms y es insensible al radio (80,14 %-80,52 % para R entre 15 y 25 px).

No se especifican datos de entrenamiento, tokens, composicion de dataset ni tecnicas de RLHF/DPO porque el framework no entrena modelos: reutiliza pesos publicados de terceros.

## Capacidades

- Localizacion precisa de elementos de interfaz (*grounding*) en capturas de escritorio de 2K a 5K, con error mediano de 3,8 px.
- Razonamiento visual sobre interfaces: identificacion de botones, iconos, menus, texto y controles a partir de una instruccion en lenguaje natural.
- Soporte de elementos de texto (90,38 % de exactitud) e iconos (64,57 %).
- Capacidad de operar en modo *single-GPU* (80,33 % con una sola RTX 4090) o sin el modelo de 27B (76,60 %).
- Inferencia *training-free*: no requiere fine-tuning ni ajuste de pesos.
- No se documentan capacidades de generacion de texto libre, tool calling, agentes multi-paso, vision general, audio ni modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Automatizacion de escritorio (computer-use agents): el pipeline localiza el elemento exacto que debe pulsar un agente en una pantalla 4K a partir de una instruccion textual, con error de 3,8 px, lo que permite clics fiables en iconos pequenos (77,25 % en objetivos de 24 px o menos).
- Testing de interfaces en CI/CD: integrado en pipelines de pruebas de regresion visual, puede verificar que un boton o campo aparece en la posicion esperada en capturas de alta resolucion sin necesidad de selectores DOM.
- Asistencia a usuarios con discapacidad visual: dado un comando en lenguaje natural ("abre el menu de archivo"), el sistema devuelve las coordenadas del control para guiar el cursor o resaltar la region.
- Automatizacion de aplicaciones CAD y cientificas: con 78,16 % en CAD y 78,35 % en Scientific, es adecuado para localizar herramientas de barras densas en software tecnico donde los iconos son pequenos y numerosos.
- RPA (automatizacion robótica de procesos) en entornos de escritorio: sustituye selectores fragiles por localizacion visual, funcionando en aplicaciones sin API accesible (Office 90,87 %, Dev 84,95 %).
- Evaluacion y benchmarking de VLM: el repositorio incluye las 1.581 predicciones item por item y scripts reproducibles, por lo que sirve como referencia para comparar nuevos modelos de grounding GUI.
- Despliegue en hardware de consumo: al caber en una RTX 4090 de 24 GB (modo single-4090 al 80,33 %), es viable en estaciones de trabajo locales sin infraestructura de datacenter.

## Benchmarks y rendimiento

Resultados en ScreenSpot-Pro oficial completo (N=1.581), segun la model card:

| Configuracion | Overall | Text | Icon | Error mediano |
|---|---|---|---|---|
| Qwen3.5-9B-4bit (S0 → S1) | 50,66 % → 57,69 % | — | — | — |
| Holo1.5-3B (S0 → S1 → Cross-Fovea) | 51,93 % → 58,76 % → 63,00 % | — | — | — |
| Qwen3.8-27B (S0 → S1) | 67,36 % → 72,74 % | — | — | — |
| Indeed-UI-8B (bf16@3072, S0 → S1) | 69,39 % → 74,64 % | — | — | — |
| DVB-Fovea v1 (27B + HoloCross + 9B) | 74,38 % (1.176/1.581) | 84,65 % | 57,78 % | 6,0 px |
| DVB-Fovea v2 (No-27B) | 76,60 % (1.211/1.581) | — | — | 4,1 px |
| DVB-Fovea v2 (Single-4090 Only) | 80,33 % (1.270/1.581) | — | — | 3,8 px |
| DVB-Fovea v2 (Full Multi-Res) | 80,52 % (1.273/1.581) | 90,38 % | 64,57 % | 3,8 px |

Desglose por dominio (configuracion completa, 80,52 %):

| Dominio | Muestras | Text | Icon | Media |
|---|---|---|---|---|
| Office | 230 | 95,48 % | 75,47 % | 90,87 % |
| Dev | 299 | 94,16 % | 75,17 % | 84,95 % |
| Scientific | 254 | 90,97 % | 61,82 % | 78,35 % |
| CAD | 261 | 85,79 % | 54,69 % | 78,16 % |
| OS | 196 | 87,85 % | 62,92 % | 76,53 % |
| Creative | 341 | 88,38 % | 57,34 % | 75,37 % |
| Overall (micro-avg) | 1.581 | 90,38 % (977) | 64,57 % (604) | 80,52 % |

Por tamano de objetivo: tiny (≤24 px, n=835) 77,25 %; small (24-40 px, n=502) 83,07 %; medium (>40 px, n=244) 86,48 %. Verificacion: `results/official_predictions_1581.json` con SHA-256 `7a4d56dfeb06387b00f22939020fff4821e8638ffa3c5531aeb96ecbc7f803f0`.

## Requisitos de hardware

- VRAM estimada: configuracion completa en 24 GB por GPU (Indeed-UI-8B en bf16, Qwen3.8-27B en Q4_K_M y Holo1.5-3B en bf16 sobre una RTX 4090; Qwen3.5-9B-4bit en MLX sobre un Mac Mini de 24 GB).
- Modo single-4090: 80,33 % usando solo una RTX 4090 de 24 GB (sin el Mac Mini).
- Modo sin 27B: 76,60 % eliminando el modelo macro de 27B.
- GPU recomendadas: RTX 4090 de 24 GB (referencia del autor); no se documentan resultados en A100, H100 ni otras GPU.
- Cabe en GPU de consumo: si, en una RTX 4090 de 24 GB.
- Opciones de despliegue: scripts Python propios (`run_vlm_s0s1.py`, `run_holo_cross_fovea.py`, `fuse_and_eval.py`) con soporte de `--resume`; MLX para Qwen3.5-9B-4bit en Apple Silicon; el consenso espacial corre en CPU en menos de 1 ms. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se indica que el consenso espacial tarda menos de 1 ms en CPU.

## Comparativa con modelos similares

| Sistema | Parametros | ScreenSpot-Pro | Hardware | Licencia |
|---|---|---|---|---|
| DVB-Fovea v2 (Full) | Multi-modelo (8B + 27B + 3B + 9B) | 80,52 % | 1× RTX 4090 + 1× Mac Mini 24 GB | MIT |
| DVB-Fovea v2 (Single-4090) | Multi-modelo (8B + 27B + 3B) | 80,33 % | 1× RTX 4090 24 GB | MIT |
| Holo2-235B-A22B | 235B totales / 22B activos | 78,49 % | No disponible | No disponible |
| MAI-UI-32B | 32B | 77,46 % | No disponible | No disponible |
| AdaZoom-GUI-4B + Qwen3.5-397B | 4B + 397B | 76,79 % | No disponible | No disponible |
| Indeed-UI-8B@3072 (single) | 8B | 74,64 % | 1× RTX 4090 24 GB | No disponible |
| Qwen3.8-27B raw | 27B | 67,36 % | 1× RTX 4090 24 GB | No disponible |

## Limitaciones y advertencias

- El rendimiento en iconos (64,57 %) es notablemente inferior al de texto (90,38 %); los objetivos de 24 px o menos bajan al 77,25 %.
- El rendimiento cae en dominios como Creative (75,37 %), OS (76,53 %) y CAD (78,16 %) frente a Office (90,87 %).
- Depende de pesos de terceros (Indeed-UI-8B, Qwen3.8-27B, Holo1.5-3B, Qwen3.5-9B) cuyas licencias no se detallan en la model card; la licencia MIT cubre el codigo del framework, no necesariamente los modelos orquestados.
- La evaluacion se limita a ScreenSpot-Pro; no hay datos de generalizacion a otras suites ni a entornos moviles o web.
- No se documentan sesgos conocidos, riesgo de alucinacion, idiomas soportados ni restricciones de uso comercial adicionales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un proyecto reciente sin validacion independiente publicada.
- Es un pipeline de inferencia, no un modelo desplegable con pesos propios: requiere orquestar varios modelos y sus dependencias (CUDA, MLX, SDPA).

## Enlaces

- Hugging Face: https://huggingface.co/mileswang/dvb-fovea-grounding
- Leaderboard de grounding GUI: https://gui-agent.github.io/grounding-leaderboard/
- Dataset ScreenSpot-Pro: https://huggingface.co/datasets/likaixin/ScreenSpot-Pro
- Predicciones oficiales: `results/official_predictions_1581.json` (SHA-256: 7a4d56dfeb06387b00f22939020fff4821e8638ffa3c5531aeb96ecbc7f803f0)
- Repositorio de codigo: no disponible como URL independiente en la informacion proporcionada
