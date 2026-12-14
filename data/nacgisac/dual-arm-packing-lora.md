# Nacgisac/dual-arm-packing-lora

## Resumen

Dual-arm packing with Neso-4B es un adaptador LoRA de rango 8 publicado por el usuario Nacgisac sobre el modelo base molinx-ai/Neso-4B, orientado a la tarea de empaquetado con dos brazos robóticos UR5e en simulacion. No se trata de un modelo de lenguaje generalista, sino de un ajuste fino de las capas de adaptacion del decodificador de lenguaje sobre una politica visomotora que combina vision, tacto, propiocepcion y un controlador cartesiano. El repositorio tiene un tamano de 0,1 GB y contiene unicamente los pesos del adaptador en formato safetensors gestionados mediante la libreria PEFT.

El adaptador anade 13.959.168 parametros entrenables (rango 8, alpha 16) mientras mantiene congelado el codificador visual del modelo base. El entrenamiento parte de trayectorias generadas por el controlador y por un operador GPT en simulacion, y se completa con 17 demostraciones completas y revisiones adicionales de comandos de transporte y recuperacion de agarre, sumando 1.764 actualizaciones del optimizador en cuatro etapas. La seleccion final se hizo entre seis checkpoints mediante tres casos de validacion en bucle cerrado.

La relevancia de esta publicacion es acotada pero concreta: demuestra que un adaptador de bajo rango sobre un modelo base de 4B puede convertir una politica fallida (cero exitos de diez en el modelo base) en una politica con ocho exitos completos de diez en el panel original de diez semillas en MuJoCo 3.3.7 y robosuite 1.5.2. Es material de investigacion en simulacion, no validado en robots fisicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 8, alpha 16) sobre modelo base multimodal molinx-ai/Neso-4B; politica visomotora para manipulacion |
| Parametros totales | No disponible (el adaptador suma 13.959.168 parametros entrenables; el total del modelo base no se detalla en la informacion proporcionada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Modelo base | molinx-ai/Neso-4B, revision fijada 76f75446e79cadde4990f2fce670cb3d394f69b4 |
| Pipeline | robotics |
| SHA-256 del adaptador | 685e31dbd429ab64410ea9f044f35e1741e9368bb75135bd701e897145c658cd |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el decodificador de lenguaje del modelo base Neso-4B mediante LoRA de rango 8 y alpha 16, con el codificador visual congelado. La politica resultante consume estimaciones RGB-D calibradas, senal tactil, propiocepcion y un controlador cartesiano, y produce comandos de manipulacion para dos brazos UR5e en el simulador. El entrenamiento arranca con trayectorias de simulacion operadas por el controlador y por un operador GPT, y continua con 17 demostraciones completas generadas por GPT mas revision adicional de comandos de transporte y recuperacion de agarre. En total se realizaron 1.764 actualizaciones del optimizador repartidas en cuatro etapas.

La seleccion de checkpoint se hizo entre seis candidatos mediante tres casos de validacion en bucle cerrado, manteniendo cuatro trayectorias GPT separadas como conjunto reservado. La configuracion del adaptador conserva la ruta local del checkpoint base usada durante el entrenamiento, lo que obliga a indicar explicitamente la ruta del checkpoint base al lanzar la inferencia. No se documentan innovaciones de decodificacion especulativa, atencion lineal ni tecnicas de RLHF/DPO; el ajuste es de imitacion supervisada sobre trayectorias.

## Capacidades

- Manipulacion robotica bimanual en simulacion: empaquetado de tres bloques en una cesta con dos brazos UR5e.
- Percepcion multimodal: integra estimaciones RGB-D calibradas, senal tactil y propiocepcion junto con el estado del controlador cartesiano.
- Generacion de comandos de accion de bajo nivel para el controlador, incluyendo secuencias de agarre, transporte, colocacion, liberacion y confirmacion.
- Recuperacion de errores de agarre: segun la model card, los tres casos de perdida forzada de agarre se recuperaron con exito completo.
- Tolerancia a interrupciones de camara: dos de las tres interrupciones programadas ocurrieron y una derivo en exito completo tras la recuperacion de la camara.
- Ejecucion en bucle cerrado dentro del entorno de simulacion MuJoCo 3.3.7 y robosuite 1.5.2.
- No se documentan capacidades de tool calling, agentes multi-paso, generacion de texto general, codigo, matematicas, vision natural, audio ni modo de razonamiento explicito.

## Casos de uso

- Investigacion en manipulacion bimanual: usar el adaptador como politica de referencia para tareas de empaquetado con dos UR5e en robosuite, comparando contra el modelo base sin ajuste, que obtuvo cero exitos de diez.
- Reproduccion de experimentos: el repositorio de reproduccion (github.com/Charliechen0829/dual-arm-packing) permite lanzar la inferencia en bucle cerrado indicando la ruta local del checkpoint base, lo que facilita replicar el panel de diez semillas.
- Estudio de recuperacion de fallos: los episodios con perdida forzada de agarre y con interrupcion de camara sirven para analizar estrategias de recuperacion en politicas visomotoras.
- Base para ajuste con nuevos layouts: al ser un adaptador LoRA de bajo rango sobre un modelo de 4B, se puede reentrenar o extender con datos propios de otras tareas de empaquetado en simulacion.
- Evaluacion de robustez sensorial: permite medir el impacto de la senal tactil y de la propiocepcion en el exito de la tarea, dado que la politica las consume junto con RGB-D.
- Docencia y formacion en robotica: entorno simulado reproducible con dependencias fijadas (MuJoCo 3.3.7, robosuite 1.5.2) para practicas de aprendizaje por imitacion.
- Pruebas de integracion con controladores cartesianos: el adaptador emite comandos pensados para un controlador cartesiano, lo que permite ensayar sustituciones o calibraciones del mismo.

## Benchmarks y rendimiento

Los unicos resultados publicados son los de la evaluacion en simulacion descritos en la model card, sobre un panel de diez semillas en MuJoCo 3.3.7 y robosuite 1.5.2. No se aportan metricas estandar de NLP (MMLU, HumanEval, GSM8K) ni comparaciones numericas con otros adaptadores.

| Metrica (panel de 10 semillas) | Adaptador | Modelo base sin ajuste |
|---|---|---|
| Exitos completos | 8/10 | 0/10 |
| Cesta vacia colocada y tres bloques cargados | 9/10 | No disponible |
| Entrega, liberacion y confirmacion completadas | 8/10 | No disponible |
| Recuperacion tras perdida forzada de agarre | 3/3 | No disponible |
| Exito tras interrupcion de camara | 1 exito completo (2 de 3 interrupciones ocurrieron; un episodio fallo antes de la interrupcion) | No disponible |

El propio autor advierte que se trata de resultados de muestra pequena y que no garantizan el rendimiento en nuevas disposiciones, hardware o ajustes de precision.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia de orden de magnitud, el adaptador ocupa 0,1 GB y el modelo base es de 4B, pero no se documentan requisitos oficiales.
- GPU recomendadas: no disponible. No se especifican modelos de GPU en la model card.
- Compatibilidad con GPU de consumo: no confirmada; no hay datos publicados sobre cuantizaciones ni sobre ejecucion en GPUs consumer.
- Opciones de despliegue: la model card remite al repositorio de reproduccion github.com/Charliechen0829/dual-arm-packing, cuyo lanzador exige indicar explicitamente la ruta local del checkpoint base. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nacgisac/dual-arm-packing-lora (este) | Adaptador LoRA de 13.959.168 parametros entrenables sobre Neso-4B | No disponible | 8/10 exitos completos en el panel de diez semillas | No disponible | Hugging Face, 0 descargas, 0 likes |
| molinx-ai/Neso-4B (modelo base) | 4B (segun el identificador) | No disponible | 0/10 exitos en el mismo panel | No disponible | Hugging Face |
| Otros adaptadores de manipulacion bimanual | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre alternativas comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- Ambito estrictamente simulado: el adaptador no ha sido validado en robots fisicos, segun la propia model card.
- Muestra pequena: los resultados de 8/10 y 9/10 proceden de diez semillas y el autor advierte que no garantizan rendimiento en nuevas disposiciones, hardware o ajustes de precision.
- Confusion de coordenadas: el modelo puede confundir coordenadas de objetos y de asas.
- Repeticion de comandos: puede repetir un comando hasta agotar el tiempo de espera (timeout).
- Dependencia de calibracion: requiere estimaciones RGB-D calibradas, senal tactil, propiocepcion y un controlador cartesiano concreto; fuera de ese esquema de herramientas el comportamiento no esta documentado.
- Ruta local en la configuracion: la configuracion del adaptador registra la ruta local del checkpoint base usada en entrenamiento, por lo que es necesario sobrescribirla al desplegar.
- Licencia no disponible: no se especifican terminos de uso comercial ni restricciones, lo que impide asumir permiso de explotacion.
- Idiomas no disponibles: no se documenta soporte linguistico, coherente con su naturaleza de politica robotica y no de modelo conversacional.
- Sin datos de sesgos, alucinacion textual ni contexto: no aplicables o no documentados en la informacion disponible.
- Repositorio sin traccion: cero descargas y cero likes en el momento de la consulta, sin senales de validacion externa por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nacgisac/dual-arm-packing-lora
- Modelo base Neso-4B: https://huggingface.co/molinx-ai/Neso-4B/tree/76f75446e79cadde4990f2fce670cb3d394f69b4
- Repositorio de reproduccion: https://github.com/Charliechen0829/dual-arm-packing
