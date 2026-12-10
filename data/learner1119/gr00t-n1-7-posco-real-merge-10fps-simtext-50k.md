# learner1119/gr00t-n1.7-posco-real-merge-10fps-simtext-50k

## Resumen

`gr00t-n1.7-posco-real-merge-10fps-simtext-50k` es un fine-tune del modelo fundacional de robotica GR00T N1.7 de NVIDIA (variante de 3B parametros, `nvidia/GR00T-N1.7-3B`), publicado por el usuario `learner1119` en Hugging Face. El modelo esta especializado en dos tareas de manipulacion bimanual sobre una linea de produccion POSCO: coger un "saggar" redondo con la mano izquierda y depositarlo en la bandeja izquierda, o coger uno cuadrado con la mano derecha y depositarlo en la bandeja derecha, manteniendo el brazo contrario quieto. El entrenamiento se realizo sobre 161 episodios de teleoperacion real (80 redondos, 81 cuadrados) capturados a 10 fps con el robot FFW SH5.

La relevancia de esta ficha es doble. Por un lado, muestra el flujo tipico de adaptacion de un modelo fundacional vision-language-action (VLA) a un entorno industrial concreto mediante fine-tuning de bajo coste (un solo nodo B200, 50.000 pasos, backbone VLM congelado). Por otro lado, ilustra las limitaciones de trazabilidad de muchos fine-tunes comunitarios: no hay model card con benchmarks, no se declara licencia, no hay pipeline definido y el repositorio solo contiene pesos en safetensors (12,6 GB).

El modelo se apoya en el backbone `nvidia/Cosmos-Reason2-2B` (VLM) mas un experto de accion tipo flow-matching, siguiendo la arquitectura de GR00T N1.7. La ventana de accion es de 30 frames (3 segundos a 10 fps) y opera sobre 54 articulaciones absolutas (dos brazos y dos manos) con tres camaras: cabeza, muneca izquierda y muneca derecha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-language-action) basada en GR00T N1.7; backbone VLM `nvidia/Cosmos-Reason2-2B` + cabeza de accion (flow matching) |
| Parametros totales | ~3B (heredados de `nvidia/GR00T-N1.7-3B`); no se especifica el recuento exacto tras el fine-tune |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors) |
| Idiomas soportados | no disponible (las instrucciones de tarea estan en ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (checkpoints cada 10.000 pasos, solo modelo, sin estado del optimizador) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GR00T N1.7: un backbone vision-language (`nvidia/Cosmos-Reason2-2B`) que procesa las tres camaras y la instruccion textual, acoplado a un modulo de generacion de acciones que produce trayectorias de 30 frames. En este fine-tune se congelaron tanto el VLM como el codificador visual, de modo que solo se adaptaron las capas de accion y proyeccion. La representacion de estado y accion cubre 54 articulaciones absolutas (ambos brazos y ambas manos), y se anade una etiqueta de embodiment `NEW_EMBODIMENT` para distinguir la morfologia del robot FFW SH5.

El entrenamiento uso 161 episodios reales de teleoperacion (80 con el saggar redondo, 81 con el cuadrado) remuestreados de 30 fps a 10 fps (uno de cada tres frames), con las mismas instrucciones textuales que el dataset simulado de referencia (`learner1119/261209-POSCO-merge-10fps-sim-text`). Hiperparametros: learning rate 1e-4, warmup 0.05, weight decay 1e-5, batch global 32, semilla 42, 50.000 pasos con checkpoints cada 10.000. Se ejecuto en una unica NVIDIA B200 usando el codigo de la rama `n1.7-doyoung-h100` del repositorio `KimDoYoung1997/Isaac-GR00T`. No se documenta RLHF, DPO ni post-entrenamiento por preferencias; es un fine-tune supervisado de imitacion.

## Capacidades

- Manipulacion bimanual especializada: ejecuta dos tareas concretas de pick-and-place (saggar redondo a bandeja izquierda con mano izquierda; saggar cuadrado a bandeja derecha con mano derecha).
- Control de 54 articulaciones absolutas (dos brazos y dos manos) con horizonte de accion de 30 frames.
- Percepcion multimodal con tres camaras (cabeza, muneca izquierda, muneca derecha).
- Seguimiento de instrucciones textuales en ingles para seleccionar entre las dos tareas entrenadas.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso agentico.
- No se documenta capacidad multilingue ni modo de pensamiento explicito.
- No se documentan capacidades de vision general (captioning, VQA) fuera del uso como backbone VLA.

## Casos de uso

- Automatizacion de pick-and-place industrial en linea POSCO: el modelo ejecuta las dos tareas de traslado de saggar redondo y cuadrado con el brazo correspondiente, adecuado porque fue entrenado especificamente sobre teleoperacion real de esa celda.
- Prototipado rapido de politicas VLA en robotica de fabricacion: sirve como punto de partida para equipos que quieran adaptar GR00T N1.7 a una nueva celda con pocos episodios (161 en este caso), gracias al backbone VLM congelado.
- Evaluacion de pipelines de fine-tuning de GR00T: util para comparar hiperparametros (lr, batch, pasos) y estrategias de congelacion sobre una tarea industrial concreta.
- Investigacion en imitacion bimanual con camaras de muneca: el uso de `cam_wrist_left` y `cam_wrist_right` permite estudiar el impacto de la percepcion egocentrica en tareas de precision.
- Benchmark interno de robustez ante cambios de iluminacion o posicion de objetos en una celda POSCO, comparando los checkpoints 10k, 20k, 30k, 40k y 50k.
- Base para destilacion o adaptacion a otros brazos robóticos mediante la etiqueta `NEW_EMBODIMENT`, reutilizando el conocimiento del backbone Cosmos-Reason2-2B.
- Docencia y demos de VLA: el tamano (~3B) y el formato safetensors permiten desplegarlo en un solo nodo con GPU de 80 GB para demostraciones controladas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de exito, MAE de trayectoria, ni comparaciones con el modelo base o con el dataset simulado.

## Requisitos de hardware

- VRAM estimada para inferencia en precision nativa (bf16/fp16): aproximadamente 6-8 GB solo para pesos del modelo (~3B parametros), mas overhead de activaciones y del codificador visual; se recomienda reservar 16-24 GB.
- GPU recomendadas: NVIDIA B200 (usada en entrenamiento), A100 80 GB, H100 80 GB para entrenamiento o fine-tuning; para inferencia, A100 40 GB o RTX 4090 24 GB son suficientes en bf16.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) o RTX 3090 (24 GB) en bf16; en GPUs de 16 GB requeriria cuantizacion, que no se documenta.
- Opciones de despliegue: el codigo de referencia es `Isaac-GR00T` (rama `n1.7-doyoung-h100` de `KimDoYoung1997/Isaac-GR00T`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son frameworks de LLM, no de VLA).
- Latencia y throughput: no disponibles. A 10 fps el modelo debe producir una accion cada 100 ms; el horizonte de 30 frames permite ejecutar bloques de 3 segundos, pero no se publican mediciones reales.
- Nota de configuracion: `config.json` y `processor_config.json` referencian el backbone por una ruta de servidor; hay que sustituirla por `nvidia/Cosmos-Reason2-2B` o una copia local.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `learner1119/gr00t-n1.7-posco-real-merge-10fps-simtext-50k` | ~3B | horizonte de accion 30 frames | no disponible | Hugging Face (0 descargas) | Fine-tune industrial POSCO, 161 episodios |
| `nvidia/GR00T-N1.7-3B` (modelo base) | ~3B | no disponible en esta ficha | no disponible | Hugging Face (NVIDIA) | Modelo fundacional generalista; este fine-tune lo especializa |
| `nvidia/GR00T-N1.5-3B` (generacion anterior) | ~3B | no disponible | no disponible | Hugging Face (NVIDIA) | Version previa de la familia; cambios exactos no documentados aqui |
| `openvla/openvla-7b` | ~7B | no disponible | no disponible | Hugging Face | VLA open source de referencia; mayor tamano, sin fine-tune POSCO |

La comparacion cuantitativa de rendimiento no esta disponible porque el autor no publica benchmarks ni tasas de exito.

## Limitaciones y advertencias

- Especializacion extrema: solo se entreno para dos instrucciones concretas; fuera de esas tareas el comportamiento no esta caracterizado.
- Dataset pequeno (161 episodios) y de un unico entorno fisico; riesgo alto de sobreajuste a posiciones, iluminacion y objetos especificos de la celda POSCO.
- No se declara licencia: no se puede asumir uso comercial; hay que contactar con el autor o con NVIDIA (titular del modelo base) antes de desplegarlo.
- El backbone `nvidia/Cosmos-Reason2-2B` tiene su propia licencia, que puede imponer restricciones adicionales.
- Riesgo de alucinacion de acciones: al ser un modelo de imitacion, puede generar trayectorias plausibles pero fisicamente invalidas ante entradas fuera de distribucion.
- No hay informacion sobre sesgos, idiomas soportados ni evaluacion de seguridad.
- Los checkpoints son solo modelo (sin optimizador), lo que impide reanudar el entrenamiento exactamente desde el paso 50k.
- La configuracion referencia rutas de servidor para el backbone; sin corregirlas el modelo no carga.
- Fecha de creacion en el repositorio (2026-12-10) es posterior a la fecha actual de redaccion, lo que sugiere un posible error de metadatos o un repositorio de prueba; conviene verificar su procedencia antes de usarlo en produccion.
- No hay demos, videos ni evaluacion cuantitativa publicados.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-posco-real-merge-10fps-simtext-50k
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Backbone VLM: https://huggingface.co/nvidia/Cosmos-Reason2-2B
- Dataset de referencia: https://huggingface.co/datasets/learner1119/261209-POSCO-merge-10fps-sim-text
- Codigo de entrenamiento (fork): https://github.com/KimDoYoung1997/Isaac-GR00T
- Repositorio oficial Isaac-GR00T (NVIDIA): https://github.com/NVIDIA/Isaac-GR00T
