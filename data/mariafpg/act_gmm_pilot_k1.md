# MariaFPG/act_gmm_pilot_k1

## Resumen

MariaFPG/act_gmm_pilot_k1 es un checkpoint experimental de política robótica basado en ACT (Action Chunking with Transformers) con un decodificador de acciones de mezcla gaussiana (GMM), desarrollado por MariaFPG y publicado en Hugging Face bajo la librería LeRobot. El modelo está entrenado para una tarea concreta de manipulación bimanual sobre el robot Trossen AI Stationary: colocar cubos en cajones, a partir del dataset MariaFPG/place_the_cubes_in_the_drawers_v5c.

El checkpoint se entrenó durante 2000 pasos con un chunk size de 100, una sola componente gaussiana y sin VAE. El autor lo publica explícitamente como material de investigación para transparencia, sin evaluación reportada y sin garantía de funcionamiento sobre el robot real. El repositorio ocupa 0,3 GB e incluye los pesos en safetensors, configuraciones, pre/post-procesadores y el log de entrenamiento, pero no el estado del optimizador.

Su relevancia es acotada: no es un modelo de propósito general, sino una pieza exploratoria de una línea de investigación sobre decodificadores de acción multimodales en robótica. Resulta útil para quien quiera reproducir o comparar variantes de ACT con decodificadores GMM en entornos LeRobot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) con decodificador de acciones GMM |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (chunk size de acciones: 100) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo robótico, no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ACT, un transformer de imitación que predice secuencias de acciones (chunks) a partir de observaciones. En esta variante, el decodificador de acciones es una mezcla gaussiana con una única componente (`policy.type = act_gmm`), sin VAE, y con un chunk size de 100 pasos de acción. El entrenamiento se realizó durante 2000 pasos sobre el dataset MariaFPG/place_the_cubes_in_the_drawers_v5c, grabado en un robot bimanual Trossen AI Stationary a 30 fps.

No se dispone de información sobre el número de tokens de entrenamiento (no aplica en el sentido lingüístico), la composición detallada del dataset ni si se emplearon técnicas de RLHF o DPO, que no son habituales en este tipo de políticas de imitación. La innovación técnica destacable es precisamente el decodificador GMM como alternativa al decodificador determinista o al VAE estándar de ACT, orientado a modelar multimodalidad en la distribución de acciones.

## Capacidades

- Generación de trayectorias de acción robótica en forma de chunks de 100 pasos.
- Control bimanual para el robot Trossen AI Stationary.
- Ejecución de la tarea específica de colocar cubos en cajones, aprendida por imitación.
- Decodificación de acciones mediante mezcla gaussiana (GMM) con una componente.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de los LLM.
- No tiene capacidades multilingües ni de visión general; las observaciones son las del entorno robótico del dataset.
- No dispone de modo de razonamiento (thinking) ni de capacidades de audio.

## Casos de uso

- Investigación en decodificadores de acción: el checkpoint sirve como punto de partida para comparar decodificadores GMM frente a VAE o deterministas en ACT, gracias a que incluye configuración y log de entrenamiento.
- Reproducción de experimentos LeRobot: permite reproducir el entrenamiento sobre el dataset place_the_cubes_in_the_drawers_v5c y verificar el efecto del chunk size de 100 y de una componente GMM.
- Evaluación de políticas bimanuales en simulación o banco de pruebas: puede cargarse en un entorno Trossen AI Stationary para medir tasas de éxito antes de desplegar en hardware real.
- Estudio de multimodalidad en imitación: la mezcla gaussiana permite analizar cómo se distribuyen las acciones predichas en tareas con ambigüedad de trayectoria.
- Base para fine-tuning en tareas de manipulación similares: al ser Apache 2.0 y estar en safetensors, puede adaptarse a otros datasets de manipulación bimanual.
- Docencia y formación en robótica de imitación: sirve como ejemplo práctico de un pipeline LeRobot completo con política ACT y decodificador GMM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no se reporta evaluación y que no se afirma que el modelo funcione sobre el robot.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,3 GB, por lo que los pesos caben con holgura en GPUs de consumo.
- GPU recomendadas: no disponible; por el tamaño del repo, cualquier GPU con al menos unos pocos GB de VRAM debería poder cargar los pesos, aunque no se especifica.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño de 0,3 GB, aunque no hay confirmación en la documentación.
- Opciones de despliegue: LeRobot con el plugin `lerobot_policy_act_gmm` (no incluido en el repositorio); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política robótica.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (políticas ACT con decodificador GMM en LeRobot).

## Limitaciones y advertencias

- Checkpoint experimental publicado solo para transparencia; no se garantiza que funcione sobre el robot real.
- No se reporta ninguna evaluación ni métrica de éxito.
- Requiere el plugin `lerobot_policy_act_gmm`, que no forma parte del repositorio, para poder cargarse.
- El archivo `train_config.json` contiene la ruta local de la máquina de entrenamiento en `dataset.root`, que debe ignorarse.
- El estado del optimizador no está incluido, lo que limita la reanudación exacta del entrenamiento.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo.
- Entrenado para una única tarea y un único robot (Trossen AI Stationary bimanual); no es transferible sin fine-tuning.
- No hay información sobre sesgos, alucinación ni idiomas, ya que no es un modelo lingüístico.

## Enlaces

- Hugging Face: https://huggingface.co/MariaFPG/act_gmm_pilot_k1
- Dataset: https://huggingface.co/datasets/MariaFPG/place_the_cubes_in_the_drawers_v5c
- No se han encontrado otros enlaces relevantes en la búsqueda web (los resultados devueltos corresponden a Microsoft Copilot y no guardan relación con el modelo).
