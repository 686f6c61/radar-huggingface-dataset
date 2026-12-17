# huiwon/vwam_droid_release_2026_11_hist2_fred_sigma1_s1cap_rep4_relq99_scratch_b128_100k

## Resumen

`vwam_droid_release_2026_11_hist2_fred_sigma1_s1cap_rep4_relq99_scratch_b128_100k` es un world-action model (VWAM) para robotica desarrollado por el usuario `huiwon` sobre la receta de entrenamiento RLDX-2-VWAM de noviembre de 2026, aplicada al dataset DROID. El modelo combina un backbone de difusion de video (inicializado desde pesos Cosmos3-Nano) con un modulo ActionDiT nuevo, y se entrena para predecir acciones de manipulacion robotica de 7 grados de libertad mas gripper a partir de observaciones visuales y estado articular.

La variante concreta anade dos innovaciones sobre la receta base: un contexto de historial de 2 latentes limpios previos al clip (History 2) y auto-destilacion FRED con un estudiante sigma-1 en las capas 12 a 23 del backbone, con un profesor EMA a sigma 0.25 y peso 0.1. El entrenamiento se realizo en 4 GPU H200 con batch global de 128 y 100.000 iteraciones. El repositorio ocupa 97,6 GB y contiene unicamente el checkpoint final en formato DistributedCheckpoint de PyTorch, sin estado del optimizador.

Su relevancia radica en que ejemplifica la tendencia de 2026 de unificar generacion de video y prediccion de acciones en un unico modelo de difusion para robotica, con recetas reproducibles y configuraciones de entrenamiento resueltas incluidas en el repo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone de difusion de video (inicializado desde Cosmos3-Nano) con modulo ActionDiT; world-action model con contexto de historial |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 25 frames por clip (muestreo cada 3 frames a 15 fps) mas 2 latentes de historial |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robotica, no de lenguaje) |
| Licencia | other (sin terminos detallados en la model card) |
| Formato de pesos | torch DistributedCheckpoint (4 ranks), con `model/`, `scheduler/` y `trainer/` |

## Arquitectura y entrenamiento

El modelo sigue la receta RLDX-2-VWAM 2026-11 sobre DROID (`vwam/configs/release_2026_11_fred_droid.yaml`, rama `huiwon/20261120`, commit `e5939c0`). Sobre la receta base DROID anade dos componentes. Primero, History 2: dos latentes limpios del pasado se colocan delante del clip de 25 frames (muestreados cada 3 frames a 15 fps). Segundo, auto-destilacion FRED: un estudiante sigma-1 en las capas 12 a 23 del backbone destila al profesor `net_ema` a sigma 0.25 con peso 0.1.

Las acciones son las siete articulaciones del brazo relativas al estado articular del frame de condicionamiento, mas el gripper en valor absoluto, en 24 pasos. Se normalizan con q01..q99 a [-1, 1] usando `normalizer_stats/droid_gr00t_lerobot_relative_stats.json` para las acciones y `droid_gr00t_lerobot_state_stats.json` para el estado; en inferencia hay que sumar el estado articular de la peticion a las articulaciones del brazo. La aumentacion es la de FRED (`moderate_allview`), servida con un recorte centrado de area 0.9.

El entrenamiento se ejecuto en 4 GPU H200 con batch global 128 (32 clips por rank, sin acumulacion de gradientes), 100.000 iteraciones, partiendo de los pesos Cosmos3-Nano con un ActionDiT nuevo. El repo contiene solo el checkpoint final `checkpoints/iter_000100000/` tal como lo escribio el entrenador (torch DistributedCheckpoint, 4 ranks), sin estado del optimizador. `config.yaml` es la configuracion resuelta y `launch_info.yaml` la linea de comandos.

## Capacidades

- Prediccion de acciones roboticas de 7 articulaciones mas gripper en 24 pasos a partir de observaciones visuales y estado articular.
- World modeling: generacion y prediccion de video condicionada por acciones y observaciones, con backbone de difusion de video.
- Condicionamiento por historial de 2 latentes previos al clip, ademas del clip de 25 frames a 15 fps.
- Auto-destilacion FRED integrada en el entrenamiento (capas 12 a 23 del backbone).
- No se documentan capacidades de lenguaje natural, tool calling, agentes conversacionales, vision generalista ni audio.

## Casos de uso

- Manipulacion robotica de brazo y gripper en entornos tipo DROID: el modelo predice 24 pasos de accion articular relativa mas gripper a partir de un clip de 25 frames y el estado articular, adecuado para control de politicas en tareas de pick-and-place.
- Investigacion en world-action models: el repo incluye `config.yaml` y `launch_info.yaml` resueltos, lo que permite reproducir o continuar el entrenamiento desde el checkpoint final apuntando el output root del launcher a un directorio con el arbol `checkpoints/`.
- Evaluacion comparativa de recetas de difusion para robotica: la variante con History 2 y FRED puede compararse contra la receta base DROID para medir el efecto del historial y la auto-destilacion.
- Generacion de datos sinteticos de video condicionados por acciones: el backbone de difusion de video permite predecir rollouts visuales para aumento de datos o simulacion de politicas.
- Fine-tuning sobre dominios roboticos especificos: al partir de pesos Cosmos3-Nano y un ActionDiT, es un punto de partida para adaptar a otros robots o tareas cambiando la normalizacion y el numero de articulaciones.
- Integracion en pipelines de control con estado articular conocido: en inferencia se suma el estado articular de la peticion a las articulaciones relativas predichas, lo que encaja en bucles de control que ya disponen de la cinematica del robot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repo pesa 97,6 GB e incluye `net` y `net_ema`, scheduler y trainer; el checkpoint se guardo en 4 ranks, por lo que la inferencia requiere consolidar o shardear segun el launcher.
- GPU de entrenamiento usadas: 4 x H200 con batch global 128 (32 clips por rank).
- GPU recomendadas para inferencia: no disponible; por el tamano del repo y el backbone Cosmos3-Nano se espera necesidad de GPU de datacenter (H100/H200 o A100) o sharding multi-GPU.
- Cabe en consumer GPU: no disponible; el tamano del checkpoint (97,6 GB) hace improbable que quepa en una RTX 4090 sin cuantizacion, pero no se documenta soporte de cuantizacion.
- Opciones de despliegue: el repo esta en formato torch DistributedCheckpoint de 4 ranks, pensado para el launcher de VWAM; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vwam_droid_release_2026_11_hist2_fred (este) | no disponible | 25 frames + 2 latentes de historial | no disponible | other | Hugging Face, 0 descargas |
| Receta base RLDX-2-VWAM DROID (`release_2026_11_droid.yaml`) | no disponible | 25 frames sin historial | no disponible | no disponible | configuracion referenciada, no como modelo publicado |
| Cosmos3-Nano | no disponible | no disponible | no disponible | no disponible | pesos base usados para inicializar el backbone |

No hay datos suficientes en la informacion proporcionada para una comparativa cuantitativa con modelos de robotica de la misma categoria.

## Limitaciones y advertencias

- Licencia `other` sin terminos detallados en la model card: antes de uso comercial hay que consultar los terminos del repo y los de los pesos base Cosmos3-Nano.
- El repo solo contiene el checkpoint final sin estado del optimizador; reanudar el entrenamiento exacto no es posible, solo evaluar o continuar desde los pesos.
- El checkpoint esta en torch DistributedCheckpoint de 4 ranks: requiere el launcher de VWAM o consolidar los shards para inferencia en un solo dispositivo.
- Las acciones estan normalizadas con estadisticas especificas de DROID (`droid_gr00t_lerobot_relative_stats.json` y `droid_gr00t_lerobot_state_stats.json`); usar otras estadisticas o robots invalida las predicciones.
- En inferencia es obligatorio sumar el estado articular de la peticion a las articulaciones relativas predichas; omitirlo produce acciones incorrectas.
- La aumentacion de inferencia debe ser el recorte centrado de area 0.9 (`moderate_allview`), coherente con el entrenamiento; otras opciones degradan el rendimiento.
- No se documentan sesgos, tasas de alucinacion ni evaluaciones de robustez; al ser un modelo de robotica, los fallos se manifiestan como acciones fisicas incorrectas.
- No se documentan idiomas ni capacidades de lenguaje; no es un modelo de chat ni de generacion de texto.
- El modelo tiene 0 descargas y 0 likes en Hugging Face y se creo en diciembre de 2026: no hay validacion comunitaria ni reportes independientes.

## Enlaces

- Hugging Face: https://huggingface.co/huiwon/vwam_droid_release_2026_11_hist2_fred_sigma1_s1cap_rep4_relq99_scratch_b128_100k
- No se proporcionan otros enlaces (papers, blogs, repos o demos) en la informacion disponible.
