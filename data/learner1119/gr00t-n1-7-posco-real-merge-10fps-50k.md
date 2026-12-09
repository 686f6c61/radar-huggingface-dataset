# learner1119/gr00t-n1.7-posco-real-merge-10fps-50k

## Resumen

gr00t-n1.7-posco-real-merge-10fps-50k es un fine-tune del modelo fundacional de robotica GR00T N1.7 (nvidia/GR00T-N1.7-3B) de NVIDIA, publicado por el usuario learner1119. Se ha entrenado sobre datos de teleoperacion reales de tareas POSCO (manipulacion de saggar redondo con la mano izquierda y cuadrado con la derecha) recogidos con el sistema FFW SH5. El resultado es un modelo de politica visuomotora especializado en dos instrucciones concretas de pick-and-place, no un modelo de lenguaje de proposito general.

El entrenamiento parte de la arquitectura GR00T N1.7, un modelo vision-language-action (VLA) de aproximadamente 3.000 millones de parametros que combina un backbone VLM (Cosmos-Reason2-2B) con un cabezal de accion tipo flow matching. El fine-tune congela el VLM y el codificador visual, y entrena unicamente el modulo de accion con 50.000 pasos sobre 161 episodios (80 de objeto redondo, 81 de objeto cuadrado) a 10 fps.

Es relevante como ejemplo de adaptacion de un modelo fundacional robotico a una celula de trabajo industrial concreta: demuestra el flujo completo de recogida de datos por teleoperacion, definicion de modalidades (54 articulaciones absolutas, horizonte de accion de 30 fotogramas, tres camaras) y ajuste fino sobre una sola GPU B200. El repositorio ocupa 12,6 GB e incluye checkpoints cada 10.000 pasos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en GR00T N1.7: backbone VLM Cosmos-Reason2-2B congelado y cabezal de accion con flow matching |
| Parametros totales | Aproximadamente 3.000 millones (modelo base GR00T-N1.7-3B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors) |
| Idiomas soportados | Ingles para las instrucciones de tarea (dos instrucciones fijas en ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (checkpoints solo de modelo, sin estado del optimizador) |

Otros datos tecnicos relevantes:

| Parametro | Valor |
|---|---|
| Estado y accion | 54 articulaciones absolutas (ambos brazos y ambas manos) |
| Horizonte de accion | 30 fotogramas |
| Camaras | cam_head, cam_wrist_left, cam_wrist_right |
| Frecuencia de datos | 10 fps (cada tercer fotograma de una grabacion a 30 fps) |
| Episodios de entrenamiento | 161 (80 redondo, 81 cuadrado) |
| Pasos de entrenamiento | 50.000 (checkpoint cada 10.000) |
| Hiperparametros | lr 1e-4, warmup 0.05, weight decay 1e-5, batch global 32, seed 42 |
| Etiqueta de embodiment | NEW_EMBODIMENT |
| Hardware de entrenamiento | 1x NVIDIA B200 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de GR00T N1.7: un backbone vision-language (Cosmos-Reason2-2B) que procesa las imagenes de las tres camaras y la instruccion textual, y un cabezal de accion que genera trayectorias de 30 fotogramas mediante flow matching sobre las 54 articulaciones en valores absolutos. Durante el fine-tune se congelan tanto el VLM como el codificador visual, de modo que solo se ajusta el modulo de accion; esto reduce el coste de entrenamiento y preserva las representaciones visuales y linguisticas del modelo base.

Los datos provienen de teleoperacion real del sistema FFW SH5 sobre tareas POSCO, remuestreados de 30 a 10 fps. El conjunto contiene dos instrucciones fijas ("pick up the round object and place it on the left" y "pick up the square object and place it on the right"), con un brazo activo por tarea mientras el otro permanece quieto. El entrenamiento se ejecuto con el codigo de la rama n1.7-doyoung-h100 del repositorio KimDoYoung1997/Isaac-GR00T. El autor advierte que config.json y processor_config.json referencian el backbone mediante una ruta de servidor que debe sustituirse por nvidia/Cosmos-Reason2-2B o una copia local, y que modality.json debe colocarse en meta/ del dataset.

## Capacidades

- Generacion de acciones visuomotoras: produce comandos de 54 articulaciones absolutas para ambos brazos y manos a partir de imagenes de tres camaras.
- Seguimiento de instrucciones de tarea en lenguaje natural, limitado a las dos instrucciones vistas en entrenamiento.
- Manipulacion pick-and-place de dos objetos concretos (saggar redondo a la izquierda, cuadrado a la derecha).
- Control bimanual con un brazo activo y otro estatico segun la tarea.
- Prediccion de trayectorias con horizonte de 30 fotogramas (3 segundos a 10 fps).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como tal; es una politica de control, no un agente conversacional.
- Capacidades multilingues: no disponible; las instrucciones de entrenamiento estan en ingles.
- Modo thinking, vision general, audio: no disponible; la vision esta integrada exclusivamente como entrada para el control motor.

## Casos de uso

- Automatizacion de una celula de pick-and-place en linea de produccion: el modelo recibe las imagenes de cabeza y munecas y emite las 54 articulaciones para colocar el saggar redondo o cuadrado en su posicion, sustituyendo la teleoperacion por inferencia autonoma en esa estacion concreta.
- Clonacion de politica desde demostraciones humanas: sirve como referencia de flujo completo (teleoperacion FFW SH5, remuestreo a 10 fps, fine-tune con VLM congelado) para equipos que quieran replicar la adaptacion de GR00T N1.7 a sus propias tareas.
- Prototipado rapido en laboratorio: con 161 episodios y 50.000 pasos sobre una sola B200, es un punto de partida realista para validar una politica VLA antes de invertir en datasets mayores.
- Investigacion en aprendizaje por imitacion: el checkpoint intermedio cada 10.000 pasos permite estudiar la evolucion del ajuste y comparar curvas de aprendizaje en tareas bimanuales.
- Evaluacion de robustez ante variaciones de iluminacion y posicion: al estar entrenado con datos reales de una celula POSCO, permite medir la generalizacion del cabezal de accion frente a cambios de escena.
- Base para fine-tunes posteriores: al conservar el backbone Cosmos-Reason2-2B congelado, se puede reutilizar como inicializacion para nuevas tareas de manipulacion con el mismo embodiment.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de exito, metricas de error de trayectoria ni comparaciones cuantitativas con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio pesa 12,6 GB en safetensors, lo que orienta a un consumo en fp16 en torno a 6-7 GB solo de pesos, mas el estado de inferencia y las imagenes de entrada.
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA B200; para inferencia se requiere una GPU con soporte de CUDA y suficiente memoria para el backbone VLM y el cabezal de accion.
- Cabe en GPU de consumo: no confirmado; por tamano de pesos (aproximadamente 3.000 millones de parametros) seria viable en tarjetas de 16-24 GB en fp16, pero no hay datos publicados de despliegue en consumer.
- Opciones de despliegue: el autor referencia el codigo de Isaac-GR00T (rama n1.7-doyoung-h100 de KimDoYoung1997/Isaac-GR00T); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a un modelo de accion.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gr00t-n1.7-posco-real-merge-10fps-50k | ~3.000 M | no disponible | VLA especializado en tareas POSCO | no disponible | Hugging Face (learner1119) |
| nvidia/GR00T-N1.7-3B | ~3.000 M | no disponible | VLA fundacional generalista | no disponible en la informacion | Hugging Face (NVIDIA) |
| Otros fine-tunes de GR00T N1.7 | no disponible | no disponible | VLA especializados | no disponible | no disponible |

La comparacion cuantitativa de rendimiento con el modelo base o con alternativas no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion extrema: solo conoce dos instrucciones y dos objetos; fuera de ese dominio la politica no tiene garantias de funcionamiento.
- Dependencia del embodiment: entrenado con la etiqueta NEW_EMBODIMENT y 54 articulaciones concretas; no es transferible sin reentrenamiento a otra configuracion de robot.
- Frecuencia fija de 10 fps: los datos se remuestrearon desde 30 fps, por lo que el control a otras frecuencias puede degradarse.
- Licencia no disponible: no se puede confirmar el uso comercial; debe verificarse con el autor y con la licencia del modelo base NVIDIA GR00T N1.7.
- Riesgo de alucinacion motora: como toda politica de imitacion, puede generar trayectorias plausibles pero incorrectas ante escenas no vistas, con riesgo fisico en un entorno industrial.
- Configuracion incompleta: config.json y processor_config.json apuntan a una ruta de servidor del backbone; hay que sustituirla por nvidia/Cosmos-Reason2-2B o una copia local antes de cargar el modelo.
- Sesgos: no documentados; al provenir de un unico operador y una unica celula, el modelo puede reproducir sesgos de estilo de teleoperacion.
- Sin benchmarks publicados: no hay evidencia cuantitativa de tasa de exito que respalde su uso en produccion.
- Repositorio con 0 descargas y 0 likes: sin validacion de la comunidad ni informes de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-posco-real-merge-10fps-50k
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Dataset de entrenamiento: https://huggingface.co/datasets/learner1119/261209-POSCO-merge-10fps
- Codigo de entrenamiento (fork): https://github.com/KimDoYoung1997/Isaac-GR00T (rama n1.7-doyoung-h100)
- Backbone VLM: https://huggingface.co/nvidia/Cosmos-Reason2-2B
