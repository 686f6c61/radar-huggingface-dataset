# Geoffrey19/cei2-pi05-base-drawer295-fp32

## Resumen

cei2-pi05-base-drawer295-fp32 es una politica robotica (vision-language-action, VLA) obtenida por ajuste fino completo del modelo base pi05 de Physical Intelligence sobre 295 episodios reales de una tarea de manipulacion con brazo Franka FR3 y mano LEAP. La tarea consiste en abrir un cajon, recoger un objeto de la mesa, colocarlo dentro y cerrar el cajon. El modelo tiene 3.616.757.520 parametros (3,62 B) almacenados en float32 y un repositorio de 14,5 GB.

El modelo parte de pi05_base (openpi) y se entrena durante 20.000 pasos con un objetivo de flow matching, usando trozos de 16 acciones de posiciones articulares absolutas en 23 dimensiones (7 del brazo y 16 de la mano). Los datos provienen de dos releases de demostraciones teleoperadas a 15 Hz, con 162.133 frames en total y una unica camara RGB exterior de 640x480.

Es relevante como ejemplo reproducible de post-entrenamiento de una politica VLA fundacional sobre hardware real (FR3 + LEAP) y como artefacto concreto para quien quiera replicar el pipeline de openpi con datos propios. No obstante, el autor no reporta evaluacion: no hay split de validacion, no se midio exito de tarea y todas las metricas publicadas son perdidas de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (pi05, openpi) con flow matching; backbone transformer no detallado en la model card |
| Parametros totales | 3.616.757.520 (3,62 B; 812 tensores) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; pesos publicados en float32 (entrenamiento con autocast bfloat16) |
| Idiomas soportados | no disponible (modelo de robotica; la entrada es estado + imagen) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors), mas metadata.pt, norm_stats.json y configuracion Python |
| Dimension de estado/accion | 23 posiciones articulares absolutas en radianes |
| Horizonte de accion | chunks de 16 pasos |
| Entrada visual | 1 camara RGB exterior, 640x480 |
| Frecuencia de datos | 15 Hz |
| Biblioteca | openpi (requiere commit 215abfb y el parche transformers_replace) |

## Arquitectura y entrenamiento

El modelo es una politica pi05 de openpi, un modelo vision-language-action que combina un backbone de lenguaje y vision con un cabezal de acciones entrenado mediante flow matching. La entrada de estado se cuantiliza y discretiza dentro del prompt (discrete_state_input=True, opcion por defecto de pi05 en openpi), y la salida son chunks de 16 acciones de 23 dimensiones en posiciones articulares absolutas. No se detalla en la model card el numero de capas, dimension oculta ni el backbone exacto.

El ajuste fino se realizo durante 20.000 pasos con batch 32 (8 por GPU en 4 GPUs), learning rate pico de 2e-5 tras 500 pasos de warmup y decaimiento coseno hasta 1e-6, con pesos maestros en float32 y autocast bfloat16, sin EMA. Los datos son 295 episodios (162.133 frames a 15 Hz) de dos releases de la misma tarea y operador: 200 episodios con teleoperacion t265 y 95 episodios suplementarios con teleoperacion vive, fusionados sin cambiar valores ni imagenes, solo renumerando. La perdida de flow matching bajo de 0,1643 en los primeros 100 pasos a 0,0132 en el tramo 19.000-20.000. Una innovacion practica destacable es la gestion explicita del orden articular: el modelo opera en el orden del robot CEI fr3v2_leaphand (mcp_forward antes que mcp_side en cada dedo), y la configuracion aplica la permutacion P = [0,1,2,3,4,5,6,8,7,9,10,12,11,13,14,16,15,17,18,19,20,21,22] internamente, de modo que el usuario no debe volver a aplicarla.

## Capacidades

- Generacion de acciones motoras para una tarea especifica de manipulacion: abrir cajon, coger objeto, colocarlo dentro y cerrar.
- Control conjunto de brazo Franka FR3 (7 articulaciones) y mano LEAP (16 articulaciones) en un unico vector de 23 dimensiones.
- Prediccion de chunks de 16 acciones absolutas, lo que permite ejecucion a 15 Hz con planificacion a corto plazo.
- Condicionamiento por imagen: una camara RGB exterior de 640x480.
- Condicionamiento por estado: posicion articular actual cuantilizada e integrada en el prompt.
- No dispone de tool calling, function calling ni capacidades de agente multi-paso.
- No se reportan capacidades multilingues ni de texto general; es un modelo de robotica, no un LLM de proposito general.
- No se reportan modos especiales (thinking, vision general, audio) mas alla de la percepcion visual para control.

## Casos de uso

- Replicacion de la tarea de cajon en un montaje FR3 + LEAP: el modelo puede desplegarse directamente sobre el mismo hardware con openpi en el commit indicado, usando norm_stats.json y la configuracion cei2_pi05_drawer295_absq, para reproducir la politica entrenada.
- Punto de partida para ajuste fino en tareas similares: al ser un post-entrenamiento de pi05_base con licencia Apache 2.0, sirve como inicializacion para nuevas tareas de pick-and-place con el mismo robot, reduciendo pasos de entrenamiento frente a partir del base.
- Generacion de datos sinteticos o aumentados en simulacion: las acciones absolutas de 23 dimensiones y el orden articular documentado permiten retargetear la politica a un gemelo digital del fr3v2_leaphand para generar trayectorias de referencia.
- Investigacion en imitacion con estado discreto: el uso de discrete_state_input permite estudiar el efecto de la cuantilizacion del estado en el rendimiento de politicas VLA sin modificar el codigo de openpi.
- Benchmark interno de infraestructura de entrenamiento: con 3,62 B parametros en float32 y 20.000 pasos en 4 GPUs, es un caso util para medir throughput y consumo de memoria del pipeline openpi en hardware propio.
- Docencia y divulgacion: ejemplo completo y pequeno (295 episodios, una camara) para explicar el ciclo completo de teleoperacion, curacion de datos, normalizacion por cuantiles y despliegue de una politica VLA.
- Validacion de pipelines de seguridad robotica: permite probar capas de supervision (limites de par, paradas de emergencia) sobre una politica aprendida antes de usarla en tareas con objetos reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta perdida de entrenamiento (objetivo de flow matching), que son ajustes a los episodios de entrenamiento y no medidas de calidad de la politica:

| Pasos | Perdida de entrenamiento |
|---|---|
| 0-100 | 0,1643 |
| 4.900-5.000 | 0,0266 |
| 9.900-10.000 | 0,0186 |
| 14.900-15.000 | 0,0149 |
| 19.000-20.000 | 0,0132 |

No hay split de validacion ni evaluacion de exito de tarea (task_outcome = not_assessed en todos los episodios).

## Requisitos de hardware

- VRAM estimada para inferencia: con 3,62 B parametros, en float32 los pesos ocupan unos 14,5 GB; en bfloat16 unos 7,2 GB; en cuantizaciones de 8 bits alrededor de 3,6 GB y en 4 bits alrededor de 1,8 GB (estimaciones teoricas, no verificadas por el autor; no se publican pesos cuantizados).
- GPU recomendadas: el entrenamiento uso 4 GPUs con 8 muestras por GPU; para inferencia se necesita al menos una GPU con memoria suficiente para el backbone VLA completo. No se especifica el modelo de GPU usado en entrenamiento.
- Cabe en GPU de consumo: previsiblemente si en RTX 4090 (24 GB) en float32 o bfloat16, y en GPUs de 8-12 GB con cuantizacion; no confirmado por el autor.
- Opciones de despliegue: openpi en el commit 215abfb con el parche PyTorch transformers_replace; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a una politica VLA de robotica).
- Latencia y throughput: no disponibles. El control opera a 15 Hz y el modelo predice chunks de 16 acciones, pero no se publican mediciones de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cei2-pi05-base-drawer295-fp32 | 3,62 B | chunks de 16 acciones, 23 dims | Tarea de cajon FR3 + LEAP | Apache 2.0 | Hugging Face (0 descargas) |
| pi05_base (openpi) | no disponible en la informacion | no disponible | Politica VLA generalista | no disponible en la informacion | openpi / Physical Intelligence |
| Otras politicas openpi post-entrenadas (p. ej. drawer200) | no disponible en la informacion | no disponible | Tarea de cajon FR3 + LEAP | no disponible en la informacion | Referenciadas como origen de datos |

No se dispone de datos de rendimiento comparativo entre estas alternativas; la comparacion se limita a parametros, licencia y disponibilidad segun la informacion proporcionada.

## Limitaciones y advertencias

- No hay evaluacion: no existe split de validacion, no se midio exito de tarea y la perdida de entrenamiento no mide calidad de politica.
- Sobreajuste probable a la tarea y al montaje: una sola tarea, un unico operador y una unica camara exterior de 640x480; no se garantiza generalizacion a otras posiciones, objetos o iluminacion.
- Dependencia estricta de la configuracion: requiere norm_stats.json, openpi_cei2_configs.py y el commit exacto de openpi; usar estadisticas de un solo release o en orden de robot produce resultados incorrectos.
- Riesgo de doble permutacion: aplicar P en el lado del robot ademas de en la configuracion intercambia pares de articulaciones y rompe la politica.
- Acciones medidas, no comandos: action[t] es la posicion articular medida 1/15 s despues, no la orden enviada; esto puede introducir desfases en el control.
- Calidad de datos heterogenea: el segundo release solo aporta limites de alineacion (huecos de hasta 200 ms en articulaciones, desalineacion de imagen de hasta 100 ms) sin registro de cribado adicional.
- Licencia Apache 2.0 permite uso comercial, pero el modelo depende de openpi y de sus parches, cuya licencia y condiciones deben verificarse por separado.
- Sesgos: no se documentan sesgos especificos, pero al entrenarse con un unico operador y montaje hereda sus sesgos de manipulacion.
- Alucinacion en el sentido de acciones no validas: al ser una politica generativa, puede producir trayectorias fisicamente invalidas; se recomienda supervision de seguridad en produccion.
- Modelo de nicho con 0 descargas y 0 likes: sin validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Geoffrey19/cei2-pi05-base-drawer295-fp32
- Repositorio openpi: https://github.com/Physical-Intelligence/openpi
- Dataset de origen 1: zwx/open_drawer_place_object_close_franka_leap_15hz_absolute_200
- Dataset de origen 2: zwx/open_drawer_place_object_close_franka_leap_vive_95_20261202
- No se han encontrado papers, blogs, demos ni repositorios adicionales en la informacion proporcionada.
