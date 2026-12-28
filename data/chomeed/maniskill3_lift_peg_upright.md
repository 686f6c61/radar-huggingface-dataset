# chomeed/maniskill3_lift_peg_upright

## Resumen

`chomeed/maniskill3_lift_peg_upright` es un repositorio de artefactos para la tarea **LiftPegUpright** del entorno de simulacion robotica ManiSkill3, publicado por el autor `chomeed` como material complementario del articulo *Online Robot Policy Refinement via Dynamics–Value Decomposition* (DVD), presentado a ICLR 2027. No es un modelo de lenguaje generico, sino un paquete completo de pesos y datos para investigacion en robotica y aprendizaje por refuerzo: demostraciones, politicas base, modelos de dinamica, modelos de valor, un adaptador de un modelo de vision-lenguaje-accion (RoboMeter-4B) y politicas refinadas.

El metodo propone refinar una politica de imitacion congelada mediante aprendizaje por refuerzo en linea (online RL). En lugar de una funcion Q, DVD puntua un bloque de acciones (action chunk) prediciendo el siguiente estado latente con un modelo de dinamica y evaluando esa prediccion con un modelo de valor. La relevancia actual radica en que muestra un flujo de trabajo completo y reproducible (con datos en formato LeRobot, checkpoints y configuraciones) para adaptar politicas de robot preentrenadas en simulacion, un area de gran actividad en IA encarnada.

El repositorio ocupa 13,0 GB e incluye componentes heterogeneos con tamanos desde 0,03 GB (modelos de valor) hasta 9,44 GB (RoboMeter-4B con LoRA y modelo fusionado). No se indica licencia ni idiomas soportados (el concepto de idiomas no aplica de forma directa a un pipeline de control robotico).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto de componentes: politica de imitacion flow-matching (DiT multi-tarea) sobre bloques de 8 acciones; modelo de dinamica Transformer sobre caracteristicas de parches congeladas de DINOv2-S/14 de dos camaras; conjunto de 3 modelos de valor con lectura por atencion de 4 consultas por camara; adaptador LoRA sobre RoboMeter-4B |
| Parametros totales | No disponible (solo se publican tamanos de archivo; el componente mayor es RoboMeter-4B, con 9,44 GB incluyendo adaptador y modelo fusionado) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (la prediccion del modelo de dinamica cubre 8 pasos hacia adelante, no una ventana de contexto de texto) |
| Tipos de cuantizacion | No disponible (store en pesos originales: safetensors, `.pt`, LoRA) |
| Idiomas soportados | No disponible (aplicacion de robotica; el modelo RoboMeter-4B puede recibir instrucciones de tarea, pero no se documenta cobertura linguistica) |
| Licencia | No disponible |
| Formato de pesos | safetensors (politica base y RoboMeter), `.pt` (dinamica, valor y DICE-RL), `.zip` y `.pt` (DSRL), JSON de configuracion, dataset LeRobot v3.0 |

## Arquitectura y entrenamiento

El repositorio agrupa seis componentes. La carpeta `demos/` contiene 1.200 demostraciones (204.782 fotogramas a 20 Hz, dos camaras de 224×224) en formato LeRobot dataset v3.0, con 1,98 GB. La politica base (`base_policy/`, 1,00 GB) es una politica de imitacion flow-matching basada en un DiT multi-tarea que propone bloques de 8 acciones y se entreno por imitacion sobre las demostraciones durante 10.000 pasos. El modelo de dinamica (`dynamics/`, 0,06 GB) es un predictor Transformer que opera sobre caracteristicas de parches congeladas de DINOv2-S/14 de dos camaras; dado un bloque de acciones, predice las caracteristicas y la propiocepcion 8 pasos hacia adelante. El modelo de valor (`value/`, 0,03 GB) antes del refinamiento es un conjunto de 3 redes con lectura de atencion de 4 consultas por camara; se inicializa con etiquetas de progreso de RoboMeter o con retornos Monte Carlo de despliegues de la politica base (variante `mc_return`).

El componente RoboMeter (`robometer/`, 9,44 GB) es RoboMeter-4B ajustado con LoRA durante 1.000 pasos; etiqueta cada fotograma de despliegue con el progreso de la tarea y alimenta la inicializacion del modelo de valor. La variante `failure_cut` recorta los despliegues fallidos en el punto de fallo irreversible antes del ajuste. Las politicas refinadas (`refined_policies/`, 0,49 GB) proceden de DICE-RL y DSRL con distintos evaluadores (`dvd` para el evaluador propio y `q` para la linea base Direct-Q) y semillas; el checkpoint presentado es DICE-RL con seed 43 tras 600.000 pasos de entorno. Un checkpoint DVD incluye tambien el modelo de dinamica y el de valor tal como quedan tras el refinamiento en linea. El metodo selecciona el modelo de dinamica `wm_dinov2s14_ph_conv_150k_cont150k` y el modelo de valor `robometer_progress` (entrenado con etiquetas de RoboMeter `failure_cut`).

## Capacidades

- Control robotico en simulacion para la tarea LiftPegUpright de ManiSkill3: elevacion y orientacion vertical de una estaca.
- Generacion de acciones como bloques de 8 pasos mediante politica flow-matching DiT.
- Prediccion futura del estado latente y de la propiocepcion a 8 pasos vista por dos camaras (modelo de dinamica).
- Puntuacion de bloques de acciones mediante modelo de valor (sin Q-function), usado en el bucle de refinamiento DVD.
- Refinamiento online de una politica congelada mediante RL: las politicas refinadas de DICE-RL y DSRL pueden cargarse por separado.
- Etiquetado automatico de progreso de tarea a partir de fotogramas, con RoboMeter-4B ajustado por LoRA.
- Puntuacion de entornos mediante dos evaluadores (`dvd` y `q`), documentados en la nomenclatura de carpetas.
- Capacidades especiales: formacion en linea, regimen de fallo irreversible (`failure_cut`) en los datos de RoboMeter y camaras de 224×224 a 20 Hz.

## Casos de uso

- Reproduccion del metodo DVD: cargar `demos/`, `base_policy/`, `dynamics/` y `value/` con `scripts/fetch_assets.sh --task lift_peg --with refined` para ejecutar el refinamiento online desde la politica base congelada.
- Investigacion en aprendizaje por refuerzo aplicado a robotica: comparar DICE-RL+DVD con la linea base Direct-Q en la politica base para validar la ganancia del refinamiento en LiftPegUpright.
- Linea base para nuevas politicas: usar la politica flow-matching y sus 1.200 demostraciones como conjunto de referencia para entrenar politicas de imitacion en la misma tarea y en el simulador ManiSkill3.
- Evaluacion de modelos de valor: probar la inicializacion `robometer_progress` frente a `mc_return` para medir el efecto de las etiquetas de progreso frente a retornos Monte Carlo.
- Aprendizaje de tasas de progreso de tarea: reciclar el adaptador LoRA de RoboMeter-4B (o su modelo fusionado) para etiquetar fotogramas de despliegue propios con probabilidad de exito o progreso.
- Despliegue de politicas refinadas en simulacion: cargar `refined_policies/dicerl_dvd/seed43/` con su `config.json` para replicar el checkpoint de 600.000 pasos de entorno.
- Construccion de un conjunto de datos reproducible: emplear el formato LeRobot v3.0 de las demostraciones como plantilla para generar nuevas tareas en el mismo simulador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Vram para inferencia: no especificada en la model card. Por tamanos de archivo, los componentes mas pesados son RoboMeter-4B (9,44 GB incluyendo adaptador y modelo fusionado; el fusionado permite cargar sin adaptador) y la politica base (1,00 GB). Los modelos de dinamica (0,06 GB) y de valor (0,03 GB) son muy pequenos. La composicion exacta de vram no se documenta.
- GPU recomendadas: no disponibles; el autor no publica GPU de referencia ni requisitos.
- Cabe en GPU de consumidor: no confirmado en la informacion disponible; los tamanos sugieren que la politica base y los modelos de dinamica y valor caben con holgura, mientras que RoboMeter-4B requiere mas analisis.
- Opciones de despliegue: no se documenta estandar de servidor (vLLM, llama.cpp, Ollama, TGI). La carga se hace con librerias Python (`huggingface_hub.snapshot_download` y scripts propios del repositorio).
- Latencia y rendimiento: no disponibles.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no permite comparar con otros paquetes equivalentes de politicas de robotica.

## Limitaciones y advertencias

- Licencia no declarada: no puede asumirse uso comercial de los pesos, datos ni codigo asociados.
- Aplicacion limitada a una tarea y un entorno: los pesos estan especializados en LiftPegUpright de ManiSkill3; no se proporciona rendimiento fuera de ese dominio.
- Dependencias externas no incluidas: el repositorio no contiene los codificadores congelados DINOv2-S/14 y CLIP ViT-B/16 ni el modelo base RoboMeter-4B; hay que obtenerlos por separado.
- Artefactos no incluidos: no se publican buffers de reproduccion ni checkpoints intermedios; la carpeta de politicas refinadas solo incluye un run de DICE-RL (seed 43) y otros runs de LiftPegUpright se entrenaron en otro cluster y no estan disponibles.
- Riesgo de alucinacion: no aplica como en modelos de lenguaje; el riesgo equivalente es que el modelo de dinamica se desvie de la realidad y degrade el refinamiento.
- Calidad de datos: el ajuste de RoboMeter depende de etiquetas de progreso; la variante `failure_cut` asume que el fallo irreversible puede identificarse, lo que es una suposicion del metodo.
- Herramientas y agentes: el repositorio no documenta soporte de tool calling, function calling ni agentes; se orienta a control de robot y puntuacion.
- Uso en produccion: no se aportan cifras de latencia, throughput ni pruebas de estabilidad, por lo que no se recomienda sin validacion adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chomeed/maniskill3_lift_peg_upright
- Codigo del proyecto: https://github.com/chomeed/dvd
- Coleccion del metodo DVD: https://huggingface.co/collections/chomeed/dvd-6acf4093c7708d288bf0c223
