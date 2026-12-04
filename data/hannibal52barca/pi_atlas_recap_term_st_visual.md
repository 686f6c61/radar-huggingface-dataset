# Hannibal52Barca/pi_atlas_recap_term_st_visual

## Resumen

Pi-Atlas RECAP es una funcion de valor (value function) de tipo RECAP construida sobre el backbone PaliGemma del modelo pi05_base y afinada por el autor Hannibal52Barca. No es un modelo de lenguaje ni un modelo de politica robotica: es un modulo de deteccion de exito y fallo pensado para monitorizar en linea la finalizacion de subtareas del sistema Pi-Atlas. Su salida es un valor escalar de progreso en el rango [0, 1], calculado a partir de una unica imagen de tres camaras y del estado del robot.

El modelo forma parte del monitor de terminacion Pi-Atlas, un componente que decide cuando una subtarea se ha completado o ha fallado durante un rollout de robotica. Recibe como entrada tres flujos visuales (camara base `zed_left` y dos camaras de muneca), un vector de estado de 21 dimensiones y un prompt de texto con el vocabulario de subtarea de entrenamiento. La salida es un valor continuo que, sumado a 1, representa el progreso normalizado hacia el final de la subtarea.

Su relevancia es practica: los sistemas de robotica basados en politicas tipo pi0.5 necesitan senales fiables de terminacion para encadenar subtareas sin supervision humana. Este checkpoint (paso 9999, batch 64, 10k pasos) se publica con licencia Apache 2.0 y pesos en formato Orbax, lo que lo hace reutilizable por la comunidad openpi, aunque con un ecosistema de despliegue mas restringido que los modelos de lenguaje convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PaliGemma (backbone de pi05_base) con cabeza de valor / completado, afinada |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en Orbax sin cuantizacion publicada) |
| Idiomas soportados | no disponible (prompts de subtarea en el vocabulario de entrenamiento) |
| Licencia | Apache 2.0 |
| Formato de pesos | Orbax (`params/`), estadisticas de normalizacion en `assets/` |

## Arquitectura y entrenamiento

El modelo reutiliza el backbone PaliGemma de pi05_base y lo afina para una tarea de regresion de valor. La formulacion es RECAP: un objetivo terminal por subtarea que asigna a cada frame un valor basado en los pasos restantes hasta el final de la subtarea, normalizado por la longitud maxima, con una penalizacion constante para los fallos. El checkpoint publicado corresponde al paso 9999 de un entrenamiento de 10.000 pasos con batch 64.

Las entradas son tres camaras (base `zed_left`, muneca izquierda y muneca derecha), un vector de estado de 21 dimensiones y un prompt de texto con la subtarea del vocabulario de entrenamiento. Los datos de entrenamiento proceden del split de entrenamiento de `adityx23/pi-atlas-full-640p-spatialanno`. La salida es un unico escalar de valor; el progreso se obtiene como valor + 1, acotado en [0, 1]. El modelo se carga mediante la configuracion openpi `pi05_recap_sa_term_st` junto con el parche `openpi_patch/pi_atlas_value_models.patch` del repositorio del monitor.

## Capacidades

- Estimacion de progreso de subtarea a partir de una unica imagen multi-camara y del estado del robot.
- Deteccion de completado en linea mediante umbral de progreso (recomendado > 0.85).
- Deteccion de fallo mediante deficit acumulado (recomendado > 2; variante con EMA de 1 s > 3).
- Clasificacion visual de completado combinada con la senal de valor (progreso > 0.2 y despues P(done now) > 0.7).
- Integracion con el monitor de terminacion Pi-Atlas para encadenar subtareas.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto: es una funcion de valor, no un modelo generativo de proposito general.

## Casos de uso

- Monitorizacion de terminacion en pipelines de robotica: el modelo evalua cada frame del rollout y emite un progreso en [0, 1] que el monitor compara con el umbral 0.85 para declarar completada una subtarea, evitando esperas fijas por temporizador.
- Deteccion temprana de fallos: el deficit acumulado (EMA de 1 s > 3) permite abortar un rollout cuando la politica se desvia, reduciendo tiempo de GPU y desgaste del hardware.
- Encadenamiento de subtareas en tareas de manipulacion de largo horizonte: al confirmar la finalizacion de cada subtarea, el sistema puede lanzar la siguiente instruccion sin intervencion humana.
- Evaluacion automatizada de politicas pi0.5: el valor de progreso sirve como metrica continua de exito por subtarea en experimentos de investigacion, mas informativa que una etiqueta binaria.
- Filtrado de datos de demostracion: aplicar el detector a trayectorias grabadas para descartar episodios con fallos o terminaciones ambiguas antes de reentrenar.
- Supervision en tiempo de ejecucion con multiples camaras: al usar vista base y ambas munecas, es adecuado para tareas donde la oclusion de la camara base impide juzgar el exito solo con la vista frontal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el repositorio ocupa 10.9 GB, por lo que se necesita al menos una GPU con esa capacidad de memoria libre para cargar los pesos en Orbax sin cuantizar.
- GPU recomendadas: no disponible en la model card; por el tamano del backbone PaliGemma, se requiere una GPU de datacenter (A100, H100) o una consumer de gama alta con memoria suficiente.
- Cabe en consumer GPU: no confirmado; depende del tamano exacto de los pesos y de si se aplica cuantizacion, dato no publicado.
- Opciones de despliegue: carga mediante openpi (`cfg.model.load(restore_params(<repo>/params))`) o a traves del wrapper detector del monitor de terminacion. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pi-Atlas RECAP (este) | Funcion de valor sobre PaliGemma | no disponible | no disponible | Apache 2.0 | Hugging Face, Orbax |
| pi05_base | Politica robotica (openpi) | no disponible | no disponible | no disponible | openpi |
| Alternativas de deteccion de exito | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos publicos de benchmarks ni de modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Es una funcion de valor, no un modelo generativo: no produce texto, codigo ni razonamiento; cualquier uso fuera de la deteccion de terminacion no esta soportado.
- Depende del vocabulario de subtareas del entrenamiento: prompts fuera de ese vocabulario pueden degradar la calibracion del valor.
- Requiere exactamente las tres camaras y el vector `state_21`; un montaje distinto invalida las estadisticas de normalizacion de `assets/`.
- Los umbrales recomendados (0.85, deficit > 2, EMA > 3) estan ajustados por rollout y pueden necesitar recalibracion en otro entorno o robot.
- Riesgo de falsos positivos y negativos en la deteccion de completado; la model card recomienda el filtro visual adicional para mitigarlo.
- No hay informacion sobre sesgos, alucinacion en sentido linguistico ni cobertura multilingue, al no ser un modelo de lenguaje.
- Licencia Apache 2.0 permite uso comercial, pero el codigo y el parche del monitor se distribuyen en un repositorio separado cuyo regimen de licencia no se detalla en la informacion disponible.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de validacion independiente por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Hannibal52Barca/pi_atlas_recap_term_st_visual
- Repositorio del monitor de terminacion: https://github.com/HannibalofBarca/pi_atlas_termination_monitor
- Repositorio de funciones de valor: https://github.com/HannibalofBarca/pi_atlas_value_functions
- Dataset de entrenamiento: `adityx23/pi-atlas-full-640p-spatialanno` (referenciado en la model card, sin URL directa en la informacion disponible)
