# Hannibal52Barca/pi_atlas_completion_classifier_visual

## Resumen

Pi-Atlas completion-time classifier (visual) es un clasificador de funcion de valor disenado para el sistema de monitorizacion de terminacion de Pi-Atlas. Desarrollado por el usuario Hannibal52Barca, el modelo estima el tiempo restante hasta que finaliza una subtarea robotica, distribuyendo la prediccion en 31 bins de 1 segundo (el bin 0 indica que la subtarea termina en 1 segundo o menos, mientras que el bin 30 indica que no terminara en 30 segundos). Se integra como segunda etapa de reglas con umbrales para deteccion online de exito y fallo en subtareas Pi-Atlas.

El modelo utiliza como backbone el PaliGemma de pi05_base, afinado con una cabeza de valor/completitud. Se entrena sobre el split de entrenamiento de `adityx23/pi-atlas-full-640p-spatialanno` durante 10.000 pasos con batch 64, incorporando un termino de consistencia temporal (TD) contra su propia prediccion 30 fotogramas mas tarde. Es relevante porque aborda un problema practico en robotica manipulativa: saber cuando una subtarea ha terminado o ha fallado, sin depender de heuristicas rigidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PaliGemma de pi05_base, afinado con cabeza de valor/completitud |
| Parametros totales | no disponible |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | Orbax (`params/`), con estadisticas de normalizacion en `assets/` |
| Tamano del repositorio | 10,8 GB |
| Entradas | Tres camaras (base `zed_left`, muneca izquierda y derecha), `state_21`, prompt con subtarea del vocabulario de entrenamiento |
| Salidas | Distribucion P sobre 31 bins; `p_done = P(bin 0)` |

## Arquitectura y entrenamiento

El modelo parte del backbone PaliGemma de pi05_base y le anade una cabeza de valor/completitud que produce una distribucion de probabilidad sobre 31 bins temporales. La entrada combina tres vistas de camara (base y dos muñecas), el vector de estado `state_21` y un prompt textual con la subtarea del vocabulario de entrenamiento. La salida es una distribucion sobre bins que representan el tiempo restante hasta completar la subtarea.

El entrenamiento se realizo sobre el split de entrenamiento de `adityx23/pi-atlas-full-640p-spatialanno` durante 10.000 pasos (checkpoint 9999) con batch 64. La innovacion tecnica principal es la inclusion de un termino de consistencia temporal (TD) que compara la prediccion actual con la prediccion del mismo modelo 30 fotogramas mas tarde, forzando coherencia temporal en la estimacion del tiempo restante. El modelo se carga mediante la configuracion de openpi `pi05_recap_sa_pdone_td` del repositorio `pi_atlas_value_functions` en el commit 2b141e8 o posterior.

## Capacidades

- Estimacion del tiempo restante hasta la finalizacion de una subtarea robotica en 31 bins de 1 segundo.
- Deteccion de exito online mediante `p_done = P(bin 0)`, con umbral recomendado de 0,6 y uso como segunda etapa de reglas con umbral 0,7.
- Deteccion de fallo en subtareas Pi-Atlas dentro del monitor de terminacion.
- Procesamiento multimodal con tres camaras (base `zed_left` y dos muñecas) mas estado `state_21`.
- Condicionamiento por prompt textual con subtareas del vocabulario de entrenamiento.
- Consistencia temporal entrenada explicitamente mediante termino TD a 30 fotogramas.
- Soporte de integracion mediante wrapper de detector del monitor de terminacion.
- No dispone de generacion de texto, tool calling, agentes ni capacidades multilingues: es un clasificador de funcion de valor especifico de robotica.

## Casos de uso

- Monitorizacion de terminacion en pipelines de robotica manipulativa: el modelo se integra en el detector del monitor para decidir cuando una subtarea Pi-Atlas ha concluido, usando `p_done` con umbral 0,6 y reglas de segunda etapa con umbral 0,7.
- Deteccion de fallo online: al estimar el tiempo restante en 31 bins, el sistema puede identificar subtareas que no progresan (bins altos sostenidos) y activar recuperacion o replanificacion.
- Control de subtareas en tareas de manipulacion de multiples pasos: el clasificador permite segmentar automaticamente episodios largos en subtareas sin etiquetado manual de instantes de finalizacion.
- Integracion en bucle cerrado con politicas Pi-Atlas: el valor de `p_done` sirve como senal de parada para la politica, evitando sobre-ejecucion de acciones una vez completada la subtarea.
- Evaluacion offline de rollouts: el modelo puede puntuar trayectorias grabadas para medir exito de subtarea y generar metricas de rendimiento sin intervencion humana.
- Investigacion en funciones de valor para robotica: sirve como referencia reproducible (license Apache 2.0, pesos Orbax y configuracion openpi) para experimentar con terminos de consistencia temporal en clasificadores de completitud.
- Filtrado de datos de entrenamiento: al detectar automaticamente el instante de finalizacion, se pueden recortar o etiquetar episodios de demostracion antes de reentrenar politicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio de pesos ocupa 10,8 GB en formato Orbax, por lo que la inferencia en precision completa requerira al menos ese orden de magnitud mas overhead de activaciones y las tres camaras de entrada.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano del checkpoint, se requiere una GPU con al menos 16-24 GB de VRAM como punto de partida, aunque el autor no lo especifica.
- Encaje en GPU de consumo: no confirmado por el autor; el tamano del repositorio (10,8 GB) sugiere que puede cargar en GPUs de consumo de gama alta (24 GB), pero no hay dato oficial.
- Opciones de despliegue: carga mediante openpi con la configuracion `pi05_recap_sa_pdone_td` (`cfg.model.load(restore_params(<repo>/params))`) o a traves del wrapper de detector del monitor de terminacion. No se mencionan vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje generativo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pi-Atlas completion-time classifier (visual) | Clasificador de funcion de valor sobre PaliGemma | no disponible | no disponible | apache-2.0 | Hugging Face (repo publico) |
| Modelos comparables de deteccion de exito en robotica | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. La categoria (clasificadores de completitud/valor para subtareas roboticas sobre backbones VLM como PaliGemma) es nicho y no se han listado alternativas concretas.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en subtareas del vocabulario de entrenamiento; prompts fuera de ese vocabulario pueden degradar la prediccion.
- Depende de la configuracion de tres camaras (base `zed_left` y dos muñecas) y de `state_21`; no funciona como modelo de texto ni con entradas parciales.
- Los umbrales recomendados (0,6 para `p_done`, 0,7 en segunda etapa) estan ajustados a rollout y pueden requerir recalibracion en entornos distintos a los de entrenamiento.
- La consistencia temporal se entrena contra la prediccion 30 fotogramas mas tarde; a frecuencias de captura muy distintas puede perder calibracion.
- Riesgo de alucinacion en el sentido de predicciones sobreconfiadas de finalizacion: al ser un clasificador probabilistico, `p_done` alto no garantiza exito real de la subtarea sin validacion adicional.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible, pero el modelo hereda los sesgos del backbone PaliGemma y de los datos de entrenamiento `adityx23/pi-atlas-full-640p-spatialanno`.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.
- No se especifican idiomas soportados; el prompt de subtarea depende del vocabulario de entrenamiento, presumiblemente en ingles pero no confirmado.

## Enlaces

- Hugging Face: https://huggingface.co/Hannibal52Barca/pi_atlas_completion_classifier_visual
- Repositorio del monitor de terminacion: https://github.com/HannibalofBarca/pi_atlas_termination_monitor
- Repositorio de funciones de valor Pi-Atlas: https://github.com/HannibalofBarca/pi_atlas_value_functions
- Dataset de entrenamiento: `adityx23/pi-atlas-full-640p-spatialanno` (referenciado en la model card; no se proporciona URL directa)
