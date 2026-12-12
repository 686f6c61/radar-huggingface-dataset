# kimjunhan/GaussianMOT

## Resumen

GaussianMOT es un modelo de deteccion 3D de objetos y seguimiento multiobjeto (MOT) en entornos de conduccion autonoma, desarrollado por kimjunhan. A diferencia de los modelos de lenguaje, se trata de un sistema de vision por computador que fusiona camaras y radar sobre una representacion Gaussian BEV (Bird's Eye View), es decir, una vista cenital construida con Gaussian splatting. El modelo resuelve el problema conjunto de detectar objetos en 3D y mantener su identidad a lo largo del tiempo en secuencias de nuScenes.

La relevancia del modelo radica en su enfoque de fusion camera-radar mediante Gaussian splatting, una alternativa a las representaciones BEV clasicas basadas en rejillas densas. El repositorio incluye tres checkpoints (modelo del paper, modelo reentrenado con correcciones de etiquetas y un checkpoint de warm-start para la fusion sin cabeza de tracking), todos en formato PyTorch `state_dict`.

El modelo procesa 6 camaras y 5 radares con una entrada de 448x800 pixeles y alcanza 6.5 FPS en una RTX 3090 con batch size 1. Esta publicado bajo licencia Apache 2.0 y esta orientado a investigacion en percepcion para conduccion autonoma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fusion camera-radar sobre Gaussian BEV con cabezas de deteccion 3D y tracking |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de percepcion, no de lenguaje) |
| Tipos de cuantizacion | no disponible (checkpoints en precision de entrenamiento, PyTorch 2.4.1 + CUDA 11.8) |
| Idiomas soportados | no aplica (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch checkpoint (`.ckpt` con `state_dict` unicamente, sin estado del optimizador) |

## Arquitectura y entrenamiento

GaussianMOT es un modelo de percepcion para conduccion autonoma que combina informacion de 6 camaras y 5 radares en una representacion Gaussian BEV. La arquitectura emplea Gaussian splatting para construir la vista cenital, sobre la que operan una cabeza de deteccion 3D y una cabeza de tracking. El checkpoint `fusion_warmstart.ckpt` contiene el modulo de fusion camera-radar sin la cabeza de tracking, lo que permite reutilizarlo como inicializacion (`warm_start_path`) para entrenamientos posteriores.

El entrenamiento se realizo sobre el dataset nuScenes. El modelo del paper corresponde al final de la 24a epoca de entrenamiento (checkpoint `gaussianmot_epoch23`). Existe un segundo checkpoint (`gaussianmot_retrained_epoch23`) que incorpora 24 epocas adicionales con dos correcciones en las etiquetas de entrenamiento, documentadas en el README del codigo como "Post-submission update". El entorno de construccion de los checkpoints es PyTorch 2.4.1 con CUDA 11.8 sobre una RTX 3090. No se especifican en la informacion disponible el numero de tokens, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO (no aplicables a este tipo de modelo).

Una particularidad tecnica es que el proceso de densificacion aplica desplazamientos aleatorios en inferencia, por lo que los resultados dependen de la semilla (`eval_seed`, por defecto 0) en el ultimo digito.

## Capacidades

- Deteccion 3D de objetos en escenas de conduccion autonoma sobre nuScenes.
- Seguimiento multiobjeto (MOT) con mantenimiento de identidades a lo largo de secuencias.
- Fusion de 6 camaras y 5 radares en una representacion Gaussian BEV.
- Estimacion de atributos de objetos: traslacion (mATE), escala (mASE), orientacion (mAOE), velocidad (mAVE) y atributos (mAAE).
- Regla de atributos configurable (`attr_rule=standard`) que etiqueta vehiculos a 0.2 m/s o menos como aparcados.
- Post-procesamiento ajustable mediante parametros de NMS circular (`nms_circle_radii`, `nms_rescale_factors`) y umbral de inicializacion del tracker (`init_score_thr`).
- No dispone de tool calling, capacidades de agente, razonamiento multi-paso ni capacidades multilingues, al no ser un modelo de lenguaje.

## Casos de uso

- Investigacion en percepcion para conduccion autonoma: el modelo sirve como base para experimentos de fusion camera-radar sobre nuScenes, con checkpoints listos para evaluar mediante `tools/evaluate.py` y comparar configuraciones de post-procesamiento.
- Deteccion 3D en tiempo casi real: con 6.5 FPS en una RTX 3090 y batch size 1, es adecuado para prototipos de percepcion en vehiculos o bancos de pruebas que no requieran tiempo real estricto.
- Seguimiento de objetos en secuencias: la cabeza de tracking permite mantener identidades de vehiculos y peatones a lo largo de frames, util para analisis de trayectorias y comportamiento en datasets de conduccion.
- Inicializacion de nuevos entrenamientos: el checkpoint `fusion_warmstart.ckpt` actua como `warm_start_path` para entrenar variantes del modelo sin partir de cero, reduciendo coste computacional.
- Estudio de representaciones Gaussian BEV: el modelo permite evaluar el rendimiento de Gaussian splatting frente a rejillas BEV clasicas en tareas de deteccion y tracking.
- Validacion de pipelines de fusion multimodal: util para comparar la contribucion de camaras y radares en escenarios de nuScenes con condiciones variadas.
- Reproduccion de resultados academicos: los SHA-256 publicados y los comandos de evaluacion permiten reproducir las cifras del paper y las post-submission con post-procesamiento ajustado.

## Benchmarks y rendimiento

Resultados en nuScenes val con semilla de inferencia 0. Modelo del paper con ajustes de evaluacion del paper (tablas I y II):

| Deteccion | Valor | Tracking | Valor |
|---|---|---|---|
| mAP | 35.0 | AMOTA | 0.348 |
| NDS | 42.5 | AMOTP | 1.31 |
| mATE | 0.539 | Recall | 0.411 |
| mASE | 0.307 | ID-S | 897 |
| mAOE | 0.681 | | |
| mAVE | 0.511 | | |
| mAAE | 0.465 | | |

Resultados post-submission (`attr_rule=standard`, post-procesamiento ajustado seleccionado sobre el split de validacion):

| Checkpoint | Post-proc. | mAP | NDS | mAOE | mAVE | AMOTA | AMOTP | Recall | ID-S |
|---|---|---|---|---|---|---|---|---|---|
| `gaussianmot_epoch23` | paper | 35.0 | 44.7 | 0.681 | 0.511 | 0.348 | 1.31 | 0.411 | 897 |
| `gaussianmot_epoch23` | tuned | 38.0 | 46.3 | 0.677 | 0.507 | 0.389 | 1.23 | 0.462 | 1084 |
| `gaussianmot_retrained_epoch23` | paper | 34.5 | 46.5 | 0.617 | 0.428 | 0.356 | 1.32 | 0.437 | 927 |
| `gaussianmot_retrained_epoch23` | tuned | 37.1 | 48.0 | 0.607 | 0.424 | 0.397 | 1.25 | 0.454 | 980 |

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos de referencia de nuScenes.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; los checkpoints ocupan entre 288 MB y 368 MB en disco, pero el consumo en GPU incluye el modelo completo y las activaciones de 6 camaras y 5 radares.
- GPU de referencia: RTX 3090 (entorno de entrenamiento y evaluacion documentado), con 6.5 FPS a batch size 1 y entrada 448x800.
- GPU recomendadas: RTX 3090 como minimo documentado; GPUs de mayor VRAM (A100, H100) no estan verificadas en la informacion disponible.
- Cabe en GPU consumer: si, al menos en RTX 3090 segun la model card.
- Opciones de despliegue: evaluacion mediante `tools/evaluate.py` del repositorio de codigo; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: 6.5 FPS en RTX 3090 con batch size 1.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de benchmarks de modelos comparables de deteccion 3D y tracking sobre nuScenes con fusion camera-radar y Gaussian BEV. Por tanto, la comparativa cuantitativa se indica como no disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GaussianMOT | no disponible | no aplica | Apache 2.0 | Hugging Face y GitHub |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de percepcion, no de lenguaje: no genera texto ni soporta conversacion, tool calling ni agentes.
- Entrenado exclusivamente sobre nuScenes: su generalizacion a otros datasets o dominios de sensores no esta documentada.
- Los resultados dependen de la semilla de evaluacion (`eval_seed`) en el ultimo digito debido a los desplazamientos aleatorios en la densificacion.
- El post-procesamiento ajustado se selecciono sobre el split de validacion, lo que puede introducir sobreajuste a esa particion.
- El modelo del paper y el reentrenado difieren en las etiquetas de entrenamiento; las cifras no son directamente intercambiables entre checkpoints.
- Rendimiento de 6.5 FPS en RTX 3090: insuficiente para tiempo real estricto en muchos sistemas de conduccion.
- No se documentan sesgos especificos, pero al entrenarse en nuScenes hereda los sesgos de distribucion de ese dataset (ciudades, condiciones meteorologicas y de iluminacion concretas).
- Riesgo de alucinacion no aplica en el sentido linguistico, pero si existe riesgo de detecciones falsas positivas o perdida de identidad en tracking (ID-S de 897 a 1084 segun configuracion).
- Licencia Apache 2.0: permite uso comercial, pero se recomienda verificar las condiciones de los datos de nuScenes subyacentes.

## Enlaces

- Hugging Face: https://huggingface.co/kimjunhan/GaussianMOT
- Codigo: https://github.com/KimJunHan/GaussianMOT
- Dataset: nuScenes (https://www.nuscenes.org/)
