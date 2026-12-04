# kimyg119/Igris_Teleop_Box_Palletizing_GR00T_N17_17D_Trimmed

## Resumen

Igris_Teleop_Box_Palletizing_GR00T_N17_17D_Trimmed es una política robótica de manipulación bimanual obtenida mediante fine-tuning de `nvidia/GR00T-N1.7-3B`, un modelo visión-lenguaje-acción (VLA) de NVIDIA con 3.144.016.000 parámetros. Lo desarrolla el usuario kimyg119 y está pensado para una tarea muy concreta: apilar y paletizar cajas de cartón con un robot de dos brazos y cintura de tres ejes (17 grados de libertad en total). El modelo parte de un backbone VLM congelado (Cosmos-Reason2, torre de visión más modelo de lenguaje) y entrena únicamente el llamado action expert, es decir, la cabeza que genera las trayectorias de articulaciones.

La relevancia de esta ficha es doble. Por un lado, muestra el flujo de trabajo típico de LeRobot para adaptar un VLA generalista a un embodiment nuevo: se registra un slot de embodiment (el 10), se normaliza el estado y la acción y se entrena solo el proyector correspondiente, sin tocar el resto de la red. Por otro, documenta con detalle las decisiones de curación de datos: se eliminan tramos de parada de más de 0,2 segundos y se descartan episodios en los que la mano izquierda queda más de 2 cm por encima de la derecha en el momento del agarre, lo que reduce el dataset de 463.905 a 381.750 fotogramas.

El resultado es un checkpoint de 30.000 pasos con loss de validación de 0,0409 y un MAE en bucle abierto de 0,0194 rad sobre 512 fotogramas de validación. El autor advierte explícitamente de que no se ha validado el rendimiento en un robot real y de que las cifras son métricas offline. La licencia es la de NVIDIA (nvidia-license), no una licencia open source permisiva, lo que condiciona su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VLA basada en GR00T N1.7: backbone VLM Cosmos-Reason2 (torre de visión + modelo de lenguaje) congelado más action expert entrenado (flow matching) |
| Parámetros totales | 3.144.016.000 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (las instrucciones de la tarea están en inglés) |
| Licencia | nvidia-license (etiqueta `license: other`) |
| Formato de pesos | safetensors (librería LeRobot; repo de 75,5 GB) |
| Modelo base | nvidia/GR00T-N1.7-3B |
| Dataset de entrenamiento | kimyg119/Igris_Teleop_Box_Palletizing (834 episodios, 463.905 fotogramas a 15 Hz; tras curación, 381.750 fotogramas y 445 episodios de entrenamiento) |
| Dimensión de estado | 17 articulaciones (rad) |
| Dimensión de acción | 16 pasos × 17 articulaciones, objetivos absolutos en rad, intervalo de 1/15 s |
| Entradas | 3 imágenes RGB (`head_cam`, `left_cam`, `right_cam`) + estado de 17 articulaciones + instrucción de texto |
| Pasos de entrenamiento | 30.000 (checkpoints intermedios en 15k, 18k, 20k, 25k y 28k) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de GR00T N1.7: un backbone VLM (Cosmos-Reason2) que procesa las tres cámaras y la instrucción de lenguaje, y un action expert que genera secuencias de acciones mediante flow matching. En este fine-tuning el backbone queda completamente congelado y solo se actualizan los módulos del action expert asociados al embodiment nuevo. El registro del embodiment usa la etiqueta `new_embodiment` y el slot de proyector 10, que en el checkpoint base está sin preentrenar (los slots preentrenados son del 24 al 27). El autor verifica mediante auditorías (`first_update_audit.json`, `embodiment_registration.json`) que el optimizador solo actualiza el slot 10 y que el resto permanece intacto.

El entrenamiento usa 445 episodios tras la curación, con estado normalizado por cuantiles q01/q99 al rango [-1, 1] y acciones expresadas internamente como desplazamiento relativo respecto al estado actual, que el postprocesador convierte de nuevo a objetivos absolutos. La generación de acción es un chunk de 16 pasos con padding interno de 40 pasos × 132 ejes. La loss de validación se calcula sobre 2.048 fotogramas de 21 episodios con semillas de ruido y tiempo fijas; el mínimo se alcanza en el paso 8.000 (0,0294) y a 30.000 pasos sube a 0,0409, señal de cierto sobreajuste. El MAE en bucle abierto mejora de 0,0210 rad (15k) a 0,0194 rad (28k y 30k), con el mejor valor en el eje de cintura (0,0076 rad).

## Capacidades

- Generación de trayectorias de 16 pasos de articulaciones para un robot bimanual de 17 grados de libertad (14 de brazos y 3 de cintura).
- Comprensión de una instrucción de lenguaje fija en inglés para la tarea de paletizado ("Grasp the stack of three boxes on the right with both hands and load it into the roll container on the left.").
- Fusión de tres vistas RGB (cabeza, mano izquierda, mano derecha) con el estado propioceptivo de las articulaciones.
- Control de agarre bimanual coordinado: el filtrado del dataset elimina precisamente los episodios con descoordinación vertical entre manos, de modo que el modelo aprende agarres simétricos.
- Generalización limitada a un único embodiment (el robot Igris con esa configuración de 17 ejes); no es un modelo de propósito general.
- No soporta tool calling, function calling, agentes multi-paso, visión general, audio ni modo de razonamiento explícito: es una política de control motor, no un asistente.

## Casos de uso

- Paletizado de cajas en línea de producción: el modelo recibe las tres cámaras y el estado articular y devuelve un chunk de 16 objetivos absolutos a 15 Hz, suficiente para cerrar el bucle de control de un robot bimanual que apila cajas en un contenedor.
- Investigación en aprendizaje por imitación: sirve como ejemplo reproducible de fine-tuning de GR00T N1.7 con LeRobot 0.6.2, incluyendo el registro de un embodiment nuevo y la auditoría de qué parámetros se actualizan.
- Estudio de curación de datos: la comparación con el modelo de referencia `kimyg119/Igris_Teleop_Box_Palletizing_GR00T_N17_17D` permite medir el efecto de eliminar paradas y de filtrar agarres asimétricos sobre la loss y el MAE.
- Prototipado de políticas VLA en laboratorio: con 3.144 millones de parámetros y pesos en safetensors, puede cargarse en una GPU de gama alta para experimentar con variantes de preprocesado de imagen (resolución original frente a 256×256).
- Base para transferencia a otros robots bimanuales: el esquema de grupos `left_arm` (0–6), `right_arm` (7–13) y `waist` (14–16) con normalización por cuantiles se puede reutilizar para registrar un embodiment distinto en el slot 10.
- Docencia y divulgación: el repositorio documenta el pipeline completo (dataset, checkpoints intermedios, métricas offline) y sirve para explicar cómo se evalúa una política robótica antes de desplegarla en hardware real.
- Automatización de tareas de carga en almacén: aunque no está validado en robot real, el objetivo declarado (cargar pilas de tres cajas en un contenedor rodante) encaja en escenarios logísticos donde se quiera evaluar la viabilidad de un VLA frente a planificación clásica.

## Benchmarks y rendimiento

El autor solo publica métricas offline sobre episodios de validación no usados en entrenamiento. No hay resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque no aplican a una política de control motor.

| Paso | Revisión | Loss de validación | MAE bucle abierto (rad) | Brazo izq. | Brazo der. | Cintura |
|---:|---|---:|---:|---:|---:|---:|
| 15.000 | `step-015000` | 0,0326 | 0,0210 | 0,0241 | 0,0231 | 0,0090 |
| 18.000 | `step-018000` | 0,0335 | 0,0200 | 0,0229 | 0,0221 | 0,0087 |
| 20.000 | `step-020000` | 0,0358 | 0,0205 | 0,0235 | 0,0227 | 0,0087 |
| 25.000 | `step-025000` | 0,0392 | 0,0196 | 0,0225 | 0,0217 | 0,0079 |
| 28.000 | `step-028000` | 0,0405 | 0,0194 | 0,0222 | 0,0215 | 0,0077 |
| 30.000 | `step-030000`, `main` | 0,0409 | 0,0194 | 0,0222 | 0,0216 | 0,0076 |

La loss de validación se mide sobre 2.048 fotogramas de 21 episodios con semillas fijas de ruido y tiempo. El MAE se calcula sobre 512 fotogramas generando chunks de 16 pasos con 4 pasos de denoising. El autor advierte de que estas cifras no son comparables con las del modelo de referencia porque el conjunto de validación también se ha recortado (se han eliminado tramos de parada).

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): en torno a 6–7 GB solo para los pesos de 3.144 millones de parámetros, más el overhead de activaciones y del backbone de visión; en la práctica conviene reservar 16 GB o más.
- GPU recomendadas: A100, H100 o L40S para despliegue con margen; RTX 4090 (24 GB) es suficiente para inferencia en bf16 de un solo proceso.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 (24 GB) y probablemente en RTX 4080 (16 GB) con cuidado en el tamaño de lote. No se han publicado variantes cuantizadas (GGUF, AWQ, GPTQ), así que no hay cifras para GPUs de 8 GB.
- Opciones de despliegue: LeRobot 0.6.2 con el extra de GR00T, que reconstruye la arquitectura del modelo base y sobrescribe los pesos; requiere acceso a `nvidia/GR00T-N1.7-3B`. No se documenta soporte para vLLM, TGI, llama.cpp u Ollama, que no encajan con una política de control motor.
- Latencia y throughput: no disponibles. El modelo genera chunks de 16 acciones con 4 pasos de denoising; el autor no publica tiempos de inferencia ni frecuencia de control alcanzable en hardware concreto.
- Almacenamiento: el repo ocupa 75,5 GB, por lo que conviene disponer de ese espacio libre antes de descargar.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Igris_Teleop_Box_Palletizing_GR00T_N17_17D_Trimmed (este) | 3.144 M | no disponible | Paletizado bimanual 17D, fine-tuning de GR00T N1.7 | nvidia-license | Hugging Face, 29 descargas |
| kimyg119/Igris_Teleop_Box_Palletizing_GR00T_N17_17D | 3.144 M (mismo base) | no disponible | Misma tarea, dataset sin curar | nvidia-license | Hugging Face |
| nvidia/GR00T-N1.7-3B | 3.000 M aprox. | no disponible | VLA generalista para robots humanoides | nvidia-license | Hugging Face (modelo base) |
| Políticas de imitación tipo ACT o Diffusion Policy en LeRobot | variable (decenas de millones) | no disponible | Control visomotor de un solo brazo o bimanual | MIT/Apache en muchos casos | Hugging Face y repositorios LeRobot |

La comparación directa más útil es con el modelo de referencia del mismo autor: comparten configuración de entrenamiento y solo difieren en la curación del dataset, aunque el propio autor advierte de que las métricas no son directamente comparables porque el conjunto de validación también cambió. Frente al GR00T N1.7 base, este checkpoint gana especialización a costa de perder generalidad. Frente a políticas ligeras como ACT o Diffusion Policy, la ventaja es la integración de lenguaje e imágenes en un backbone VLM grande; la desventaja es el coste computacional y la dependencia de la licencia de NVIDIA.

## Limitaciones y advertencias

- El autor declara explícitamente que no ha validado el rendimiento en un robot real; todas las cifras son offline y pueden no trasladarse al hardware.
- La loss de validación empeora a partir del paso 8.000 (0,0294) y llega a 0,0409 en el paso 30.000, lo que sugiere sobreajuste; conviene evaluar checkpoints intermedios como `step-025000` o `step-028000`.
- Las métricas no son comparables con las del modelo de referencia porque el conjunto de validación también se ha recortado al eliminar tramos de parada.
- El modelo está entrenado con una única instrucción de lenguaje fija en inglés; no se ha demostrado que responda a otras órdenes ni a variaciones de la frase.
- El embodiment está fijado al robot Igris con 17 ejes (14 de brazos y 3 de cintura); reutilizarlo en otro robot exige registrar un embodiment nuevo y reentrenar el action expert.
- La cámara de cabeza debe ser un fotograma ojo de pez sin márgenes negros: los episodios a 720p del dataset venían sobre un lienzo de 1080p y el margen se recortó durante el entrenamiento, por lo que una entrada con bordes negros degradará la predicción.
- La licencia `nvidia-license` no es open source; el uso comercial está sujeto a los términos de NVIDIA y hay que revisar el archivo LICENSE del repositorio antes de desplegar.
- El repositorio pesa 75,5 GB y requiere descargar también el modelo base, lo que complica su uso en entornos con ancho de banda o almacenamiento limitados.
- Riesgo de alucinación en el sentido de generar trayectorias plausibles pero incorrectas: al ser una política de flow matching sin verificación física, puede producir objetivos articulares que colisionen o no alcancen el objeto.
- Sesgos de datos: el filtrado elimina agarres con la mano izquierda más de 2 cm por encima de la derecha, de modo que el modelo puede fallar en configuraciones asimétricas legítimas que no estén representadas.
- No hay información sobre sesgos demográficos o culturales porque el modelo no procesa personas ni texto libre; su ámbito es el control motor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kimyg119/Igris_Teleop_Box_Palletizing_GR00T_N17_17D_Trimmed
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Dataset de entrenamiento: https://huggingface.co/datasets/kimyg119/Igris_Teleop_Box_Palletizing
- Modelo de referencia del mismo autor: https://huggingface.co/kimyg119/Igris_Teleop_Box_Palletizing_GR00T_N17_17D
- LeRobot (librería de despliegue): https://github.com/huggingface/lerobot
- No se han encontrado en la información proporcionada papers, blogs ni demos adicionales.
