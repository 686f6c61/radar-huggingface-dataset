# kimyg119/Igris_Teleop_Box_Palletizing_GR00T_N17_17D

## Resumen

Igris_Teleop_Box_Palletizing_GR00T_N17_17D es una política robótica de tipo vision-language-action (VLA) obtenida por ajuste fino del modelo base nvidia/GR00T-N1.7-3B sobre un conjunto de datos de teleoperación propio del autor (kimyg119). El modelo resuelve una tarea concreta de paletizado de cajas: agarrar una pila de tres cajas con ambas manos y cargarla en un contenedor con ruedas situado a la izquierda. Es un caso de uso muy específico de robot de doble brazo con cintura móvil, y su relevancia radica en que demuestra el flujo de trabajo de especialización de un VLA de propósito general mediante ajuste de una cabeza de acción.

Arquitectura y tamaño: el modelo base GR00T N1.7-3B emplea un backbone VLM (Cosmos-Reason2, con torre de visión y modelo de lenguaje) congelado durante el ajuste, más una cabeza de acción («action expert») que es lo único que se entrena. El checkpoint final tiene 3.144.016.000 parámetros totales, de los cuales 1.620,5 M corresponden a la cabeza de acción entrenable y 1.523,5 M al backbone congelado. No es un modelo de lenguaje conversacional: su salida es una secuencia de 16 pasos de posiciones articulares absolutas en 17 dimensiones (14 de brazos y 3 de cintura), a 15 Hz.

El modelo se distribuye en formato safetensors a través de la librería LeRobot 0.6.2 (con el extra de GR00T) y requiere acceso al modelo base de NVIDIA. El repositorio ocupa 75,5 GB y la licencia es la NVIDIA License (no es código abierto permisivo). El autor advierte explícitamente de que el rendimiento en robot real no ha sido validado; todas las métricas son offline sobre episodios de validación no usados en entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en GR00T N1.7: backbone VLM Cosmos-Reason2 (torre de vision + modelo de lenguaje) congelado + cabeza de accion flow-matching entrenable |
| Parametros totales | 3.144.016.000 |
| Parametros activos | no disponible (no es MoE) |
| Parametros entrenables | 1.620,5 M (cabeza de accion); 1.523,5 M congelados (backbone) |
| Longitud de contexto | no disponible (no aplica como contexto de texto; entrada: 3 imagenes RGB + estado 17D + instruccion de texto fija) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponible (la instruccion de texto es una frase fija en ingles) |
| Licencia | NVIDIA License (license_name: nvidia-license) |
| Formato de pesos | safetensors |
| Dimension de estado (state) | 17D (posiciones articulares en radianes) |
| Dimension de accion | 16 pasos x 17D posiciones articulares absolutas (rad), intervalo 1/15 s |
| Entradas de imagen | 3 camaras RGB: head_cam, left_cam, right_cam; preprocesado a 256x256 |
| Frecuencia de datos | 15 Hz |
| Embodiment tag / slot | new_embodiment / 10 |
| Tamano del repo | 75,5 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GR00T N1.7 de NVIDIA: un backbone VLM (Cosmos-Reason2, compuesto por torre de vision y modelo de lenguaje) que se mantiene congelado, y una cabeza de accion que se entrena mediante flow matching. La cabeza de accion genera chunks de 16 pasos temporales con 17 dimensiones articulares, usando internamente representaciones relativas (objetivo menos estado actual) y un postprocesador que reconstruye los objetivos absolutos sumando el estado en el momento de la inferencia. El espacio interno de la cabeza usa padding de 40 pasos x 132 ejes, con 16x17 validos.

El ajuste fino se realizo sobre el dataset kimyg119/Igris_Teleop_Box_Palletizing (834 episodios, 463.905 frames a 15 Hz). Se usaron 810 episodios para entrenamiento (449.372 frames) y 21 para validacion (13.992 frames); se excluyeron 3 episodios (793, 794 y 803) por ser registros de prueba sin movimiento o por inconsistencias graves entre comando y medicion (hasta 1,47 rad en el codo). El 10,4 % de los frames de entrenamiento (215 episodios) corresponden a sesiones sin rotacion de cintura (solo agarre). La instruccion de texto fue identica en todos los episodios y es la misma que se usa en inferencia.

Configuracion de entrenamiento: 30.000 pasos con batch de 160, optimizador AdamW con lr 1e-4, betas (0,9, 0,999), weight decay 1e-5, grad clip 1,0, warmup de 1.500 pasos seguido de schedule coseno, parametros en fp32 con autocast bf16, semilla 1000 y aumentacion de imagen por defecto de LeRobot. Solo se actualizo el slot de embodiment 10 (nuevo), verificado mediante auditoria (`training_recipe/first_update_audit.json`); los slots preentrenados (24-27) no se modificaron.

## Capacidades

- Generacion de trayectorias de accion para robot de doble brazo con cintura: produce chunks de 16 pasos x 17 articulaciones a 15 Hz.
- Control visomotor a partir de tres camaras RGB (cabeza y dos munecas) y una instruccion de texto fija.
- Tarea especifica de paletizado: agarrar una pila de tres cajas con ambas manos y cargarla en un contenedor con ruedas.
- Manejo de sub-tareas parciales: el modelo fue entrenado tambien con episodios de solo agarre (sin rotacion de cintura), por lo que puede ejecutar fases intermedias del proceso.
- Representacion relativa de acciones: internamente predice desplazamientos respecto al estado actual, lo que favorece la robustez ante pequenas variaciones de posicion inicial.
- No soporta tool calling, function calling, agentes multi-paso ni conversacion multilingue; no dispone de modo de razonamiento explicito ni capacidades de audio.
- No soporta `select_action()`; la API prevista es `predict_action_chunk()`.

## Casos de uso

- Paletizado automatizado en almacen: el modelo ejecuta la secuencia completa de agarre de una pila de tres cajas y carga en un contenedor con ruedas, usando las tres camaras para localizar la pila y el destino. Es su caso de uso principal y el unico entrenado de forma explicita.
- Investigacion en ajuste fino de VLA: sirve como referencia reproducible de como especializar GR00T N1.7-3B congelando el backbone y entrenando solo la cabeza de accion, con receta de entrenamiento y auditoria de slots incluida en el repositorio.
- Desarrollo de politicas de doble brazo con cintura movil: el esquema de 17 ejes (14 de brazos + 3 de cintura) y la definicion de grupos (`left_arm`, `right_arm`, `waist`) son reutilizables como plantilla para otros robots con morfologia similar.
- Evaluacion offline de politicas de robot: las metricas de validacion (loss de flow matching y MAE de bucle abierto) permiten comparar checkpoints y configuraciones sin necesidad de robot fisico.
- Pruebas de integracion con LeRobot 0.6.2: el ejemplo de codigo de la model card sirve para validar pipelines de preprocesado y postprocesado con camaras reales y estados articulares en radianes.
- Docencia y prototipado en robotica de manipulacion: al ser un modelo de 3B con requisitos de GPU moderados y API clara, es adecuado para experimentos academicos de imitation learning sobre tareas de pick-and-place.

## Benchmarks y rendimiento

Los unicos datos publicados son metricas offline de validacion sobre 21 episodios no usados en entrenamiento. La loss es flow-matching sobre 2.048 frames con semilla de ruido y tiempo fija; la MAE de bucle abierto se mide sobre 512 frames de validacion generando chunks de 16 pasos con 4 pasos de denoising, promediando 16x17 valores.

| Checkpoint | Loss de validacion | MAE bucle abierto (rad) | MAE brazo izq. | MAE brazo der. | MAE cintura |
|---|---:|---:|---:|---:|---:|
| step-015000 | 0,0222 | 0,0178 | 0,0206 | 0,0187 | 0,0093 |
| step-018000 | 0,0227 | 0,0177 | 0,0202 | 0,0191 | 0,0085 |
| step-020000 | 0,0238 | 0,0179 | 0,0207 | 0,0192 | 0,0083 |
| step-025000 | 0,0244 | 0,0165 | 0,0191 | 0,0178 | 0,0076 |
| step-028000 | 0,0250 | 0,0163 | 0,0190 | 0,0175 | 0,0072 |
| step-030000 (main) | 0,0250 | 0,0162 | 0,0189 | 0,0175 | 0,0071 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) ni evaluaciones en robot real en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no documentada por el autor. Como referencia orientativa, un modelo de 3,14B parametros en bf16 requiere aproximadamente 6,3 GB solo para pesos, mas el estado del optimizador no aplica en inferencia; con overhead de activaciones y las tres camaras a 256x256, es razonable esperar un consumo de 8-16 GB, aunque esta cifra no esta confirmada en la model card.
- GPU recomendadas: no especificadas. El codigo de ejemplo usa `device="cuda"` sin indicar modelo de GPU.
- Cabe en GPU de consumo: no confirmado. Por tamano de pesos (3,14B), seria viable en GPUs con 16-24 GB de VRAM, pero el autor no lo verifica.
- Opciones de despliegue: LeRobot 0.6.2 con el extra de GR00T, cargando primero la estructura del modelo base nvidia/GR00T-N1.7-3B y sobrescribiendo con los pesos de este repositorio. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son herramientas de LLM, no aplicables directamente a un VLA).
- Latencia y throughput: no disponibles. El control opera a 15 Hz (chunks de 16 pasos, 1,07 s), pero no se publican tiempos de inferencia medidos.
- Almacenamiento: el repositorio ocupa 75,5 GB, lo que requiere espacio en disco considerable ademas de los pesos del modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Igris_Teleop_Box_Palletizing_GR00T_N17_17D | 3,14B (1,62B entrenables) | 3 camaras RGB + estado 17D + texto fijo | Paletizado de cajas, doble brazo + cintura | NVIDIA License | Hugging Face (11 descargas) |
| nvidia/GR00T-N1.7-3B (base) | ~3B | VLA generalista | Manipulacion robotica general | NVIDIA License | Hugging Face |
| Politicas LeRobot genericas (p. ej. ACT, Diffusion Policy) | Variable (tipicamente <1B) | Imagenes + estado | Manipulacion de un solo brazo o configuraciones simples | Apache 2.0 / MIT segun implementacion | Hugging Face / GitHub |

La comparativa con modelos de la misma categoria es limitada: no se dispone de datos publicados de otros VLA ajustados para esta tarea concreta ni de benchmarks comunes. El modelo base GR00T N1.7-3B es el referente directo; las politicas clasicas de LeRobot (ACT, Diffusion Policy) son alternativas mas ligeras pero no incorporan backbone VLM ni generalizacion semantica a instrucciones en lenguaje natural.

## Limitaciones y advertencias

- Rendimiento en robot real no validado: el autor indica explicitamente que no se ha probado en hardware fisico; todas las metricas son offline.
- Instruccion de texto fija: el modelo solo fue entrenado con una unica frase en ingles; no generaliza a otras ordenes ni a variaciones de la tarea.
- Tarea unica: paletizado de una pila de tres cajas en un contenedor con ruedas; no es un modelo generalista de manipulacion.
- Dependencia del modelo base: requiere acceso a nvidia/GR00T-N1.7-3B y a LeRobot 0.6.2 con el extra de GR00T; no es autocontenido.
- Restricciones de licencia: la NVIDIA License no es una licencia de codigo abierto permisiva; el uso comercial esta sujeto a los terminos de NVIDIA, que deben revisarse antes de cualquier despliegue en produccion.
- Dependencia de calibracion de camaras: la camara de cabeza debe entregar frames ojo de pez sin margenes negros; los episodios a 720p con canvas negro 1080p requieren recorte previo.
- Sensibilidad al estado inicial: al usar acciones relativas normalizadas con q01/q99 de entrenamiento, estados fuera de ese rango se recortan (clip), lo que puede degradar el comportamiento.
- Riesgo de alucinacion de trayectorias: como todo modelo generativo, puede producir secuencias de accion fisicamente invalidas o inseguras; se recomienda validacion con limites de par y paradas de emergencia en el robot.
- Sesgos de dataset: 10,4 % de los frames de entrenamiento corresponden a sesiones sin rotacion de cintura, lo que puede sesgar el comportamiento hacia el agarre en lugar del ciclo completo.
- Repositorio de gran tamano (75,5 GB) y muy pocas descargas (11) y likes (0): no hay evidencia de uso comunitario ni de replicacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kimyg119/Igris_Teleop_Box_Palletizing_GR00T_N17_17D
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Dataset de entrenamiento: https://huggingface.co/datasets/kimyg119/Igris_Teleop_Box_Palletizing
- Licencia NVIDIA: incluida en el repositorio como LICENSE (enlace relativo en la model card)
- LeRobot (libreria): https://github.com/huggingface/lerobot
- No se han encontrado papers, blogs, repositorios de codigo ni demos adicionales en la informacion proporcionada.
