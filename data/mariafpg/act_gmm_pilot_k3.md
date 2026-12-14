# MariaFPG/act_gmm_pilot_k3

## Resumen

MariaFPG/act_gmm_pilot_k3 es un checkpoint experimental de política robótica basada en ACT (Action Chunking Transformer) con un decodificador de acciones de mezcla gaussiana (GMM) de 3 componentes, entrenado con la librería LeRobot sobre el dataset bimanual `MariaFPG/place_the_cubes_in_the_drawers_v5c` para el robot Trossen AI Stationary a 30 fps. No es un modelo de lenguaje: es un modelo de visión-a-acción para control robótico, con chunk size de 100 pasos y sin VAE.

El autor lo publica explícitamente como checkpoint de investigación para transparencia, sin evaluación reportada y sin afirmar que funcione sobre el robot real. El entrenamiento se limitó a 2000 pasos, lo que refuerza su carácter de exploración preliminar más que de artefacto listo para producción.

Su relevancia es acotada: sirve como referencia reproducible de una variante de ACT con decodificador GMM, y como ejemplo de integración con el ecosistema LeRobot. Requiere un plugin externo (`lerobot_policy_act_gmm`) que no está incluido en el repositorio para poder cargarse.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer) con decodificador de acciones GMM de 3 componentes, sin VAE |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política robótica; chunk size de 100 pasos de acción) |
| Tipos de cuantización | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors` dentro de `checkpoints/<step>/pretrained_model`) |

## Arquitectura y entrenamiento

ACT es una arquitectura de imitación para robótica que combina un backbone de visión (codificador de imágenes) con un transformer que predice secuencias de acciones (*action chunks*) en lugar de acciones individuales, lo que reduce el error de acumulación en tareas de manipulación. En esta variante, el decodificador de acciones no es determinista ni L1/L2, sino una mezcla gaussiana de 3 componentes (`policy.type = act_gmm`), lo que permite modelar multimodalidad en las trayectorias de demostración. El chunk size es de 100 pasos y se entrenó sin VAE.

El entrenamiento se realizó durante 2000 pasos sobre el dataset `MariaFPG/place_the_cubes_in_the_drawers_v5c`, correspondiente a un robot bimanual Trossen AI Stationary a 30 fps. No se documentan el número de tokens ni la composición detallada del dataset, ni si hubo fases de RL o DPO (no aplica en este paradigma de imitación supervisada). El repositorio incluye `train.log` con el registro de entrenamiento, pero el estado del optimizador no se conserva. No se reporta ninguna innovación técnica adicional más allá del propio decodificador GMM.

## Capacidades

- Generación de secuencias de acciones robóticas (action chunks de 100 pasos) a partir de observaciones visuales y de estado del robot.
- Control bimanual para el robot Trossen AI Stationary.
- Modelado multimodal de trayectorias mediante el decodificador GMM de 3 componentes.
- Inferencia a 30 fps según la configuración del dataset de entrenamiento.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de un LLM.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo de razonamiento explícito ni de visión generalista más allá del codificador de imágenes propio de ACT.

## Casos de uso

- Investigación en imitación robótica: sirve como checkpoint de referencia para comparar decodificadores GMM frente a decodificadores deterministas en ACT, cargándolo con el plugin `lerobot_policy_act_gmm` y evaluando la distribución de acciones predicha.
- Reproducción de experimentos con LeRobot: el repositorio incluye configuraciones, pre/post-procesadores y `train.log`, lo que permite reproducir el pipeline de entrenamiento sobre el dataset `place_the_cubes_in_the_drawers_v5c`.
- Estudio de multimodalidad en trayectorias: el GMM de 3 componentes permite analizar si el modelo captura modos alternativos de agarre o colocación de cubos en el entorno bimanual.
- Punto de partida para fine-tuning: al ser un checkpoint intermedio de 2000 pasos, puede usarse como inicialización para entrenamientos más largos sobre el mismo dataset o sobre variantes del entorno.
- Validación de integración de plugins en LeRobot: útil para probar el mecanismo de carga de políticas externas (`lerobot_policy_act_gmm`) en un pipeline de inferencia.
- Benchmark interno de infraestructura: con 0.3 GB de repo y pesos en safetensors, sirve para medir latencia de carga y throughput de inferencia de políticas ACT en el hardware disponible, aunque no haya métricas publicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se reporta evaluación y que no se afirma que el checkpoint funcione sobre el robot.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el tamaño del repositorio es de 0.3 GB, lo que sugiere que los pesos caben holgadamente en GPUs de consumo, pero no se documenta el pico de memoria en ejecución.
- GPU recomendadas: no disponible. Al tratarse de una política ACT con backbone de visión, es habitual ejecutarla en GPUs de gama media (RTX 3060/4070 o superiores) o incluso en CPU para inferencia de baja frecuencia, pero no hay datos confirmados.
- Cabe en consumer GPU: previsiblemente sí por tamaño de pesos (0.3 GB), aunque no está verificado en la documentación.
- Opciones de despliegue: carga mediante la librería LeRobot con el plugin `lerobot_policy_act_gmm` (no incluido en el repositorio). No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible. El dataset se grabó a 30 fps, pero no se reporta la frecuencia de inferencia alcanzada.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / chunk | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MariaFPG/act_gmm_pilot_k3 | ACT + GMM (3 componentes), sin VAE | no disponible | chunk 100 pasos | Apache 2.0 | Hugging Face (repo 0.3 GB) |
| ACT estándar (LeRobot) | ACT con decodificador determinista | no disponible | configurable | Apache 2.0 | Librería LeRobot |
| Políticas de imitación tipo Diffusion Policy | Difusión sobre acciones | no disponible | configurable | según implementación | Repositorios de investigación |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada. La diferencia principal documentada es el decodificador GMM de 3 componentes frente a decodificadores deterministas o de difusión, y la ausencia de VAE en este checkpoint.

## Limitaciones y advertencias

- Checkpoint experimental de solo 2000 pasos de entrenamiento; no se ha evaluado y el autor no afirma que funcione sobre el robot real.
- Requiere el plugin externo `lerobot_policy_act_gmm` para cargarse; sin él, el modelo no es utilizable.
- El estado del optimizador no se incluye, por lo que no es posible reanudar el entrenamiento exactamente desde el checkpoint.
- `train_config.json` contiene la ruta local de la máquina de entrenamiento en `dataset.root`, que debe ignorarse.
- No hay información sobre sesgos, alucinación o comportamiento fuera de distribución; al ser una política de imitación, su generalización fuera del dataset de entrenamiento es incierta.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías, pero el propio autor desaconseja asumir funcionamiento en producción.
- No es un modelo de lenguaje: no soporta idiomas, tool calling ni razonamiento textual; cualquier uso fuera del control robótico bimanual Trossen AI Stationary no está respaldado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MariaFPG/act_gmm_pilot_k3
- Dataset de entrenamiento: https://huggingface.co/datasets/MariaFPG/place_the_cubes_in_the_drawers_v5c
- Librería LeRobot: no se proporciona enlace en la información disponible
- Plugin `lerobot_policy_act_gmm`: no se proporciona enlace en la información disponible
- Paper de ACT: no se proporciona enlace en la información disponible
