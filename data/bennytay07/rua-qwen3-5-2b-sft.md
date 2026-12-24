# bennytay07/rua-qwen3.5-2b-sft

## Resumen

rua-qwen3.5-2b-sft es un modelo vision-lenguaje de 2.213.241.664 parametros (unos 2,2 mil millones) derivado de Qwen/Qwen3.5-2B mediante fine-tuning supervisado (SFT) por bennytay07. Su funcion es controlar un brazo robotico escribiendo scripts cortos de Python que invocan herramientas del robot; recibe una tarea y fotogramas de camara, devuelve un script, lee su salida y continua el bucle hasta completar la tarea o agotar los turnos.

El modelo se entrena por destilacion de trazas exitosas de un agente robotico de 27B (Fast-RUA-27B-RL) sobre el benchmark LIBERO-Spatial, y esta especializado en una unica tarea: coger el cuenco correcto de entre dos y colocarlo en un plato. No es autonomo: requiere el arnes de Fast-RUA para construir el prompt y ejecutar los scripts, y SAM 3 para localizar los objetos.

Es relevante porque demuestra que un VLM de 2B entrenado por destilacion de un profesor de 27B puede igualar casi el rendimiento del profesor en simulacion (85/100 frente a 90/100 en el cuenco negro) y ejecutarse en GPUs de consumo tras convertir a MLX 8 bits, lo que abre la puerta a agentes roboticos locales de bajo coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (Qwen3.5-2B); el codificador de vision se mantiene congelado durante el SFT |
| Parametros totales | 2.213.241.664 (~2,2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 32.768 tokens (secuencia mas larga usada en entrenamiento) |
| Tipos de cuantizacion | 8 bits via MLX (mencionado para el brazo real); no se documentan otras cuantizaciones |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); exportable a MLX |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un VLM de tipo image-text-to-text, y se le aplica SFT completo sobre todos los pesos excepto el codificador de vision (sin LoRA). El entrenamiento utiliza 492 ejecuciones exitosas del profesor Fast-RUA-27B-RL (de 495 intentos) sobre nueve de las diez tareas de LIBERO-Spatial; aproximadamente el 40% emplea cuenco rojo, azul o amarillo. Se excluyen los turnos en los que el propio script del profesor fallaba.

Hiperparametros: 4 epocas (492 pasos), tasa de aprendizaje 1e-5 con 3% de calentamiento y decaimiento coseno, lote de 4 ejecuciones completas, secuencia maxima de 32.768 tokens y una unica A100 de 80 GB. El razonamiento se desactiva en entrenamiento (enable_thinking=False). Los pesos de prediccion multi-token (MTP) del modelo base no se incluyen en la publicacion, y generation_config.json anade la parada en el token de fin de respuesta del modelo.

## Capacidades

- Generacion de scripts cortos de Python que llaman a herramientas del robot a partir de una tarea y fotogramas de camara.
- Bucle agentico multi-turno: lee la salida del script ejecutado y decide el siguiente paso hasta completar la tarea o agotar turnos.
- Percepcion visual image-text-to-text (una o varias camaras, incluyendo solo la camara del gripper).
- Razonamiento con modo de pensamiento desactivable mediante la etiqueta de configuracion enable_thinking.
- Uso de herramientas (tool calling) restringido al conjunto de herramientas de Fast-RUA.
- Idioma: solo ingles.

## Casos de uso

- Recogida y colocacion de cuencos en simulacion LIBERO-Spatial: el modelo resuelve el 85% de los intentos en el cuenco negro y el 85% (17/20) en el cuenco verde no visto en entrenamiento, con el arnes de Fast-RUA y SAM 3.
- Control local de un brazo SO-101 en Mac: tras exportar a MLX 8 bits, coloco el cuenco en el plato en 2 de 3 intentos reales usando solo la camara del gripper.
- Validacion de destilacion profesor-alumno: sirve como referencia para medir cuanto de un agente de 27B se transfiere a un modelo de 2B (90/100 frente a 85/100).
- Investigacion en agentes roboticos con bajo presupuesto: un modelo de 2,2B cabe en una GPU de 24 GB y permite iterar rapidamente sobre prompts y harnesses.
- Ensayo de pipelines de vision: combinado con SAM 3 y camaras de profundidad, sirve para probar la conversion de segmentaciones 2D a posiciones 3D.
- Demostraciones educativas de control por codigo: el modelo ilustra el patron "percibir, escribir script, ejecutar, observar".

## Benchmarks y rendimiento

| Modelo | Cuenco negro (LIBERO-Spatial) | Cuenco verde (no visto) |
|---|---|---|
| Fast-RUA-27B-RL (profesor) | 90/100 | 18/20 |
| rua-qwen3.5-2b-sft (este modelo) | 85/100 | 17/20 |
| rua-qwen3.5-2b-semi-opd | 83/100 | 12/20 |
| Qwen3.5-2B sin entrenar | 0/30 | no probado |

Muestreo: temperatura 1.0, top-p 0.95, mismos disenos iniciales para todos los modelos, ninguno usado en entrenamiento. Con una sola camara y sin profundidad, el modelo resolvio 41 de 50 intentos en cinco de las diez tareas tras corregir el filtrado de contornos de SAM 3 (34/50 antes). El 25% de sus scripts en la prueba del cuenco negro terminaron en error, frente al 2% del profesor, concentrandose la mayoria en ejecuciones fallidas.

## Requisitos de hardware

- VRAM estimada: el autor indica que 24 GB son suficientes para un modelo de 2B; en bfloat16 los 2,2B parametros ocupan unos 4,4 GB de pesos mas cache KV, y en MLX 8 bits alrededor de 2,2 GB.
- GPU de entrenamiento: una A100 de 80 GB fue suficiente para el SFT completo a 32.768 tokens de secuencia.
- GPU de inferencia recomendadas: A100/H100 para lotes grandes; RTX 4090 o similar de 24 GB para inferencia comoda.
- GPU de consumo: cabe en tarjetas de 24 GB y, en cuantizacion 8 bits MLX, en Mac con memoria unificada.
- Despliegue: transformers (AutoModelForImageTextToText), exportacion a MLX (rua mac export); requiere SAM 3 y el arnes Fast-RUA.
- Latencia y throughput: no disponibles.
- Simulacion: Linux con GPU NVIDIA y token de Hugging Face con acceso a SAM 3 (infra/setup_gpu.sh y infra/setup_sim.sh).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | LIBERO-Spatial (cuenco negro) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rua-qwen3.5-2b-sft | ~2,2B | 32.768 tokens | 85/100 | Apache 2.0 | Hugging Face |
| Fast-RUA-27B-RL | 27B | no disponible | 90/100 | Apache 2.0 | Hugging Face |
| rua-qwen3.5-2b-semi-opd | ~2,2B | no disponible | 83/100 | Apache 2.0 | Hugging Face |
| Qwen3.5-2B (base) | ~2,2B | no disponible | 0/30 | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Una sola tarea: entrenado y probado unicamente para coger un cuenco y ponerlo en un plato; no es un agente general.
- Tarea del cajon: 0 de 10 intentos cuando el cuenco esta dentro de un cajon; el profesor tambien obtiene 0 de 10 y esa tarea se excluyo del entrenamiento.
- Una sola semilla de entrenamiento: con 100 intentos por modelo, las diferencias pequenas pueden ser ruido estadistico.
- Dependencias externas: sin el arnes Fast-RUA y SAM 3 no es utilizable; SAM 3 tiene su propia licencia distinta de Apache 2.0.
- Tasa de errores en scripts del 25% frente al 2% del profesor, lo que degrada la fiabilidad en ejecuciones largas.
- Brazo real: los resultados reales (2/3) usan codigo adicional (aim_help) que no se emplea en las puntuaciones de simulacion; no hay capa de seguridad, por lo que se exigen limites de velocidad y de espacio de trabajo y una persona lista para detener el robot.
- Idioma: solo ingles; no se documenta soporte multilingue.
- Riesgo de alucinacion: no se ha evaluado de forma independiente; el modelo podria generar llamadas a herramientas o coordenadas incorrectas.
- Sesgos: no se documentan sesgos conocidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bennytay07/rua-qwen3.5-2b-sft
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Profesor (Fast-RUA-27B-RL): https://huggingface.co/Haodong082399/Fast-RUA-27B-RL
- Variante SFT + Semi-OPD: https://huggingface.co/bennytay07/rua-qwen3.5-2b-semi-opd
- Arnes Fast-RUA: https://github.com/roboterax/Fast-RUA
- SAM 3: https://huggingface.co/facebook/sam3
- Repositorio rua_local_vlms: https://github.com/bennytay/rua_local_vlms
- Guia del brazo real SO-101: https://github.com/bennytay/rua_local_vlms/blob/main/docs/so101.md
- Configuracion de entrenamiento: https://github.com/bennytay/rua_local_vlms/blob/main/configs/study.yaml
- Guia de entrenamiento: https://github.com/bennytay/rua_local_vlms/blob/main/docs/training.md
- Registro de entrenamiento: train_log.jsonl (en el repositorio de Hugging Face)
- Paper: https://arxiv.org/abs/2612.06021
