# emopointer/clab-rss27-ckpts

## Resumen

`emopointer/clab-rss27-ckpts` es un repositorio de checkpoints asociado al articulo (RSS 2027) sobre DSI-Policy, una politica de imitacion para robotica manipulativa evaluada sobre un brazo KUKA iiwa7. El autor, `emopointer`, publica en un unico repositorio los pesos del metodo propuesto (DSI-Policy y sus ablaciones), los track transformers (`tt/`), y las lineas base reentrenadas (Diffusion Policy, GreenAug, BEACON, UOT, DANN, MMD, Point Bridge, RCAN, CycleGAN), ademas de ajustes finos derivados de modelos fundacionales como pi05 (PaliGemma/openpi) y NVIDIA Isaac GR00T N1.7 (backbone Cosmos-Reason2-2B).

El objetivo es el aprendizaje por imitacion con transferencia sim-to-real: cada checkpoint corresponde a una ejecucion concreta y se acompana de su tasa de exito media en dos dominios de evaluacion, "sim source" y "Gaussian", sobre un conjunto de cinco tareas con 100 episodios por tarea. El repositorio ocupa 311,2 GB repartidos en 259 archivos, con pesos en safetensors y en checkpoints de PyTorch (`.ckpt`, `.pt`, `.pth`).

Su relevancia es de reproducibilidad: incluye la seleccion exacta de epocas usada en el articulo, las tablas md5/sha256 y las instrucciones de servidor de politica (`official_dp_server.py`, `kuka_policy_server.py`) para ejecutar los checkpoints. No es un modelo de lenguaje general: no hay idiomas, contexto textual ni generacion de texto; las entradas son observaciones de robot e instrucciones codificadas como embeddings de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politicas de robotica (Diffusion Policy y variantes, DSI-Policy con track transformers, VLA derivados de pi05/PaliGemma y GR00T N1.7) |
| Parametros totales | No disponible (repartidos en 259 checkpoints; los `.ckpt` de DP co-train pesan 2,756 GB y 5,333 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se indica inferencia en `--weights-dtype fp32` para los checkpoints pi05) |
| Idiomas soportados | No disponible (instrucciones codificadas como embeddings CLIP de 5 tareas; `clip_lang_emb_easy.npz`) |
| Licencia | Mixta (`other` / `mixed`): pesos propios pendientes de anuncio con la liberacion del codigo; `*/pi05_*` sujeto a Gemma Terms of Use y a la licencia openpi; `*/gr00t_*` sujeto a la licencia de NVIDIA Isaac GR00T N1.7 |
| Formato de pesos | safetensors, checkpoints de PyTorch (`.ckpt`, `.pt`, `.pth`), configuraciones JSON y tablas de embeddings `.npz` |

## Arquitectura y entrenamiento

El repositorio agrupa familias heterogeneas bajo un mismo layout `<suite>/<method_variant>/<file>`, donde `suite` es `easy` o `hard`. La familia principal, DSI-Policy, se descompone en un track transformer (`tt/`, archivos de 0,465 GB) y una politica; las lineas base de Diffusion Policy usan checkpoints de 2,756 a 5,333 GB. Los ajustes finos sobre modelos fundacionales usan pesos safetensors derivados de pi05 (`pi05_base`, con backbone vision-lenguaje PaliGemma) y de NVIDIA Isaac GR00T N1.7 (backbone Cosmos-Reason2-2B).

El entrenamiento es por imitacion, con variantes cooperativas ("co-train"), solo fuente ("source-only"), solo objetivo ("target-only") y adaptacion de video ("video-adapt"). La evaluacion reporta exito medio en porcentaje, escrito como `sim source / Gaussian`, con 100 episodios por tarea en cinco tareas. No se detalla en la informacion disponible el numero de tokens ni la composicion del dataset, ni si hubo RLHF, DPO u otra fase de preferencias; al tratarse de politicas de robotica, dichas fases no son de aplicacion estandar. Se menciona que las rutas absolutas de las maquinas de entrenamiento se sustituyeron por `<root>` en configuraciones de texto y por marcadores `<redacted---->` de igual longitud dentro de los pickles, sin alterar el layout ni los bytes de los tensores.

## Capacidades

- Control de brazo robotico KUKA iiwa7 en manipulacion: generacion de acciones a partir de observaciones, con evaluacion en dominio de simulacion y en dominio "Gaussian".
- Aprendizaje por imitacion y transferencia sim-to-real, con variantes cooperativas, solo fuente, solo objetivo y adaptacion de video.
- Condicionamiento por instruccion de tarea mediante embeddings de lenguaje CLIP (cinco tareas "easy" en `clip_lang_emb_easy.npz`).
- Ejecucion como servidor de politica local: `official_dp_server.py` (familia DP) y `kuka_policy_server.py` (familia pi05/FluxVLA), con fichero de puerto (`--port-file port.txt`).
- Soporte de pesos EMA junto con los pesos de politica en los checkpoints de inferencia seleccionados.
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision general ni tool calling; no disponible.

## Casos de uso

- Reproduccion del articulo DSI-Policy en RSS 2027: usar los checkpoints seleccionados (ep110 y ep120 en `easy/dp_cotrain/`) para replicar las cifras de exito reportadas (72,0/93,0 en ep110).
- Reentrenamiento y evaluacion de lineas base: cargar `easy/beacon/model_epoch_300.pth`, `easy/dann_cotrain_w01/model_epoch_540.pth` o las variantes de GreenAug para comparar contra la politica propuesta en la misma suite.
- Servidor de politica para el brazo KUKA iiwa7: lanzar `official_dp_server.py --ckpt epoch=0110.ckpt --lang-emb clip_lang_emb_easy.npz --port-file port.txt` desde `easy/dp_cotrain/`.
- Despliegue de un VLA ajustado sobre pi05: colocar el peso seleccionado en `RUN/checkpoints/` junto a `config.json` y `dataset_statistics.json`, instalar `pi05_base` en `checkpoints/pi05_base/` y ejecutar `python scripts/kuka_policy_server.py --config RUN/config.json --ckpt RUN/checkpoints/WEIGHT.safetensors --weights-dtype fp32`.
- Estudio de seleccion de checkpoint: reproducir la seleccion de epoca 110 tras evaluar 14 checkpoints (72,0 % Sim, 93,0 % Gaussian) frente a la seleccion previa de epoca 120.
- Analisis de brecha sim-to-real: comparar `easy/dp_tgtonly/epoch=0139.ckpt` (0,0 % Sim, 82,8 % Gaussian; 414/500) con las variantes co-train y source-only para cuantificar el colapso en el dominio de simulacion de origen.
- Registro de auditoria: usar los hashes md5/sha256 incluidos para integrar los checkpoints en pipelines de verificacion antes de la evaluacion.

## Benchmarks y rendimiento

| Suite | Metodo | Checkpoint | Sim / Gaussian | Archivo |
|---|---|---|---|---|
| easy | BEACON (config real) | ep300 | 53,0 / 70,2 | `easy/beacon/model_epoch_300.pth` |
| easy | DANN co-train (w0.1) | ep540 | 14,0 / 16,8 | `easy/dann_cotrain_w01/model_epoch_540.pth` |
| easy | DP co-train | ep110 | 72,0 / 93,0 | `easy/dp_cotrain/epoch=0110.ckpt` |
| easy | DP co-train | ep120 | 72,6 / 91,8 | `easy/dp_cotrain/epoch=0120.ckpt` |
| easy | GreenAug (DP) co-train | ep120 | 62,8 / 74,2 | `easy/dp_greenaug_cotrain/epoch=0120.ckpt` |
| easy | GreenAug (DP) source-only | ep130 | 54,8 / 27,4 | `easy/dp_greenaug_srconly/epoch=0130.ckpt` |
| easy | DP Target-Only (500 Gaussian/tarea) | ep139 | 0,0 / 82,8 | `easy/dp_tgtonly/epoch=0139.ckpt` |
| easy | DP Target-Only | ep120 | no disponible | `easy/dp_tgtonly/` (82,0 Gaussian, 0,0 Sim) |
| easy | DP Target-Only | ep130 | no disponible | `easy/dp_tgtonly/` (81,2 Gaussian, 0,0 Sim) |
| easy | DP source-only | ep120 | 67,0 / 35,6 | `easy/dp_srconly/epoch=0120.ckpt` |
| easy | DSI co-train (tt3 co-train TT) | ep120 step-83880 | 82,2 / 83,6 | `easy/dsi_cotrain_tt3/step-83880.pt` |
| easy | DSI source-only (TT source-only) | ep90 step-57240 | 77,0 / 76,4 | `easy/dsi_srconly_tt3srconly/step-57240.pt` |
| easy | DSI target-only (Gaussian-500, TT target-only) | ep80 step-50560 | 60,2 / 87,4 | `easy/dsi_tgtonly/step-50560.pt` |
| easy | DSI video-adapt (tt3 co-train TT) | ep100 step-63600 | 79,2 / 77,4 | `easy/dsi_videoadapt_tt3/step-63600.pt` |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; el articulo se evalua con tasa de exito en tareas de manipulacion.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; los checkpoints DP oscilan entre 1,8 y 5,3 GB en disco, lo que sugiere requisitos de VRAM del mismo orden mas el estado de inferencia.
- El checkpoint pi05 evaluado se ejecuta con `--weights-dtype fp32`, lo que aumenta el requisito de memoria frente a la inferencia en media precision.
- GPU recomendadas: no disponibles; el articulo no especifica modelo de GPU.
- Cabe en GPU de consumo: no se confirma; el tamano de los checkpoints (hasta 5,333 GB) es compatible con GPU de 8 GB o mas, pero no hay datos de latencia ni de VRAM medida.
- Opciones de despliegue: servidores propios `official_dp_server.py` (familia DP) y `kuka_policy_server.py` (FluxVLA/pi05); no se documentan vLLM, llama.cpp, Ollama ni TGI, al no ser modelos de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo / variante | Suite | Mejor resultado (Sim / Gaussian) | Checkpoint | Licencia |
|---|---|---|---|---|
| DP co-train | easy | 72,0 / 93,0 | ep110 | pendiente de anuncio |
| DP co-train | easy | 72,6 / 91,8 | ep120 | pendiente de anuncio |
| DSI co-train | easy | 82,2 / 83,6 | ep120 step-83880 | pendiente de anuncio |
| DSI target-only | easy | 60,2 / 87,4 | ep80 step-50560 | pendiente de anuncio |
| DSI video-adapt | easy | 79,2 / 77,4 | ep100 step-63600 | pendiente de anuncio |
| BEACON (config real) | easy | 53,0 / 70,2 | ep300 | pendiente de anuncio |
| GreenAug (DP) co-train | easy | 62,8 / 74,2 | ep120 | pendiente de anuncio |
| DANN co-train (w0.1) | easy | 14,0 / 16,8 | ep540 | pendiente de anuncio |
| pi05 fine-tunes | easy | no disponible | `*/pi05_*` | Gemma Terms of Use + openpi |
| GR00T N1.7 (Cosmos-Reason2-2B) | easy | no disponible | `*/gr00t_*` | licencia NVIDIA del modelo base |

## Limitaciones y advertencias

- Licencia mixta y no cerrada: los pesos propios tienen licencia "to be announced with the code release"; si se usan comercialmente antes de esa fecha, la situacion legal no esta resuelta.
- Los checkpoints `*/pi05_*` heredan las Gemma Terms of Use y la Gemma Prohibited Use Policy, ademas de la licencia de openpi; los `*/gr00t_*` heredan la licencia de NVIDIA Isaac GR00T N1.7.
- Sesgos conocidos: no disponibles; no hay analisis de sesgo publicado en la informacion proporcionada.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de fallo de politica; el resultado de `easy/dp_tgtonly/epoch=0139.ckpt` (0,0 % Sim frente a 82,8 % Gaussian) muestra que una seleccion puramente por exito en dominio objetivo puede degradar por completo el rendimiento en simulacion.
- Alcance limitado: evaluaciones sobre un KUKA iiwa7 y cinco tareas por suite; no se documenta generalizacion a otro hardware, tareas o idiomas.
- Rutas originales eliminadas: configuraciones de texto muestran `<root>` y los pickles contienen `<redacted---->`; reproducir el entrenamiento tal cual puede requerir reconstruir rutas y datasets.
- El repo es muy grande (311,2 GB): descargar el conjunto completo no es practico; conviene descargar archivos individuales por md5.
- Los checkpoints de inferencia seleccionados incluyen pesos modelo y EMA; usar otro checkpoint puede alterar las cifras reportadas.

## Enlaces

- Hugging Face: https://huggingface.co/emopointer/clab-rss27-ckpts
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Modelo base pi05 / openpi (referencia): no disponible en la informacion
- Modelo base NVIDIA Isaac GR00T N1.7 (referencia): no disponible en la informacion
- Articulo RSS 2027, repositorio de codigo y demos: no disponibles en la informacion
