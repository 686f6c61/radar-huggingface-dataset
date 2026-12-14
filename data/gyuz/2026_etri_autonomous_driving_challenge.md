# gyuz/2026_ETRI_Autonomous_Driving_Challenge

## Resumen

Este repositorio no contiene un modelo de lenguaje, sino un conjunto de checkpoints para la tarea de conduccion autonoma end-to-end del 2026 ETRI E2E Driving Challenge, en la pista LAW_split. Los pesos pertenecen a la familia VAD/LAW, una arquitectura de percepcion y planificacion basada en el modelo VAD (Vectorized Autonomous Driving) adaptada al dataset ETRI. El autor publica tanto la inicializacion preentrenada en nuScenes como las dos etapas de entrenamiento sobre las 376 escenas completas del conjunto ETRI, junto con las configuraciones aplanadas que produjeron cada checkpoint.

La relevancia de esta publicacion es de caracter metodologico y de reproducibilidad: cada fichero `.pth` incluye su configuracion completa sin cadenas `_base_`, los pesos se entregan en su version EMA con los pesos crudos conservados en entradas `ema_*`, y el estado del optimizador se ha eliminado. El repositorio conserva unicamente la linea de datos completa, habiendo retirado los checkpoints de la particion 301/75.

El modelo resuelve la generacion de trayectorias de conduccion a partir de percepcion y comandos de navegacion, con una etapa de destilacion desde un profesor que tiene acceso al estado real del ego. El tamano del repositorio es de 6,2 GB y la licencia es `other`, sin especificacion adicional en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VAD/LAW (percepcion y planificacion end-to-end para conduccion autonoma) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; ventana temporal a 10 Hz sobre escenas de conduccion) |
| Tipos de cuantizacion | no disponible (checkpoints PyTorch en coma flotante, sin variantes cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | `.pth` (PyTorch, `state_dict` + `meta`, sin estado del optimizador) |

## Arquitectura y entrenamiento

La linea de entrenamiento parte de `law_pretrained_nus.pth`, un LAW basado en percepcion preentrenado en nuScenes, que se usa como `load_from` en la etapa 1. La etapa 1 (`stage1_fulldata376_10hz_nolcf_epoch48.pth`) se entrena durante 48 epocas sobre las 376 escenas completas de ETRI a 10 Hz, con el estado del ego desactivado (`ego_lcf_feat_idx=None`), es decir, sin filtrar informacion de estado del ego hacia el planificador. Este checkpoint actua como donante para la etapa 2.

Entre etapas se construye un donante fusionado: primero se ejecuta `tools/merge_stage1_world_model.py` y despues `tools/surgical_ego_fut_decoder_transfer.py`, que ensancha la primera capa del planificador con una columna de ceros para alojar la ranura de estado. La etapa 2 parte de ese donante y se entrena 12 epocas con un planificador de celdas que aplica un suelo de escena a cada comando, con 512 dimensiones de escena mas 8 de estado derivado de vision. Existe una variante profesora (`teacher8_NOSUBMIT`) que lee el estado real del ego y sirve unicamente para destilar; el estudiante se entrena con perdida de destilacion (escena 0,3 y estado 0,5) y dos formulaciones de regresion de planificacion: sobre deltas por paso (`kd_deltaloss`) y sobre posiciones acumuladas (`kd_cumloss`), que es lo que mide la metrica.

Los datos provienen de `data/etri/annotations_10hz/vad_etri_10hz_infos_temporal_train.pkl` (376 escenas) y de una cache geometrica construida con `tools/cache/etri_geometry_cache.py`, con `expected_scene_count=376`; el cargador rechaza cualquier cache construida para otro conjunto. El numero de tokens o muestras de entrenamiento no se detalla en la informacion disponible.

## Capacidades

- Generacion de trayectorias de conduccion end-to-end a partir de percepcion multi-camara y comandos de navegacion.
- Planificacion condicionada por comando con suelo de escena por comando (variante de etapa 2).
- Destilacion de conocimiento desde un profesor con acceso privilegiado al estado real del ego.
- Dos objetivos de regresion de planificacion: deltas por paso y posiciones acumuladas.
- Uso de estado derivado de vision (8 dimensiones) en lugar del estado real del ego en las variantes enviables.
- Seleccion de trayectorias entre las ya generadas mediante el punto objetivo a 5 s, sin que este entre en la ruta de generacion.
- Procesamiento a 10 Hz de frecuencia de ego-motion.
- No dispone de generacion de texto, codigo, matematicas, vision general, tool calling ni capacidades de agente.

## Casos de uso

- Evaluacion de referencia en el 2026 ETRI E2E Driving Challenge: los checkpoints `kd_deltaloss` y `kd_cumloss` son enviables y permiten reproducir la submission del autor en la pista LAW_split.
- Reproduccion de experimentos: al incluir la configuracion aplanada de cada checkpoint, se puede reconstruir el entrenamiento sin resolver cadenas `_base_`, lo que facilita la verificacion byte a byte.
- Investigacion en destilacion para conduccion: la pareja profesor (`teacher8_NOSUBMIT`) y estudiante (`kd_*`) permite estudiar el efecto de eliminar el estado privilegiado del ego en el planificador.
- Ablacion de objetivos de planificacion: comparar regresion sobre deltas frente a posiciones acumuladas usando el mismo donante de etapa 1 y el mismo profesor.
- Desarrollo de planificadores con estado derivado de vision: el ensanchamiento quirurgico de la primera capa del planificador con columnas a cero sirve como patron para inyectar nuevas entradas sin romper pesos preentrenados.
- Analisis de seleccion de trayectorias: el uso del punto objetivo a 5 s solo para elegir entre trayectorias ya generadas es un caso concreto de post-procesado compatible con las respuestas de los organizadores del 25, 26 y 27 de agosto de 2026.
- Reutilizacion del preentrenamiento en nuScenes: `law_pretrained_nus.pth` sirve como inicializacion para otras adaptaciones de LAW a dominios de conduccion.
- Auditoria de cumplimiento: la separacion explicita entre checkpoints enviables y no enviables permite verificar que el estado del ego no alcanza la ruta de generacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica expresamente que no se lista ninguna metrica L2 y que ninguna puede listarse: la etapa 1 no tiene planificador que puntuar y la linea publicada entrena sobre las 376 escenas, de modo que las 75 escenas reservadas en la particion 301/75 estan dentro de su conjunto de entrenamiento. Cualquier cifra medida contra ellas seria una cifra de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 6,2 GB e incluye seis checkpoints, por lo que el peso individual de cada uno es una fraccion de ese total; no se especifica el numero de parametros.
- GPU recomendadas: no disponible en la informacion proporcionada. Al tratarse de un modelo de percepcion multi-camara para conduccion, se requiere una GPU con soporte CUDA; el modelo VAD original se evalua habitualmente en GPU de datacenter.
- Cabe en GPU de consumo: no disponible. No se puede confirmar sin conocer el numero de parametros y la resolucion de entrada.
- Opciones de despliegue: no se documentan en la model card. Los checkpoints son `state_dict` de PyTorch y el codigo de entrenamiento y evaluacion esta en el repositorio `gyuz1/2026_Etri_challenge`, rama `LAW-split`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VAD/LAW ETRI (este repositorio) | no disponible | 10 Hz, 376 escenas ETRI | sin L2 publicable (entrenado con las 75 escenas de test) | other | Hugging Face, 6,2 GB |
| VAD original (nuScenes) | no disponible en la informacion proporcionada | nuScenes, 10 Hz | no disponible | no disponible | codigo publico, pesos segun repositorio original |
| Alternativas de conduccion end-to-end en ETRI | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con modelos de la misma categoria.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no admite prompts de texto, tool calling, agentes ni tareas generativas generales.
- Ausencia total de metricas publicadas: no hay L2 ni ninguna otra cifra de rendimiento, por lo que no se puede evaluar su calidad objetiva a partir de esta ficha.
- Contaminacion de test: la linea publicada entrena con las 376 escenas, incluidas las 75 que la particion 301/75 reserva para evaluacion; cualquier evaluacion sobre esas escenas es invalida.
- El checkpoint `stage2_fulldata376_10hz_teacher8_NOSUBMIT_epoch12.pth` no es enviable porque el estado del ego alcanza el planificador; usarlo en una submission incumpliria las reglas del reto.
- La licencia es `other` sin texto adicional en la model card: no se especifican condiciones de uso comercial, atribucion ni redistribucion. Es necesario contactar con el autor o consultar el repositorio de codigo antes de cualquier uso en produccion.
- La configuracion de etapa 1 conserva un `data_root` heredado que apunta a `data/etri/.causal_regen_split_301_75/`; segun el autor no se lee, pero puede inducir a error en una reproduccion manual.
- Dependencia estricta de la cache geometrica: el cargador rechaza caches con otro `expected_scene_count` o `expected_ann_file`, lo que limita la reutilizacion con otros conjuntos sin regenerar la cache.
- Los pesos entregados son los EMA, con los crudos en entradas `ema_*`; mezclar ambos sin criterio altera el comportamiento respecto al checkpoint evaluado.
- Sin estado del optimizador: no es posible reanudar el entrenamiento exactamente desde estos ficheros.
- Riesgo de sobreajuste al dominio ETRI y a la camara y calibracion de ese conjunto; no hay evidencia de generalizacion a otras ciudades, sensores o condiciones meteorologicas.
- No se documentan sesgos demograficos ni geograficos, ni evaluaciones de robustez o seguridad, algo critico en un sistema de conduccion.

## Enlaces

- Hugging Face: https://huggingface.co/gyuz/2026_ETRI_Autonomous_Driving_Challenge
- Codigo de entrenamiento y evaluacion: https://github.com/gyuz1/2026_Etri_challenge (rama `LAW-split`)
- Herramienta de fusion de etapa 1: `tools/merge_stage1_world_model.py` (en el repositorio de codigo)
- Transferencia quirurgica del decodificador de ego futuro: `tools/surgical_ego_fut_decoder_transfer.py` (en el repositorio de codigo)
- Construccion de la cache geometrica: `tools/cache/etri_geometry_cache.py` (en el repositorio de codigo)
- Paper, blog o demo: no disponible en la informacion proporcionada
