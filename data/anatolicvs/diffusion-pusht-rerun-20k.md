# anatolicvs/diffusion-pusht-rerun-20k

## Resumen
Diffusion-pusht-rerun-20k es una política de imitación basada en difusión para la tarea robótica PushT del entorno `gym-pusht`, publicada por el usuario anatolicvs en Hugging Face. El modelo observa una imagen de 96 x 96 píxeles junto con la posición del agente circular y predice las siguientes 8 posiciones objetivo, generando la secuencia de acciones mediante un proceso de desruido de 100 pasos. Pertenece a la familia de diffusion policies de LeRobot y cuenta con 262.709.026 parámetros en formato safetensors.

El modelo se entrenó durante 20.000 pasos (batch size 64, semilla 100000) con un fork de LeRobot mantenido por Rerun (`rerun-io/lerobot`, rama `alexander/train_viz`), que registra curvas de entrenamiento y vídeos de evaluación en Rerun. Es relevante como ejemplo reproducible de entrenamiento de políticas robóticas con trazabilidad visual, así como por su evaluación pública y verificable en 500 episodios cerrados, donde alcanza una tasa de éxito del 33,8 % frente al 62,0 % de la política de referencia entrenada cinco veces más pasos.

La ficha corresponde a un modelo de investigación pequeño y especializado en una única tarea, con licencia Apache 2.0 y dependencias estrictas en versiones concretas de LeRobot de mediados de 2024.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política de difusión (diffusion policy) para robótica, sobre observaciones de imagen 96 x 96 y posición del agente; horizonte de acción de 8 posiciones objetivo; 100 pasos de desruido |
| Parámetros totales | 262.709.026 |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de robótica sin contexto de texto) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (`model.safetensors`, 1.050.862.408 bytes), más `config.json` (1.078 bytes) y `config.yaml` (2.930 bytes) |
| Tamaño del repositorio | 1,1 GB |
| Librería | lerobot |
| Pipeline | robotics |
| Datos de entrenamiento | `lerobot/pusht` (commit `c1df3abe`, rama v1.5): 206 episodios, 25.650 frames |
| Descargas | 68 |
| Likes | 0 |
| Creado | 2026-12-08 |
| Actualizado | 2026-12-23 |

## Arquitectura y entrenamiento
El modelo es una diffusion policy clásica de LeRobot: una red que parte de ruido y genera en 100 pasos de desruido una secuencia de acciones condicionada por la observación (imagen de 96 x 96 y posición del agente redondo), emitiendo las siguientes 8 posiciones objetivo. La model card no detalla la estructura interna de la red neuronal (tipos de capas, atención o resnet), por lo que ese detalle queda como no disponible en la información proporcionada.

El entrenamiento se realizó con el comando `lerobot/scripts/train.py` del fork `rerun-io/lerobot` en el commit `4e3c0ef1b32a2a2c177f30255eb0cf2c1d6bf9f4` (12 de julio de 2024), con `training.offline_steps=20000`, `training.save_freq=5000`, `training.eval_freq=1500` (50 episodios por evaluación), `seed=100000` y `device=cuda`. Se usó determinismo estricto (kernels deterministas de PyTorch, modo benchmark de cuDNN desactivado): una segunda ejecución de 400 pasos reprodujo de forma bit a bit la pérdida, la norma del gradiente y la tasa de aprendizaje de los pasos 0 a 350. La pérdida final fue 0,0114 en el paso 19.950 (media de los últimos 20 valores registrados: 0,0216). El fork de Rerun llama a `rr.init("lerobot", spawn=True)`; el autor lo sustituyó por una escritura a fichero. Entorno: Python 3.10.22, PyTorch 2.3.1+cu121, rerun-sdk 0.17.0, diffusers 0.27.2 y datasets 2.20.0, sobre una NVIDIA L40S con 61 minutos de entrenamiento y 13 evaluaciones de 50 episodios.

## Capacidades
- Control robótico por imitación en la tarea PushT de `gym-pusht`: a partir de una imagen de 96 x 96 píxeles y la posición del agente, predice 8 posiciones objetivo consecutivas.
- Generación de secuencias de acción mediante difusión con 100 pasos de desruido.
- Integración con el ecosistema LeRobot para entrenamiento y evaluación (`lerobot/scripts/eval.py`).
- Registro y visualización de curvas de entrenamiento y vídeos de evaluación en Rerun mediante el fork `rerun-io/lerobot`.
- Evaluación determinista y reproducible (semillas fijas y kernels deterministas).
- No dispone de capacidades de generación de texto, código, matemáticas, visión general, tool calling, agentes ni multilingüismo: es una política de control específica de una tarea.

## Casos de uso
- Reproducción de investigación en aprendizaje por imitación: el repositorio incluye la configuración completa de Hydra (`config.yaml`) y el comando exacto de entrenamiento, lo que permite repetir el experimento y comprobar la reproducibilidad bit a bit de los primeros pasos.
- Evaluación comparativa frente a la política de referencia `lerobot/diffusion_pusht`: el protocolo de 500 semillas (100000 a 100499) y el test exacto de McNemar permiten medir diferencias estadísticamente significativas entre políticas.
- Docencia y formación en diffusion policies: es un ejemplo autocontenido de 20.000 pasos que se entrena en una sola GPU (L40S) en unos 61 minutos, adecuado para prácticas de laboratorio.
- Trazabilidad de entrenamientos robóticos con Rerun: el fork utilizado registra curvas e imágenes de evaluación, útil para equipos que quieran instrumentar sus propios entrenamientos de LeRobot.
- Base para experimentos de ajuste o prolongación del entrenamiento: al estar limitado a 20.000 pasos, sirve como punto de partida para estudiar el efecto del número de pasos frente a la política de referencia de 200.000.
- Prototipado de políticas de difusión en entornos simulados: la observación de imagen de 96 x 96 y la acción de 8 pasos de horizonte permiten probar el pipeline completo en `gym-pusht` antes de trasladarlo a otras tareas robóticas.

## Benchmarks y rendimiento

Evaluación cerrada en `gym-pusht` sobre 500 semillas (100000 a 100499). El éxito se define como que el bloque T cubra más del 95 % del objetivo; la recompensa de cada paso es la parte cubierta dividida por 0,95, con máximo 1. Los intervalos son del 95 % (Wilson para la tasa de éxito, normal para la media).

| Política | Episodios | Tasa de éxito | Recompensa máxima media |
|---|---:|---|---|
| Esta política, 20.000 pasos | 500 | 33,8 % [29,8; 38,1] | 0,850 [0,833; 0,866] |
| `lerobot/diffusion_pusht`, evaluación del autor | 500 | 62,0 % [57,7; 66,1] | 0,949 [0,936; 0,963] |
| `lerobot/diffusion_pusht`, su `eval_info.json` | 500 | 63,8 % [59,5; 67,9] | 0,959 [0,947; 0,971] |

Comparación emparejada en las mismas semillas: 115 episodios tienen éxito con ambas políticas, 136 con ninguna, 54 solo con esta política y 195 solo con la de referencia (test exacto de McNemar, p = 6,6e-20). Los resultados del model-index están marcados como no verificados.

## Requisitos de hardware
- GPU: la model card indica que la carga y ejecución requiere una GPU. El entrenamiento se realizó en una NVIDIA L40S con 61 minutos de duración para 20.000 pasos (batch size 64) y 13 evaluaciones de 50 episodios.
- VRAM estimada: no disponible en la información proporcionada. El repositorio pesa 1,1 GB y el fichero de pesos 1.050.862.408 bytes, por lo que la inferencia en punto flotante de 32 bits necesita del orden de 1 GB solo para los pesos, más memoria para el entorno y los búferes de inferencia.
- GPU consumidoras: no disponible. No se confirma que quepa en tarjetas RTX de consumo.
- Despliegue: la única vía documentada es la del fork `rerun-io/lerobot` en el commit `4e3c0ef1b32a2a2c177f30255eb0cf2c1d6bf9f4`, con Python 3.10 y las versiones de `env/requirements.lock.txt` del repositorio de la lección. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y no son aplicables a una política de difusión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Pasos de entrenamiento | Parámetros | Éxito en PushT (500 semillas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `anatolicvs/diffusion-pusht-rerun-20k` | 20.000 | 262.709.026 | 33,8 % [29,8; 38,1] | Apache 2.0 | Hugging Face (68 descargas, 0 likes) |
| `lerobot/diffusion_pusht` (commit `859723f`, rama v1.1) | 200.000 | No disponible | 62,0 % [57,7; 66,1] medido por el autor; 63,8 % [59,5; 67,9] según su `eval_info.json` | No disponible en la información proporcionada | Hugging Face (referencia de LeRobot) |

No hay más modelos comparables en la información proporcionada. La diferencia principal es la cantidad de pasos de entrenamiento: con un décimo de los pasos, esta política obtiene aproximadamente la mitad de la tasa de éxito de la referencia, con una diferencia estadísticamente significativa (p = 6,6e-20).

## Limitaciones y advertencias
- Ámbito muy restringido: solo está entrenado para PushT en `gym-pusht`; no es transferible directamente a otras tareas ni entornos.
- Rendimiento inferior a la referencia: 33,8 % de éxito frente al 62,0 % de `lerobot/diffusion_pusht`, por lo que no es adecuado como política de producción en esta tarea.
- Dependencias frágiles: necesita el código de LeRobot de mediados de 2024 (commit `4e3c0ef1b32a2a2c177f30255eb0cf2c1d6bf9f4`), Python 3.10 y las versiones exactas de `env/requirements.lock.txt`; la compatibilidad con versiones actuales de LeRobot no está garantizada.
- Requiere ambas configuraciones: el cargador del fork necesita `config.json` y `config.yaml`; sin `config.yaml` la carga falla.
- Requiere GPU: la model card indica que la ejecución necesita una GPU.
- Sesgos y alucinación: no disponibles como tales; en su lugar, el riesgo propio de una política de difusión es generar trayectorias de acción no válidas o subóptimas, reflejado en la tasa de éxito del 33,8 %.
- Licencia: Apache 2.0, permisiva para uso comercial, pero el código de entrenamiento y el modelo dependen de LeRobot y de `diffusers`, con sus propias licencias y condiciones.
- Resultados no verificados: las métricas del model-index figuran como `verified: false`; proceden del autor.
- Bajo interés de la comunidad: 0 likes y 68 descargas en el momento de la consulta.
- Documentación interna incompleta: no se detalla la arquitectura de la red neuronal ni la composición exacta del dataset más allá del número de episodios y frames.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/anatolicvs/diffusion-pusht-rerun-20k
- Dataset: https://huggingface.co/datasets/lerobot/pusht (commit `c1df3abeac5765aa90727551dc559f91bb6df247`, rama v1.5)
- Política de referencia: https://huggingface.co/lerobot/diffusion_pusht (commit `859723f`, rama v1.1)
- Lección y código de la evaluación: https://github.com/anatolicvs/intelligentmachinevision/tree/main/imitation_learning/diffusion_pusht_rerun
- Código de entrenamiento (fork de Rerun de LeRobot, commit `4e3c0ef1b32a2a2c177f30255eb0cf2c1d6bf9f4`): https://github.com/rerun-io/lerobot/archive/4e3c0ef1b32a2a2c177f30255eb0cf2c1d6bf9f4.tar.gz
- Proyecto LeRobot: https://github.com/huggingface/lerobot
- Rerun: https://rerun.io
