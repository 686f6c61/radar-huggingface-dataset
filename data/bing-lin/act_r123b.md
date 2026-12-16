# Bing-lin/act_r123b

## Resumen

`act_r123b` es un checkpoint de política robótica basado en ACT (Action Chunking with Transformers), desarrollado por el usuario Bing-lin en el contexto del proyecto de curso "Robot Learning from Evaluation Feedback" de la NYCU Physical AI course. El modelo resuelve una tarea concreta de manipulación robótica: apilar vasos (cup stacking) en un entorno simulado con Isaac Sim, a partir de demostraciones guionizadas.

Técnicamente es una política de imitación que combina un backbone visual ResNet-18 preentrenado en ImageNet con un transformer que predice "chunks" de 100 acciones, con una VAE auxiliar (kl_weight 10) para modelar la multimodalidad de las trayectorias. Se entrenó con LeRobot 0.4.4 sobre el dataset `Qian0203/cup_stacking_r123b` (538 demostraciones, 327.468 frames a 60 fps) durante 200.000 pasos, y alcanza 46/50 éxitos en evaluación con temporal ensembling.

Su relevancia es acotada: no es un modelo de lenguaje ni un modelo fundacional generalista, sino un artefacto de investigación reproducible para una tarea de robótica simulada. Resulta útil como referencia de pipeline completo (dataset, entrenamiento, evaluación) y como punto de comparación frente a Diffusion Policy sobre los mismos datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers): backbone visual ResNet-18 preentrenado en ImageNet + transformer de predicción de acciones + VAE auxiliar |
| Parametros totales | 51.673.736 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: política de imitación, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería `lerobot`) |
| Pipeline | robotics |
| Chunk size / n_action_steps | 100 / 100 en entrenamiento; 1 con temporal ensembling en evaluación |
| Tamaño del repositorio | 0,2 GB |
| Checkpoint | paso 200.000 |
| Dataset de entrenamiento | Qian0203/cup_stacking_r123b (538 demostraciones, 327.468 frames, 60 fps) |
| Entorno de simulación | Isaac Sim |

## Arquitectura y entrenamiento

ACT es una política de imitación diseñada para manipulación robótica de precisión. El modelo procesa observaciones visuales mediante un ResNet-18 preentrenado en ImageNet y predice bloques de 100 acciones consecutivas (`chunk_size=100`, `n_action_steps=100`), lo que reduce el error de acumulación típico de las políticas paso a paso. Una VAE auxiliar con `kl_weight=10` captura la variabilidad de las demostraciones humanas, permitiendo representar múltiples modos de ejecución válidos para una misma tarea.

El entrenamiento se realizó con LeRobot 0.4.4 sobre el dataset `Qian0203/cup_stacking_r123b` en el commit `8d7522b`, compuesto por 538 demostraciones guionizadas que cubren las rondas 1 y 2 más una ronda 3 que añade vasos azules en el borde lejano e iluminación cálida. Se usó una tasa de aprendizaje constante de 1e-5, batch size 8, semilla 1000 y 200.000 pasos sobre una RTX 5080 (4 h 54 min), con una pérdida final de 0,025. El run de W&B asociado es `5o2100tx`. No se empleó RLHF ni DPO: es entrenamiento supervisado puro por imitación.

## Capacidades

- Predicción de acciones robóticas en bloques de 100 pasos para la tarea de apilar vasos.
- Control de política visual a partir de observaciones de cámara en Isaac Sim.
- Manejo de variabilidad en las trayectorias mediante la VAE auxiliar.
- Generalización parcial a configuraciones nuevas: la ronda 3 introduce vasos azules e iluminación distinta respecto a las rondas 1 y 2.
- Evaluación reproducible con temporal ensembling (`temporal_ensemble_coeff=0.01`, `n_action_steps=1`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, generación de texto, código, matemáticas ni capacidades multilingües: es exclusivamente una política de control robótico.

## Casos de uso

- Evaluación comparativa de políticas de imitación: sirve como referencia ACT frente a Diffusion Policy sobre el mismo dataset (`dp_r123b` obtiene 34/50 y 38/50 en dos runs, frente a 46/50 de este checkpoint), lo que permite comparar arquitecturas en condiciones controladas.
- Reproducción de pipelines de LeRobot: el comando de entrenamiento y el de evaluación están documentados, de modo que un equipo puede replicar el flujo completo (descarga del dataset, entrenamiento con `lerobot-train`, rollout con `scripts/rollout.py`) para validar su infraestructura.
- Investigación en aprendizaje por imitación: el checkpoint a paso 100.000 (39/50) y el de paso 200.000 (46/50) permiten estudiar la curva de mejora y el efecto de la cantidad de pasos en tareas de manipulación.
- Estudio de fallos y cobertura del dataset: dos de los cuatro fallos restantes sitúan el vaso azul en x = 8,80, donde los datos de entrenamiento no tienen ningún inicio a menos de 2 cm, lo que convierte al modelo en un caso de análisis de brechas de cobertura.
- Benchmark interno de simulación con Isaac Sim: el script `eval/cup_stacking_eval.py` con `--num_envs 4` y semilla 42 proporciona un protocolo de 50 episodios con layouts idénticos entre filas, útil como test de regresión al cambiar políticas.
- Docencia y formación en robótica: al tratarse de un proyecto de curso con dataset, configuración y métricas públicas, es un ejemplo didáctico completo de entrenamiento y evaluación de una política ACT.

## Benchmarks y rendimiento

Evaluación con `eval/cup_stacking_eval.py`, semilla 42, 50 episodios, `--num_envs 4` (mismos 50 layouts para todas las filas), temporal ensembling (`temporal_ensemble_coeff=0.01`, `n_action_steps=1`):

| Política | Éxitos |
|---|---|
| act_r123b, paso 200.000 (este checkpoint) | 46/50 |
| act_r123b, paso 100.000 (mismo run) | 39/50 |
| Bing-lin/act_r12 (solo rondas 1 y 2, 100k pasos) | 29/50 |
| Diffusion Policy `dp_r123b`, mismos datos, 100k pasos (sin ensembling) | 34/50 y 38/50 (dos runs) |

Entre el paso 100.000 y el 200.000, 7 layouts pasan a ser éxitos y ninguno pasa a fallo; la mejora se concentra en layouts con el vaso azul cerca del robot. El autor advierte que repetir el mismo checkpoint y semilla puede cambiar algunos episodios, por lo que diferencias de aproximadamente 4 deben tratarse como ruido. Las semillas 43 y 44 no estaban evaluadas en el momento de publicar la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,2 GB en safetensors y el modelo tiene 51,7 M de parámetros, por lo que la inferencia cabe holgadamente en GPUs de consumo.
- GPU de entrenamiento utilizada: RTX 5080, 4 h 54 min para 200.000 pasos con batch size 8.
- GPU recomendadas: cualquier GPU CUDA con memoria suficiente para el entorno de simulación; el cuello de botella real es Isaac Sim, no el modelo.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 4090, RTX 5080 y gamas similares; no se han publicado mediciones de VRAM.
- Opciones de despliegue: LeRobot (`lerobot-act`), con rollout vía `scripts/rollout.py` sobre Isaac Sim; no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (50 episodios) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act_r123b (este) | 51,7 M | no aplica | 46/50 | no disponible | Hugging Face, repo 0,2 GB |
| act_r12 | no disponible | no aplica | 29/50 | no disponible | Hugging Face |
| dp_r123b (Diffusion Policy) | no disponible | no aplica | 34/50 y 38/50 | no disponible | no disponible en la información proporcionada |

La comparación directa es válida porque las tres políticas se evalúan sobre los mismos 50 layouts con la misma semilla. La ventaja de `act_r123b` sobre `act_r12` se explica en parte por el uso de la ronda 3 del dataset, que añade los vasos azules y la iluminación cálida; la ventaja sobre Diffusion Policy se obtiene además con temporal ensembling, que `dp_r123b` no emplea.

## Limitaciones y advertencias

- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- Modelo específico de tarea: solo apila vasos en el entorno y dataset descritos; no generaliza a otras tareas de manipulación.
- Cobertura del dataset limitada: dos de los cuatro fallos restantes corresponden a posiciones del vaso azul en x = 8,80, sin inicios de entrenamiento a menos de 2 cm.
- Ruido en la evaluación: repetir checkpoint y semilla altera algunos episodios; diferencias de unas 4 unidades deben considerarse ruido. Las semillas 43 y 44 no estaban evaluadas.
- El temporal ensembling está desactivado en el `config.json` subido; hay que copiar la carpeta y activarlo manualmente para reproducir los 46/50.
- `train_config.json` apunta a `policy.repo_id=Qian0203/act_r123b`, que no es el repositorio donde vive el checkpoint; hay que tenerlo en cuenta al cargar.
- Sesgos conocidos: no disponibles; al ser una política de imitación sobre demostraciones guionizadas, hereda las limitaciones de distribución de esos datos.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de acciones erróneas fuera de la distribución de entrenamiento.
- Solo simulación: no hay evidencia de transferencia a robot físico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bing-lin/act_r123b
- Dataset de entrenamiento: https://huggingface.co/datasets/Qian0203/cup_stacking_r123b
- Checkpoint previo comparable: https://huggingface.co/Bing-lin/act_r12
