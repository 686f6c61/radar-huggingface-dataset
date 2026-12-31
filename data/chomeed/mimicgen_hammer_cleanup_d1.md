# chomeed/mimicgen_hammer_cleanup_d1

## Resumen

DVD: HammerCleanup-D1 (MimicGen) es un repositorio de artefactos asociado al articulo *Online Robot Policy Refinement via Dynamics–Value Decomposition* (DVD), presentado en ICLR 2027 y desarrollado por el autor chomeed. El metodo propone refinar una politica de imitacion congelada mediante aprendizaje por refuerzo online: en lugar de una funcion Q clasica, puntua un chunk de acciones prediciendo el siguiente estado latente con un modelo de dinamica y evaluandolo con un modelo de valor.

El repositorio no contiene un unico modelo, sino todos los componentes necesarios para reproducir la tarea HammerCleanup-D1 del benchmark MimicGen: 1.000 demostraciones, una politica base de flow matching (DiT multitarea) que propone chunks de 8 acciones, rollouts etiquetados como exito o fallo, modelo de dinamica sobre features congeladas de DINOv2-S/14, un ensemble de tres modelos de valor y politicas refinadas con DICE-RL y DSRL.

Es relevante para investigadores en robotica y aprendizaje por refuerzo porque publica los pesos intermedios y los configs exactos de cada experimento (incluidas ablaciones de chunks largos y de inicializacion de valor), lo que permite reproducir los resultados del articulo y reutilizar los componentes en pipelines propios de manipulacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto heterogeneo: politica base DiT con flow matching; modelo de dinamica Transformer sobre features DINOv2-S/14; ensemble de 3 modelos de valor con atencion de 4 queries por camara; RoboMeter-4B con LoRA |
| Parametros totales | No disponible (el repositorio agrega artefactos de distintos modelos; tamano total 16,1 GB) |
| Parametros activos | No aplica (no se describe como MoE) |
| Longitud de contexto | No aplica en el sentido de LLM: el modelo de dinamica predice 8 pasos (o 16 y 24 en las ablaciones) a partir de un chunk de acciones |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (tarea de robotica, sin capacidades de lenguaje documentadas) |
| Licencia | No disponible |
| Formato de pesos | safetensors en el repo; `.pt`, `.zip`, parquet y LeRobot dataset v3.0 en los artefactos internos |

## Arquitectura y entrenamiento

La politica base es un DiT multitarea entrenado por imitacion supervisada durante 35.000 pasos sobre 1.000 demostraciones (286.847 frames a 20 Hz con dos camaras de 224x224). Genera chunks de 8 acciones mediante flow matching. Sobre ella actua el refinamiento online DVD: un modelo de dinamica Transformer que, a partir de features de parches de DINOv2-S/14 congelado y de propriocepcion, predice el estado latente 8 pasos adelante dado un chunk de acciones; un modelo de valor, inicializado con etiquetas de progreso de RoboMeter-4B ajustado con LoRA durante 1.000 pasos, evalua ese estado predicho. El conjunto de valor es un ensemble de tres redes con un readout de atencion de 4 queries por camara.

Los datos de entrenamiento del modelo de dinamica y del modelo de valor son 100 episodios exitosos y 100 fallidos de la politica base. Se documentan ablaciones: modelos de dinamica para chunks de 16 y 24 acciones (`k16`, `k24`), una inicializacion de valor basada en retornos Monte Carlo (`mc_return`) frente a la basada en progreso de RoboMeter (`robometer_progress`), y una variante de RoboMeter (`failure_cut`) en la que los rollouts fallidos se truncan en el punto de fallo irreversible. No se detalla en la informacion disponible el uso de RLHF o DPO, ni el numero total de tokens de entrenamiento.

## Capacidades

- Generacion de chunks de acciones para manipulacion robotica (8 acciones por defecto; 16 y 24 en las ablaciones).
- Prediccion de estados latentes futuros a partir de features visuales de dos camaras y propriocepcion.
- Evaluacion de calidad de acciones mediante un ensemble de tres modelos de valor con readout de atencion por camara.
- Etiquetado de progreso de tarea por frame con RoboMeter-4B ajustado con LoRA (variante `failure_cut` incluida).
- Refinamiento online de politicas de imitacion con dos algoritmos: DICE-RL y DSRL.
- Soporte de evaluacion comparativa frente a la linea base Direct-Q.
- No se documentan capacidades de generacion de texto, razonamiento simbolico, matematicas, vision general ni tool calling.

## Casos de uso

- Reproduccion del articulo DVD: el repositorio incluye configs, semillas y checkpoints (600k y 1M pasos de entorno) para replicar las tablas principales en HammerCleanup-D1.
- Investigacion en refinamiento online de politicas: permite partir de una politica de imitacion congelada y aplicar DICE-RL o DSRL sin reentrenar el policy base.
- Estudio de modelos de mundo para robotica: los modelos de dinamica sobre DINOv2-S/14 pueden reutilizarse para evaluar chunks de acciones y analizar predicciones a 8, 16 y 24 pasos.
- Ablaciones de inicializacion de valor: la inclusion de `mc_return` frente a `robometer_progress` permite medir el impacto del etiquetado de progreso en el rendimiento del refinamiento.
- Desarrollo de recompensas densas: las predicciones por frame de RoboMeter (`predictions.parquet`) sirven como etiquetas de progreso para entrenar funciones de valor en otras tareas de manipulacion.
- Analisis de fallos: los 100 episodios fallidos etiquetados y la variante `failure_cut` permiten estudiar donde se vuelve irreversible un fallo y disenar estrategias de recuperacion.
- Benchmarking interno: usar HammerCleanup-D1 como tarea de referencia para comparar nuevos algoritmos de RL online contra las lineas base publicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio completo ocupa 16,1 GB en disco; el mayor componente individual es la carpeta `robometer/` (9,44 GB, con el modelo fusionado y el adaptador LoRA).
- El modelo de dinamica ocupa 0,24 GB y el conjunto de modelos de valor 0,03 GB, por lo que la inferencia de esos componentes cabe en GPU de consumo.
- La politica base ocupa 1,00 GB; el almacenamiento y la VRAM dependen del entorno de entrenamiento de RL y del evaluador, no especificados.
- No se proporcionan estimaciones de VRAM para inferencia ni GPU recomendadas (A100, H100, RTX 4090, etc.).
- No se indican opciones de despliegue como vLLM, llama.cpp, Ollama o TGI; los formatos son `.pt`, `.zip` y LeRobot dataset v3.0, con scripts de descarga en `scripts/fetch_assets.sh`.
- No se documentan latencias ni throughput estimados.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma tarea ni datos numericos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- La licencia no esta disponible: no puede asumirse uso comercial sin consultar al autor.
- Los idiomas y capacidades de lenguaje no estan documentados; el repositorio es especifico de robotica de manipulacion.
- Los resultados se limitan a la tarea HammerCleanup-D1 del benchmark MimicGen; no hay evidencia de generalizacion a otras tareas en la informacion disponible.
- La model card indica que no se incluyen los buffers de replay, checkpoints intermedios, los encoders congelados DINOv2-S/14 y CLIP ViT-B/16, ni el modelo base RoboMeter-4B, que deben obtenerse de sus releases originales.
- El uso de `robometer/` requiere aproximadamente 9,4 GB adicionales por incluir el modelo fusionado junto al adaptador.
- No se han publicado benchmarks en la informacion disponible, por lo que las afirmaciones de rendimiento del articulo no son verificables a partir de esta ficha.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/chomeed/mimicgen_hammer_cleanup_d1
- Codigo: https://github.com/chomeed/dvd
- Coleccion DVD: https://huggingface.co/collections/chomeed/dvd-6acf4093c7708d288bf0c223
