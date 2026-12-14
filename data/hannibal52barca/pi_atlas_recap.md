# Hannibal52Barca/Pi_atlas_RECAP

## Resumen

Pi_atlas_RECAP es una familia de seis funciones de valor (value functions) para el robot bimanual YOR, construidas sobre el backbone PaliGemma del modelo `pi05_base` de openpi. El autor, Hannibal52Barca, las entrena sobre el dataset Pi-Atlas-Full y las publica como checkpoints de openpi/Orbax. No es un modelo de lenguaje generativo ni un modelo de politica: es un estimador de valor que, dada una unica observacion (una imagen, el estado de 21 dimensiones y un prompt con tarea y subtarea), predice una recompensa escalar normalizada. El objetivo es servir de componente para entrenamiento por refuerzo o planificacion en robotica, del estilo de RECAP.

Cada modelo anade al backbone un token de valor aprendido y una cabeza de 201 bins; el entrenamiento es una entropia cruzada sobre el objetivo discretizado y la prediccion final es la esperanza sobre los bins. La familia cubre varios objetivos: terminal por episodio, denso por vuelta de ciclo, terminal por subtarea, version con horizonte de 30 fotogramas, una variante con consistencia de Bellman y una variante critica Q(s, a) que recibe el chunk de acciones ejecutado como tokens FAST.

Su relevancia es acotada pero concreta: es un ejemplo reproducible (codigo en un fork de openpi, seis configuraciones y resultados de holdout publicados) de como anadir funciones de valor a un stack de robotica VLA, con metricas de correlacion por encima de 0,7 en la mayoria de variantes sobre el conjunto nuevo. El repositorio pesa 65,1 GB y no tiene descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PaliGemma (backbone de `pi05_base` de openpi) con token de valor aprendido y cabeza de 201 bins |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de un solo fotograma, sin historial) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el prompt es texto libre en formato `<task>. Subtask: <subtask>`) |
| Licencia | gemma (Gemma Terms of Use y licencia de openpi) |
| Formato de pesos | checkpoint openpi/Orbax (`params/`, `assets/` con norm-stats, `_CHECKPOINT_METADATA`); sin estado del optimizador |

## Arquitectura y entrenamiento

El modelo parte del backbone PaliGemma inicializado desde `pi05_base`. Sobre el se anade un token de valor aprendido y una cabeza lineal de 201 bins que discretiza el retorno normalizado. La perdida es entropia cruzada sobre el bin objetivo y la prediccion se obtiene como la esperanza sobre los 201 bins, lo que da una salida continua. La entrada combina una unica imagen (sin historial), un vector de estado de 21 dimensiones y un prompt con el formato `<task>. Subtask: <subtask>`. Durante el entrenamiento, el 5 % de las muestras reciben una subtarea incorrecta de la misma trayectoria con objetivo −1, una tecnica de contraste negativo para que el modelo aprenda a detectar subtareas no cumplidas.

Todas las variantes se entrenan 10 000 pasos con batch 64, semilla 0 y 2 GPUs con FSDP. Los objetivos difieren: `recap_full_terminal` usa −(pasos hasta el final del episodio)/longitud maxima; `recap_full_dense` usa progreso denso por vuelta de ciclo; `recap_term_st` usa terminal por subtarea; `recap_term_st_h30` anade una segunda cabeza para el valor 30 fotogramas en el futuro; `recap_term_st_h30_bellman` anade consistencia de Bellman (λ = 1) entre la cabeza +30 en t y la cabeza actual con stop-gradient en t+30; y `recap_term_st_critic` modela Q(s, a) incorporando el chunk de acciones ejecutado (30 pasos) como tokens FAST en el prompt. En todos los casos el valor −1 marca fallo. La variante densa se detuvo pronto, en el paso 4000.

## Capacidades

- Estimacion de valor escalar para un par (observacion, tarea/subtarea) en robotica bimanual.
- Prediccion de retorno terminal por episodio y de progreso denso por ciclo.
- Prediccion de valor terminal por subtarea, util para segmentar tareas largas.
- Prediccion de valor a 30 fotogramas vista (`h30`) y version con consistencia de Bellman.
- Modelado de Q(s, a) condicionado al chunk de acciones ejecutado (variante critica).
- Deteccion implicita de subtareas incorrectas o no cumplidas gracias al entrenamiento con objetivos −1.
- Entrada multimodal: imagen unica, estado de 21 dimensiones y prompt textual.
- No es un modelo generativo de texto, no soporta tool calling ni razonamiento multi-paso, y no tiene capacidades multilingues declaradas.

## Casos de uso

- Entrenamiento por refuerzo de politicas de robot: usar la funcion de valor como critica o como recompensa aprendida en algoritmos tipo actor-critico sobre el robot YOR, aprovechando la variante `recap_term_st_critic` para Q(s, a).
- Filtrado de datos de demostracion: puntuar trayectorias del dataset Pi-Atlas-Full con `recap_full_dense` y descartar las de bajo progreso antes de reentrenar la politica.
- Segmentacion de tareas largas: emplear `recap_term_st` para detectar cuando se completa una subtarea y disparar la siguiente fase de un plan de manipulacion.
- Planificacion con modelo de valor: evaluar candidatos de accion o de subtarea con `recap_term_st_h30` para elegir el que maximiza el valor esperado a 30 fotogramas.
- Deteccion de fallos: el objetivo −1 en subtarea incorrecta permite usar el modelo como clasificador de anomalias o de subtarea no ejecutada en una linea de montaje.
- Investigacion en value learning para robotica: reproducir las seis configuraciones y comparar objetivos (terminal, denso, por subtarea, Bellman) sobre el mismo backbone y dataset.
- Aprendizaje por refuerzo offline: usar la funcion de valor para reetiquetar recompensas en trayectorias ya recogidas sin necesidad de interaccion adicional con el robot.

## Benchmarks y rendimiento

Resultados de holdout publicados en la model card. El conjunto "Old" tiene 28 episodios (10 de chile rojo, 18 de vueltas de berenjena) y el "New" 126 episodios de todas las tareas. Cada modelo se evalua contra su propio objetivo, por lo que solo son comparables entre modelos con el mismo objetivo.

| Modelo | Old MAE | Old Pearson | Old Spearman | New MAE | New Pearson | New Spearman |
|---|---|---|---|---|---|---|
| recap_full_terminal | 0,070 | 0,734 | 0,773 | 0,138 | 0,607 | 0,744 |
| recap_full_dense | 0,065 | 0,782 | 0,783 | 0,047 | 0,923 | 0,914 |
| recap_term_st | 0,067 | 0,818 | 0,818 | 0,115 | 0,787 | 0,779 |
| recap_term_st_h30 | 0,073 | 0,771 | 0,773 | 0,121 | 0,766 | 0,751 |
| recap_term_st_h30_bellman | 0,065 | 0,806 | 0,806 | 0,115 | 0,785 | 0,778 |
| recap_term_st_critic | 0,076 | 0,790 | 0,789 | 0,133 | 0,731 | 0,721 |

La variante densa es la que mejor correlaciona en el conjunto nuevo (Pearson 0,923, MAE 0,047), aunque se detuvo en el paso 4000. La variante terminal por episodio es la mas debil en el conjunto nuevo (Pearson 0,607).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 65,1 GB e incluye seis checkpoints; el tamano de un checkpoint individual no se detalla.
- GPU recomendadas: el entrenamiento se hizo con 2 GPUs y FSDP; no se especifica el modelo. Para inferencia se puede usar una GPU con memoria suficiente para el backbone PaliGemma mas la cabeza de valor, pero no hay cifras publicadas.
- Cabe en GPU consumer: no disponible; depende del checkpoint y de si se aplica cuantizacion, que no esta documentada.
- Opciones de despliegue: openpi (restauracion via `openpi.training.config` y `openpi.models.model.restore_params`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pi_atlas_RECAP | no disponible | un fotograma, sin historial | Pearson 0,607-0,923 en holdout nuevo | gemma | Hugging Face, 0 descargas |
| pi05_base (openpi) | no disponible | no disponible | no disponible | openpi | Hugging Face / repositorio openpi |
| Otras funciones de valor para robotica | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos publicados de modelos comparables de funciones de valor para el robot YOR en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de proposito general: solo estima valores para el robot YOR y el dataset Pi-Atlas-Full; fuera de ese dominio su validez es dudosa.
- Entrada de un unico fotograma sin historial: no puede razonar sobre dependencias temporales largas salvo lo que capture el estado de 21 dimensiones y el prompt.
- Los objetivos de las seis variantes no son comparables entre si; usar sus metricas de forma cruzada induce a error.
- El repositorio no tiene descargas ni likes, y la model card no documenta cuantizaciones, latencias ni requisitos de memoria.
- Riesgo de alucinacion de valor: al ser una cabeza de regresion discreta, puede producir estimaciones sobreconfiadas en estados fuera de distribucion.
- Sesgos: no se documentan sesgos demograficos, pero el modelo hereda los del backbone PaliGemma y los del dataset de robotica.
- Licencia Gemma: el uso comercial esta sujeto a los Gemma Terms of Use y a la licencia de openpi; conviene revisarlos antes de desplegar en produccion.
- La variante densa se entreno solo 4000 pasos (parada temprana), por lo que su comparacion con las demas no es del todo justa.
- No hay garantias de soporte ni mantenimiento por parte del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hannibal52Barca/Pi_atlas_RECAP
- Dataset Pi-Atlas-Full: https://huggingface.co/datasets/adityx23/Pi-Atlas-Full
- Codigo (fork de openpi): https://github.com/HannibalofBarca/pi_atlas_value_functions
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
