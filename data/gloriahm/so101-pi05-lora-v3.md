# gloriaHM/so101-pi05-lora-v3

## Resumen

`gloriaHM/so101-pi05-lora-v3` es un adaptador LoRA (PEFT) sobre el modelo base `lerobot/pi05_base`, un modelo de vision-lenguaje-accion (VLA) orientado a robotica. Lo publica el usuario `gloriaHM` en Hugging Face bajo licencia Apache 2.0 y se distribuye con la libreria LeRobot. El adaptador se entrena sobre el dataset propio `gloriaHM/so101-pi05-datacentric-v3`, compuesto por 196 episodios de una tarea de pick-and-place con el brazo robotico SO-101 y dos camaras.

El adaptador anade 7,55 millones de parametros entrenables (0,18 % del total del modelo base) con configuracion LoRA `r=16, alpha=32, dropout=0.05`, entrenados durante 5,0 epocas (24.395 pasos, `batch_size=8`, decaimiento coseno de `1.5e-5` a `2.5e-6`) en una RTX 4090 de 24 GB. Su relevancia radica en que demuestra una mejora medible en tareas de manipulacion real (incremento de 12,1 puntos porcentuales en exito de agarre y eliminacion de bloqueos largos) con un coste de entrenamiento muy bajo, lo que lo convierte en un ejemplo practico de ajuste fino eficiente de un VLA para un brazo robotico concreto.

El repositorio ocupa aproximadamente 0,1 GB y no registra descargas ni likes en el momento de la consulta. La model card documenta evaluaciones en robot real (A/B cerrado, N=45) y evaluaciones offline sobre episodios no vistos (N=586).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre el modelo VLA `lerobot/pi05_base`; la arquitectura interna del modelo base no se detalla en la informacion disponible |
| Parametros totales | 7,55 M entrenables en el adaptador (0,18 % del modelo base); total del modelo base no disponible |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el modelo procesa instrucciones en lenguaje natural; la model card muestra ejemplos en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA, libreria LeRobot) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 16 (`alpha=32`, `dropout=0.05`) acoplado a `lerobot/pi05_base`, un modelo de tipo VLA (vision-lenguaje-accion) que combina observaciones visuales de dos camaras e instrucciones en lenguaje natural para predecir acciones del brazo SO-101. El adaptador entrena 7,55 M de parametros, un 0,18 % del total, lo que permite ajustar el modelo base a una tarea concreta con un coste computacional minimo.

El entrenamiento se realizo sobre el dataset `gloriaHM/so101-pi05-datacentric-v3`: 196 episodios de pick-and-place con dos camaras, de los cuales 174 se usaron para entrenamiento y el resto para validacion. Se ejecutaron 5,0 epocas (24.395 pasos) con `batch_size=8` y una tasa de aprendizaje con decaimiento coseno de `1.5e-5` a `2.5e-6`, en una GPU RTX 4090 de 24 GB. Un detalle tecnico relevante es la normalizacion: los archivos `safetensors` de preprocesado y postprocesado almacenan los percentiles 2 y 98 calculados solo sobre los episodios de entrenamiento (sin fuga de validacion) en las claves `q01` y `q99` que LeRobot espera, para preservar gradientes en rangos medios de las articulaciones y cubrir rotaciones ampliadas de `wrist_roll` (de -26,6 grados a +63,9 grados). La model card recomienda usar directamente los `policy_preprocessor` y `policy_postprocessor` incluidos para una desnormalizacion exacta.

## Capacidades

- Control de un brazo robotico SO-101 mediante instrucciones en lenguaje natural y observaciones de dos camaras (modelo VLA).
- Ejecucion de tareas de pick-and-place con objetos concretos (osito de peluche y caracol en la evaluacion).
- Generalizacion zero-shot a parafrasis no vistas: la model card reporta 4/4 de exito en objetivo y agarre con sinonimos y atributos visuales no presentes en entrenamiento (por ejemplo, "Place the stuffed animal with black ears into the box").
- Inferencia en bucle cerrado a 30 Hz con `exec_steps=12`.
- Normalizacion por cuantiles embebida en los preprocesadores incluidos.
- No se documentan capacidades de tool calling, agentes, matemáticas, codigo ni vision generica mas alla de la percepcion necesaria para el control robotico.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Automatizacion de pick-and-place en laboratorio: el adaptador ejecuta la tarea de recoger un objeto y depositarlo en una caja con un 63,6 % de exito completo (14/22) en evaluacion real, lo que lo hace adecuado para prototipos de manipulacion controlada donde se acepta intervencion humana ocasional.
- Investigacion en ajuste fino eficiente de VLA: sirve como referencia reproducible para aplicar LoRA a `lerobot/pi05_base` con 7,55 M de parametros entrenables en una unica RTX 4090, reduciendo el coste frente a un fine-tuning completo.
- Evaluacion de robustez a parafrasis: el modelo mantiene 7/8 aciertos de objetivo con instrucciones sinonimas no vistas, por lo que es util para estudiar generalizacion linguistica en robotica.
- Benchmarking de normalizacion en LeRobot: el truco de almacenar `q02/q98` en las claves `q01/q99` es un caso practico para quienes necesitan rangos articulares ajustados sin fuga de validacion.
- Integracion en pipelines de robotica con LeRobot: el adaptador se carga con la libreria LeRobot y los preprocesadores incluidos, lo que facilita su despliegue en entornos de investigacion que ya usan ese ecosistema.
- Comparativa A/B de politicas: la model card documenta una evaluacion emparejada cerrada (N=45) frente al baseline V0, util como plantilla metodologica para comparar checkpoints de una misma politica.
- Eliminacion de bloqueos en ejecucion: el adaptador reduce la latencia de arranque de 20 a 8 pasos (mediana) y elimina los bloqueos de 30 pasos o mas (de 26,1 % a 0 %), lo que lo hace apto para despliegues donde los parones son criticos.

## Benchmarks y rendimiento

Evaluacion en robot real, bucle cerrado emparejado (`exec_steps=12`, 30 Hz, N=45):

| Metrica | V0 baseline (N=23) | V3 LoRA (N=22) | Delta |
|---|---:|---:|---:|
| Objetivo correcto (>=1) | 100,0 % (23/23) | 100,0 % (22/22) | — |
| Exito de agarre (>=2) | 65,2 % (15/23) | 77,3 % (17/22) | +12,1 pp |
| Exito de caja (>=3) | 52,2 % (12/23) | 63,6 % (14/22) | +11,4 pp |
| Latencia de arranque (mediana / max) | 20,0 / 53 pasos | 8,0 / 14 pasos | 2,6x mas rapido |
| Bloqueos largos (>=30 pasos) | 26,1 % (6/23) | 0,0 % (0/22) | Eliminados |

Desglose por bucket de exito de caja: `bear/std` 40 % (agarre 80 %), `bear/swap` 50 %, `snail/std` 60 %, `snail/swap` 100 % (6/6).

Evaluacion offline sobre 10 episodios fisicamente no vistos (4 buckets, N=586):

| Metrica | V0 | V2 | V3 | Delta V3 vs V0 |
|---|---:|---:|---:|---:|
| Exec-12 MAE | 3,010 grados | 2,892 grados | 2,568 grados | -14,7 % |
| Grasp-12 wrist_roll MAE | 2,692 grados | — | 2,036 grados | -24,4 % |
| Grasp-12 gripper MAE | 5,115 grados | — | 3,980 grados | -22,2 % |

Generalizacion zero-shot a lenguaje no visto (N=8): 4/4 objetivo (100 %), 4/4 agarre (100 %), 3/4 caja (75 %) con parafrasis sin palabras de entrenamiento; en conjunto, 7/8 objetivo (87,5 %) y 6/8 agarre (75,0 %).

## Requisitos de hardware

- Entrenamiento: se realizo en una RTX 4090 de 24 GB, con `batch_size=8` y 24.395 pasos, lo que indica que el ajuste LoRA cabe en GPU de consumo.
- VRAM de inferencia: no disponible de forma explicita; el adaptador ocupa unos 0,1 GB en disco, pero la VRAM total depende del modelo base `lerobot/pi05_base` y del numero de camaras y observaciones.
- GPU recomendadas: RTX 4090 (24 GB) validada para entrenamiento; para inferencia en tiempo real a 30 Hz no se detalla el hardware empleado.
- Cabe en GPU de consumo: si, al menos para entrenamiento en RTX 4090; no se confirma para tarjetas de menor VRAM.
- Opciones de despliegue: libreria LeRobot con los `policy_preprocessor` y `policy_postprocessor` incluidos; no se documentan opciones como vLLM, llama.cpp, Ollama o TGI (no aplicables a un VLA de robotica).
- Latencia y throughput: inferencia en bucle cerrado a 30 Hz con `exec_steps=12`; latencia de arranque mediana de 8 pasos (maximo 14) en la evaluacion V3.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros entrenables | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `gloriaHM/so101-pi05-lora-v3` | Adaptador LoRA sobre VLA | 7,55 M (0,18 %) | No disponible | Exito de caja 63,6 % en robot real (N=22) | Apache 2.0 | Hugging Face, 0 descargas |
| `lerobot/pi05_base` | VLA base | No disponible | No disponible | Baseline V0: exito de caja 52,2 % (N=23) | No disponible | Hugging Face (referenciado como base) |
| `gloriaHM/so101-pi05-lora-v2` | Adaptador LoRA (version previa) | No disponible | No disponible | Exec-12 MAE 2,892 grados (offline) | No disponible | Referenciado en la model card |

No se han identificado otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador esta especializado en una unica tarea (pick-and-place con SO-101 y dos objetos concretos: osito y caracol); no se documenta su comportamiento fuera de ese dominio.
- El exito completo de la tarea en robot real es del 63,6 % (14/22), por lo que un 36,4 % de los intentos no completa el ciclo; requiere supervision o recuperacion de errores en produccion.
- La normalizacion utiliza percentiles `q02/q98` almacenados en las claves `q01/q99` de LeRobot; usar los preprocesadores incluidos es obligatorio para una desnormalizacion correcta, y omitirlos puede degradar las acciones.
- La generalizacion linguistica se evaluo con solo 8 prompts no vistos; la muestra es pequena y no permite garantizar robustez a parafrasis arbitrarias.
- No se documentan sesgos, riesgos de alucinacion en el sentido de modelos de lenguaje, ni limitaciones de contexto o idioma; el modelo no es un generador de texto general.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base `lerobot/pi05_base` tiene licencia no disponible en la informacion proporcionada, por lo que conviene verificar sus terminos antes de un despliegue comercial.
- El repositorio no registra descargas ni likes, y la model card no incluye informacion sobre cuantizacion, latencia en hardware distinto de la RTX 4090 ni requisitos de VRAM de inferencia.
- La fecha de creacion del repositorio (2026-12-15) es posterior a la fecha actual habitual de consulta; conviene verificar la vigencia de los artefactos antes de reutilizarlos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gloriaHM/so101-pi05-lora-v3
- Dataset de entrenamiento: https://huggingface.co/datasets/gloriaHM/so101-pi05-datacentric-v3
- Modelo base: https://huggingface.co/lerobot/pi05_base
