# learner1119/gr00t-n1.7-posco-tray-dart-dense-mujoco-v3-50k

## Resumen

gr00t-n1.7-posco-tray-dart-dense-mujoco-v3-50k es un ajuste fino del modelo fundacional de robotica GR00T N1.7 de NVIDIA (backbone nvidia/GR00T-N1.7-3B), publicado por el usuario learner1119. El modelo resuelve una tarea de manipulacion bimanual concreta: colocar un saggar cuadrado en la bandeja derecha con la mano derecha y un cilindro gris en la bandeja izquierda con la mano izquierda, dentro de un entorno simulado en MuJoCo para el cliente POSCO.

El ajuste se ha realizado sobre el conjunto de datos `learner1119/posco_square_cylinder_tray_mp_dart_dense_mujoco` (100 episodios, 10 fps, imagenes MuJoCo), con 50.000 pasos de entrenamiento, semilla 42 y checkpoints cada 10.000 pasos. La variante "DART B" introduce entre 4 y 6 empujones con ruido leve antes de la aprehension, y la version v2.1 (desde el 8 de diciembre de 2026) modifica el final del episodio para terminar tras la retirada con la palma hacia arriba, sin volver a la pose inicial, y con un cierre mas firme de la mano izquierda sobre el cilindro.

Es relevante porque demuestra el flujo de trabajo de ajuste fino de un modelo fundacional de robotica (VLA, vision-language-action) sobre una tarea industrial especifica, con congelacion del codificador visual y del VLM, y con un formato de checkpoint compatible con el ecosistema Isaac-GR00T. El repositorio ocupa 12,6 GB y solo contiene pesos en formato safetensors, sin datos de rendimiento publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA basada en GR00T N1.7 (backbone nvidia/GR00T-N1.7-3B, VLM Cosmos-Reason2-2B con codificador visual congelado) |
| Parametros totales | no disponible (modelo base de 3B segun su nombre; el ajuste no declara recuento propio) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors) |
| Idiomas soportados | no disponible (modelo orientado a control robotico, no a texto) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Entrada | estado de 54 articulaciones (ambos brazos y ambas manos, absolutas) + imagenes de cam_head, cam_wrist_left, cam_wrist_right |
| Salida | accion de 54 articulaciones absolutas, horizonte de accion 30 |
| Entrenamiento | 50.000 pasos, lr 1e-4, warmup 0.05, weight decay 1e-5, batch global 32, semilla 42, checkpoints cada 10.000 pasos |
| Hardware de entrenamiento | 1x NVIDIA B200 |
| Tamano del repositorio | 12,6 GB |

## Arquitectura y entrenamiento

El modelo parte de GR00T N1.7, un modelo fundacional vision-language-action de NVIDIA que combina un VLM (Cosmos-Reason2-2B) con un codificador visual y una cabeza de accion que produce trayectorias de articulaciones. En este ajuste se congelan tanto el VLM como el codificador visual, de modo que solo se entrena la parte de accion sobre el dominio POSCO; se usa la etiqueta de embodiment NEW_EMBODIMENT y checkpoints que contienen unicamente el modelo (sin estado del optimizador).

El entrenamiento se realizo con el codigo de la rama n1.7-doyoung-h100 de KimDoYoung1997/Isaac-GR00T, con los mismos hiperparametros que ejecuciones previas en H100, pero sobre una B200. El dataset son 100 episodios renderizados en MuJoCo a 10 fps, con variante DART B (4-6 empujones y ruido leve antes de la aprehension) y la version v2.1 del 8 de diciembre de 2026, que recorta el final del episodio tras la retirada con la palma arriba y refuerza el cierre de la mano izquierda sobre el cilindro. La configuracion de modalidad se define en `gr00t_ffw_sh5_posco_h30_config.py` y el `modality.json` debe colocarse en `meta/` del dataset. Los ficheros `config.json` y `processor_config.json` referencian el backbone mediante una ruta de servidor que debe sustituirse por `nvidia/Cosmos-Reason2-2B` o una copia local.

## Capacidades

- Control bimanual de robot: genera acciones absolutas para 54 articulaciones (dos brazos y dos manos) con horizonte de 30 pasos.
- Manipulacion de objetos especifica: colocar un saggar cuadrado en la bandeja derecha y un cilindro gris en la bandeja izquierda.
- Percepcion visual multi-camara: consume imagenes de cabeza y de ambas munecas (cam_head, cam_wrist_left, cam_wrist_right).
- Ejecucion de politicas con ruido y empujones previos (variante DART B), lo que aporta cierta robustez ante perturbaciones en la fase de aproximacion.
- Cierre reforzado de la mano izquierda sobre el cilindro, segun la model card, para mantener la aprehension en el robot real.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision general, audio ni thinking mode; el modelo esta especializado en una unica tarea de manipulacion.

## Casos de uso

- Automatizacion de una celda de clasificacion de piezas en simulacion: el modelo recibe el estado de 54 articulaciones y las tres camaras y emite la accion de 30 pasos para depositar cada pieza en su bandeja; es adecuado porque ha sido entrenado exactamente con esa geometria y esas camaras.
- Validacion de politicas antes del despliegue en el robot real: al estar entrenado sobre imagenes MuJoCo, permite probar la politica en el mismo simulador y detectar fallos de aprehension o de retirada sin riesgo fisico.
- Pruebas de robustez frente a perturbaciones: la variante DART B (4-6 empujones con ruido) sirve para evaluar como se recupera la politica cuando la pieza no esta perfectamente colocada antes de la aprehension.
- Generacion de datos de demostracion sintetica: la politica puede ejecutarse en bucle en MuJoCo para producir episodios adicionales que amplien el dataset original de 100 episodios.
- Estudio de ajuste fino de modelos VLA: sirve como referencia de un pipeline completo (congelacion de VLM y codificador visual, etiqueta de embodiment, checkpoints cada 10.000 pasos) para replicar el proceso con otras tareas.
- Benchmark interno de control bimanual: al fijar estado, acciones, horizonte y camaras, permite comparar variantes de entrenamiento (por ejemplo, con y sin empujones DART) sobre la misma tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio pesa 12,6 GB en safetensors y el backbone declarado es de 3B parametros, por lo que se necesita al menos una GPU con capacidad suficiente para cargar los pesos completos (orientativamente 16-24 GB en precision reducida, estimacion no confirmada por el autor).
- GPU recomendadas: el autor entreno en una NVIDIA B200; las ejecuciones previas de referencia se hicieron en H100. No se documentan requisitos minimos.
- Cabe en GPU de consumo: no confirmado; por tamano del backbone (3B) podria caber en tarjetas de 24 GB como la RTX 4090, pero no hay datos del autor que lo verifiquen.
- Opciones de despliegue: el ecosistema Isaac-GR00T (rama n1.7-doyoung-h100 de KimDoYoung1997/Isaac-GR00T); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de control robotico de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gr00t-n1.7-posco-tray-dart-dense-mujoco-v3-50k | no disponible (base 3B) | no disponible | Manipulacion bimanual POSCO en MuJoCo | no disponible | Hugging Face, 0 descargas |
| nvidia/GR00T-N1.7-3B | 3B (segun nombre) | no disponible | Modelo fundacional VLA general | no disponible en la informacion | Hugging Face (referenciado como backbone) |
| Otros ajustes de GR00T N1.7 | no disponible | no disponible | Tareas roboticas especificas | no disponible | no disponible |

No se dispone de datos de rendimiento comparables entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion extrema: el modelo solo ha sido entrenado para la tarea POSCO de bandejas con saggar cuadrado y cilindro gris; no se espera que generalice a otras piezas, geometrias o disposiciones de camaras.
- Dominio simulado: el entrenamiento usa imagenes MuJoCo, por lo que existe una brecha de dominio (sim-to-real) no cuantificada en la model card.
- Dependencia de rutas: `config.json` y `processor_config.json` apuntan a una ruta de servidor para el backbone; es obligatorio cambiarla a `nvidia/Cosmos-Reason2-2B` o a una copia local antes de cargar el modelo.
- Requiere ficheros auxiliares: `gr00t_ffw_sh5_posco_h30_config.py` (configuracion de modalidad) y `modality.json` en `meta/` del dataset; sin ellos la carga no es directa.
- Checkpoints sin estado del optimizador: no permiten reanudar el entrenamiento tal cual, solo inferencia o ajuste posterior desde cero del optimizador.
- Licencia no declarada: no se puede confirmar el uso comercial; hay que contactar con el autor o revisar el modelo base.
- Sin datos de benchmarks ni de latencia: no hay evidencia publicada de tasa de exito en la tarea ni de comportamiento en el robot real.
- Riesgo de alucinacion y sesgos: no aplica en el sentido de texto generativo, pero si existe riesgo de acciones erroneas o inseguras fuera del dominio entrenado; no se documentan evaluaciones de seguridad.
- Repositorio con 0 descargas y 1 like: no hay validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-posco-tray-dart-dense-mujoco-v3-50k
- Dataset de entrenamiento: https://huggingface.co/datasets/learner1119/posco_square_cylinder_tray_mp_dart_dense_mujoco
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Backbone VLM: https://huggingface.co/nvidia/Cosmos-Reason2-2B
- Repositorio de codigo (rama usada): https://github.com/KimDoYoung1997/Isaac-GR00T (rama n1.7-doyoung-h100)
- Repositorio oficial Isaac-GR00T de NVIDIA: no disponible en la informacion proporcionada
- Paper de GR00T N1.7: no disponible en la informacion proporcionada
