# emopointer/clab-rss27-ckpts

## Resumen

DSI-Policy / CLab KUKA checkpoints (RSS 2027) es una colección de checkpoints publicada por el usuario emopointer en Hugging Face, correspondiente a los experimentos con el robot KUKA iiwa7 del método DSI-Policy y de sus líneas base (baselines) presentados en el paper RSS 2027. No se trata de un modelo de lenguaje, sino de un conjunto de políticas robóticas entrenadas mediante imitation learning con técnicas de sim-to-real, empaquetadas en un repositorio de 305,7 GB con 259 archivos y 300,20 GB de pesos.

El repositorio incluye, para cada ejecución, el checkpoint con mejor éxito en el dominio gaussiano, los track transformers (`tt/`) y checkpoints adicionales usados en las ablaciones del paper. La organización es `<suite>/<method_variant>/<file>`, con suites `easy` y `hard` y variantes como DP co-train, DP Target-Only, DSI co-train, DSI source-only, DSI target-only, DSI video-adapt, GreenAug, BEACON, DANN, entre otras. También contiene configuraciones para políticas basadas en modelos fundacionales como π0.5 (openpi) y NVIDIA Isaac GR00T N1.7.

Su relevancia radica en que expone de forma reproducible los pesos y configuraciones de un estudio comparativo de políticas de imitación para manipulación robótica con transferencia sim-to-real, incluyendo métricas de éxito por tarea y detalles de selección de checkpoints. La licencia es mixta: los pesos entrenados desde cero por los autores quedan pendientes de anuncio con la publicación del código, mientras que los derivados de π0.5 y GR00T N1.7 heredan las licencias de sus modelos base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Políticas de imitación para robótica (DSI-Policy, Diffusion Policy y variantes); track transformers (`tt/`) para DSI-Policy; fine-tunes de π0.5 (openpi) y GR00T N1.7 (Cosmos-Reason2-2B) |
| Parametros totales | No disponible (depende del checkpoint; los checkpoints de DP/DSI pesan entre 0,465 GB y 5,333 GB) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se menciona `--weights-dtype fp32` en el servidor de FluxVLA) |
| Idiomas soportados | No disponible (instrucciones en inglés mediante embeddings CLIP; tabla `clip_lang_emb_easy.npz` para cinco tareas) |
| Licencia | Mixta (`other` / `mixed`): pesos propios pendientes de anuncio; `*/pi05_*` sujeto a Gemma Terms of Use y openpi; `*/gr00t_*` sujeto a licencia NVIDIA |
| Formato de pesos | `.pth`, `.ckpt`, `.pt`, `.safetensors`, `.npz`, `config.json`, `dataset_statistics.json` |

## Arquitectura y entrenamiento

El repositorio agrupa políticas de imitación para el robot KUKA iiwa7 entrenadas en dos suites (`easy` y `hard`) con distintos regímenes de entrenamiento: co-train (datos de simulación y de dominio gaussiano), source-only (solo fuente) y target-only (solo objetivo, con 500 episodios gaussianos por tarea). El método principal, DSI-Policy, emplea track transformers (`tt/`) y se compara con líneas base como Diffusion Policy (DP), GreenAug, BEACON, UOT, DANN, MMD, Point Bridge, RCAN y CycleGAN, todas ellas reentrenadas por los autores con el código público de sus respectivos autores.

Además de los pesos propios, el repositorio incluye fine-tunes de modelos fundacionales: variantes `pi05_*` derivadas de π0.5 (openpi de Physical Intelligence, con backbone vision-language PaliGemma) y variantes `gr00t_*` derivadas de NVIDIA Isaac GR00T N1.7 (backbone Cosmos-Reason2-2B). Los fine-tunes completos de 40k para `easy` y `hard` target-only usan full fine-tuning y el modo de padding por defecto. Las rutas absolutas de las máquinas de entrenamiento fueron eliminadas de las configuraciones de texto (`<root>`) y sustituidas en los pickles por marcadores `<redacted---->` de igual longitud, de modo que el layout de archivos y los bytes de los tensores no cambian. No se proporcionan datos sobre número de tokens, composición del dataset ni uso de RLHF o DPO, al no ser un modelo de lenguaje.

## Capacidades

- Generación de acciones de manipulación robótica para el robot KUKA iiwa7 en tareas de las suites `easy` y `hard`.
- Políticas de imitación con transferencia sim-to-real, evaluadas en dominio de simulación y en dominio gaussiano.
- Soporte de instrucciones en lenguaje natural mediante embeddings CLIP (`clip_lang_emb_easy.npz` cubre las cinco tareas `easy`).
- Track transformers (`tt/`) para el método DSI-Policy.
- Checkpoints con pesos de modelo y EMA, junto con su configuración de inferencia.
- Servidores de política listos para ejecutar: `official_dp_server.py` para DP y `scripts/kuka_policy_server.py` para FluxVLA.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling ni agentes multi-paso.

## Casos de uso

- Evaluación reproducible de políticas de imitación: los checkpoints permiten reproducir los resultados del paper RSS 2027 ejecutando `official_dp_server.py --ckpt epoch=0110.ckpt --lang-emb clip_lang_emb_easy.npz --port-file port.txt` desde `easy/dp_cotrain/`, con 93,0 % de éxito gaussiano y 72,0 % en simulación.
- Investigación en sim-to-real: comparar regímenes co-train, source-only y target-only con métricas de éxito publicadas por tarea (100 episodios por tarea) para estudiar la brecha entre dominio de simulación y dominio gaussiano.
- Desarrollo de servidores de política robótica: integrar los checkpoints en un servidor local que expone la política por puerto (`port.txt`), adecuado para entornos de laboratorio con KUKA iiwa7.
- Ablaciones sobre track transformers: usar los pesos `tt/` y las variantes DSI co-train, source-only, target-only y video-adapt para analizar el efecto de cada componente.
- Fine-tuning de modelos fundacionales para robótica: partir de los fine-tunes de π0.5 y GR00T N1.7 incluidos, colocando el peso seleccionado en `RUN/checkpoints/` junto con `config.json` y `dataset_statistics.json`.
- Benchmarking de líneas base: emplear los checkpoints reentrenados de Diffusion Policy, GreenAug, BEACON, UOT, DANN, MMD, Point Bridge, RCAN y CycleGAN como referencia comparativa en nuevos experimentos.
- Reproducción de selección de checkpoints: replicar la selección por mejor éxito gaussiano (por ejemplo, epoch 110 frente a epoch 120 en DP co-train) para validar protocolos de selección de modelos.

## Benchmarks y rendimiento

Los resultados publicados en la model card corresponden a porcentaje de éxito medio sobre las tareas de la suite (100 episodios por tarea), expresado como `sim source / Gaussian`:

| Suite | Metodo | Checkpoint | Sim / Gaussian | Tamano (GB) |
|---|---|---|---|---|
| easy | DP co-train | ep110 | 72,0 / 93,0 | 2,756 |
| easy | DP co-train | ep120 | 72,6 / 91,8 | 5,333 |
| easy | DP Target-Only (500 Gaussian/task) | ep139 | 0,0 / 82,8 | 2,756 |
| easy | DP source-only | ep120 | 67,0 / 35,6 | 5,333 |
| easy | GreenAug (DP) co-train | ep120 | 62,8 / 74,2 | 5,333 |
| easy | GreenAug (DP) source-only | ep130 | 54,8 / 27,4 | 5,333 |
| easy | BEACON (real config) | ep300 | 53,0 / 70,2 | 1,830 |
| easy | DANN co-train (w0.1) | ep540 | 14,0 / 16,8 | 1,823 |
| easy | DSI co-train (tt3 co-train TT) | ep120 step-83880 | 82,2 / 83,6 | 0,465 |
| easy | DSI source-only (source-only TT) | ep90 step-57240 | 77,0 / 76,4 | 0,465 |
| easy | DSI target-only (Gaussian-500, tt3 target-only TT) | ep80 step-50560 | 60,2 / 87,4 | 0,465 |
| easy | DSI video-adapt (tt3 co-train TT) | ep100 step-63600 | 79,2 / 77,4 | 0,465 |

Datos adicionales de la model card: Easy DP co-train alcanzó 93,0 % de éxito gaussiano medio en las épocas 100 y 110; se seleccionó la época 110 tras evaluar los 14 checkpoints (72,0 % Sim, 93,0 % Gaussian), y la época 120 se conserva para reproducibilidad. Easy DP Target-Only (500 episodios gaussianos por tarea) obtuvo 82,8 % (414/500) en gaussiano y 0,0 % (0/500) en simulación en la época 139, con 82,0 % y 81,2 % en las épocas 120 y 130 respectivamente (0,0 % Sim en ambas). No se han publicado resultados de benchmarks para las suites `hard` ni para los fine-tunes de π0.5 y GR00T N1.7 en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; los checkpoints de DP y DSI pesan entre 0,465 GB y 5,333 GB, por lo que el consumo de memoria dependerá del checkpoint y del dtype (se menciona `fp32` en el servidor de FluxVLA).
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; por el tamaño de los checkpoints (hasta 5,333 GB), algunos podrían caber en GPU de consumo, pero no se confirma.
- Opciones de despliegue: servidores propios del proyecto, `official_dp_server.py` para DP y `scripts/kuka_policy_server.py` para FluxVLA; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a políticas robóticas).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento (easy, Sim/Gaussian) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DSI-Policy (este repo) | Política de imitación con track transformers | No disponible (checkpoint 0,465 GB) | No disponible | 82,2 / 83,6 (co-train) | Pendiente de anuncio | Hugging Face |
| Diffusion Policy (DP) co-train | Política de imitación | No disponible (checkpoint 2,756–5,333 GB) | No disponible | 72,0 / 93,0 (ep110) | Pendiente de anuncio | Hugging Face |
| GreenAug (DP) co-train | Política de imitación con aumento de datos | No disponible (checkpoint 5,333 GB) | No disponible | 62,8 / 74,2 (ep120) | Pendiente de anuncio | Hugging Face |
| BEACON (real config) | Línea base | No disponible (checkpoint 1,830 GB) | No disponible | 53,0 / 70,2 (ep300) | Pendiente de anuncio | Hugging Face |

## Limitaciones y advertencias

- Licencia mixta: los pesos entrenados desde cero por los autores tienen licencia pendiente de anuncio con la publicación del código; no se garantiza uso comercial hasta entonces.
- Los fine-tunes `*/pi05_*` están sujetos a Gemma Terms of Use y Gemma Prohibited Use Policy además de la licencia openpi; los `*/gr00t_*` están sujetos a la licencia NVIDIA de su modelo base.
- Los checkpoints están especializados en el robot KUKA iiwa7 y en las tareas de las suites `easy` y `hard`; no son modelos de propósito general.
- Riesgo de brecha sim-to-real: algunos checkpoints muestran 0,0 % de éxito en simulación pese a alto éxito gaussiano (por ejemplo, DP Target-Only ep139), lo que advierte sobre su uso fuera del dominio de evaluación.
- Las rutas absolutas de entrenamiento fueron redactadas en configuraciones y pickles; puede ser necesario ajustar rutas al reproducir.
- El repositorio ocupa 305,7 GB (259 archivos), lo que exige almacenamiento considerable.
- No hay información sobre sesgos, idiomas soportados ni latencia; la evaluación se limita a las métricas publicadas en la model card.
- La información disponible está parcialmente truncada en la tabla de archivos, por lo que pueden existir checkpoints adicionales no listados aquí.

## Enlaces

- Hugging Face: https://huggingface.co/emopointer/clab-rss27-ckpts
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- openpi (Physical Intelligence): no disponible como enlace en la información proporcionada
- NVIDIA Isaac GR00T N1.7: no disponible como enlace en la información proporcionada
- Paper RSS 2027: no disponible como enlace en la información proporcionada
