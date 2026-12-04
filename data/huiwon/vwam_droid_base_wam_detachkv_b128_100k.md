# huiwon/vwam_droid_base_wam_detachkv_b128_100k

## Resumen

vwam_droid_base_wam_detachkv_b128_100k es un modelo de accion y mundo (world-action model, WAM) desarrollado por el usuario huiwon, orientado a robotica y publicado bajo la etiqueta de pipeline `robotics`. Se trata de un modelo de difusion de video combinado con un experto de accion, entrenado sobre el conjunto de datos DROID para predecir tanto fotogramas futuros como secuencias de acciones motoras de un brazo robotico. El modelo emplea una arquitectura Mixture-of-Transformers (MoT) con un backbone Cosmos3-Nano y un ActionDiT entrenado desde cero.

El checkpoint publicado corresponde a la iteracion 100.000 de entrenamiento, con un lote global de 128 clips distribuidos en 4 GPU H200 y una tasa de aprendizaje de 5e-5. La innovacion principal es la configuracion `VWAM_DETACH_KV`, que desacopla las claves y valores del backbone en el flujo de perdida de accion: la perdida de accion entrena unicamente el ActionDiT, mientras que el backbone aprende exclusivamente de la perdida de video.

El modelo es relevante para investigadores en robotica que trabajen en politicas visomotoras y modelos generativos de video aplicados a control. Su tamano de repositorio (96 GB) y su naturaleza de checkpoint de investigacion lo sitúan como una pieza para experimentacion y evaluacion, no como un modelo listo para produccion. No se dispone de informacion sobre idiomas, parametros totales ni resultados de benchmarks en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Transformers (MoT): backbone Cosmos3-Nano + ActionDiT entrenado desde cero |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se especifica si es MoE) |
| Longitud de contexto | no disponible (9 fotogramas por clip, 24 pasos de accion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | torch DistributedCheckpoint (directorios `model/`, `scheduler/`, `trainer/`); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture-of-Transformers (MoT) en la que conviven un backbone de difusion de video (Cosmos3-Nano) y un experto de accion denominado ActionDiT, entrenado desde cero. La configuracion `VWAM_DETACH_KV=1` establece `detach_backbone_kv=True`, de modo que la perdida de accion solo actualiza los parametros del ActionDiT y el backbone se entrena unicamente con la perdida de video. El canvas de entrenamiento es `t256`, de 256 de alto por 320 de ancho, con la vista de muneca (160x320) arriba y dos vistas exteriores (96x160 cada una) dispuestas en paralelo debajo. Cada clip contiene 9 fotogramas, tomados cada tercer fotograma del video a 15 fps.

El entrenamiento se realizo sobre DROID (GR00T-LeRobot v2.0, 57.774 episodios, 15 fps) con la configuracion `vwam/configs/base_wam_droid.yaml`. Las acciones son de 24 pasos a 15 Hz, con representacion de posicion articular absoluta de 8 dimensiones (7 de articulaciones mas 1 de pinza), normalizadas con media y desviacion tipica (`normalizer_stats/droid_gr00t_lerobot_stats.json`) y con el estado actual como token de prefijo. Se aplico aumento de imagen `moderate_allview`. El entrenamiento uso un lote global de 128 (4 x H200 x 32 clips, sin acumulacion de gradientes) durante 100.000 iteraciones con lr 5e-5. Solo se publica el checkpoint final `checkpoints/iter_000100000/`, sin estado del optimizador.

## Capacidades

- Prediccion de acciones motoras: genera secuencias de 24 pasos a 15 Hz con posicion articular absoluta de 8 dimensiones (7 articulaciones mas pinza).
- Generacion de video condicionada: produce fotogramas futuros a partir de observaciones visuales multi-vista (vista de muneca y dos vistas exteriores).
- Modelado conjunto de mundo y accion: combina difusion de video con un experto de accion en una arquitectura MoT.
- Percepcion multi-vista: procesa simultaneamente tres camaras dispuestas en un canvas de 256x320.
- Control visomotor: apto para politicas de robotica manipulativa entrenadas sobre DROID.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, capacidades multilingues, modo thinking, vision general, audio ni otras capacidades fuera del ambito robotico.

## Casos de uso

- Investigacion en politicas visomotoras: el modelo puede evaluarse como politica de accion sobre tareas de manipulacion del conjunto DROID, sirviendo de base para comparar variantes de entrenamiento (por ejemplo, con y sin `detach_backbone_kv`).
- Generacion de video predictivo para robotica: permite simular fotogramas futuros a partir de observaciones multi-vista, util para estudiar la coherencia entre prediccion visual y accion.
- Reentrenamiento y ajuste fino: al incluir `config.yaml` resuelto y `launch_info.yaml`, el checkpoint puede reanudarse o ajustarse apuntando el launcher a un directorio que contenga el arbol `checkpoints/`.
- Estudio del desacoplamiento de gradientes: la configuracion `VWAM_DETACH_KV=1` permite analizar como afecta separar la perdida de accion de la del backbone en el aprendizaje de representaciones.
- Evaluacion de modelos de mundo en robotica: el checkpoint final sirve como referencia para medir la calidad de prediccion de video y accion en el dominio DROID.
- Reproduccion de experimentos: la documentacion del commit `b1828ad`, el loader `droid_gr00t_lerobot_dataset.py` y el experimento `action_expert_droid_nano` permiten reproducir el pipeline de entrenamiento en entornos con 4 GPU H200.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 96 GB e incluye `net` y `net_ema` en formato DistributedCheckpoint, sin cuantizacion documentada.
- GPU recomendadas: el entrenamiento se realizo con 4 GPU H200 (lote global 128, 32 clips por GPU). No se documentan requisitos de inferencia.
- Cabe en GPU de consumo: no disponible; el tamano del checkpoint y la ausencia de cuantizaciones publicadas hacen improbable su ejecucion en GPU de consumo sin conversion previa.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; el formato DistributedCheckpoint requiere el codigo del repositorio (rama `huiwon-s320-vaeview` y commit DROID `b1828ad`) para cargar los pesos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vwam_droid_base_wam_detachkv_b128_100k | no disponible | no disponible | no disponible | other | Hugging Face (huiwon) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- Licencia `other`: no se especifican los terminos exactos de uso comercial; es necesario consultar al autor antes de cualquier despliegue productivo.
- Checkpoint de investigacion: solo se publica la iteracion final, sin estado del optimizador, lo que limita la reanudacion exacta del entrenamiento.
- Dominio restringido: entrenado exclusivamente sobre DROID (manipulacion robotica a 15 Hz); no se documenta generalizacion a otros dominios, tareas o morfologias.
- Sin informacion de idiomas: no se declaran capacidades linguisticas, por lo que no debe asumirse soporte de texto o conversacion.
- Riesgo de alucinacion visual y de accion: al ser un modelo generativo de video y accion, puede producir predicciones fisicamente inconsistentes fuera de la distribucion de entrenamiento.
- Sesgos: no se documentan analisis de sesgo; el dataset DROID condiciona las trayectorias y el entorno representado.
- Formato de pesos no estandar: el uso de DistributedCheckpoint con 4 rangos exige el codigo y la configuracion del autor, lo que complica la integracion con herramientas convencionales.
- Ausencia de benchmarks: no hay metricas publicadas que permitan validar el rendimiento frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/huiwon/vwam_droid_base_wam_detachkv_b128_100k
- Codigo: rama `huiwon-s320-vaeview` y commit DROID `b1828ad` (referenciados en la model card; no se proporciona URL directa)
- Configuracion de entrenamiento: `vwam/configs/base_wam_droid.yaml` (referenciada en la model card)
- Loader: `droid_gr00t_lerobot_dataset.py` (referenciado en la model card)
- Launcher: `examples/launch_vwam_droid.sh` (referenciado en la model card)
- Dataset: DROID (GR00T-LeRobot v2.0, 57.774 episodios, 15 fps; no se proporciona URL directa)
