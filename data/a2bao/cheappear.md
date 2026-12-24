# A2bao/CheapPEAR

## Resumen

CheapPEAR (tambien denominado UniGAV-Ω) es un agente robotico de proposito general para manipulacion, desarrollado por el usuario A2bao y publicado en Hugging Face. Se construye sobre un VLM congelado de 500M de parametros (`SmolVLM-500M-Instruct`, cuantizado en 4-bit NF4) al que se acoplan tres cabezas ligeras entrenables: una cabeza de *grounding* que predice puntos 3D de objeto y objetivo, una cabeza planificadora que genera un programa corto sobre un vocabulario compartido de primitivas y una cabeza de parametros que estima offsets de agarre/liberacion, altura de elevacion, direccion de aproximacion, vector de movimiento y orientacion de agarre. El objetivo es "entrenar una vez, ejecutar en todo": un unico checkpoint sirve para las cuatro suites de LIBERO (Spatial, Object, Goal y LIBERO-10) sin consultas de tablas por tarea ni poses privilegiadas del simulador.

El modelo es relevante ahora porque demuestra que un VLM pequeno congelado (500M) puede actuar como interfaz geometrico-simbolica para un robot, delegando la ejecucion en una biblioteca de primitivas OSC-goal y manteniendo el bucle de verificacion basado unicamente en `gripper qpos` y pose del efector final. Los resultados publicados en la model card son honestos y de prototipo de investigacion (49/80 episodios exitosos en el protocolo fijo de 10 tareas por suite con 2 demos), y el autor declara explicitamente que no reclama estado del arte en LIBERO.

El repositorio ocupa 0,2 GB, no tiene descargas ni likes, fue creado el 24 de diciembre de 2026 y no declara licencia, idiomas ni pipeline en los metadatos de Hugging Face. Toda la informacion tecnica detallada proviene de la model card y de los documentos y resultados referenciados en ella.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM congelado `SmolVLM-500M-Instruct` (4-bit NF4) + tres cabezas ligeras entrenables (grounding, planner, parametros) + biblioteca de primitivas OSC-goal |
| Parametros totales | Base VLM de 500M; parametros de las cabezas no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit NF4 para el VLM base; cuantizaciones adicionales no disponibles |
| Idiomas soportados | No disponibles en los metadatos (instrucciones de tarea en LIBERO) |
| Licencia | No disponible |
| Formato de pesos | `runs/unified_heads.pt` (PyTorch); formatos adicionales no disponibles |

## Arquitectura y entrenamiento

UniGAV-Ω combina un VLM congelado (`SmolVLM-500M-Instruct` en 4-bit NF4) con tres cabezas entrenadas de forma separada: la cabeza de grounding predice puntos 3D para hasta tres slots de objeto/objetivo; la cabeza planificadora emite un programa corto sobre un vocabulario de primitivas compartido; y la cabeza de parametros estima offsets de agarre y liberacion, altura de elevacion, direccion de aproximacion y orientacion del agarre. La ejecucion la realiza una biblioteca de primitivas OSC-goal, y un verificador lee unicamente `gripper qpos` y la pose del efector final. No hay consulta a un banco de affordances, ni tablas de calibracion por tarea, ni programa oracle, ni poses de objetos del simulador en la ruta de test.

El entrenamiento se realiza sobre demostraciones de LIBERO. El protocolo held-out fija 10 tareas por suite y 2 demostraciones por tarea (ids `48` y `49`) declaradas antes de cualquier rollout. El entrenamiento de cuatro suites usa un unico checkpoint (`runs/unified_heads.pt`). El autor detalla dos mejoras no privilegiadas anadidas tras el baseline V17: un descenso por contacto con fixture en OPEN/CLOSE/GRASP_HANDLE (utilizando solo propiocepcion) y un reintento final de agarre lateral cuando el descenso vertical se atasca mas de 2 cm por encima del suelo previsto. El informe menciona que el repositorio incluye papers en ingles y chino, referencias y figuras de auditoria de cabezas.

## Capacidades

- Prediccion de puntos 3D de objetivo y objeto (hasta tres slots) para tareas de manipulacion.
- Planificacion simbolica: genera un programa corto sobre un vocabulario de primitivas OSC-goal compartido.
- Prediccion de parametros de bajo nivel: offsets de agarre/liberacion, altura de elevacion, direccion de aproximacion, vector de movimiento y orientacion del agarre.
- Ejecucion de tareas de manipulacion robotica en LIBERO-Spatial, LIBERO-Object, LIBERO-Goal y LIBERO-10 (horizonte largo) con un unico checkpoint.
- Verificacion del exito basada en propiocepcion: leer `gripper qpos` y la pose del efector final.
- Recuperacion de fallos en ejecucion (tasa de recuperacion reportada del 67,6 %).
- Capacidad multilingue: no disponible.
- Tool calling / function calling: no disponible como capacidad de un LLM convencional; la interaccion con el entorno es a traves de la biblioteca de primitivas.
- Modo thinking o similar: no disponible.

## Casos de uso

- Manipulacion robotica de proposito general en entornos LIBERO: el unico checkpoint `runs/unified_heads.pt` ejecuta las cuatro suites (Spatial, Object, Goal, LIBERO-10) sin cambios por tarea, lo que permite desplegar un agente sin reentrenamiento por escenario.
- Recuperacion de agarres fallidos en produccion robotica: la cabeza de parametros y el reintento de agarre lateral permiten recuperar intentos cuando el descenso vertical se bloquea (por ejemplo, por el borde de un cajon o armario), con una tasa de recuperacion publicada del 67,6 %.
- Investigacion en VLM aplicado a robotica con recursos limitados: al congelar un VLM de 500M en 4-bit NF4, el coste de entrenamiento se concentra en las tres cabezas ligeras, lo que reduce requisitos de GPU frente a ajustar un VLM grande.
- Benchmark y reproduccion de agentes robotico-visuales: el protocolo fijo (10 tareas por suite, demostraciones 48/49, semilla fijada con `env.seed(0)`) y los resultados publicados en el repositorio permiten replicar y comparar con ACT y Diffusion Policy bajo el mismo presupuesto de 1000 pasos.
- Auditoria de agentes de robotica: el diseno no privilegiado (sin banco de affordances, sin tablas de calibracion, sin pose oracle del objeto) permite auditar cada senal que entra en la decision del agente, algo relevante para validacion de sistemas robóticos.
- Planificacion a nivel de tarea en simulacion: la cabeza planificadora logra un 95,0 % de exactitud offline en el programa oracle de las tareas held-out, util para generar secuencias de primitivas antes de ejecutar en el entorno fisico o simulado.
- Investigacion en interfaces geometria-lenguaje para robotica: la descomposicion en grounding, planificacion y parametros facilita experimentos para aislar el error de cada componente (objeto L2, objetivo L2, orientacion geodesica, etc.).
- Prototipado de agentes con modelos de 500M: el resultado de R4 `uni-robot-agent` con proveedor local de 500M (0/4 sin llamadas a herramientas) sirve como evidencia de los limites de agentes basados en modelo pequeno frente al enfoque de cabezas acopladas.

## Benchmarks y rendimiento

Resultados principales en el protocolo held-out fijo (10 tareas por suite, 2 demos por tarea, ids 48 y 49):

| Suite | A: entrenamiento solo Spatial | B: entrenamiento cuatro suites (principal) |
|---|---:|---:|
| LIBERO-Spatial | 9/20 | 15/20 |
| LIBERO-Object | 0/20 | 17/20 |
| LIBERO-Goal | 0/20 | 12/20 |
| LIBERO-10 (horizonte largo) | 0/20 | 5/20 |
| Total | 9/80 (11,3 %) | 49/80 (61,3 %) |

Metricas offline held-out del run principal: exactitud de programa exacto del planificador 95,0 %, L2 de objeto en grounding 20,7 mm, L2 de objetivo 14,1 mm, tasa de recuperacion 67,6 %, duracion media de episodio 13,5 s.

Diagnosticos a nivel de cabeza tras la mejora V4: L2 de objeto en grounding 22,7 mm, L2 de objetivo 16,5 mm, MAE de coordenadas 9,4 mm, L2 de offset de liberacion 34,7 mm, error absoluto de elevacion 16,7 mm, geodesica de orientacion 0,0070 rad.

Comparativa con baselines en LIBERO-Spatial bajo el mismo protocolo (10 tareas, demos 48/49, observaciones 128 px, 1000 pasos):

| Metodo | Exito en Spatial | Notas |
|---|---:|---|
| UniGAV-Ω V17 (un unico checkpoint) | 15/20 (75 %) | sin lookups, cubre tambien las otras tres suites |
| ACT (checkpoint por tarea, 8k pasos) | 15/20 (75 %) | ResNet18 + CVAE + transformer |
| Diffusion Policy (checkpoint por tarea, 24k pasos) | 17/20 (85 %) | DDPM + U-Net 1D + FiLM, DDIM-20 |
| R4 `uni-robot-agent` + proveedor local 500M | 0/4 | el modelo de 500M no emite llamadas a herramientas |

El autor indica que las cifras de V4 de 38/80 provenian de ejecuciones con fallos por OOM del subproceso VLM contados como fallos; al re-ejecutar el mismo checkpoint V4 bajo el evaluador identico se obtienen 45-46/80. Emparejando los 80 episodios fijos, V17 gana 3, pierde 2 y comparte 44 exitos y 31 fallos, una diferencia de aproximadamente +1 episodio, dentro del ruido de +-1-2 episodios con la semilla fijada. Tambien se reporta que un ensamblado a 3 semillas de V4 mejoro los diagnosticos offline pero solo alcanzo 28/ (valor truncado en la model card).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el VLM base tiene 500M de parametros y se carga en 4-bit NF4 (en torno a 0,3-0,5 GB en pesos, mas overhead de activaciones y el servidor de inferencia; estimacion orientativa, no publicada).
- GPU recomendadas: no disponible; no se especifican modelos concretos en la documentacion.
- Compatibilidad con GPU de consumo: no disponible de forma explicita; el tamano del VLM base en 4-bit apunta a que cabe en GPU de consumo, pero no hay confirmacion publicada.
- Opciones de despliegue: el repositorio referenciado usa PyTorch y un subproceso VLM (`VLM-subprocess`), con evaluador MuJoCo/LIBERO y checkpoints `.pt`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la model card reporta una duracion media de episodio de 13,5 s en el run principal, sin desglose por componente ni throughput medido.
- Otros requisitos: MuJoCo con entorno LIBERO para la parte de simulacion; el autor documenta problemas de OOM en el subproceso VLM en versiones anteriores del evaluador.

## Comparativa con modelos similares

| Modelo | Enfoque | Parametros | Contexto | Rendimiento LIBERO-Spatial | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| UniGAV-Ω / CheapPEAR (este) | VLM congelado + 3 cabezas + primitivas OSC | 500M (base) | no disponible | 15/20; 49/80 total | no disponible | repo de 0,2 GB, 0 descargas, 0 likes |
| ACT | Checkpoint por tarea, ResNet18 + CVAE + transformer | no disponible | no aplica | 15/20 | no disponible en la documentacion | baseline implementado en el repositorio |
| Diffusion Policy | Checkpoint por tarea, DDPM + U-Net 1D + FiLM | no disponible | no aplica | 17/20 | no disponible en la documentacion | baseline implementado en el repositorio |
| R4 `uni-robot-agent` + proveedor local 500M | Agente basado en herramientas con LLM/VLM de 500M | 500M | no disponible | 0/4 | no disponible en la documentacion | baseline referenciado |

La comparativa es parcial: ACT y Diffusion Policy se ejecutan con un checkpoint especifico por tarea y solo se evaluan en Spatial, mientras que UniGAV-Ω usa un unico checkpoint que cubre las cuatro suites. No se dispone de datos de benchmarks de otros modelos comparables fuera del material publicado en la model card.

## Limitaciones y advertencias

- Los propios resultados son de prototipo de investigacion; el autor declara que no reclama estado del arte en LIBERO.
- Rendimiento modesto en tareas de horizonte largo: LIBERO-10 solo alcanza 5/20 episodios exitosos.
- Los cambios de V17 sobre V4 estan dentro del ruido de +-1-2 episodios con la semilla fijada; no se reportan como mejora significativa.
- Riesgo de memorizacion: la cabeza de grounding muestra un L2 de objeto de 0,1 mm en entrenamiento frente a 22,7 mm en held-out en la version V4.
- La reproducibilidad depende de la semilla: el RNG de MuJoCo no forma parte de `qpos`, por lo que estados guardados identicos divergieron tras los primeros pasos; tres repeticiones de V17 dieron 47/45/47 y un episodio exitoso solo en 1 de 5 re-ejecuciones hasta fijar `env.seed(0)`.
- Dependencia de un entorno de simulacion concreto (MuJoCo/LIBERO) y de una biblioteca de primitivas OSC-goal compartida; no hay evidencia publicada de transferencia a robots reales.
- La verificacion del exito se basa solo en `gripper qpos` y pose del efector final; no se ha validado con sensores externos.
- La model card no declara licencia; el uso comercial y la redistribucion deben considerarse no autorizados hasta confirmacion del autor.
- No se declaran idiomas soportados ni pipeline en los metadatos de Hugging Face.
- La cuantizacion 4-bit NF4 del VLM base puede introducir degradacion no cuantificada en la model card.
- La model card menciona de forma truncada que el ensamblado V4 a 3 semillas solo alcanzo 28/ (el numero final aparece cortado en el texto disponible).
- Se documentan fallos previos por OOM del subproceso VLM que inflaban las cifras de fallo en versiones antiguas del evaluador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/A2bao/CheapPEAR
- Paper en chino (referenciado en la model card): `docs/paper_unigav_omega_zh.md` / `.html` / `.pdf`, titulado "UniGAV-Ω：面向可部署、可审计机器人使用的冻结 500M VLM 几何–原语接口"
- Paper en ingles: `docs/paper_final.md` / `.html` / `.pdf`
- Presentacion del informe: `report/UniGAV_Omega_Report.pptx` / `.pdf` (19 diapositivas)
- Figuras: `figures/pipeline_unified.png`, `figures/unigav_main_results.png`, `figures/unigav_stage_ledger.png`, `figures/unigav_head_audit.png`
- Referencias: `docs/references_final.md`, `docs/references.bib`, `docs/references_pdf/`
- Resultados y evaluaciones: `runs/eval_main_*.json`, `runs/seeded_comparison.json`, `runs/baseline_results.json`
- Protocolo de baselines: `docs/baseline_protocol.md`, `docs/baseline_results.md`
- No se han encontrado URLs externas adicionales (paper, blog, repo o demo) mas alla del enlace de Hugging Face y las rutas internas citadas en la model card.
