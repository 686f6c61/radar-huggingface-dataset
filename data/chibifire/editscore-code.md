# chibifire/EditScore-code

## Resumen

EditScore-code es un espejo del repositorio de código fuente de EditScore, no un modelo con pesos publicados. Contiene el paquete Python `editscore`, que carga un modelo de recompensa (reward model) de edición de imágenes y puntúa un par formado por una imagen editada y la instrucción de edición que la originó. El repositorio incluye además scripts de evaluación sobre el benchmark EditReward-Bench y ejemplos de entrenamiento de modelos de recompensa, selección best-of-N y ajuste fino por refuerzo de modelos de edición de imágenes.

El trabajo upstream lo desarrolla VectorSpaceLab y está descrito en el artículo arXiv 2509.23909. Los pesos del modelo viven en repositorios separados, dentro de la colección EditScore de Hugging Face; este repositorio concreto tiene un tamaño de 0.0 GB, lo que confirma que solo aloja código y no artefactos de modelo.

Su relevancia es práctica: proporciona la infraestructura de evaluación y entrenamiento necesaria para construir y comparar modelos de recompensa aplicados a edición de imágenes por instrucciones, un componente clave para pipelines de RLHF y selección best-of-N en generación de imágenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (repositorio de código; la arquitectura corresponde a los pesos de EditScore, alojados en repositorios separados) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (el repositorio contiene código Python; los pesos están en repositorios aparte) |

## Arquitectura y entrenamiento

Este repositorio no define una arquitectura de modelo, sino la capa de software que la rodea. El paquete `editscore` implementa la carga de un modelo de recompensa EditScore y la puntuación de una edición de imagen frente a su instrucción. Los scripts de evaluación permiten medir modelos de recompensa sobre EditReward-Bench, y el directorio `examples/` recoge guías de entrenamiento, selección best-of-N y ajuste fino por refuerzo de modelos de edición.

El entrenamiento de los modelos de recompensa se apoya en los conjuntos de datos upstream EditScore-Reward-Data y EditScore-RL-Data, según la procedencia indicada en la model card. No se detallan en la información disponible el número de tokens, la composición del dataset ni si se emplearon RLHF o DPO en el pipeline de los pesos. La instalación requiere PyTorch compilado para la versión de CUDA del entorno, y `vllm` es una dependencia opcional que acelera la inferencia.

## Capacidades

- Puntuación de ediciones de imágenes: evalúa si una imagen editada cumple la instrucción de edición recibida.
- Carga de modelos de recompensa EditScore mediante el paquete `editscore`.
- Evaluación comparativa de reward models sobre el benchmark EditReward-Bench.
- Entrenamiento de modelos de recompensa de edición, con ejemplos incluidos en `examples/`.
- Selección best-of-N: uso del modelo de recompensa para elegir la mejor edición entre varias candidatas.
- Ajuste fino por refuerzo (reinforcement fine-tuning) de modelos de edición de imágenes.
- Aceleración opcional de inferencia mediante `vllm`.
- No se documentan capacidades de generación de texto, tool calling, agentes ni multilingüismo para este repositorio.

## Casos de uso

- Evaluación de modelos de edición de imágenes: ejecutar `evaluate.sh` para puntuar modelos de recompensa sobre EditReward-Bench y comparar candidatos antes de integrarlos en un pipeline.
- Selección best-of-N en producción: generar N ediciones candidatas con un modelo de difusión y usar EditScore para puntuarlas y devolver la mejor, mejorando la fidelidad a la instrucción sin reentrenar el generador.
- Ajuste fino por refuerzo: emplear el modelo de recompensa como señal de recompensa en un bucle de RL para afinar un modelo de edición de imágenes con los ejemplos de `examples/`.
- Filtrado de datos de entrenamiento: puntuar pares instrucción-edición de un dataset propio y descartar muestras de baja calidad antes de entrenar un generador.
- Investigación en reward models: reproducir los experimentos del artículo arXiv 2509.23909 con los scripts de evaluación incluidos.
- Integración en pipelines de CI: ejecutar la evaluación automática como control de regresión al cambiar el modelo de edición o la versión del reward model.
- Desarrollo de herramientas internas: construir una API de puntuación de ediciones sobre el paquete `editscore` para revisiones asistidas de resultados de edición.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente indica que el repositorio contiene los scripts para evaluar modelos de recompensa sobre EditReward-Bench, sin incluir cifras.

## Requisitos de hardware

- VRAM estimada: no disponible. Depende de los pesos EditScore que se carguen, alojados en repositorios separados.
- GPU recomendadas: no disponible. La instalación exige PyTorch acorde a la versión de CUDA del entorno.
- Compatibilidad con GPU de consumo: no disponible.
- Despliegue: instalación local con `pip install -e .`; `vllm` es opcional y acelera la inferencia. No se documentan integraciones con llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones de pesos que permitan una comparación cuantitativa con otros modelos de recompensa para edición de imágenes.

## Limitaciones y advertencias

- No es un modelo con pesos: es un espejo del código fuente. Para inferencia hay que descargar los pesos desde la colección EditScore.
- El repositorio tiene 0 descargas y 0 likes, y un tamaño de 0.0 GB; conviene verificar la integridad del contenido antes de usarlo en producción.
- Es un espejo no oficial: la fuente de referencia es el repositorio GitHub de VectorSpaceLab/EditScore, que puede recibir actualizaciones no reflejadas aquí.
- La licencia Apache 2.0 permite uso comercial, pero debe respetarse el aviso de licencia del repositorio upstream.
- No se documentan sesgos, tasas de alucinación ni limitaciones de idioma para los pesos; estos aspectos deben evaluarse sobre el modelo concreto que se cargue.
- La calidad de las puntuaciones depende del modelo de recompensa elegido y de su dominio de entrenamiento; no se garantiza su calibración fuera de los datos de EditReward-Bench.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/chibifire/EditScore-code
- Código upstream: https://github.com/VectorSpaceLab/EditScore
- Artículo: https://arxiv.org/abs/2509.23909
- Página del proyecto: https://vectorspacelab.github.io/EditScore
- Dataset EditReward-Bench: https://huggingface.co/datasets/EditScore/EditReward-Bench
- Dataset EditScore-Reward-Data: https://huggingface.co/datasets/EditScore/EditScore-Reward-Data
- Dataset EditScore-RL-Data: https://huggingface.co/datasets/EditScore/EditScore-RL-Data
- Colección de modelos EditScore: https://huggingface.co/collections/EditScore/editscore-68d8e27ee676981221db3cfe
- Licencia upstream: https://github.com/VectorSpaceLab/EditScore/blob/main/LICENSE
