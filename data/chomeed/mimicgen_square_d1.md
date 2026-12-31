# chomeed/mimicgen_square_d1

## Resumen

`chomeed/mimicgen_square_d1` es un paquete de artefactos de investigacion publicado por el usuario chomeed (cuenta asociada al repositorio `github.com/chomeed/dvd`) para la tarea Square-D1 del entorno MimicGen, dentro del trabajo *Online Robot Policy Refinement via Dynamics–Value Decomposition* (DVD), aceptado en ICLR 2027. DVD refina una politica de imitacion congelada mediante aprendizaje por refuerzo online: en lugar de una funcion Q, puntua un chunk de acciones prediciendo el siguiente estado latente con un modelo de dinamica y evaluandolo con un modelo de valor.

El repositorio no contiene un unico modelo de lenguaje, sino un conjunto empaquetado de componentes de robotica: 1.000 demostraciones (152.400 frames a 20 Hz con dos camaras de 224x224), una politica de imitacion flow-matching basada en un DiT multi-tarea que propone chunks de 8 acciones, rollouts de exito y fallo de la politica base, un modelo de dinamica Transformer sobre caracteristicas congeladas de DINOv2-S/14, un ensamble de tres modelos de valor y adaptadores LoRA de RoboMeter-4B para etiquetado de progreso. El peso total del repositorio es de 24,8 GB, dominado por los 18,89 GB de RoboMeter.

Es relevante ahora porque documenta de forma reproducible la receta de refinement online de politicas roboticas, incluyendo ablaciones (chunks de 16 y 24 acciones, inicializacion de valor por retorno Monte Carlo frente a progreso RoboMeter) y las politicas refinadas resultantes. No es un modelo utilizable como generador de texto ni como modelo de proposito general: es material de investigacion de robotica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Compuesta: politica flow-matching DiT multi-tarea (chunks de 8 acciones); modelo de dinamica Transformer sobre parches congelados de DINOv2-S/14 de dos camaras; ensamble de 3 redes de valor con readout de atencion de 4 queries por camara; adaptador LoRA sobre RoboMeter-4B |
| Parametros totales | No disponible (el modelo de mayor tamano, RoboMeter-4B, ocupa 18,89 GB en el repo con adaptador y modelo fusionado) |
| Parametros activos | No disponible (no es un MoE) |
| Longitud de contexto | No disponible; el horizonte operativo son chunks de 8 acciones (16 y 24 en las ablaciones), a 20 Hz |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible (la model card no declara licencia) |
| Formato de pesos | `.pt` y `.json` de configuracion (dinamica, valor, politicas DICE-RL); LeRobot `pretrained_model` (politica base); LeRobot dataset v3.0 (demos y rollouts); LoRA + cabezas + modelo fusionado (RoboMeter); `.zip` y `_svg.pt` (DSRL) |

## Arquitectura y entrenamiento

La politica base (`base_policy/`, 1,00 GB) es un DiT multi-tarea entrenado por imitacion sobre las 1.000 demostraciones durante 45.000 pasos, y genera chunks de 8 acciones. Los 1.000 episodios suman 152.400 frames a 20 Hz, con dos camaras de 224x224, almacenados en formato LeRobot dataset v3.0 (0,65 GB).

Sobre esa politica congelada se construye el refinement online de DVD. El modelo de dinamica (`dynamics/`, 0,36 GB) es un predictor Transformer de 8 pasos sobre caracteristicas de parche congeladas de DINOv2-S/14 de las dos camaras: dado un chunk de acciones, predice las caracteristicas y la propiocepcion 8 pasos hacia delante. Los modelos de valor (`value/`, 0,04 GB) son un ensamble de 3 redes con un readout de atencion de 4 queries por camara. Se incluyen variantes de inicializacion: `mc_return` (retornos Monte Carlo de rollouts de la politica base) y `robometer_progress` (etiquetas de progreso, la usada en el paper), mas `robometer_progress_failure_cut`.

El etiquetado de progreso proviene de RoboMeter-4B afinado con LoRA durante 1.000 pasos sobre la tarea (18,89 GB en el repo, que incluye adaptador, cabezas personalizadas y el modelo fusionado). Se publican dos variantes: `failure_cut` (episodios fallidos truncados en el punto de fallo irreversible) y `full_episodes`. Las ablaciones de dinamica cubren chunks de 16 y 24 acciones, cada uno antes y despues del entrenamiento continuado (150k y `cont150k`). Las politicas refinadas (`refined_policies/`, 3,60 GB) Corresponden a DICE-RL y DSRL con semillas 43 y 44 (checkpoint a 600k pasos de entorno) y 45 (checkpoint a 1M pasos), con evaluadores `dvd` y `q` (Direct-Q).

## Capacidades

- Generacion de chunks de acciones para control robotico en la tarea Square-D1 de MimicGen (8 acciones por chunk, 16 y 24 en las ablaciones).
- Condicionamiento multimodal: dos camaras de 224x224 procesadas mediante caracteristicas congeladas de DINOv2-S/14, mas propiocepcion.
- Prediccion de dinamica latente: pronostico a 8 pasos de caracteristicas visuales y propiocepcion dado un chunk de acciones.
- Estimacion de valor de chunk de acciones mediante ensamble de 3 redes con readout de atencion.
- Etiquetado automatico de progreso de tarea por frame con RoboMeter-4B afinado con LoRA.
- Refinement online de politicas mediante RL (DICE-RL+DVD y DSRL+DVD) con evaluadores propios (`dvd`) y baseline Direct-Q (`q`).
- Soporte de multiples inicializaciones de valor y horizontes de chunk para ablaciones.
- No se documentan capacidades de generacion de texto, razonamiento simbolico, codigo, tool calling ni agentes.

## Casos de uso

- Refinement online de politicas de imitacion en robotica: cargar `base_policy/` congelada y los modelos de `dynamics/` y `value/`, y ejecutar DICE-RL+DVD o DSRL+DVD segun la configuracion por semilla publicada en `refined_policies/` para mejorar la tasa de exito de la politica sin reentrenarla por imitacion.
- Reproduccion de resultados del paper: usar los checkpoints de las semillas 43 y 44 a 600k pasos (y la semilla 45 a 1M) junto con las configuraciones incluidas para comparar contra el baseline Direct-Q.
- Ablacion de horizonte de chunk: emplear `dynamics/ablations/` con chunks de 16 y 24 acciones para medir el efecto del horizonte en el rendimiento del refinement.
- Estudio de inicializacion de la funcion de valor: comparar `mc_return` frente a `robometer_progress` y `robometer_progress_failure_cut` usando `robometer_scores/predictions.parquet` como referencia de progreso.
- Generacion de etiquetas de progreso para nuevas trayectorias: aplicar los adaptadores LoRA de RoboMeter-4B publicados en `robometer/` sobre RoboMeter-4B base (no incluido en el repo) para obtener progreso por frame de rollouts de la tarea.
- Analisis de fallos de la politica base: explotar `rollouts/` (100 exitos y 100 fallos, 0,25 GB) como conjunto etiquetado para depurar modos de fallo y validar modelos de valor.
- Investigacion sobre modelos de mundo para robotica: utilizar el predictor de dinamica latente sobre DINOv2-S/14 como base para trabajos que requieran forecasting de estados visuales a corto horizonte en tareas de manipulacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card no incluye tablas de tasas de exito ni metricas numericas comparativas; solo describe los metodos (`dvd`, `q`), las semillas y los pasos de entrenamiento.

## Requisitos de hardware

- El repositorio completo ocupa 24,8 GB en disco; el subconjunto minimo de inferencia de la politica base (`base_policy/`) es de 1,00 GB y los modelos de dinamica y valor suman 0,40 GB.
- La generacion de etiquetas RoboMeter requiere aproximadamente 9,4 GB por variante y la carga de RoboMeter-4B fusionado, cuyas necesidades de VRAM no estan documentadas.
- No se especifican VRAM estimada, GPU recomendadas ni si cabe en GPU de consumo; no disponible.
- No se documentan opciones de despliegue (vLLM, llama.cpp, Ollama, TGI, etc.); la carga se hace mediante scripts del repositorio `github.com/chomeed/dvd` y `huggingface_hub.snapshot_download`.
- Latencia y throughput no disponibles; el entorno esta registrado a 20 Hz y los chunks de 8 acciones implican un horizonte de 0,4 s por decision, pero no se publican mediciones de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano en repo | Contexto / horizonte | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `chomeed/mimicgen_square_d1` | Paquete de politicas y modelos de mundo para Square-D1 (MimicGen) | 24,8 GB | Chunks de 8 acciones (16 y 24 en ablaciones), 20 Hz | No disponible | Publico en Hugging Face |
| `chomeed/dvd` (coleccion de otros tasks) | Mismo pipeline DVD para otras tareas | No disponible | No disponible | No disponible | Coleccion publica en Hugging Face |
| Politica base LeRobot (`base_policy/`) | Politica de imitacion flow-matching DiT | 1,00 GB | Chunks de 8 acciones | No disponible | Incluida en el repo |
| Baseline Direct-Q | Refinement con funcion Q directa | No disponible | No disponible | No disponible | Solo como configuraciones de evaluacion |

No se dispone de datos de rendimiento de estos modelos en la informacion proporcionada, por lo que la comparativa se limita a formato, tamano y disponibilidad.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no admite prompts de texto, generacion de codigo ni conversacion.
- La tarea esta restringida a Square-D1 de MimicGen; no se documenta generalizacion a otras tareas en este repositorio.
- La licencia no esta declarada: no hay permiso explicito de uso comercial y debe consultarse con el autor antes de cualquier uso productivo.
- El repositorio depende de encoders externos no incluidos (DINOv2-S/14 y CLIP ViT-B/16 congelados, RoboMeter-4B base), lo que impide reconstruir el pipeline solo con estos archivos.
- No se incluyen replay buffers ni checkpoints intermedios, por lo que no es posible reanudar exactamente el entrenamiento hasta 600k pasos.
- Las semillas 43 y 44 solo se conservan a 600k pasos y la semilla 45 solo a 1M: no hay correspondencia directa entre todas las semillas.
- Los modelos de valor y dinamica incluidos son especificos de la tarea y de esta politica base; su uso con otra politica o entorno invalida las garantias del paper.
- Los nombres de modelo y las rutas de la model card usan `chomeed/mimicgen_square_d1` mientras que los ejemplos de descarga citan `chomeed/dvd_mimicgen_square_d1`; debe verificarse la ruta correcta antes de automatizar descargas.
- No se publican cifras de VRAM, latencia ni tasa de exito en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chomeed/mimicgen_square_d1
- Codigo del proyecto DVD: https://github.com/chomeed/dvd
- Coleccion DVD con otras tareas: https://huggingface.co/collections/chomeed/dvd-6acf4093c7708d288bf0c223
- Paper de referencia: *Online Robot Policy Refinement via Dynamics–Value Decomposition* (DVD), ICLR 2027 (enlace no disponible)
