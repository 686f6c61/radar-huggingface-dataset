# learner1119/gr00t-n1.7-posco-r2s-v6-grp-s015-l05-isaacphys-round-joint27-50k

## Resumen

`learner1119/gr00t-n1.7-posco-r2s-v6-grp-s015-l05-isaacphys-round-joint27-50k` es un checkpoint de politica de robot (policy) derivado de GR00T N1.7, el modelo fundacional de NVIDIA para robótica, afinado para una unica tarea de manipulacion: depositar un saggar redondo (recipiente ceramico) sobre una bandeja izquierda usando el brazo y la mano izquierdos. El autor, el usuario de Hugging Face `learner1119`, lo publica como artefacto de investigacion con 42,9 GB de pesos en formato safetensors.

Tecnicamente es un modelo de accion continua sobre 27 joints (7 del brazo + 20 de la mano) con horizonte de accion de 30 pasos, entrenado durante 50.000 pasos sobre una NVIDIA B200 con el VLM congelado y un learning rate de 1e-4. El entrenamiento combina datos de MuJoCo v6 con reejecucion en Isaac Sim PhysX y renderizado con domain randomization en Isaac Lab, lo que lo convierte en un ejemplo de pipeline sim-to-real para politicas de imitacion.

Su relevancia es acotada: no es un modelo de proposito general sino un checkpoint de tarea unica, sin licencia declarada y sin metricas publicadas, util como referencia para quien reproduzca experimentos de GR00T N1.7 con datos sinteticos y aumentacion de trayectorias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GR00T N1.7 (modelo fundacional de robotica de NVIDIA, base `nvidia/GR00T-N1.7-3B`, VLM congelado durante el afinado) |
| Parametros totales | 3B (modelo base); parametros del checkpoint afinado no disponibles |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de accion robotica, no de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Estado / accion | joint27: 7 joints del brazo activo + 20 joints de la mano activa, objetivos absolutos de joint |
| Horizonte de accion | 30 pasos |
| Entrenamiento | 50.000 pasos, lr 1e-4, batch 32, semilla 42, checkpoint cada 10.000 pasos, 1x NVIDIA B200 |
| Camaras | cabeza + muñeca activa (render Isaac DR) |

## Arquitectura y entrenamiento

El modelo parte de `nvidia/GR00T-N1.7-3B`, un modelo fundacional de robotica que combina un VLM con un modulo de generacion de acciones; en este afinado el VLM permanece congelado y solo se adapta la cabeza de accion. La configuracion usada es `gr00t_ffw_sh5_posco_task_joint27_h30_config.py` junto con un `modality.json` colocado en `meta/` del dataset, con horizonte de accion h=30.

Los datos proceden de tres fuentes combinadas: episodios MP v6 ejecutados con una banda gaussiana aleatoria alrededor de la trayectoria planificada (sigma 0,15 rad, length scale 0,5 s, con bandas lejana y cercana al agarre) donde la etiqueta es el comando ejecutado; los mismos comandos reejecutados en Isaac Sim PhysX (tomando estado y poses de objeto de ahi) y renderizados en Isaac Lab con domain randomization; y los episodios redondos de los layouts de entrenamiento compartidos (`meta/episodes.jsonl`, `real_episode`). Se reservan 10 layouts reales por tarea como conjunto de evaluacion. La accion es identica a la de los datos MuJoCo v6.

## Capacidades

- Generacion de acciones de manipulacion continua sobre 27 joints (brazo izquierdo de 7 joints y mano izquierda de 20 joints) con objetivos absolutos de joint.
- Politica de tarea unica: colocar el saggar redondo en la bandeja izquierda con brazo y mano izquierdos.
- Prediccion con horizonte de 30 pasos de accion.
- Entrada multimodal basada en imagenes de camara de cabeza y de muñeca activa.
- No dispone de generacion de texto, razonamiento, codigo, matematicas ni capacidades multilingues.
- No se documenta soporte de tool calling, agentes ni modos de pensamiento.

## Casos de uso

- Investigacion en imitacion robotica: reproducir el pipeline de afinado de GR00T N1.7 sobre datos sinteticos con aumentacion de trayectorias gaussianas y medir la transferencia a layouts reales reservados.
- Sim-to-real en manipulacion de precision: usar el checkpoint como linea base para evaluar cuanto ayuda el domain randomization de Isaac Lab frente a entrenar solo con MuJoCo.
- Generacion de datos sinteticos de agarre: emplear la politica para rodar episodios en Isaac Sim PhysX y ampliar el dataset con nuevas trayectorias etiquetadas.
- Estudio de robustez a perturbaciones: la banda gaussiana (sigma 0,15 rad, length scale 0,5 s) permite analizar la sensibilidad de la politica a desviaciones respecto a la trayectoria planificada.
- Comparativa de configuraciones de horizonte: al fijar h=30 con VLM congelado, sirve para comparar horizontes y tasas de aprendizaje en la misma tarea.
- Docencia y formacion en robotica: ejemplo reproducible de politica de tarea unica con separacion clara entre estado, accion y observaciones de camara.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona 10 layouts reales por tarea reservados como held-out, pero no reporta tasas de exito ni metricas de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repo ocupa 42,9 GB en safetensors, lo que sugiere pesos en precision alta (posiblemente bf16/fp32 con varios componentes); no se especifica el desglose.
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA B200; para inferencia no se indica hardware objetivo.
- Cabe en GPU consumer: no disponible; el tamano del repo (42,9 GB) excede la VRAM de la mayoria de GPU consumer, por lo que previsiblemente requiere GPU de datacenter o cuantizacion no documentada.
- Opciones de despliegue: no disponibles en la informacion proporcionada (no se mencionan vLLM, llama.cpp, Ollama ni TGI; al ser una politica robotica, el despliegue tipico seria via el stack de GR00T/Isaac).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (`gr00t-n1.7-posco-...-joint27-50k`) | 3B (base) | no disponible | no disponible | no disponible | Hugging Face, 0 descargas |
| `nvidia/GR00T-N1.7-3B` (base) | 3B | no disponible | no disponible | no disponible en la informacion | Hugging Face (referenciado en la model card) |
| Otros checkpoints de tarea unica de GR00T N1.7 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar rendimiento con alternativas de la misma tarea.

## Limitaciones y advertencias

- Modelo de tarea unica: no generaliza a otras tareas, objetos ni brazos; la politica esta especializada en el saggar redondo y la bandeja izquierda.
- Sin licencia declarada: no se especifican condiciones de uso comercial; debe tratarse como uso incierto hasta que el autor la defina.
- Sin metricas de evaluacion publicadas: no hay tasas de exito en los 10 layouts reales reservados ni en simulacion.
- Riesgo de sobreajuste al simulador: aunque se usa domain randomization en Isaac Lab, no se documenta la brecha sim-to-real.
- Dependencia fuerte del pipeline: requiere `modality.json`, la configuracion `gr00t_ffw_sh5_posco_task_joint27_h30_config.py` y el formato de observaciones (camara de cabeza y muñeca) para funcionar.
- Repo de 42,9 GB: coste de almacenamiento y descarga elevado; no se documentan versiones cuantizadas.
- Sin informacion sobre sesgos, idiomas ni comportamiento fuera de distribucion.
- Checkpoint intermedio de una serie (paso 50.000 de 50.000, con checkpoints cada 10.000): no hay garantia de que sea el mejor de la serie.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-posco-r2s-v6-grp-s015-l05-isaacphys-round-joint27-50k
- Modelo base referenciado: https://huggingface.co/nvidia/GR00T-N1.7-3B
