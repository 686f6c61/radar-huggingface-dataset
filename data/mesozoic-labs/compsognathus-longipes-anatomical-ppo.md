# mesozoic-labs/compsognathus-longipes-anatomical-ppo

## Resumen

`compsognathus-longipes-anatomical-ppo` es un paquete de politicas de aprendizaje por refuerzo entrenadas con Stable-Baselines3 (version 2.9.0, Python 3.12.16) por mesozoic-labs. El modelo resuelve una tarea de simulacion concreta: mantener una postura estable ("Hold") de un agente morfologico basado en *Compsognathus longipes* con anatomia detallada ("anatomical"), es decir, controlar un cuerpo articulado simulado para que permanezca en pie sin desplazarse.

No es un modelo de lenguaje ni una red neuronal generativa: es un conjunto de politicas PPO (Proximal Policy Optimization) empaquetadas como archivos ZIP de SB3 junto con sus ficheros de normalizacion `VecNormalize` en formato pickle. El repositorio ocupa 0.0 GB y no registra descargas ni valoraciones en el momento de la consulta. Su relevancia es acotada: sirve como ejemplo reproducible de entrenamiento de control motor en simulacion, con trazabilidad de semillas, revisiones de fisica e interfaz de politica, y con avisos explicitos del autor sobre la caducidad de los tests de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica de aprendizaje por refuerzo (PPO) entrenada con Stable-Baselines3; topologia de red no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de control, no de lenguaje) |
| Tipos de cuantizacion | no disponible; los pesos se distribuyen en ZIP de SB3 |
| Idiomas soportados | no aplica |
| Licencia | no disponible |
| Formato de pesos | ZIP de Stable-Baselines3 (`model.zip`) y `vecnormalize.pkl` (pickle) |

## Arquitectura y entrenamiento

Se trata de politicas PPO implementadas con Stable-Baselines3 2.9.0 sobre Python 3.12.16. El entorno es una simulacion fisica versionada: el autor indica "Physics r4", "Policy interface r9" y "Visual r4" como planta registrada para las grabaciones. La morfologia corresponde a un *Compsognathus longipes* con representacion anatomica. No se especifica en la informacion disponible el numero de capas, unidades ni observaciones/acciones del espacio, ni el presupuesto de entrenamiento.

El repositorio incluye tres semillas de entrenamiento (42, 43 y 44), cada una con su politica, su `vecnormalize.pkl`, `stage_config.json`, `evaluation.json`, CSV de episodios y pruebas de orientacion (*heading tests*). El autor advierte de que los archivos SB3 y `VecNormalize` usan pickle, que la politica ZIP omite ajustes de maquina y de log, y que los parametros entrenados no se modifican. Para inferencia hay que congelar la normalizacion con `training = False` y `norm_reward = False`, y emparejar cada politica con el `vecnormalize.pkl` de la misma fila. El manifiesto publica checksums SHA-256 tanto de los checkpoints originales como de los publicados.

## Capacidades

- Control motor en simulacion: mantener una postura estable ("Hold") con el agente en pie.
- Generalizacion por orientacion: las pruebas de orientacion reportan exito en 40/40 semillas de reinicio para las tres semillas de entrenamiento en el test original.
- Estabilidad medida: en el ensayo de 10 segundos grabado con la semilla 42, el modelo termina a 0,16 cm de su posicion inicial, con una deriva maxima registrada de 0,31 cm y una altura final de raiz de 0,245 m.
- Reproducibilidad: manifiesto con checksums, configuraciones por etapa y enlaces al codigo de entrenamiento en un commit concreto.
- No dispone de generacion de texto, razonamiento simbolico, codigo, vision, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Reproduccion de experimentos de RL: cargar `model.zip` y `vecnormalize.pkl` de una misma semilla con la planta y el entorno del commit `f2ec489f` para replicar las metricas publicadas.
- Control de postura en simulacion biomecanica: usar la politica "Hold" como linea base de control para agentes articulados antes de entrenar tareas de locomocion.
- Evaluacion de robustez por orientacion: reutilizar los `hold_heading_panel_selected.csv` como referencia para comparar nuevas politicas frente a la misma bateria de orientaciones.
- Docencia y formacion en PPO con SB3: ejemplo completo de entrenamiento, evaluacion y empaquetado con normalizacion de observaciones.
- Integracion en pipelines de simulacion: servir la politica como controlador de un cuerpo rigido dentro de un bucle de simulacion fisica versionada.
- Auditoria de artefactos: verificar los checksums del manifiesto y fijar una revision del Hub antes de descargar, como recomienda el autor.
- Comparacion entre semillas: contrastar el comportamiento de las semillas 42, 43 y 44 para estudiar varianza en el entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de evaluacion son los del test original de la tarea "Hold":

| Semilla | Test original | Reinicios limpios | Deriva final (ensayo grabado) | Deriva maxima | Altura final de raiz |
|---|---|---|---|---|---|
| 42 | Superado | 40/40 | 0,16 cm | 0,31 cm | 0,245 m |
| 43 | Superado | 40/40 | no disponible | no disponible | no disponible |
| 44 | Superado | 40/40 | no disponible | no disponible | no disponible |

El autor advierte de que el test ha cambiado desde entonces y que estas politicas experimentales carecen de certificacion actual.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0.0 GB y la politica es una red pequena de control, por lo que cabe en CPU y en cualquier GPU consumer, aunque no se publican medidas.
- GPU recomendadas: no disponibles; no se especifica ningun requisito de aceleracion.
- Cabe en GPU consumer: previsiblemente si en cualquier GPU consumer y en CPU, sin datos publicados que lo confirmen.
- Opciones de despliegue: carga mediante Stable-Baselines3 (`PPO.load`), emparejando `vecnormalize.pkl` de la misma semilla y congelando la normalizacion (`training = False`, `norm_reward = False`). No aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| mesozoic-labs/compsognathus-longipes-anatomical-ppo | Politica PPO (SB3) para control en simulacion | no disponible | no aplica | 40/40 reinicios limpios en el test original de Hold (3 semillas) | no disponible | Hub de Hugging Face |
| Politicas PPO genericas de SB3 | Politica PPO | no disponible | no aplica | depende del entorno | MIT (SB3) | GitHub |
| Otros agentes de control motor en simulacion | RL | no disponible | no aplica | no disponible | no disponible | no disponible |

No se han identificado en la informacion proporcionada modelos comparables de la misma serie (otras morfologias o tareas de mesozoic-labs).

## Limitaciones y advertencias

- Sin certificacion vigente: el autor indica que las politicas son experimentales, que el test original ha cambiado y que los resultados 40/40 corresponden al test antiguo.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- Riesgo de deserializacion insegura: los archivos de SB3 y `VecNormalize` usan pickle; solo deben cargarse desde revisiones de confianza, y el autor recomienda fijar un commit completo del Hub.
- Acoplamiento fuerte al entorno: la politica requiere la misma planta ("Physics r4", "Policy interface r9", "Visual r4") y el mismo entorno que el commit de entrenamiento; cambios de fisica o interfaz pueden invalidar el comportamiento.
- Normalizacion obligatoria: si no se empareja el `vecnormalize.pkl` correcto y no se congelan las estadisticas en inferencia, las acciones pueden degradarse.
- Alcance minimo: solo cubre la tarea "Hold"; no hay evidencia de locomocion, seguimiento de consignas ni generalizacion a otras morfologias.
- Sin datos de sesgos ni de robustez fuera de las condiciones de prueba publicadas.
- Repositorio vacio en metricas: 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/mesozoic-labs/compsognathus-longipes-anatomical-ppo
- Ficha de la especie en Mesozoic Labs: https://mesozoiclabs.com/animals/compsognathus_longipes?version=anatomical
- Replay principal: https://huggingface.co/mesozoic-labs/compsognathus-longipes-anatomical-ppo/blob/main/replay.mp4
- Video limpio: https://huggingface.co/mesozoic-labs/compsognathus-longipes-anatomical-ppo/blob/main/hold/6eb08e88306817077efc6bda7fae30995351d8b0d20b2f5fceb63eeaad219160/clean.mp4
- Video con panel: https://huggingface.co/mesozoic-labs/compsognathus-longipes-anatomical-ppo/blob/main/hold/6eb08e88306817077efc6bda7fae30995351d8b0d20b2f5fceb63eeaad219160/dashboard.mp4
- Detalles del replay: https://huggingface.co/mesozoic-labs/compsognathus-longipes-anatomical-ppo/blob/main/hold/replay.json
- Politica semilla 42: https://huggingface.co/mesozoic-labs/compsognathus-longipes-anatomical-ppo/resolve/main/hold/preview/42/model.zip
- VecNormalize semilla 42: https://huggingface.co/mesozoic-labs/compsognathus-longipes-anatomical-ppo/resolve/main/hold/preview/42/vecnormalize.pkl
- Config semilla 42: https://huggingface.co/mesozoic-labs/compsognathus-longipes-anatomical-ppo/blob/main/hold/preview/42/stage_config.json
- Evaluacion semilla 42: https://huggingface.co/mesozoic-labs/compsognathus-longipes-anatomical-ppo/blob/main/hold/preview/42/evaluation.json
- Episodios semilla 42: https://huggingface.co/mesozoic-labs/compsognathus-longipes-anatomical-ppo/blob/main/hold/preview/42/evaluation_selected.csv
- Pruebas de orientacion semilla 42: https://huggingface.co/mesozoic-labs/compsognathus-longipes-anatomical-ppo/blob/main/hold/preview/42/hold_heading_panel_selected.csv
- Politica semilla 43: https://huggingface.co/mesozoic-labs/compsognathus-longipes-anatomical-ppo/resolve/main/hold/preview/43/model.zip
- VecNormalize semilla 43: https://huggingface.co/mesozoic-labs/compsognathus-longipes-anatomical-ppo/resolve/main/hold/preview/43/vecnormalize.pkl
- Config semilla 43: https://huggingface.co/mesozoic-labs/compsognathus-longipes-anatomical-ppo/blob/main/hold/preview/43/stage_config.json
- Evaluacion semilla 43: https://huggingface.co/mesozoic-labs/compsognathus-longipes-anatomical-ppo/blob/main/hold/preview/43/evaluation.json
- Episodios semilla 43: https://huggingface.co/mesozoic-labs/compsognathus-longipes-anatomical-ppo/blob/main/hold/preview/43/evaluation_selected.csv
- Pruebas de orientacion semilla 43: https://huggingface.co/mesozoic-labs/compsognathus-longipes-anatomical-ppo/blob/main/hold/preview/43/hold_heading_panel_selected.csv
- Politica semilla 44: https://huggingface.co/mesozoic-labs/compsognathus-longipes-anatomical-ppo/resolve/main/hold/preview/44/model.zip
- VecNormalize semilla 44: https://huggingface.co/mesozoic-labs/compsognathus-longipes-anatomical-ppo/resolve/main/hold/preview/44/vecnormalize.pkl
- Config semilla 44: https://huggingface.co/mesozoic-labs/compsognathus-longipes-anatomical-ppo/blob/main/hold/preview/44/stage_config.json
- Evaluacion semilla 44: https://huggingface.co/mesozoic-labs/compsognathus-longipes-anatomical-ppo/blob/main/hold/preview/44/evaluation.json
- Episodios semilla 44: https://huggingface.co/mesozoic-labs/compsognathus-longipes-anatomical-ppo/blob/main/hold/preview/44/evaluation_selected.csv
- Pruebas de orientacion semilla 44: https://huggingface.co/mesozoic-labs/compsognathus-longipes-anatomical-ppo/blob/main/hold/preview/44/hold_heading_panel_selected.csv
- Manifiesto y checksums SHA-256: https://huggingface.co/mesozoic-labs/compsognathus-longipes-anatomical-ppo/blob/main/hold/preview/manifest.json
- Codigo de entrenamiento (commit f2ec489f): https://github.com/mesozoic-labs/mesozoic-labs/tree/f2ec489f0f5f3e01433d1b48d818256318bd6fb0
