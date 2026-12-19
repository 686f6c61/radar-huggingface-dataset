# Myungkyu/pi0_5_jax_robodojo_vanilla_b64_60k

## Resumen

`pi0_5_jax_robodojo_vanilla_b64_60k` es un checkpoint de ajuste fino completo del modelo de vision-lenguaje-accion (VLA) Pi0.5 de Physical Intelligence, implementado en JAX sobre el framework openpi y publicado por el usuario Myungkyu. El modelo se entrena como baseline "vanilla" para el benchmark robótico RoboDojo en configuracion de co-entrenamiento en simulacion (35 tareas x 100 episodios, brazos duales ARX X5, exportacion oficial de LeRobot).

El modelo resuelve el problema de control robótico guiado por instrucciones en lenguaje natural: recibe imagenes de camara (cabeza y muñecas izquierda/derecha), el estado articular de 14 dimensiones y una instruccion de tarea, y predice objetivos articulares absolutos de 14 dimensiones. Es relevante como referencia reproducible y abierta para investigacion en manipulacion bimanual con VLA, y como punto de partida para comparaciones frente a otras recetas de entrenamiento sobre RoboDojo.

El checkpoint ocupa 12,4 GB en el repositorio, se distribuye en formato Orbax (params de JAX) y se inicializa desde `pi05_base` de openpi (no desde la version PyTorch de LeRobot).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pi0.5 (VLA, backbone transformer vision-lenguaje-accion) sobre openpi en JAX |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint en Orbax/JAX; no se documenta cuantizacion) |
| Idiomas soportados | no disponible (instrucciones de tarea en lenguaje natural, idioma no especificado) |
| Licencia | no disponible |
| Formato de pesos | Orbax (params de JAX), con configuracion `openpi.json` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Pi0.5 de Physical Intelligence, un VLA que combina un backbone vision-lenguaje con una cabeza de accion que genera trayectorias de control. La implementacion usa JAX a traves de openpi, con el adaptador Pi_05 de XPolicyLab que incluye el codigo de openpi vendorizado. La configuracion de openpi es `pi05jax_robodojo`.

El entrenamiento es un ajuste fino completo desde `gs://openpi-assets/checkpoints/pi05_base` siguiendo la receta oficial de RoboDojo `pi05_base_aloha_full_sim_arx-x5_seed_0`, con batch de 64 y 60.000 pasos de optimizador. Se usa chunk de 50, delta de articulaciones con pinzas absolutas y normalizacion por cuantiles con estadisticas de `assets/arx_x5_sim/norm_stats.json`. Los pesos publicados corresponden a EMA 0.99 en `params/`; el estado del optimizador no se incluye. Los datos de entrenamiento son el conjunto de simulacion RoboDojo (35 tareas x 100 episodios) sobre robots duales ARX X5.

## Capacidades

- Generacion de acciones roboticas: predice objetivos articulares absolutos de 14 dimensiones a partir de observaciones visuales, estado articular e instruccion.
- Control bimanual: entrenado para configuracion de dos brazos ARX X5 con pinzas.
- Entrada multimodal: imagenes de camara de cabeza y de muñecas izquierda y derecha, mas estado articular de 14 dimensiones.
- Seguimiento de instrucciones en lenguaje natural para seleccion de tarea.
- Planificacion de trayectorias por chunks de 50 pasos con delta de articulaciones y pinzas absolutas.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Investigacion en manipulacion bimanual simulada: el modelo sirve como baseline reproducible para comparar recetas de ajuste fino sobre RoboDojo en tareas de dos brazos ARX X5.
- Evaluacion de VLA en entornos simulados: permite medir tasas de exito en las 35 tareas del benchmark RoboDojo con la configuracion oficial de co-entrenamiento.
- Punto de partida para ajuste fino en tareas propias: al estar inicializado desde `pi05_base` y documentar la receta completa, se puede reentrenar con nuevos datasets manteniendo la misma configuracion de normalizacion y chunk.
- Reproduccion de resultados de openpi: la configuracion `pi05jax_robodojo` y los pesos EMA permiten reproducir el baseline "vanilla" del benchmark para validar pipelines de evaluacion.
- Desarrollo de adaptadores de politica: el adaptador Pi_05 de XPolicyLab sirve como base para integrar el modelo en pipelines de control robótico en JAX.
- Comparacion de estrategias de entrenamiento: permite contrastar co-entrenamiento en simulacion frente a otras variantes (por ejemplo, ajuste con datos reales o destilacion) sobre el mismo backbone.
- Transferencia sim-a-real en prototipos: como modelo entrenado en simulacion con entradas visuales y estado articular, puede servir de referencia para estudiar brechas de transferencia antes de desplegar en hardware ARX X5.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 12,4 GB en formato Orbax, lo que da una cota inferior del espacio en disco necesario para cargar los pesos.
- GPU recomendadas: no disponible. Al ser un modelo JAX/openpi, se espera compatibilidad con GPUs NVIDIA con soporte CUDA, pero no se documentan modelos concretos.
- Cabe en GPU consumer: no disponible; el tamano de 12,4 GB sugiere que podria cargar en GPUs con 16 GB o mas, pero no hay confirmacion en la documentacion.
- Opciones de despliegue: openpi en JAX con configuracion `pi05jax_robodojo`; no se documentan vLLM, llama.cpp, Ollama ni TGI (son herramientas de LLM de texto y no aplican a este checkpoint).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi0_5_jax_robodojo_vanilla_b64_60k | no disponible | no disponible | no disponible | no disponible | Hugging Face (este repo) |
| pi05_base (openpi, JAX) | no disponible | no disponible | no disponible | no disponible | gs://openpi-assets/checkpoints/pi05_base |
| lerobot/pi05_base (PyTorch) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La diferencia principal entre este checkpoint y `pi05_base` es que este ha sido ajustado con la receta RoboDojo (35 tareas x 100 episodios, batch 64, 60.000 pasos), mientras que `pi05_base` es el checkpoint base de Physical Intelligence. `lerobot/pi05_base` es la version PyTorch de LeRobot y no es el origen de la inicializacion de este modelo.

## Limitaciones y advertencias

- Licencia no disponible: no se especifica licencia en el repositorio, por lo que el uso comercial queda sin autorizacion explicita hasta que el autor la declare.
- Entrenado exclusivamente en simulacion (RoboDojo Sim): el rendimiento en robots reales no esta documentado y puede degradarse por la brecha sim-a-real.
- Especifico de hardware: el modelo esta ajustado para robots duales ARX X5 con pinzas; su uso en otras plataformas no esta validado.
- Checkpoint final sin estado del optimizador: no se puede reanudar el entrenamiento desde este punto sin reconstruir el estado.
- Dependencia de estadisticas de normalizacion: requiere `assets/arx_x5_sim/norm_stats.json`; usar otras estadisticas invalidaria las predicciones.
- Sin datos de benchmarks ni de parametros: no es posible estimar el rendimiento esperado ni los requisitos de memoria con precision.
- Repositorio sin descargas ni likes: no hay evidencia de validacion por parte de la comunidad.
- Idiomas no especificados: no se documenta que idiomas soporta para las instrucciones de tarea.

## Enlaces

- Hugging Face: https://huggingface.co/Myungkyu/pi0_5_jax_robodojo_vanilla_b64_60k
- Dataset RoboDojo: https://huggingface.co/datasets/RoboDojo-Benchmark/RoboDojo
- Modelo base en LeRobot: https://huggingface.co/lerobot/pi05_base
- Checkpoint base de openpi (JAX): gs://openpi-assets/checkpoints/pi05_base (no es un repositorio de Hugging Face)
- openpi (repositorio de Physical Intelligence): no disponible en la informacion proporcionada
- XPolicyLab (adaptador Pi_05): no disponible en la informacion proporcionada
