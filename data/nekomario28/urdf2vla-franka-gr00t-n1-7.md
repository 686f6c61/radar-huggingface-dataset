# nekomario28/urdf2vla-franka-gr00t-n1.7

## Resumen
`urdf2vla-franka-gr00t-n1.7` es un ajuste fino de la politica robotica NVIDIA Isaac GR00T N1.7 sobre el modelo base `nvidia/GR00T-N1.7-DROID`, orientado a tareas de pick & place con un brazo Franka Emika Panda en NVIDIA Isaac Sim (Isaac Lab Arena). Lo publica el usuario nekomario28 y forma parte del flujo de trabajo de la herramienta urdf2vla, que genera el proyecto de simulacion, la interfaz de modalidad y los scripts de evaluacion.

El modelo resuelve el problema de trasladar una politica VLA (vision-language-action) generica a un robot concreto: en este caso un brazo de 7 grados de libertad con pinza Franka Hand, tres camaras de 256x256 y un espacio de estado/accion de 8 dimensiones (7 articulaciones mas el escalar de la pinza). Se entrenó exclusivamente con 50 demostraciones scriptadas (10.792 frames a 20 Hz) recogidas en simulacion, ajustando solo el projector y la cabeza de accion de difusion mientras el LLM y el encoder de vision permanecen congelados.

Es relevante ahora porque demuestra un ciclo completo y reproducible de calibracion de un VLA para un robot nuevo con hardware modesto (una L40S, menos de tres horas de entrenamiento) y porque publica una evaluacion cuantitativa en simulacion: 19 de 20 episodios exitosos. No obstante, el modelo tiene cero descargas y cero likes en el Hub en el momento de la consulta, por lo que debe considerarse un artefacto experimental de un solo autor y no una politica validada en hardware real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA derivada de NVIDIA Isaac GR00T N1.7 (base `nvidia/GR00T-N1.7-DROID`): encoder de vision, LLM congelado, projector y cabeza de accion de difusion |
| Parametros totales | 3.144.016.000 (3,14 B) segun metadatos del Hub |
| Parametros activos | No disponible (no se indica que el modelo sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; los pesos publicados estan en safetensors |
| Idiomas soportados | No disponibles |
| Licencia | `nvidia-open-model-license` (etiquetada como "other" en el Hub) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura de NVIDIA Isaac GR00T N1.7: un VLA que combina un encoder visual, un modelo de lenguaje y una cabeza de accion generativa de tipo difusion. En este ajuste fino se congelan tanto el LLM como el encoder de vision y se entrena unicamente el projector multimodal y la cabeza de accion de difusion, lo que reduce el coste de adaptacion a un robot nuevo a un par de horas de GPU.

El entrenamiento utilizo el dataset `nekomario28/urdf2vla-franka-pickplace`, con 50 demostraciones scriptadas y 10.792 frames capturados a 20 Hz. Las observaciones incluyen tres camaras (`wrist_cam`, `left_cam`, `right_cam`) de 256x256 píxeles, y el estado y la accion se representan en 8 dimensiones (`panda_joint1` a `panda_joint7` mas `main_gripper.scalar`). Se ejecutaron 10.000 pasos de entrenamiento con batch global de 32 en una unica NVIDIA L40S, con una duracion aproximada de 2 h 45 min. La pose inicial (`default_pose`) esta fijada a `panda_joint1=0.0`, `panda_joint2=-0.7854`, `panda_joint3=0.0`, `panda_joint4=-2.3562`, `panda_joint5=0.0`, `panda_joint6=1.5708`, `panda_joint7=0.7854`. No se reporta el uso de RLHF, DPO ni otros metodos de ajuste por preferencias, algo esperable en una politica de control de bajo nivel.

## Capacidades
- Generacion de acciones de control continuas de 8 dimensiones (7 articulaciones del brazo Franka Panda mas apertura/cierre de la pinza) condicionadas a observaciones visuales y de estado.
- Percepcion visual multimodal con tres camaras simultaneas (muñeca, izquierda y derecha) a 256x256.
- Ejecucion de tareas pick & place en Isaac Sim sobre cuatro categorias de objeto evaluadas: `apple`, `color_cube`, `lime` y `pear`.
- Generalizacion a objeto aleatorio y pose inicial aleatoria por episodio, segun la configuracion de evaluacion declarada.
- Integracion con el pipeline urdf2vla para importar el robot, configurar camaras y tarea, lanzar la simulacion y evaluar la politica.
- No se declaran capacidades de tool calling, funcion calling, razonamiento multi-paso, agentes, dialogo multilingue, audio ni vision generalista fuera del contexto de control robotico.

## Casos de uso
- Evaluacion de politicas VLA en simulacion: usar `urdf2vla evaluate_vla` con el modelo y 20 episodios para medir tasa de exito y longitud de episodio antes de comprometer hardware; el propio autor reporta 19/20 en esta configuracion.
- Prototipado de pick & place para un brazo Franka Panda: partir de esta politica como linea base y sustituir el dataset por demostraciones propias del laboratorio manteniendo el pipeline de modalidad.
- Calibracion de un pipeline urdf2vla para un robot nuevo: el repositorio incluye `urdf2vla_modality_franka.py`, que sirve de plantilla para mapear articulaciones, camaras y acciones de otros manipuladores.
- Generacion de datos sinteticos y teleoperacion en Isaac Sim: los comandos `setup_teleoperation` y `launch_sim` permiten capturar demostraciones scriptadas o teleoperadas con el mismo formato que consumio el entrenamiento (50 demos, 10.792 frames a 20 Hz).
- Estudio de ajuste eficiente de VLA: el ajuste congela LLM y encoder visual y solo entrena projector y cabeza de difusion, lo que lo convierte en un caso reproducible de adaptacion con una sola GPU L40S en menos de tres horas.
- Analisis de fallos de agarre: el desglose por objeto del autor (con un `missed_grasp` en `pear`) sirve como punto de partida para diagnosticar errores de grasp en funcion de geometria y pose inicial.

## Benchmarks y rendimiento
Los unicos datos de evaluacion disponibles son los publicados por el autor en simulacion (Isaac Sim, `execution_horizon=16`, objeto y pose inicial aleatorios por episodio):

| Metrica | Resultado |
|---|---|
| Exito global | 19 / 20 (95 %) |
| `apple` | 5 / 5 |
| `color_cube` | 7 / 7 |
| `lime` | 3 / 3 |
| `pear` | 4 / 5 (1 `missed_grasp`) |
| Longitud mediana de episodio (exitos) | 195 pasos (9,75 s a 20 Hz) |
| Distancia final mediana al objetivo | 23,3 mm |
| `release_check` previo a evaluacion | 10 / 10 (100 %) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K ni equivalentes de robotica como LIBERO o RoboArena) en la informacion disponible, ni comparaciones con otras politicas.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; con 3,14 B parametros en safetensors (repo de 12,6 GB) y sin cuantizaciones publicadas, la carga en precision de entrenamiento requiere del orden de decenas de GB, aunque el modelo base GR00T N1.7 suele ejecutarse en GPUs de datacenter.
- GPU de entrenamiento utilizada: 1x NVIDIA L40S, 2 h 45 min para 10.000 pasos con batch global 32.
- GPU recomendadas: no disponibles en la informacion; por el perfil de entrenamiento, GPUs de datacenter tipo L40S, A100 o H100 son el entorno natural de ejecucion.
- Cabe en GPU de consumo: no disponible; no se publican pesos GGUF ni cuantizaciones que permitan estimar un despliegue en RTX 4090 o similar.
- Opciones de despliegue: el flujo documentado es urdf2vla sobre Isaac Sim / Isaac Lab Arena; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican directamente a una cabeza de accion de difusion.
- Latencia y throughput: no disponibles; el dato mas cercano es la duracion mediana de episodio exitoso, 195 pasos a 20 Hz (9,75 s) con `execution_horizon=16`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `nekomario28/urdf2vla-franka-gr00t-n1.7` | 3,14 B | No disponible | 19/20 en pick & place Franka en Isaac Sim (evaluacion del autor) | NVIDIA Open Model License | Hugging Face, 0 descargas |
| `nvidia/GR00T-N1.7-DROID` (modelo base) | No disponible en la informacion | No disponible | No disponible en la informacion | NVIDIA Open Model License | Hugging Face (modelo base declarado) |
| Otras politicas VLA para manipuladores | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar con alternativas de la misma categoria (por ejemplo, otras politicas VLA ajustadas para Franka o para pick & place); la unica comparacion posible es con su modelo base, del que no se aportan metricas en la informacion disponible.

## Limitaciones y advertencias
- Entrenado exclusivamente con 50 demostraciones scriptadas en simulacion; no hay evidencia de transferencia a hardware real (sim-to-real) ni de robustez ante variaciones de iluminacion, camaras o friccion.
- La evaluacion se limita a 20 episodios y cuatro categorias de objeto, con un unico fallo de agarre reportado; la muestra es demasiado pequena para estimar intervalos de confianza fiables.
- La pose inicial esta fijada a un `default_pose` concreto; no se documenta el comportamiento con poses iniciales fuera de ese rango ni con configuraciones de pinza distintas.
- El modelo es un ajuste fino de un solo autor con cero descargas y cero likes en el Hub; no ha pasado por revision comunitaria ni por validacion independiente.
- La licencia es la NVIDIA Open Model License, con terminos adicionales respecto a licencias permisivas estandar; es obligatorio revisar sus condiciones antes de cualquier uso comercial o redistribucion.
- La cabeza de accion es de difusion y depende de la interfaz de modalidad `urdf2vla_modality_franka.py`; cambiar el orden de articulaciones, el numero de camaras o la frecuencia de control invalida la politica.
- No se dispone de informacion sobre sesgos, comportamiento multilingue ni riesgos de alucinacion en el sentido habitual de un LLM, ya que el modelo no se distribuye como modelo de lenguaje de proposito general; aun asi, el LLM subyacente congelado mantiene los sesgos de su entrenamiento original, que no se documentan aqui.
- No se publican cuantizaciones ni recetas de despliegue fuera de Isaac Sim, lo que limita su uso en entornos de produccion con requisitos de latencia estrictos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/nekomario28/urdf2vla-franka-gr00t-n1.7
- Dataset de entrenamiento: https://huggingface.co/datasets/nekomario28/urdf2vla-franka-pickplace
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-DROID
- Repositorio urdf2vla: https://github.com/momoiorg-repository/urdf2vla
- Licencia NVIDIA Open Model: https://www.nvidia.com/en-us/agreements/enterprise-services/nvidia-open-model-license/
