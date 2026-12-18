# BennyWang/cup_pyramid-e1-dp-base200v2-sequence-500k

## Resumen

`cup_pyramid-e1-dp-base200v2-sequence-500k` es una política de difusión (Diffusion Policy) entrenada para control robótico, publicada por el usuario BennyWang dentro del ecosistema LeRobot de Hugging Face. El modelo aprende una tarea concreta de manipulación denominada `cup_pyramid` a partir del dataset `LouisChang/cup_pyramid_base200_sequence` (revisión `a167b29d2b`), y se distribuye como checkpoint tras 500.000 pasos de entrenamiento (etiqueta `500k`).

No es un modelo de lenguaje: es un modelo de robótica que, a partir de observaciones (imágenes y estado del robot), genera secuencias de acciones motoras mediante difusión. Su relevancia es acotada pero útil: sirve como punto de partida reproducible para tareas de apilado de vasos, y demuestra un flujo completo de entrenamiento con LeRobot (configuración, rollout e integración con `lerobot-diffusion`).

El checkpoint pesa 266.802.120 parámetros según los metadatos del Hub y el repositorio ocupa 1,1 GB en formato `safetensors`. La licencia no está declarada, lo que limita su uso comercial sin aclaración previa del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (política de difusión para robótica, librería LeRobot) |
| Parametros totales | 266.802.120 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; política de control por pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Pipeline | robotics |
| Libreria | lerobot |
| Tarea | cup-pyramid (apilado de vasos) |
| Dataset de entrenamiento | LouisChang/cup_pyramid_base200_sequence (rev. a167b29d2b) |
| Pasos de entrenamiento | 500.000 |
| Batch size | 8 |
| Semilla | 1000 |
| Loss final de entrenamiento | 0,001 |
| Aumento de datos (imagen) | activado |
| Tamano del repositorio | 1,1 GB |
| Revision / tag | 500k |

## Arquitectura y entrenamiento

El modelo sigue el paradigma Diffusion Policy: una red neuronal que modela la distribución de acciones futuras condicionada por observaciones (imágenes de cámara y estado propioceptivo del robot) y genera trayectorias mediante un proceso de difusión denoising. La arquitectura interna concreta (backbone visual, tipo de UNet o transformer, horizonte de predicción, dimensionalidad de la acción) no está detallada en la información disponible; solo se indica que se usa el tipo de política `lerobot-diffusion` de LeRobot.

El entrenamiento se realizó sobre el dataset `LouisChang/cup_pyramid_base200_sequence` durante 500.000 pasos con batch size 8, semilla 1000 y aumento de imágenes activado. El código de entrenamiento corresponde a la rama `training`, commit `41b6ab5`, con fichero de configuración `training/runs/cup_pyramid-e1-dp-base200v2-sequence-500k.yaml` y ajustes completos en `train_config.json`. La pérdida final de entrenamiento fue de 0,001. No se documenta el número de tokens ni composición de dataset (no aplica), ni si hubo fases de RLHF/DPO (no aplica a este tipo de modelo).

## Capacidades

- Generación de trayectorias de acción para control robótico en la tarea `cup_pyramid` (apilado de vasos).
- Política condicionada por observaciones visuales y de estado, entrenada con aumento de imágenes.
- Integración nativa con LeRobot mediante `policy_type=lerobot-diffusion` y el script `scripts/rollout.py`.
- Ejecución de rollouts reproducibles a partir del checkpoint descargado con `hf download`.
- No dispone de capacidades de lenguaje, visión general, tool calling, agentes, razonamiento multi-paso ni multilingüismo; no aplica.
- No se documentan modos especiales (thinking mode, audio, etc.).

## Casos de uso

- Reproducción de experimentos de robótica: permite replicar el entrenamiento E1 con la configuración publicada (`train_config.json`, semilla 1000, batch 8) y comparar curvas de pérdida frente a otros checkpoints del mismo autor.
- Apilado de vasos en entorno controlado: el modelo ejecuta la política entrenada para la tarea `cup_pyramid` sobre el dataset `LouisChang/cup_pyramid_base200_sequence`, sirviendo como baseline en bancos de prueba de manipulación.
- Evaluación de políticas de difusión: útil como referencia para medir el efecto de pasos de entrenamiento (comparando el checkpoint `500k` con versiones anteriores o posteriores del mismo experimento).
- Integración en pipelines de LeRobot: el checkpoint se carga con `hf download` y se ejecuta con `scripts/rollout.py`, lo que facilita su inclusión en flujos de evaluación automatizados.
- Punto de partida para fine-tuning: al estar en `safetensors` y con la configuración de entrenamiento publicada, puede reutilizarse como inicialización para tareas de apilado similares.
- Docencia y demostración de Diffusion Policy: ejemplo compacto (1,1 GB, 266,8 M de parámetros) para ilustrar el ciclo completo de entrenamiento y despliegue de una política de difusión en robótica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El único dato de rendimiento reportado es la pérdida final de entrenamiento (0,001) tras 500.000 pasos. No hay tasas de éxito, métricas de evaluación en simulación o en robot real, ni comparaciones con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 266,8 M de parámetros en `safetensors` (1,1 GB de repositorio), la inferencia en precisión nativa debería requerir del orden de 1-2 GB de VRAM, pero es una estimación no confirmada por el autor.
- GPU recomendadas: no disponible. No se especifican GPU de entrenamiento ni de inferencia.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño del checkpoint, aunque no está verificado en la documentación.
- Opciones de despliegue: LeRobot (`lerobot-diffusion`) mediante `scripts/rollout.py`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia estructural, otras políticas de difusión de LeRobot comparten el mismo formato de checkpoint (`safetensors`, pipeline `robotics`), pero no se aportan datos de parámetros, contexto, rendimiento ni licencia de alternativas concretas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cup_pyramid-e1-dp-base200v2-sequence-500k | 266.802.120 | no aplica | loss 0,001 (train) | no disponible | Hugging Face (LeRobot) |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial sin consultar al autor.
- Modelo específico de una única tarea (`cup_pyramid`); no generaliza a otras tareas de manipulación sin reentrenamiento o fine-tuning.
- Sin métricas de evaluación publicadas: la pérdida de entrenamiento (0,001) no garantiza buen desempeño en robot real ni en condiciones distintas a las del dataset.
- Dependencia del dataset `LouisChang/cup_pyramid_base200_sequence` y de la revisión `a167b29d2b`; cambios en el dataset o en el entorno pueden degradar el rendimiento.
- Sesgos conocidos: no disponibles; en robótica, el sesgo proviene de la distribución del dataset de demostraciones, no documentada aquí.
- Riesgo de alucinación: no aplica en el sentido de lenguaje, pero sí existe riesgo de trayectorias inválidas fuera de la distribución de entrenamiento.
- No soporta entrada de texto, tool calling ni agentes; no es un modelo de lenguaje.
- Documentación mínima: faltan detalles de arquitectura interna, horizonte de predicción y requisitos de hardware.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BennyWang/cup_pyramid-e1-dp-base200v2-sequence-500k
- Dataset de entrenamiento: https://huggingface.co/datasets/LouisChang/cup_pyramid_base200_sequence
- LeRobot (librería): no se proporciona enlace en la información disponible
- Paper de Diffusion Policy: no se proporciona enlace en la información disponible
- Repositorio de código de entrenamiento (rama `training`, commit `41b6ab5`): no se proporciona URL en la información disponible
