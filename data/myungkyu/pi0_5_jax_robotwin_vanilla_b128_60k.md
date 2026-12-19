# Myungkyu/pi0_5_jax_robotwin_vanilla_b128_60k

## Resumen

`pi0_5_jax_robotwin_vanilla_b128_60k` es un checkpoint de ajuste fino completo del modelo de vision-lenguaje-accion (VLA) Pi0.5, desarrollado originalmente por Physical Intelligence y reentrenado por el usuario Myungkyu sobre el simulador RoboTwin 2.0. El modelo parte de los pesos JAX de `pi05_base` (publicados en `gs://openpi-assets/checkpoints/pi05_base`) y se entrena con el pipeline openpi en JAX, siguiendo la receta oficial `pi05_base_aloha_full_sim_arx-x5_seed_0` con lote de 128 durante 60 000 pasos.

El objetivo es proporcionar una línea base ("vanilla baseline") reproducible para el leaderboard de RoboTwin 2.0 en configuración de co-entrenamiento: 50 tareas con 50 episodios `demo_clean` cada una, sobre el robot bimanual Aloha-AgileX y con la exportación oficial de LeRobot. El modelo recibe imágenes de cabeza y de ambas muñecas, el estado articular de 14 dimensiones y la instrucción de tarea, y predice objetivos articulares absolutos de 14 dimensiones en bloques de 50 pasos.

Su relevancia radica en que sirve como referencia pública y verificable para investigaciones de manipulación robótica con VLA en simulación, además de ofrecer checkpoints intermedios (pasos 15 000, 30 000 y 45 000) que permiten analizar la evolución del entrenamiento. El repositorio ocupa 49,8 GB, no tiene descargas ni likes en el momento de la consulta y no declara licencia ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA Pi0.5 sobre openpi (JAX), fine-tune completo del backbone `pi05_base` |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en formato orbax; no se mencionan cuantizaciones) |
| Idiomas soportados | no disponible (instrucciones de tarea en texto; idioma no especificado) |
| Licencia | no disponible |
| Formato de pesos | orbax (checkpoint JAX en `params/`); repo de 49,8 GB con checkpoints intermedios y ficheros SHA256SUMS |

## Arquitectura y entrenamiento

El modelo se basa en Pi0.5, un modelo de visión-lenguaje-acción que combina un backbone preentrenado con un cabezal de acción que predice trayectorias articulares. En esta variante se emplea la implementación JAX de openpi, integrada mediante el adaptador Pi_05 de XPolicyLab. El ajuste es completo sobre los pesos de `pi05_base`, con tamaño de bloque (chunk) de 50, representación de articulaciones en modo delta para el estado y absoluto para las pinzas, y normalización por cuantiles usando las estadísticas de `assets/aloha_agilex_sim/norm_stats.json`.

El entrenamiento sigue la receta oficial `pi05_base_aloha_full_sim_arx-x5_seed_0` con lote de 128 y 60 000 pasos de optimizador. Se mantienen pesos EMA con factor 0,99 en `params/`. Las entradas son tres cámaras (cabeza y muñeca izquierda/derecha), un vector de estado articular de 14 dimensiones y la instrucción textual de la tarea; la salida son 14 objetivos articulares absolutos. El checkpoint final no incluye el estado del optimizador, pero se publican checkpoints intermedios de inferencia en los pasos 15 000, 30 000 y 45 000.

## Capacidades

- Generación de acciones articulares para manipulación robótica bimanual (Aloha-AgileX) a partir de observaciones visuales y estado articular.
- Comprensión de instrucciones de tarea en texto para condicionar la política de acción.
- Procesamiento multimodal con tres flujos de imagen (cabeza, muñeca izquierda, muñeca derecha).
- Predicción de trayectorias en bloques de 50 pasos con control de pinzas en modo absoluto.
- Ejecución en simulación RoboTwin 2.0 en configuración de co-entrenamiento (50 tareas, 50 episodios `demo_clean`).
- Soporte de inferencia con checkpoints intermedios para análisis de convergencia.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión general fuera del dominio robótico, audio ni modo "thinking".

## Casos de uso

- Línea base para el leaderboard de RoboTwin 2.0: permite comparar nuevas políticas VLA contra una referencia reproducible entrenada con la receta oficial y el mismo conjunto de datos.
- Investigación en co-entrenamiento sim-a-real: el checkpoint sirve para estudiar cómo se transfieren políticas entrenadas en simulación a configuraciones Aloha-AgileX antes de desplegar en hardware.
- Análisis de convergencia del entrenamiento: los checkpoints en los pasos 15 000, 30 000 y 45 000 permiten trazar curvas de éxito por tarea y detectar cuándo satura el ajuste.
- Desarrollo de adaptadores JAX/openpi: el repo ejemplifica la integración con XPolicyLab y la configuración `pi05jax_robotwin`, útil como plantilla para nuevos experimentos.
- Evaluación de manipulación bimanual en tareas de ensamblaje y pick-and-place: el modelo consume estado de 14 articulaciones y tres cámaras, adecuado para tareas que requieren coordinación de ambos brazos.
- Reproducción de experimentos académicos: al publicar la receta exacta (lote 128, 60 000 pasos, EMA 0,99, normalización por cuantiles), facilita replicar resultados en entornos de investigación.
- Pruebas de robustez ante instrucciones textuales: permite evaluar cómo varía el éxito al reformular la instrucción de tarea sin reentrenar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 49,8 GB, por lo que se necesita espacio en disco equivalente para descargar el checkpoint completo con checkpoints intermedios; el checkpoint final solo puede descargarse con `ignore_patterns="checkpoints/*"`.
- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del tamaño del backbone Pi0.5 y del número de cámaras procesadas.
- GPU recomendadas: no disponible; por el uso de JAX y el tamaño del checkpoint, se espera hardware de datacenter (A100/H100) para entrenamiento, pero no se confirma en la documentación.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: inferencia vía openpi en JAX (adaptador Pi_05 de XPolicyLab); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `pi0_5_jax_robotwin_vanilla_b128_60k` | no disponible | no disponible | sin benchmarks publicados | no disponible | Hugging Face (0 descargas, 0 likes) |
| `pi05_base` (openpi, JAX) | no disponible | no disponible | no disponible | no disponible | `gs://openpi-assets/checkpoints/pi05_base` (sin repo en Hub) |
| `lerobot/pi05_base` (PyTorch) | no disponible | no disponible | no disponible | no disponible | Hugging Face (release oficial de LeRobot) |

La comparación se limita a los tres checkpoints mencionados en la model card; no se dispone de datos de parámetros, contexto ni rendimiento para ninguno de ellos en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en el dominio RoboTwin 2.0 con robot Aloha-AgileX; no se documenta generalización fuera de ese simulador ni a otros robots.
- No se declara licencia, por lo que el uso comercial queda sin marco legal explícito y requiere contactar con el autor.
- No se especifican sesgos conocidos, riesgo de alucinación en instrucciones textuales ni limitaciones de idioma.
- El checkpoint final no incluye el estado del optimizador, lo que impide reanudar el entrenamiento exactamente desde el paso 60 000.
- El modelo base declarado en la model card es `pi05_base` de openpi (JAX), pero el campo `base_model` del Hub apunta a `lerobot/pi05_base` (PyTorch), que no es el origen real del checkpoint; conviene tenerlo en cuenta al reproducir.
- Los checkpoints intermedios son de inferencia, no de reanudación completa.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia comunitaria de validación ni reportes de uso en producción.
- No se documentan requisitos de hardware ni latencias, lo que dificulta planificar despliegues.

## Enlaces

- Hugging Face: https://huggingface.co/Myungkyu/pi0_5_jax_robotwin_vanilla_b128_60k
- Dataset RoboTwin 2.0: https://huggingface.co/datasets/TianxingChen/RoboTwin2.0
- Modelo base LeRobot (PyTorch): https://huggingface.co/lerobot/pi05_base
- Checkpoint base openpi (JAX): `gs://openpi-assets/checkpoints/pi05_base` (no disponible como URL HTTP en la información proporcionada)
