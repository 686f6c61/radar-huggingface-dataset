# anatolicvs/gr00t-n1.7-urdf2vla-franka-finetunes

## Resumen

Este repositorio contiene tres ajustes finos (fine-tunes) del modelo vision-language-action (VLA) NVIDIA GR00T N1.7, derivados de `nvidia/GR00T-N1.7-DROID`, adaptados a la tarea de pick-and-place de un brazo robotico Franka Panda en simulacion. Lo publica el usuario anatolicvs como material de investigacion asociado al proyecto urdf2vla, y su proposito es demostrar el flujo de conversion de una descripcion URDF de robot a una politica VLA entrenable con Isaac-GR00T.

Cada ejecucion se entrena sobre las mismas 1,28 millones de muestras (50 demostraciones simuladas de pick-and-place) variando el tamano de batch por GPU (256, 288 y 512), y guarda cuatro checkpoints intermedios con los pesos completos mas el estado de DeepSpeed en el ultimo paso. El repositorio ocupa 169,3 GB en total, con 207 ficheros y checkpoints individuales de 6,9 GB sin estado de entrenamiento.

Es relevante como referencia practica para quien quiera reproducir o extender el ajuste de GR00T N1.7 a un nuevo embodiment robotico: incluye fichero de modalidad, argumentos de entrenamiento, enlaces al codigo de urdf2vla y registro de los trabajos Slurm. No se trata de un modelo listo para produccion: la evaluacion es una comprobacion de liberacion sobre episodios de entrenamiento y la politica no se ha probado en un robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (GR00T N1.7): modelo vision-lenguaje congelado (`nvidia/Cosmos-Reason2-2B`) mas proyector y cabeza de accion con flow matching |
| Parametros totales | no disponible (el checkpoint sin estado de entrenamiento pesa 6,9 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponibles |
| Idiomas soportados | no disponibles |
| Licencia | NVIDIA Open Model License (`other`, con nombre `nvidia-open-model-license`) |
| Formato de pesos | safetensors |
| Libreria | gr00t (Isaac-GR00T) |
| Pipeline | robotics |
| Tamano del repositorio | 169,3 GB (207 ficheros) |
| Dataset de entrenamiento | `umegan/urdf2vla-franka-pickplace` (50 demostraciones simuladas, Apache-2.0) |

## Arquitectura y entrenamiento

El modelo parte de `nvidia/GR00T-N1.7-DROID` y mantiene congelado el modelo vision-lenguaje (`nvidia/Cosmos-Reason2-2B`), entrenando unicamente el proyector de modalidad y la cabeza de accion con flow matching. El ajuste se realizo a una tasa de aprendizaje de 1e-4 sobre cuatro GPU H200 siguiendo la receta `train_vla` del proyecto urdf2vla.

Se publican tres ejecuciones sobre el mismo dataset de 1,28 millones de muestras, diferenciadas solo por el tamano de batch por GPU:

| Ejecucion | Batch por GPU | Pasos | Pasos guardados | Perdida (primero a ultimo) |
|---|---|---|---|---|
| `franka_b256` | 256 | 1.250 | 313, 626, 939, 1250 | 1,24 a 0,013 |
| `franka_probe2` | 288 | 1.112 | 278, 556, 834, 1112 | 1,24 a 0,015 |
| `franka_fit` | 512 | 625 | 157, 314, 471, 625 | 1,24 a 0,020 |

Cada paso guardado incluye los pesos completos. El ultimo paso de cada ejecucion guarda ademas el estado de DeepSpeed (`global_step*/`, 4 GPU, ZeRO etapa 2) para reanudar el entrenamiento. Cada carpeta `checkpoints` ocupa 56,4 GB (63 ficheros).

## Capacidades

- Generacion de acciones de control para un brazo Franka Panda en tareas de pick-and-place a partir de observaciones visuales y de la descripcion del embodiment.
- Integracion con Isaac-GR00T cargando la carpeta del checkpoint como `new_embodiment` junto con el fichero de modalidad `urdf2vla_modality_franka.py`.
- Reanudacion del entrenamiento desde el ultimo paso gracias al estado de DeepSpeed incluido.
- Soporte de tool calling / function calling: no disponible (modelo de robotica, no de chat).
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad de texto; el bucle de control se limita a la tarea pick-and-place simulada.
- Capacidades multilingues: no disponibles.
- Capacidad especial: apertura de pinza dentro de plazo verificada en la comprobacion de liberacion (10 de 10 respuestas abren la pinza a tiempo sobre 5 episodios del conjunto de entrenamiento).

## Casos de uso

- Reproduccion del ajuste de GR00T N1.7 a un nuevo robot: el repositorio incluye configuracion (`slurms/urdf2vla_gr00t_train.sh`), argumentos de entrenamiento (`train_args.json`) e identificadores de trabajos Slurm (26192402, 26192485, 26192498), lo que permite replicar el pipeline sobre otro URDF.
- Estudio del efecto del tamano de batch en VLA: las tres ejecuciones comparten datos y solo cambian el batch por GPU, por lo que sirven para analizar convergencia (perdida final de 0,013 a 0,020) y pasos necesarios (625 a 1.250).
- Punto de partida para ajuste adicional: el estado de DeepSpeed en el ultimo checkpoint permite continuar el entrenamiento con mas demostraciones o con datos de otro brazo sin empezar desde cero.
- Validacion del flujo URDF a VLA en simulacion: el fichero `urdf2vla_modality_franka.py` define la modalidad del robot, util para comprobar que la conversion de la descripcion cinematica a la interfaz de Isaac-GR00T funciona antes de invertir en datos reales.
- Pruebas de inferencia en bucle abierto: los resultados de `release_check` documentados por el autor (10 de 10 aperturas de pinza a tiempo) sirven como prueba de humo de que el checkpoint se carga y responde.
- Referencia docente o de benchmarking interno: el repositorio documenta hashes SHA-256 de cada fichero en `backup.json`, lo que facilita la verificacion de integridad en entornos academicos o de laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta la comprobacion de liberacion `release_check` (10 de 10 respuestas abren la pinza a tiempo sobre 5 episodios de los datos de entrenamiento), la evolucion de la perdida y el numero de pasos de cada ejecucion. No se ha medido la tasa de exito en bucle cerrado y la politica nunca se ha ejecutado en un robot real.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia de peso, un checkpoint sin estado de entrenamiento ocupa 6,9 GB en disco en safetensors.
- GPU recomendadas para entrenamiento: 4 GPU H200, segun la model card (entrenamiento con DeepSpeed ZeRO etapa 2).
- GPU recomendadas para inferencia: no disponibles.
- Compatibilidad con GPU de consumo: no disponible; el peso de 6,9 GB sugiere que un checkpoint en precision nativa encajaria en GPUs con 12-16 GB o mas, pero no hay datos publicados por el autor.
- Opciones de despliegue: Isaac-GR00T cargando la carpeta como `new_embodiment` con `urdf2vla_modality_franka.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Dataset | Licencia | Checkpoints publicados |
|---|---|---|---|---|
| `anatolicvs/gr00t-n1.7-urdf2vla-franka-finetunes` | `nvidia/GR00T-N1.7-DROID` | 50 demostraciones simuladas (`umegan/urdf2vla-franka-pickplace`) | NVIDIA Open Model License | 3 ejecuciones, 12 checkpoints |
| `nvidia/GR00T-N1.7-DROID` | GR00T N1.7 | datos DROID | NVIDIA Open Model License | no disponible en la informacion |
| `nvidia/Cosmos-Reason2-2B` | Cosmos-Reason2 | no disponible en la informacion | NVIDIA Open Model License | no disponible en la informacion |

No se dispone de cifras de parametros, contexto ni rendimiento comparativo de los modelos de la tabla en la informacion proporcionada.

## Limitaciones y advertencias

- Evaluacion muy limitada: `release_check` se ejecuta sobre 5 episodios de los propios datos de entrenamiento y solo detecta una liberacion defectuosa; no mide generalizacion.
- No se ha medido la tasa de exito en bucle cerrado ni se ha ejecutado la politica en un robot real.
- Entrenado exclusivamente con 50 demostraciones simuladas de un Franka Panda en pick-and-place; cabe esperar un comportamiento pobre fuera de esa tarea, ese brazo o ese entorno.
- Licencia NVIDIA Open Model License: los terminos del repositorio derivan de los modelos base y deben transmitirse a cualquier tercero que reciba los ficheros; revisar condiciones de uso comercial en el texto de `licenses/NVIDIA_Open_Model_License.txt`.
- Licencias de las entradas: los modelos base y Cosmos-Reason2-2B estan bajo NVIDIA Open Model License; el codigo de Isaac-GR00T y urdf2vla y el dataset estan bajo Apache-2.0; los activos de NVIDIA contenidos en las imagenes del dataset conservan sus propias licencias.
- Repositorio muy pesado (169,3 GB, 207 ficheros): conviene descargar solo el checkpoint y los ficheros necesarios con `--include`/`--exclude`, como indica la model card.
- Idiomas y sesgos: no disponibles en la informacion; al estar disenado para control robotico, las capacidades linguisticas del modelo congelado no estan validadas en este repositorio.
- Riesgo de alucinacion: no se aplica de forma directa como en modelos de texto, pero el modelo puede generar trayectorias o aperturas de pinza incorrectas fuera de la distribucion de entrenamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/anatolicvs/gr00t-n1.7-urdf2vla-franka-finetunes
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-DROID
- Componente congelado: https://huggingface.co/nvidia/Cosmos-Reason2-2B
- Dataset: https://huggingface.co/datasets/umegan/urdf2vla-franka-pickplace
- Codigo de urdf2vla: https://github.com/momoiorg-repository/urdf2vla
- Codigo del autor (vla/urdf2vla): https://github.com/anatolicvs/intelligentmachinevision/tree/main/vla/urdf2vla
- Isaac-GR00T: https://github.com/NVIDIA/Isaac-GR00T
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
