# desperati0n/pi05-metaworld-runtime-monitor

## Resumen

`desperati0n/pi05-metaworld-runtime-monitor` no es un modelo generativo al uso, sino un conjunto de cabezas ligeras de deteccion de fallos y actores de ruido latente entrenados sobre el VLA `tiantianx/pi05_metaworld` (una variante de pi0.5 ajustada a tareas de MetaWorld). Lo publica el usuario `desperati0n` con licencia MIT y el repositorio ocupa 0.0 GB, lo que encaja con su naturaleza: pesos auxiliares de tamano muy reducido, no un transformer completo.

El componente principal, `failure_logit_head_h10`, es un detector de 266.497 parametros que opera sobre caracteristicas congeladas del prefijo de PaliGemma (2048 dimensiones, mean-pooled) y no sobre estado del simulador. Su proposito es detectar fallos silenciosos en VLAs con flow matching, donde el gripper falla el objeto pero todas las trayectorias muestreadas se mueven suavemente hacia el objetivo, algo que las heuristicas de varianza de accion no capturan. Alcanza AUROC 0.9502 en calibracion y un recall online del 91.7% (66/72) en cinco tareas de MetaWorld.

El segundo bloque, `dsrl_noise_actors`, incluye cinco actores de ruido latente especificos por tarea (147.208 parametros cada uno) que leen un vector de estado de simulador de 46 dimensiones y sirven para pruebas de rollback exacto en MuJoCo. El resultado agregado es un incremento de tasa de exito del 42.4% al 52.0% (`p=0.0042`), aunque el propio autor advierte que la mayor parte de la mejora proviene de una sola tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector MLP sobre caracteristicas congeladas de PaliGemma; actores de ruido latente DSRL |
| Parametros totales | 266.497 (failure_logit_head) + 5 x 147.208 (DSRL noise actors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoints en FP32) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (FP32) |

## Arquitectura y entrenamiento

`failure_logit_head_h10` es una red feed-forward minima: `LayerNorm(2048) -> Dropout(0.2) -> Linear(2048, 128) -> GELU -> Dropout(0.3) -> Linear(128, 1)`. Se entrena sobre caracteristicas del prefijo de PaliGemma congelado, con pooling de media, sin acceso a estado del simulador. El umbral se calibra en espacio de logit crudo (`tau_logit = 0.5325`), con un FPR de calibracion del 15.4%. La innovacion clave es precisamente esa separacion: el detector solo ve lo que el VLA ve, lo que permite desplegarlo sin instrumentar el entorno.

Los cinco `dsrl_noise_actors` son actores de ruido latente acotado con magnitud 2.5, especificos para `coffee-push-v3`, `push-back-v3`, `sweep-into-v3`, `peg-unplug-side-v3` y `bin-picking-v3`. A diferencia del detector, estos si consumen un vector de estado de 46 dimensiones (`obs, obj-ee, goal-obj, step/max_steps`). Se usan para el benchmark de rollback exacto al estado de MuJoCo en el momento del trigger, verificado con diferencia de pixeles nula respecto a rollouts base no perturbados. No se documenta el volumen de datos de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Deteccion de fallos en tiempo de ejecucion en VLAs con flow matching, incluyendo fallos "confiados" donde la trayectoria parece correcta pero el agarre falla.
- Clasificacion binaria a partir de caracteristicas de prefijo de VLM (2048D), sin necesidad de estado del simulador.
- Trigger online con umbral calibrado en espacio de logit.
- Rollback exacto a estado de MuJoCo para pruebas controladas de recuperacion.
- Generacion de ruido latente acotado por tarea como politica de recuperacion (DSRL).
- Evaluacion pareada con test exacto de McNemar sobre episodios emparejados.
- No soporta tool calling, function calling, agentes multi-paso, vision general, audio ni modo thinking: es un modulo auxiliar de monitorizacion, no un modelo conversacional.

## Casos de uso

- Monitorizacion de un VLA en produccion robotica: integrar `FailureLogitHead` como observador del prefijo de PaliGemma para disparar alertas cuando el modelo cree estar actuando bien pero el episodio va a fallar, con recall online del 91.7% en las cinco tareas evaluadas.
- Parada segura y reintento: usar `should_trigger(feat)` para abortar un episodio antes de completar una tarea fallida y relanzar la politica desde el estado actual, reduciendo desgaste mecanico en tareas de pick-and-place.
- Investigacion en recuperacion post-fallo: emplear los `dsrl_noise_actors` como linea base reproducible de steering por ruido latente, con benchmark de rollback exacto ya implementado.
- Validacion de pipelines de VLA: el detector, al no depender del simulador, se puede enchufar en entornos reales donde no hay acceso al estado privilegiado, sirviendo como test de regresion conductual.
- Analisis de calibracion de umbrales: el checkpoint incluye `tau_logit` y metricas de FPR/TPR, util para estudiar el compromiso entre falsos positivos y recall en despliegues con coste asimetrico de error.
- Docencia y reproduccion de experimentos: el codigo en GitHub y los pesos minimos permiten reproducir el benchmark McNemar de cinco tareas en una sola GPU consumer.
- Deteccion de fallos en tareas fuera de MetaWorld: como el detector solo consume features del VLM, es candidato a fine-tuning rapido sobre otras distribuciones de tarea sin reentrenar el VLA.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| AUROC (calibracion) | 0.9502 |
| FPR (calibracion) | 15.4% |
| Recall online 5 tareas (N=125, H=10) | 91.7% (66/72) |
| FPR online | 24.5% (13/53) |

| Tarea (N=25) | Recall online | SR base | SR con Detect + DSRL | Cambio pareado | p McNemar |
|---|---:|---:|---:|---|---:|
| `coffee-push-v3` | 100.0% | 16% (4/25) | 16% (4/25) | +0.0 pp (R=1 / H=1) | 1.0000 |
| `push-back-v3` | 100.0% | 28% (7/25) | 68% (17/25) | +40.0 pp (R=10 / H=0) | 0.0020 |
| `sweep-into-v3` | 100.0% | 52% (13/25) | 60% (15/25) | +8.0 pp (R=2 / H=0) | 0.5000 |
| `peg-unplug-side-v3` | 88.9% | 64% (16/25) | 60% (15/25) | -4.0 pp (R=0 / H=1) | 1.0000 |
| `bin-picking-v3` | 58.3% | 52% (13/25) | 56% (14/25) | +4.0 pp (R=1 / H=0) | 1.0000 |
| Pooled (N=125) | 91.7% | 42.4% (53/125) | 52.0% (65/125) | +9.6 pp (R=14 / H=2) | 0.0042 |

## Requisitos de hardware

- VRAM para el detector: inferior a 1 GB en FP32 (266.497 parametros); las caracteristicas de PaliGemma congelado (2048D) son el unico coste relevante y ya las produce el VLA base.
- VRAM para los cinco DSRL actors: aproximadamente 3 MB en FP32 (5 x 147.208 parametros).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 en adelante) basta para el detector; el VLA base `tiantianx/pi05_metaworld` requiere hardware muy superior, no especificado en la informacion disponible.
- Cabe en GPU consumer: si, el monitor y los actores; el VLA subyacente no se evalua aqui.
- Despliegue: integracion via PyTorch (`from_pretrained` sobre el subfolder correspondiente); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modulo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `pi05-metaworld-runtime-monitor` | 266.497 + 5 x 147.208 | no disponible | AUROC 0.9502, recall 91.7% | MIT | Hugging Face + GitHub |
| `tiantianx/pi05_metaworld` (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Heuristicas de varianza de accion | 0 (regla) | no aplica | fallan en fallos "confiados" segun el autor | no aplica | no aplica |

No se dispone de otros monitores de fallo comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La recuperacion post-deteccion no generaliza: el incremento agregado de +9.6 pp se concentra en `push-back-v3` (+40.0 pp); en las otras cuatro tareas el rescate de fallos reales es solo 4/48 (8.3%).
- FPR online del 24.5%: uno de cada cuatro episodios correctos dispara el monitor, con el coste de rollback o reintento que ello conlleva.
- El detector esta entrenado sobre caracteristicas de `tiantianx/pi05_metaworld`; cambiar el VLA o el backbone de vision invalida las features de entrada.
- Los DSRL actors requieren estado de simulador de 46 dimensiones, por lo que no son desplegables en entornos reales sin instrumentacion equivalente.
- Evaluacion limitada a cinco tareas de MetaWorld y N=125 episodios; sin datos de generalizacion a otras distribuciones.
- Sin informacion sobre sesgos, idiomas o comportamiento fuera de dominio; el modulo no es un modelo linguistico y no debe evaluarse como tal.
- Licencia MIT permite uso comercial, pero el modelo base `tiantianx/pi05_metaworld` tiene condiciones propias no documentadas aqui; verificar antes de produccion.
- Riesgo de alucinacion no aplica en el sentido habitual, pero si existe riesgo de falsos negativos en tareas con recall bajo (`bin-picking-v3`, 58.3%).

## Enlaces

- Hugging Face: https://huggingface.co/desperati0n/pi05-metaworld-runtime-monitor
- Modelo base: https://huggingface.co/tiantianx/pi05_metaworld
- Codigo, graficas y detalles de evaluacion: https://github.com/desperati0n/pi05-runtime-failure-monitor
