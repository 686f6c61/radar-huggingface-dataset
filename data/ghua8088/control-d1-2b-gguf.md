# ghua8088/Control-d1-2B-GGUF

## Resumen

Control (`d1-2B` Stage 2 `Q4_K_M`) es un ajuste fino mediante QLoRA de 4 bits del modelo `LiquidAI/d1-2B`, desarrollado por el usuario `ghua8088`, orientado a la localizacion de elementos de interfaz (GUI grounding) y a la clasificacion de acciones sobre escritorios de ordenador. En lugar de obligar a un LLM planificador a analizar arboles UIA/DOM ruidosos o a emitir coordenadas de pixel token a token, Control delega la decision de raton o interfaz a un unico pase hacia adelante sin generar tokens, devolviendo `found`, `box` (en milesimas para arriba/abajo/izquierda/derecha) y `action` (click, double_click, right_click, type, scroll, noop).

El modelo parte de la arquitectura System-One de `d1-2B` (LFM3-VL-2B) y se distribuye en formato GGUF cuantizado a `Q4_K_M`, con un proyector multimodal `F16` y los pesos del adaptador PEFT. Su relevancia radica en que permite automatizacion de escritorio local sobre GPU de consumo: en la evaluacion publicada con `n=200` de ScreenSpot, el Stage 2 alcanza 1.0000 de `action_acc`, 0.9750 de `found_acc` y 0.9100 de `click_in_box`, con una latencia p50 de 557 ms para dos llamadas en una RTX 3050 Laptop de 4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | System-One de `LiquidAI/d1-2B` (LFM3-VL-2B) con atencion de conjunto (`d1` set-attention); ajuste QLoRA de 4 bits (NF4, ViT y proyector multimodal congelados, `r=16`, `alpha=32`) |
| Parametros totales | No disponible en la informacion proporcionada (el nombre del modelo indica 2B) |
| Parametros activos | No disponible |
| Longitud de contexto | 4096 tokens en el ejemplo de lanzamiento de `llama-server`; el modelo gestiona 768 tokens visuales |
| Tipos de cuantizacion | `Q4_K_M` para el modelo principal y `F16` para el proyector multimodal |
| Idiomas soportados | No disponibles |
| Licencia | `other`, con nombre `lfm1.0` (`https://huggingface.co/LiquidAI/d1-2B/blob/main/LICENSE`) |
| Formato de pesos | GGUF (`d1-2b-stage2-Q4_K_M.gguf`, `d1-2b-mmproj-f16.gguf`) y adaptador PEFT (`adapter/`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura System-One de `LiquidAI/d1-2B`, una variante de la familia LFM3-VL que incorpora un mecanismo de decision basado en atencion de conjunto (`d1` set-attention), capaz de resolver tareas de tipo `box`, `boxes`, `choice` y `noul` en un unico pase hacia adelante. Sobre esa base se aplico un ajuste QLoRA de 4 bits en NF4 con rango 16 y alpha 32, manteniendo congelados el codificador visual ViT y el proyector multimodal. El resultado no genera texto de forma autoregresiva para estas tareas: devuelve directamente la accion y la caja delimitadora que corresponden al objeto de interfaz solicitado.

El entrenamiento se estructuro en dos etapas. La Stage 1 utilizo `agentsea/wave-ui-25k` (425 ejemplos de entrenamiento y 75 de validacion, `lr=1e-4`, 2 epocas). La Stage 2 combino `showlab/ShowUI-desktop` (1.000 filas) con una repeticion de `agentsea/wave-ui-25k` (500 filas) a `lr=5e-5`, con un limite de 1280x720 pixeles durante el entrenamiento. Ademas, el autor evalua sobre el split de test de `rootsautomation/ScreenSpot` (n=200). No se informa de uso de RLHF ni DPO.

## Capacidades

- Localizacion de elementos de interfaz (GUI grounding) mediante cajas delimitadoras en milesimas (`top`, `bottom`, `left`, `right`).
- Clasificacion de acciones de escritorio en seis clases: `click`, `double_click`, `right_click`, `type`, `scroll` y `noop`.
- Decision en un unico pase hacia adelante con 0 tokens generados, lo que reduce la latencia frente a enfoques autoregresivos.
- Integracion con planificadores LLM que conservan el contexto natural de alto nivel (por ejemplo, «Click Play Coach»).
- Soporte de informes de ausencia (`found`) cuando el objetivo no se localiza en la captura.
- Compatibilidad con `llama-server /v1/systemone` y con la API de decision `box`, `boxes`, `choice` y `noul` de `ggml-org/llama.cpp`.
- Uso en PyTorch a traves de `LiquidAI/d1-2B` con `system_one()` y el adaptador incluido.
- Capacidad multimodal por imagen (captura de escritorio) con proyector `F16`.
- No se informa de capacidades de generacion de texto libre, codigo, matematicas, audio o tool calling generico.

## Casos de uso

- Automatizacion de escritorio local: Control recibe la captura y la intencion del planificador y devuelve la accion y la caja del elemento, permitiendo a un agente ejecutar flujos de interfaz sin parsear arboles UIA o DOM, con una latencia p50 de ~557 ms en GPU de consumo.
- Agentes computer-use en produccion ligera: al separar la planificacion (LLM) de la percepcion/decision (Control), se reduce el coste de tokens y se mejora la precision en objetivos pequenos (0.8788 de `click_in_box` en el subconjunto `small` de ScreenSpot).
- Asistentes de accesibilidad: traduccion de instrucciones en lenguaje natural a acciones concretas sobre la pantalla para usuarios con movilidad reducida, aprovechando la salida estructurada de accion y caja.
- Pruebas automatizadas de interfaz (RPA y QA): localizacion robusta de botones y controles en aplicaciones de escritorio para pipelines de regresion, con deteccion de ausencias (`found_acc` 0.9750) que evita clics erroneos.
- Ejecucion local en equipos sin servidor: al caber en 4 GB de GPU, puede desplegarse en portatiles y estaciones de trabajo para tareas de automatizacion personal sin conexion a la nube.
- Integracion en pipelines de agentes multi-paso: el planificador encadena varias consultas `/v1/systemone` manteniendo el foco en la intencion de alto nivel mientras Control resuelve cada paso visual.
- Clasificacion de acciones previa a la ejecucion: el campo `action` permite filtrar y validar la operacion (por ejemplo, descartar `noop` o `right_click`) antes de lanzar eventos reales de entrada.

## Benchmarks y rendimiento

Evaluacion en `rootsautomation/ScreenSpot` (n=200, split de test reservado), en formato GGUF mediante `llama-server /v1/systemone` sobre una RTX 3050 Laptop de 4 GB:

| Modelo | Tamano (MB) | action_acc | found_acc | click_in_box | mean_iou | IoU@0.5 | center_dist | small click_in_box | small center_dist | p50 (2 llamadas, ms) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `d1-2b-base-Q8_0` | 1760.7 | 0.8300 | 0.7600 | 0.7900 | 0.5190 | 0.5950 | 0.2009 | 0.7273 | 0.2335 | 610.4 |
| Stage 1 (`d1-2b-merged-Q4_K_M`) | 1048.7 | 0.9550 | 0.9450 | 0.8950 | 0.6113 | 0.7100 | 0.0487 | 0.8636 | 0.0473 | 540.5 |
| Stage 2 (`d1-2b-stage2-Q4_K_M`) | 1048.7 | 1.0000 | 0.9750 | 0.9100 | 0.6418 | 0.7450 | 0.0381 | 0.8788 | 0.0346 | 557.0 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u similares) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el paquete GGUF ocupa 1.05 GB (modelo `Q4_K_M`) mas 379 MB (proyector `F16`), aproximadamente 1.4 GB en disco; el uso en memoria cuantitativo exacto no esta disponible. El autor demuestra la inferencia completa en una RTX 3050 Laptop de 4 GB.
- GPU recomendadas: el modelo esta disenado para GPU de consumo; no se reportan requisitos para A100, H100 o RTX 4090.
- Cabe en GPU de consumo: si, segun la evidencia del autor, en una RTX 3050 Laptop de 4 GB.
- Opciones de despliegue: `llama.cpp` (`llama-server` con `-b 2048 -ub 2048` para los 768 tokens visuales), con soporte nativo de `/v1/systemone`; tambien PyTorch con `LiquidAI/d1-2B` y el adaptador `adapter/`.
- Latencia y throughput: p50 de 557.0 ms para dos llamadas en RTX 3050 Laptop de 4 GB; no se informa de throughput.
- Recomendacion de lanzamiento indicada por el autor: `llama-server -m d1-2b-stage2-Q4_K_M.gguf --mmproj d1-2b-mmproj-f16.gguf -ngl 99 -c 4096 -b 2048 -ub 2048 --port 8090`.

## Comparativa con modelos similares

| Modelo | Tamano (MB) | action_acc | found_acc | click_in_box | mean_iou | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---:|---|---|
| `d1-2b-base-Q8_0` | 1760.7 | 0.8300 | 7600 -> 0.7600 | 0.7900 | 0.5190 | lfm1.0 | Base `LiquidAI/d1-2B` |
| Stage 1 (`d1-2b-merged-Q4_K_M`) | 1048.7 | 0.9550 | 0.9450 | 0.8950 | 0.6113 | lfm1.0 | Fine-tune del autor |
| Stage 2 (`d1-2b-stage2-Q4_K_M`) | 1048.7 | 1.0000 | 0.9750 | 0.9100 | 0.6418 | lfm1.0 | Este repositorio |

No se dispone de datos de otros modelos comparables de grounding de interfaz (por ejemplo, modelos especializados de UI grounding) en la informacion proporcionada.

## Limitaciones y advertencias

- La model card es escueta: no detalla sesgos, idiomas soportados ni composicion completa del dataset de entrenamiento.
- Riesgo de alucinacion controlado parcialmente por el campo `found` (0.9750 de acierto), pero la deteccion de objetivos pequenos cae a 0.8788 de `click_in_box` en el subconjunto `small`.
- La evaluacion se ha realizado sobre capturas con tope de 1280x720 durante el entrenamiento; el comportamiento en resoluciones superiores no esta documentado.
- El contexto es de 4096 tokens y los tokens visuales consumen 768, por lo que no es adecuado para tareas de texto largo.
- Licencia `lfm1.0` (marcada como `other`): las condiciones de uso comercial deben verificarse en `https://huggingface.co/LiquidAI/d1-2B/blob/main/LICENSE` antes de desplegar en produccion.
- Es un ajuste fino comunitario con 0 descargas y 1 like en el momento de la ficha; no se dispone de una validacion externa mas alla del benchmark del autor.
- El modelo se limita a decision de interfaz y accion; no genera texto ni codigo, y su integracion requiere un planificador LLM externo.
- El recuento de parametros no esta verificado; el tamano de pesos y la VRAM no deben inferirse a partir del nombre del modelo.

## Enlaces

- [Hugging Face: ghua8088/Control-d1-2B-GGUF](https://huggingface.co/ghua8088/Control-d1-2B-GGUF)
- [Modelo base: LiquidAI/d1-2B](https://huggingface.co/LiquidAI/d1-2B)
- [Licencia lfm1.0](https://huggingface.co/LiquidAI/d1-2B/blob/main/LICENSE)
- [Repositorio llama.cpp](https://github.com/ggml-org/llama.cpp)
- [Dataset agentsea/wave-ui-25k](https://huggingface.co/datasets/agentsea/wave-ui-25k)
- [Dataset showlab/ShowUI-desktop](https://huggingface.co/datasets/showlab/ShowUI-desktop)
- [Dataset rootsautomation/ScreenSpot](https://huggingface.co/datasets/rootsautomation/ScreenSpot)
