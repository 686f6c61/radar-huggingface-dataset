# learner1119/gr00t-n1.7-posco-round-isaac-dr-v4-50k

## Resumen

gr00t-n1.7-posco-round-isaac-dr-v4-50k es un fine-tune del modelo fundacional de robotica GR00T N1.7 (nvidia/GR00T-N1.7-3B) de NVIDIA, publicado por el usuario learner1119 en Hugging Face. El modelo ha sido ajustado para una tarea industrial concreta de manipulacion bimanual: colocar un saggar cuadrado en la bandeja derecha con la mano derecha y un saggar redondo (cuenco pequeno) en la bandeja izquierda con la mano izquierda, en el contexto de las tareas de bandejas de POSCO. El repositorio contiene unicamente los pesos del modelo en formato safetensors, con un tamano de 12,6 GB.

El entrenamiento se realizo sobre un dataset propio (`learner1119/posco_square_round_tray_mp_isaac_dr`) compuesto por 150 episodios (75 por tarea) de imagenes renderizadas en Isaac Sim con domain randomization (pantallas, colores de objetos y bandejas, iluminacion) y fisica PhysX. Se trata, por tanto, de un modelo de politica visuomotora para control robotico, no de un modelo de lenguaje: no genera texto ni codigo, sino acciones motoras de 54 articulaciones (ambos brazos y ambas manos) a partir de tres camaras (cabeza y dos munecas).

La relevancia de esta ficha es acotada: es un checkpoint de investigacion de un tercero, sin licencia declarada, sin benchmarks publicados y con cero descargas, orientado exclusivamente a la replicacion de una tarea de pick-and-place industrial en simulacion. Resulta util como referencia de como se configura un fine-tune de GR00T N1.7 con horizonte de accion 30 y congelacion del VLM y del codificador visual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GR00T N1.7 (modelo fundacional visuomotor con backbone VLM Cosmos-Reason2-2B y codificador visual; detalles internos no disponibles) |
| Parametros totales | aproximadamente 3B (derivado de nvidia/GR00T-N1.7-3B; no confirmado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica en el sentido de LLM; horizonte de accion de 30 pasos) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible (modelo de control robotico, no conversacional) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de GR00T N1.7-3B de NVIDIA, un modelo fundacional para robotica que combina un backbone de vision-lenguaje (Cosmos-Reason2-2B, segun la configuracion indicada en la model card) con un codificador visual y una cabeza de politica que produce acciones motoras. En este fine-tune, tanto el VLM como el codificador visual permanecen congelados; solo se entrena la parte de politica de accion. La representacion de estado y accion cubre ambos brazos y ambas manos (54 articulaciones, valores absolutos) con un horizonte de accion de 30 pasos, y consume tres camaras: cam_head, cam_wrist_left y cam_wrist_right.

El entrenamiento se ejecuto durante 50.000 pasos con seed 42, learning rate 1e-4, warmup de 0,05, weight decay de 1e-5 y batch global de 32, guardando checkpoints cada 10.000 pasos (checkpoint-<step>/). Se uso una etiqueta de embodiment NEW_EMBODIMENT y los checkpoints son solo del modelo (sin estado del optimizador). El dataset de entrenamiento contiene 150 episodios a 10 fps de imagenes renderizadas en Isaac Sim con domain randomization sobre una rejilla de 5 x 5 posiciones, con movimientos MP (motion planning) ejecutados bajo fisica PhysX. El entrenamiento se realizo en una unica NVIDIA B200 usando el codigo de la rama n1.7-doyoung-h100 de KimDoYoung1997/Isaac-GR00T, con los mismos ajustes que ejecuciones previas en H100.

## Capacidades

- Control visuomotor bimanual: genera acciones absolutas para 54 articulaciones (ambos brazos y ambas manos) a partir de tres vistas de camara.
- Ejecucion de tareas de pick-and-place: colocar un saggar cuadrado en la bandeja derecha con la mano derecha y un saggar redondo en la bandeja izquierda con la mano izquierda.
- Generalizacion limitada por domain randomization: el modelo fue entrenado con variaciones de pantallas, colores de objetos y bandejas e iluminacion, lo que busca cierta robustez ante cambios visuales en simulacion.
- Prediccion de secuencias de accion con horizonte de 30 pasos.
- No soporta tool calling, function calling, agentes conversacionales, generacion de texto, codigo ni matematicas: no es un modelo de lenguaje.
- Capacidades multilingues: no aplica.
- No dispone de modo thinking, vision general, audio ni otras capacidades de los LLM.

## Casos de uso

- Replicacion de la tarea POSCO en simulacion: cargar el checkpoint en Isaac Sim con la configuracion de modalidad `gr00t_ffw_sh5_posco_h30_config.py` y el `modality.json` en `meta/` del dataset para reproducir la colocacion de saggares en bandejas.
- Investigacion en fine-tuning de modelos fundacionales de robotica: sirve como ejemplo de configuracion de GR00T N1.7 con VLM y codificador visual congelados, horizonte de accion 30 y embodiment nuevo.
- Generacion de datos sinteticos y evaluacion de robustez: comparar el comportamiento del modelo bajo distintas condiciones de domain randomization (colores, luces, pantallas) para medir sensibilidad visual.
- Benchmark interno de pipelines de entrenamiento: usar los checkpoints intermedios (cada 10.000 pasos) para estudiar la curva de aprendizaje en tareas bimanuales de manipulacion.
- Pruebas de transferencia sim-to-real: aunque no hay evidencia publicada de despliegue en hardware, el modelo puede emplearse como punto de partida para experimentos de transferencia en entornos controlados.
- Docencia y divulgacion: ilustrar el flujo completo de un fine-tune de GR00T N1.7 sobre un dataset propio con fisica PhysX e imagenes de Isaac Sim.
- Integracion en pipelines de evaluacion automatizada: ejecutar el modelo en entornos simulados para comparar politicas de manipulacion bimanual con metricas de exito por episodio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el repositorio ocupa 12,6 GB en safetensors, por lo que se necesita al menos esa cantidad de memoria para cargar los pesos en precision original, mas el overhead de activaciones y buffers de las tres camaras.
- GPU recomendadas: el autor entreno en una NVIDIA B200; por tamano del modelo (aproximadamente 3B) es plausible su ejecucion en GPU de datacenter como A100 o H100, aunque no hay datos publicados de latencia ni throughput.
- Cabe en GPU de consumo: no confirmado; con cuantizacion o carga en precision reducida podria intentarse en GPUs con 24 GB o mas, pero no hay evidencia publicada.
- Opciones de despliegue: el flujo previsto es el repositorio Isaac-GR00T (rama n1.7-doyoung-h100 de KimDoYoung1997/Isaac-GR00T); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de politica robotica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Licencia | Disponibilidad |
|---|---|---|---|---|
| gr00t-n1.7-posco-round-isaac-dr-v4-50k | aprox. 3B (no confirmado) | horizonte de accion 30 | no disponible | Hugging Face, 0 descargas |
| nvidia/GR00T-N1.7-3B (modelo base) | 3B | no disponible | no disponible en esta ficha | Hugging Face (NVIDIA) |
| Otros fine-tunes de GR00T N1.7 | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion de un tercero: sin licencia declarada, lo que impide determinar si el uso comercial esta permitido; debe tratarse como no apto para produccion hasta aclarar la licencia.
- Especifico de una unica tarea y embodiment: entrenado para la colocacion de saggares cuadrado y redondo en bandejas POSCO con 54 articulaciones; no generaliza a otras tareas, robots ni morfologias sin reentrenamiento.
- Entrenado solo con imagenes sinteticas de Isaac Sim: aunque se aplico domain randomization, no hay evidencia publicada de transferencia a camaras y fisica reales; el gap sim-to-real es un riesgo alto.
- Dataset pequeno: 150 episodios (75 por tarea) a 10 fps, lo que limita la diversidad de trayectorias y puede provocar sobreajuste a las condiciones de entrenamiento.
- Riesgo de fallo silencioso: al ser una politica motora, los errores se manifiestan como acciones incorrectas o inseguras, no como texto alucinado; requiere supervision y limites de seguridad en cualquier prueba con hardware.
- Dependencia de rutas de servidor: `config.json` y `processor_config.json` referencian el backbone por una ruta de servidor; es necesario cambiarla a `nvidia/Cosmos-Reason2-2B` o a una copia local para que el modelo cargue.
- Sin benchmarks ni metricas de exito publicadas: no es posible evaluar su calidad frente a alternativas.
- Sesgos conocidos: no documentados; en modelos visuales de robotica los sesgos suelen aparecer como dependencia de colores, iluminacion o posiciones concretas del dataset de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-posco-round-isaac-dr-v4-50k
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Dataset de entrenamiento: https://huggingface.co/datasets/learner1119/posco_square_round_tray_mp_isaac_dr
- Repositorio de codigo usado (rama n1.7-doyoung-h100): https://github.com/KimDoYoung1997/Isaac-GR00T
- Repositorio oficial de Isaac-GR00T: https://github.com/NVIDIA/Isaac-GR00T
