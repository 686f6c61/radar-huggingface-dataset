# MariaFPG/act_gmm_k3_100k

## Resumen

`MariaFPG/act_gmm_k3_100k` es un checkpoint de investigación de robótica publicado por MariaFPG en Hugging Face, orientado a control bimanual mediante el framework LeRobot. Se trata de una variante experimental de la política ACT (Action Chunking with Transformers) en la que el decodificador de acciones se sustituye por una mezcla de gaussianas (GMM) con 3 componentes, sin VAE, y con un horizonte de predicción (*chunk size*) de 100 pasos. El entrenamiento se realizó durante 100.000 pasos sobre el dataset `MariaFPG/place_the_cubes_in_the_drawers_v5c`, correspondiente a un robot bimanual Trossen AI Stationary a 30 fps.

El modelo no es un modelo de lenguaje ni un modelo multimodal generalista: es una política robótica que mapea observaciones (imágenes y estado del robot) a acciones motoras. Su relevancia reside en que documenta una exploración técnica concreta —sustituir la salida determinista o VAE de ACT por una GMM para modelar la multimodalidad de las acciones— y en que se publica de forma transparente como material de investigación reproducible, con log de entrenamiento y checkpoints intermedios.

El autor advierte explícitamente de que no se reportan evaluaciones y de que no se garantiza que el checkpoint funcione sobre el robot real. Está liberado bajo licencia Apache 2.0 y el repositorio ocupa 1,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) con decodificador de acciones GMM de 3 componentes, sin VAE |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (chunk size de acciones: 100 pasos) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible (política robótica, no lingüística) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors` dentro de `checkpoints/<step>/pretrained_model/`) |

## Arquitectura y entrenamiento

La política se basa en ACT, un transformer que predice *chunks* de acciones futuras a partir de observaciones visuales y propioceptivas. La innovación de esta variante es el tipo de política `act_gmm`: el decodificador modela la distribución de acciones como una mezcla de 3 gaussianas en lugar de una salida determinista o un VAE. El *chunk size* es de 100, lo que implica que cada inferencia produce una secuencia de 100 acciones que se ejecutan antes de volver a planificar.

El entrenamiento se realizó durante 100.000 pasos sobre el dataset `MariaFPG/place_the_cubes_in_the_drawers_v5c` (robot bimanual Trossen AI Stationary, 30 fps), una tarea de manipulación de cubos en cajones. No se especifica el número de tokens, la composición del dataset, ni si hubo etapas de RLHF o DPO (no aplicables en el contexto de políticas robóticas). El repositorio incluye el log de entrenamiento (`train.log`) y checkpoints por paso, pero no el estado del optimizador.

## Capacidades

- Generación de chunks de acciones de 100 pasos para control robótico continuo.
- Control bimanual sobre la plataforma Trossen AI Stationary.
- Modelado probabilístico de acciones mediante una mezcla de 3 gaussianas (GMM), lo que permite representar multimodalidad en la distribución de acciones.
- Inferencia en tiempo real a 30 fps (frecuencia del dataset de entrenamiento).
- Integración con el ecosistema LeRobot para carga, preprocesado y postprocesado de observaciones y acciones.
- No soporta tool calling, ni agentes, ni capacidades multilingües, ni visión generativa: es exclusivamente una política de control.

## Casos de uso

- Investigación en políticas robóticas multimodales: el checkpoint sirve como referencia para estudiar cómo una GMM de 3 componentes modela la ambigüedad de trayectorias en tareas de manipulación, comparándola con ACT estándar o con políticas basadas en difusión.
- Reproducción de experimentos de LeRobot: al incluir `train.log`, `train_config.json` y checkpoints por paso, permite replicar la curva de entrenamiento y analizar la convergencia de la política GMM.
- Punto de partida para fine-tuning en tareas bimanuales: puede inicializarse sobre el checkpoint y ajustarse a otros datasets de manipulación con la misma configuración de robot Trossen AI Stationary.
- Análisis de la distribución de acciones: la salida GMM permite inspeccionar medias, varianzas y pesos de las componentes para diagnosticar modos de fallo o comportamientos multimodales en la tarea de colocar cubos en cajones.
- Evaluación comparativa de decodificadores: útil como baseline experimental frente a ACT con VAE o políticas de difusión en el mismo dataset y número de pasos.
- Docencia y formación en robótica de aprendizaje: ejemplo real y reproducible de una política ACT con decodificador probabilístico, con todos los artefactos de entrenamiento disponibles.
- Integración en pipelines de simulación: los checkpoints pueden cargarse en entornos simulados compatibles con LeRobot para validar el comportamiento antes de desplegar en hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que no se reporta evaluación y que no se garantiza que el checkpoint funcione sobre el robot.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio pesa 1,5 GB, lo que sugiere que el checkpoint completo cabe en GPUs de consumo, pero no se especifica el tamaño exacto de los pesos ni el consumo en inferencia.
- GPU recomendadas: no disponible. Al ser una política ACT de tamaño moderado, es razonable esperar que funcione en GPUs de consumo (RTX 3060 o superiores), pero no hay datos confirmados.
- Cabe en consumer GPU: probablemente sí, dado el tamaño del repositorio, aunque no está confirmado.
- Opciones de despliegue: LeRobot (carga nativa con el plugin `lerobot_policy_act_gmm`), que no está incluido en el repositorio. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a políticas robóticas.
- Latencia y throughput estimados: no disponible. La frecuencia del dataset es de 30 fps, pero no se reporta latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto / chunk | Licencia | Disponibilidad |
|---|---|---|---|---|
| MariaFPG/act_gmm_k3_100k | ACT + GMM (3 componentes), sin VAE | Chunk de 100 acciones | Apache 2.0 | Hugging Face (LeRobot) |
| ACT estándar (LeRobot) | ACT con VAE | Configurable | Apache 2.0 | Hugging Face (LeRobot) |
| Políticas de difusión (Diffusion Policy) | Diffusion sobre acciones | Configurable | MIT/Apache 2.0 | Repositorios de investigación |

La comparativa se limita a familias de políticas robóticas de la misma categoría; no se dispone de datos de rendimiento para comparar numéricamente. Las políticas de difusión y ACT estándar son las alternativas naturales, pero no hay benchmarks publicados en la información disponible para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Checkpoint experimental de investigación: el autor advierte de que no se reporta evaluación y de que no se garantiza su funcionamiento sobre el robot real.
- Requiere un plugin externo (`lerobot_policy_act_gmm`) que no está incluido en el repositorio; sin él no se puede cargar la política.
- `train_config.json` contiene la ruta local de la máquina de entrenamiento en `dataset.root`, que debe ignorarse.
- No se incluye el estado del optimizador, lo que limita la reanudación exacta del entrenamiento.
- Sesgos conocidos: no disponibles (no es un modelo lingüístico; los sesgos relevantes serían los del dataset de entrenamiento, no documentados).
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero sí existe riesgo de acciones fuera de distribución si el modelo se despliega en escenarios distintos a los del dataset.
- Limitaciones de contexto o idioma: no aplica; la limitación relevante es el horizonte de predicción de 100 pasos y la dependencia de la plataforma Trossen AI Stationary.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantías de idoneidad para producción.
- Caveat importante para producción: al no haber evaluación publicada, no debe desplegarse en entornos reales sin validación previa en simulación o en hardware controlado.

## Enlaces

- Hugging Face: https://huggingface.co/MariaFPG/act_gmm_k3_100k
- Dataset de entrenamiento: https://huggingface.co/datasets/MariaFPG/place_the_cubes_in_the_drawers_v5c
- LeRobot (framework): https://github.com/huggingface/lerobot
