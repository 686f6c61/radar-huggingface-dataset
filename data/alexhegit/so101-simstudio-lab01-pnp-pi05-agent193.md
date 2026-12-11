# alexhegit/so101-simstudio-lab01-pnp-pi05-agent193

## Resumen

SO-101 Lab01 Pick-and-Place — pi05 (193 episodes, 10K) es un ajuste fino (fine-tune) del modelo de politica robotica pi05, desarrollado por el usuario alexhegit y publicado en Hugging Face. Parte de `ant0nh/pi05_pnp_425_25k`, que a su vez deriva de `lerobot/pi05_base` mediante un ajuste fino sobre un conjunto real de pick-and-place con un brazo SO-follower. El modelo resuelve una tarea concreta de manipulacion robotica: recoger un objeto y colocarlo en una posicion objetivo (pick-and-place) en el entorno simulado Lab01, con observaciones de dos camaras (muñeca y cenital) y estado/accion de 6 articulaciones en posicion absoluta.

El modelo tiene 4.143.404.816 parametros (aproximadamente 4,14 mil millones) almacenados en formato safetensors con precision bfloat16, y un tamano de repositorio de 9,4 GB. Se distribuye a traves de la libreria LeRobot y esta etiquetado con el pipeline de robotica. Su relevancia es acotada: es un experimento de investigacion sobre ajuste fino de politicas vision-lenguaje-accion (VLA) para un brazo de bajo coste SO-101, no un modelo de proposito general.

Los resultados publicados por el autor son modestos: en la evaluacion Lab01-PnP-Home20 obtiene 12/60 exitos (4/20, 6/20 y 2/20 en tres tandas), con 60/60 de alcance, 39/60 de cierre de pinza y solo 15/60 de elevacion. El propio autor identifica el punto debil en la fase de elevacion tras el cierre de la pinza, y remite a una variante posterior con descongelacion completa que alcanza 34/60.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pi05 (politica vision-lenguaje-accion, VLA, sobre LeRobot) |
| Parametros totales | 4.143.404.816 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria LeRobot) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de pi05, una politica vision-lenguaje-accion integrada en el ecosistema LeRobot. La configuracion de entrenamiento indicada en la model card especifica `train_expert_only=true`, `use_relative_actions=false` y dtype bfloat16. Las acciones y el estado se representan como posiciones absolutas de 6 articulaciones (`.pos`), y las observaciones visuales provienen de dos camaras: `camera_wrist` mapeada a `observation.images.wrist` y `camera_top` mapeada a `observation.images.front`.

El ajuste fino se realizo sobre el dataset `alexhegit/so101-simstudio-lab01-pnp-agent-yaw-v4-actonly-follow2`, con 193 episodios y un entrenamiento de 10K pasos (checkpoint `010000`). El modelo base `ant0nh/pi05_pnp_425_25k` ya habia sido ajustado desde `lerobot/pi05_base` sobre un conjunto real de pick-and-place con SO-follower. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion detallada del dataset ni el uso de RLHF o DPO. La innovacion tecnica destacable es el uso de chunking de acciones con `n_action_steps` de 50, lo que permite ejecutar secuencias de acciones de forma sincrona.

## Capacidades

- Generacion de acciones de manipulacion robotica: produce comandos de 6 articulaciones en posicion absoluta para un brazo SO-101.
- Percepcion visual multimodal: procesa simultaneamente imagenes de camara de muñeca y camara cenital.
- Ejecucion de tareas de pick-and-place: alcance, cierre de pinza y elevacion de objetos en entorno simulado.
- Control por chunks de accion: emite bloques de 50 acciones (`n_action_steps` 50) para inferencia sincrona.
- Integracion con LeRobot: API `PI05Policy.from_pretrained` para carga directa de la politica.
- No se documentan capacidades de tool calling, agentes multi-paso, razonamiento textual, codigo, matematicas ni audio.

## Casos de uso

- Investigacion en politicas VLA para robotica de bajo coste: el modelo sirve como punto de partida reproducible para estudiar el ajuste fino de pi05 sobre el brazo SO-101, comparando variantes congeladas y descongeladas.
- Evaluacion comparativa de estrategias de entrenamiento: permite contrastar el ajuste solo del experto (`train_expert_only=true`) frente a la descongelacion completa, con metricas de exito publicadas (12/60 frente a 34/60).
- Replicacion de experimentos de pick-and-place en simulacion: util para validar pipelines de LeRobot y el entorno SimStudio Lab01 antes de transferir a hardware real.
- Docencia y formacion en robotica: ejemplo concreto de modelo VLA con dataset y entorno publicos para practicas de aprendizaje por imitacion.
- Desarrollo de lineas base (baselines) para tareas de manipulacion: sirve como referencia de rendimiento en tareas de alcance y agarre con dos camaras.
- Analisis de fallos en fases especificas: el desglose por fases (alcance 60/60, cierre 39/60, elevacion 15/60) permite estudiar donde falla la politica y disenar mejoras.

## Benchmarks y rendimiento

Evaluacion publicada por el autor en la tarea Lab01-PnP-Home20:

| Metrica | Resultado |
|---|---|
| Exito global (3 tandas) | 12/60 (4/20, 6/20, 2/20) |
| Fase de alcance (reach) | 60/60 |
| Fase de cierre de pinza (close) | 39/60 |
| Fase de elevacion (lift) | 15/60 |

El autor senala que el principal cuello de botella es la elevacion tras el cierre de la pinza. La variante con descongelacion completa (`alexhegit/so101-simstudio-lab01-pnp-pi05-agent193-unfreeze`) alcanza 34/60. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que no es un modelo de lenguaje general.

## Requisitos de hardware

- VRAM estimada para inferencia: con 4,14 mil millones de parametros en bfloat16, los pesos ocupan aproximadamente 8,3 GB; se recomienda al menos 12-16 GB de VRAM para margen de activaciones y procesamiento de imagenes.
- GPU recomendadas: A100, H100 o RTX 4090 para inferencia comoda; tarjetas consumer de 16 GB o mas (RTX 4080, RTX 3090) podrian ser suficientes.
- Cabe en GPU consumer: si, en modelos con 16 GB o mas de VRAM; en tarjetas de 8-12 GB requeriria cuantizacion, no documentada por el autor.
- Opciones de despliegue: libreria LeRobot (`PI05Policy.from_pretrained`), con inferencia sincrona.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exito Lab01-PnP-Home20 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alexhegit/so101-simstudio-lab01-pnp-pi05-agent193 | 4,14 mil millones | no disponible | 12/60 | Apache 2.0 | Hugging Face |
| alexhegit/so101-simstudio-lab01-pnp-pi05-agent193-unfreeze | no disponible | no disponible | 34/60 | no disponible | Hugging Face |
| ant0nh/pi05_pnp_425_25k (modelo base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| lerobot/pi05_base (modelo raiz) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Rendimiento limitado: solo 12/60 exitos en la tarea objetivo; la fase de elevacion falla en 45 de 60 intentos.
- Especificidad de tarea: el modelo esta entrenado exclusivamente para pick-and-place en el entorno Lab01 con el brazo SO-101; no generaliza a otras tareas ni morfologias.
- Dominio simulado: los datos provienen de simulacion (SimStudio), por lo que la transferencia a hardware real no esta validada.
- Sin soporte multilingue ni de lenguaje natural: no es un modelo conversacional; no dispone de idiomas documentados.
- Riesgo de sobreajuste al dataset de 193 episodios y 10K pasos, con posible degradacion fuera de la distribucion de entrenamiento.
- No se documentan sesgos, riesgos de alucinacion textual ni cuantizaciones disponibles; la licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias de rendimiento.
- Requiere el ecosistema LeRobot y la configuracion exacta de camaras y articulaciones para funcionar correctamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alexhegit/so101-simstudio-lab01-pnp-pi05-agent193
- Modelo base: https://huggingface.co/ant0nh/pi05_pnp_425_25k
- Variante con descongelacion completa: https://huggingface.co/alexhegit/so101-simstudio-lab01-pnp-pi05-agent193-unfreeze
- Dataset de entrenamiento: https://huggingface.co/datasets/alexhegit/so101-simstudio-lab01-pnp-agent-yaw-v4-actonly-follow2
- Comparativa de resultados (home20.md): https://github.com/rocPAI-Forge/so101-simstudio/blob/main/labs/lab01_pnp_agent/home20.md
