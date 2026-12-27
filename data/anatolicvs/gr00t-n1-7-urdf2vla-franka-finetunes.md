# anatolicvs/gr00t-n1.7-urdf2vla-franka-finetunes

## Resumen

`anatolicvs/gr00t-n1.7-urdf2vla-franka-finetunes` es un conjunto de 12 checkpoints (tres ejecuciones de entrenamiento con cuatro pasos guardados cada una) que parten del modelo fundacional de robótica `nvidia/GR00T-N1.7-DROID` y lo ajustan para una tarea concreta de *pick-and-place* con un brazo Franka Panda en simulacion. Lo publica el usuario `anatolicvs` el 23 de diciembre de 2026, y la receta de entrenamiento sigue el flujo `train_vla` del proyecto `urdf2vla`, que convierte descripciones URDF de robots en politicas vision-language-action.

El modelo resuelve el problema de adaptar una politica generalista VLA a un robot y una tarea especificos con muy pocos datos: 50 demostraciones simuladas, ampliadas hasta 1,28 millones de muestras, sobre las que se entrena solo el proyector y la cabeza de accion (flow-matching), manteniendo congelado el modelo vision-lenguaje base. Es relevante porque documenta de forma reproducible una receta de ajuste fino completa (hiperparametros, pasos, perdidas, estado DeepSpeed) sobre hardware de datacenter (4x H200) con los pesos completos disponibles.

La relevancia practica es acotada: es un artefacto de investigacion de 169,3 GB con 0 descargas y 0 *likes* en el momento de la consulta, y el propio autor advierte de que la politica nunca se ha ejecutado en un robot real y no se ha medido la tasa de exito en bucle cerrado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (GR00T N1.7): modelo vision-lenguaje congelado (Cosmos-Reason2-2B) + proyector + cabeza de accion con flow-matching |
| Parametros totales | No disponible por componente; un checkpoint individual sin estado de entrenamiento ocupa 6,9 GB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (distribucion en safetensors; no se publican versiones cuantizadas) |
| Idiomas soportados | No disponible |
| Licencia | NVIDIA Open Model License (`license: other`) |
| Formato de pesos | safetensors; estado de entrenamiento DeepSpeed en el ultimo paso de cada ejecucion |

## Arquitectura y entrenamiento

El modelo es un derivado de `nvidia/GR00T-N1.7-DROID`, que a su vez contiene como parte congelada el modelo vision-lenguaje `nvidia/Cosmos-Reason2-2B`. Durante el ajuste fino el modelo vision-lenguaje permanece congelado y solo se entrenan el proyector y la cabeza de accion basada en flow-matching, con una tasa de aprendizaje de 1e-4 sobre cuatro GPUs H200. La receta reproduce `train_vla` del repositorio `urdf2vla`; el embebimiento (embodiment) se registra como `new_embodiment` con el fichero de modalidad `urdf2vla_modality_franka.py` incluido en el repositorio.

Los datos son 50 demostraciones simuladas de pick-and-place de un Franka Panda (dataset `umegan/urdf2vla-franka-pickplace`, licencia Apache-2.0), que las tres ejecuciones comparten: 1,28 millones de muestras en total, diferenciandose solo en el tamano de batch. Se publican tres ejecuciones con su curva de perdida:

| Ejecucion | Batch por GPU | Pasos | Pasos guardados | Perdida (primero a ultimo) |
|---|---|---|---|---|
| `franka_b256` | 256 | 1250 | 313, 626, 939, 1250 | 1,24 a 0,013 |
| `franka_probe2` | 288 | 1112 | 278, 556, 834, 1112 | 1,24 a 0,015 |
| `franka_fit` | 512 | 625 | 157, 314, 471, 625 | 1,24 a 0,020 |

Cada paso guardado contiene los pesos completos; el ultimo paso de cada ejecucion incluye ademas el estado de DeepSpeed (`global_step*/`, 4 GPUs, ZeRO etapa 2) para poder reanudar el entrenamiento. El repositorio ocupa 169,3 GB repartidos en 207 ficheros (63 ficheros y 56,4 GB por ejecucion), con un `backup.json` que lista el SHA-256 de cada fichero. Los trabajos de Slurm asociados son 26192402, 26192485 y 26192498, todos en estado `finished`.

## Capacidades

- Control de robótica: genera acciones de una politica vision-language-action para un brazo Franka Panda en tarea de pick-and-place (abrir/cerrar pinza y trayectorias de agarre).
- Acondicionamiento multimodal: consume observaciones visuales y de estado del robot como entrada, segun la modalidad definida en `urdf2vla_modality_franka.py`.
- Generacion de acciones por flow-matching: la cabeza de accion produce trayectorias continuas, no texto.
- Reutilizacion del backbone vision-lenguaje de Cosmos-Reason2-2B congelado, lo que permite heredar su representacion de escenas sin reentrenarlo.
- Registro como nuevo embebimiento (`new_embodiment`) en el ecosistema Isaac-GR00T, lo que permite integrarlo en el pipeline de inferencia de NVIDIA.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad general; el modelo esta especializado en una unica tarea de manipulacion.
- Capacidades multilingues: no disponibles.
- Capacidades especiales: no se documentan modos de pensamiento, vision o audio mas alla del bucle VLA del backbone.

## Casos de uso

- Validacion de recetas de ajuste fino VLA: las tres ejecuciones con distinto batch y sus curvas de perdida permiten comparar la estabilidad del entrenamiento de proyector y cabeza de accion en un entorno reproducible, reutilizando los hiperparametros publicados.
- Punto de partida para reanudar entrenamientos: el estado DeepSpeed (ZeRO etapa 2, 4 GPUs) del ultimo paso permite continuar el ajuste en un cluster sin repetir las 1250 iteraciones iniciales.
- Pruebas de integracion con Isaac-GR00T: sirve para verificar el flujo de carga de un nuevo embebimiento (`new_embodiment`) y el fichero de modalidad personalizado en la pila de inferencia de NVIDIA.
- Prototipado de pick-and-place en simulacion: la tarea entrenada corresponde a agarre y colocacion de un Franka Panda, por lo que el checkpoint final (perdida 0,013) es el candidato natural para reproducir la tarea en un entorno simulado antes de evaluar en hardware.
- Generacion automatica de politicas desde URDF: combinado con el pipeline `urdf2vla`, el mismo procedimiento puede replicarse sobre otros robots cuyo URDF este disponible, usando este repositorio como ejemplo de referencia de la modalidad y los argumentos de entrenamiento.
- Auditoria de licencias y trazabilidad: el repositorio incluye los textos de licencia de cada entrada (`licenses/NVIDIA_Open_Model_License.txt`) y la procedencia de cada componente, lo que facilita la revision legal interna antes de usar los pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta la comprobacion `release_check`, en la que 10 de 10 respuestas abren la pinza a tiempo; esa prueba consulta 5 episodios del propio conjunto de entrenamiento, por lo que detecta publicaciones defectuosas y no mide generalizacion ni tasa de exito en bucle cerrado.

## Requisitos de hardware

- Inferencia: un checkpoint individual sin estado de entrenamiento ocupa 6,9 GB en safetensors; con pesos en precision de entrenamiento y el backbone Cosmos-Reason2-2B cargado, se necesita una GPU con memoria suficiente para alojar el modelo vision-lenguaje congelado mas la cabeza de accion, aunque no se publica la VRAM exacta recomendada.
- GPU recomendadas: el entrenamiento se realizo en 4x H200 con ZeRO etapa 2; para inferencia no se documenta ninguna recomendacion especifica.
- Cabe en GPU de consumo: no disponible; no se publican medidas ni cuantizaciones que lo confirmen.
- Opciones de despliegue: carga mediante la libreria `gr00t` (Isaac-GR00T) como `new_embodiment` con el fichero `urdf2vla_modality_franka.py`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican directamente a una politica de control robotico.
- Descarga selectiva: el autor demuestra el comando `hf download` con `--include "franka_b256/checkpoints/checkpoint-1250/*" --exclude "*/global_step*/*"` para bajar solo un checkpoint sin el estado de entrenamiento.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `anatolicvs/gr00t-n1.7-urdf2vla-franka-finetunes` | No disponible (6,9 GB por checkpoint) | No disponible | Solo `release_check`: 10/10 | NVIDIA Open Model License | Hugging Face, 169,3 GB |
| `nvidia/GR00T-N1.7-DROID` (base) | No disponible | No disponible | No disponible en la informacion proporcionada | NVIDIA Open Model License | Hugging Face |
| `nvidia/Cosmos-Reason2-2B` (componente congelado) | 2B | No disponible | No disponible en la informacion proporcionada | NVIDIA Open Model License | Hugging Face |
| Politicas VLA genericas de la misma categoria | No disponible | No disponible | No disponible | Variable | No disponible |

La unica comparativa realmente informada es de linaje: este repositorio es un ajuste fino de GR00T-N1.7-DROID sobre 50 demostraciones, que a su vez integra Cosmos-Reason2-2B congelado. No se dispone de datos de otros modelos VLA para una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- No se ha medido la tasa de exito en bucle cerrado: la unica comprobacion publicada es `release_check` sobre 5 episodios de entrenamiento, insuficiente para afirmar generalizacion.
- La politica nunca se ha ejecutado en un robot real; solo se entreno y comprobo en simulacion.
- Entrenado para una unica tarea (pick-and-place) y un unico robot (Franka Panda) con 50 demostraciones; cualquier cambio de objeto, posicion inicial o robot invalida el ajuste.
- Riesgo de sobreajuste al conjunto de entrenamiento: la perdida cae de 1,24 a 0,013 en 1250 pasos sobre 1,28 millones de muestras repetidas, sin validacion independiente documentada.
- Tamano del repositorio de 169,3 GB: la descarga completa es costosa; es necesario filtrar con `--include`/`--exclude` para bajar un solo checkpoint.
- Licencia NVIDIA Open Model License con condiciones adicionales; el autor exige trasladar los terminos a cualquier tercero que reciba los ficheros. No se garantiza uso comercial sin revisar el texto completo en `licenses/` y el enlace de NVIDIA.
- Datos de entrenamiento no incluidos en el repositorio y con licencias propias de los recursos de NVIDIA contenidos en sus imagenes; hay que revisar la carta del dataset `umegan/urdf2vla-franka-pickplace`.
- Idiomas, contexto, cuantizaciones y requisitos de latencia no documentados, lo que dificulta estimar el coste de despliegue en produccion.
- Repositorio sin traccion publica (0 descargas, 0 likes) y con fecha de creacion muy reciente; no existe validacion externa de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/anatolicvs/gr00t-n1.7-urdf2vla-franka-finetunes
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-DROID
- Componente vision-lenguaje congelado: https://huggingface.co/nvidia/Cosmos-Reason2-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/umegan/urdf2vla-franka-pickplace
- Codigo Isaac-GR00T: https://github.com/NVIDIA/Isaac-GR00T
- Receta de entrenamiento urdf2vla: https://github.com/momoiorg-repository/urdf2vla
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
