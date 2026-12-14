# Hannibal52Barca/Pi_atlas_KI

## Resumen

Pi_atlas_KI es un modelo de visión-lenguaje-acción (VLA) para robótica construido sobre la base `pi05_base` de openpi (la familia pi0.5 de Physical Intelligence). Lo desarrolla el usuario Hannibal52Barca y está orientado al robot bimanual YOR, entrenado sobre el dataset Pi-Atlas-Full. A diferencia de un VLA convencional, el backbone genera en secuencia tres salidas: la subtarea en texto, un token de valor aprendido (cabeza de 201 bins) y el chunk de acciones como tokens FAST, mientras un experto de acción por flow matching produce las acciones continuas.

La contribución principal es la incorporación de una función de valor con "aislamiento de conocimiento" (knowledge insulation, KI, Driess et al. 2025): en la variante KI el experto lee el backbone a través de un stop-gradient, de modo que la pérdida de flujo no entrena el backbone. El repositorio incluye dos checkpoints (KI activado y desactivado) entrenados 10 000 pasos con batch 64, semilla 0 y 2 GPUs con FSDP, y publica resultados de la cabeza de valor sobre dos conjuntos de validación.

Es relevante ahora porque explora cómo añadir estimación de valor (útil para planificación, filtrado de acciones y detección de subtareas erróneas) a un VLA sin degradar el backbone, un problema abierto en el entrenamiento conjunto de políticas robóticas. No obstante, las acciones no se han evaluado en el robot, por lo que su utilidad práctica como política está por demostrar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VLA pi0.5 sobre backbone `pi05_base` (openpi) con experto de acción por flow matching; cabeza de valor de 201 bins y decodificación de acciones como tokens FAST |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (checkpoints en formato Orbax, sin versiones cuantizadas publicadas) |
| Idiomas soportados | no disponible (las instrucciones de tarea se expresan como prompt de texto; el modelo card no declara idiomas) |
| Licencia | gemma (Gemma Terms of Use y licencia de openpi) |
| Formato de pesos | Orbax (checkpoint openpi: `params/`, `assets/` con norm-stats y `_CHECKPOINT_METADATA`) |

## Arquitectura y entrenamiento

El modelo parte de `pi05_base` de openpi. El backbone emite, en orden, la subtarea como texto (`Subtask: <subtask>;`), un token de valor aprendido cuya cabeza de 201 bins predice un objetivo RECAP terminal por episodio de subtarea (de −(pasos al final)/longitud máxima, y −1 en caso de fallo) y el chunk de acciones como tokens FAST. Un experto de acción por flow matching atiende a las imágenes, el prompt y la subtarea para generar las acciones continuas; los tokens de acción no atienden al slot de valor. Durante el entrenamiento, el 5 % de las muestras reciben una subtarea incorrecta, lo que enmascara las pérdidas de subtarea y acción y fija el objetivo de valor a −1, presumiblemente para enseñar al modelo a detectar subtareas erróneas.

Las dos variantes solo difieren en el aislamiento de conocimiento: en `ki/` (config `pi05_atlas_KI_vla_ki`) el experto lee el backbone mediante stop-gradient, de modo que la pérdida de flujo no entrena el backbone; en `noki/` (config `pi05_atlas_KI_vla_noki`) el entrenamiento es conjunto. Ambos se entrenaron 10 000 pasos, batch 64, semilla 0, con 2 GPUs y FSDP, sobre el dataset Pi-Atlas-Full y sin guardar el estado del optimizador. No se detalla la composición del dataset ni el número de tokens de entrenamiento.

## Capacidades

- Percepción y acción robótica: genera chunks de acciones continuas para un robot bimanual (YOR) a partir de imágenes y un prompt de tarea.
- Predicción de subtarea: emite la subtarea actual como texto antes de la acción.
- Estimación de valor: cabeza de 201 bins que puntúa el progreso restante del episodio de subtarea.
- Detección de subtareas erróneas: la AUROC de subtarea incorrecta (0,914 en KI, 0,896 en noki) indica que el valor separa frames bajo la subtarea correcta frente a una incorrecta.
- Decodificación de acciones como tokens FAST en el backbone, con acciones continuas refinadas por el experto de flow matching.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (no es un modelo de lenguaje de propósito general).
- Capacidades multilingües: no disponible.
- Capacidades especiales: modo de pensamiento, visión o audio no documentadas más allá de la entrada visual propia del VLA.

## Casos de uso

- Control de robot bimanual en tareas de manipulación: el modelo recibe imágenes y una instrucción y emite chunks de acciones; encaja en el robot YOR para el que fue entrenado, aunque sus acciones no se han validado en hardware.
- Filtrado de acciones con la función de valor: usar la puntuación de valor para descartar o reordenar chunks de acción candidatos antes de ejecutarlos, aprovechando la cabeza de 201 bins.
- Detección de subtareas mal especificadas: la AUROC de subtarea incorrecta (0,914 en KI) permite usar el valor como señal para rechazar o corregir una subtarea dada antes de actuar.
- Investigación sobre aislamiento de conocimiento: comparar `ki/` y `noki/` para estudiar cómo el stop-gradient entre experto y backbone afecta a la calidad del valor y de las acciones.
- Segmentación de episodios por progreso: la predicción de valor normalizada (−(pasos al final)/longitud máxima) puede alimentar módulos de planificación o de recompensa en pipelines de aprendizaje por refuerzo.
- Prototipado en openpi: los checkpoints Orbax y las configs se cargan directamente con `openpi.training.config` y `openpi.models.model`, lo que facilita integrarlos en experimentos existentes de la librería.
- Análisis de fallos en episodios: el valor −1 en caso de fallo y el entrenamiento con subtareas corruptas permiten construir detectores de anomalías a partir de la salida de valor.

## Benchmarks y rendimiento

Resultados de la cabeza de valor publicados en la model card. "Old" son 28 episodios (10 de red chili, 18 de vueltas de eggplant) y "New" son 126 episodios de todas las tareas. La AUROC de subtarea incorrecta se mide en el holdout nuevo.

| Modelo | Old MAE | Old Pearson | Old Spearman | New MAE | New Pearson | New Spearman | Wrong-subtask AUROC |
|---|---|---|---|---|---|---|---|
| ki | 0,056 | 0,830 | 0,804 | 0,125 | 0,627 | 0,755 | 0,914 |
| noki | 0,061 | 0,789 | 0,794 | 0,154 | 0,583 | 0,735 | 0,896 |

No se han publicado resultados de benchmarks de acción ni evaluaciones en el robot en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 24,9 GB y no se publican versiones cuantizadas.
- GPU recomendadas: el entrenamiento usó 2 GPUs con FSDP; para inferencia se requiere una GPU con memoria suficiente para el checkpoint completo, sin cifra publicada.
- ¿Cabe en GPU de consumo? no disponible; sin datos de cuantización ni de tamaño de parámetros no puede confirmarse.
- Opciones de despliegue: openpi (carga vía `openpi.training.config` y `openpi.models.model.restore_params`); vLLM, llama.cpp, Ollama o TGI no están soportados para este formato Orbax.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pi_atlas_KI | VLA pi0.5 + valor | no disponible | Valor: MAE 0,125 / Pearson 0,627 (nuevo); acciones sin evaluar | gemma | Hugging Face (openpi/Orbax) |
| pi05_base (openpi) | VLA pi0.5 base | no disponible | no disponible | openpi / Gemma | Hugging Face (openpi) |
| Alternativas VLA de otros autores | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Las acciones no se han evaluado en el robot; el rendimiento como política es desconocido.
- El modelo está entrenado específicamente para el robot bimanual YOR y el dataset Pi-Atlas-Full; su generalización a otros robots o entornos no está demostrada.
- El valor se degrada en el holdout nuevo (MAE 0,125 frente a 0,056 en el antiguo), lo que sugiere menor fiabilidad fuera de las tareas de validación originales.
- Riesgo de alucinación en la subtarea textual y de predicciones de valor erróneas, especialmente con subtareas mal especificadas.
- Sesgos conocidos: no documentados en la información disponible.
- Limitaciones de contexto e idioma: no disponibles.
- Licencia Gemma: uso sujeto a los Gemma Terms of Use y a la licencia de openpi; conviene revisar las restricciones de uso comercial antes de desplegar.
- Los checkpoints no incluyen el estado del optimizador, por lo que no permiten reanudar el entrenamiento tal cual.
- Repositorio sin descargas ni likes y con un único autor; no hay evidencia de validación por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hannibal52Barca/Pi_atlas_KI
- Dataset de entrenamiento: https://huggingface.co/datasets/adityx23/Pi-Atlas-Full
- Código (fork de openpi): https://github.com/HannibalofBarca/pi_atlas_value_functions
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
