# fansunqi/RL-Qwen3.5-9B-RoboTwin-joint10-step200

## Resumen

RL-Qwen3.5-9B-RoboTwin-joint10-step200 es un checkpoint de aprendizaje por refuerzo (GRPO) desarrollado por el usuario de Hugging Face `fansunqi` sobre el modelo base multimodal Qwen/Qwen3.5-9B. El modelo se ha entrenado de forma online y multi-tarea directamente sobre el checkpoint crudo de Qwen3.5-9B, sin un paso previo de ajuste supervisado (SFT) específico de robótica, lo que lo sitúa en una línea de investigación de "zero-SFT" que busca demostrar que el RL puede hacer emerger habilidades de manipulación robótica en un VLM multimodal sin necesidad de datos de demostración etiquetados.

El modelo se especializa en tareas de manipulación robótica simuladas en el entorno RoboTwin 2.0, un benchmark de brazos manipuladores con objetos y escenas aleatorizadas. El checkpoint corresponde al paso 200 de entrenamiento GRPO y es la continuación de un checkpoint anterior en el paso 100 (referencia cruzada en la model card). El modelo se distribuye en formato safetensors con 9.409.813.744 parámetros (aproximadamente 9,41 mil millones) y un tamaño de repositorio de 19,8 GB, compatible con la librería `transformers` y con el pipeline `image-text-to-text`.

Su relevancia actual radica en dos aspectos: por un lado, demuestra mejoras sustanciales en éxito de tareas robóticas (del 11,9% al 27,2% en el conjunto de las 50 tareas de RoboTwin 2.0) sin SFT de robótica; por otro, sirve como punto de partida para investigaciones sobre transferencia zero-shot y optimización con RL en dominios embebidos. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible explicitamente en la informacion; el modelo base es Qwen/Qwen3.5-9B, un VLM de la familia Qwen 3.5 (transformers, image-text-to-text) |
| Parametros totales | 9.409.813.744 (~9,41 mil millones) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; al ser safetensors, admite cuantizacion externa a FP16/BF16/INT8/INT4 mediante herramientas como llama.cpp o AutoGPTQ, pero no se documenta oficialmente |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un modelo de lenguaje multimodal con pipeline `image-text-to-text`. No se documenta en la informacion disponible la arquitectura interna detallada del backbone (número de capas, dimensiones de atención, mecanismo de atención o si emplea atención lineal), por lo que se trata de un transformer multimodal de la familia Qwen 3.5.

El entrenamiento consiste en un ajuste con GRPO (Group Relative Policy Optimization) online y multi-tarea sobre 10 tareas del entorno RoboTwin 2.0: 7 tareas de manipulación "core" (Orig-7: `place_a2b_left`, `place_container_plate`, `beat_block_hammer`, `turn_switch`, `place_mouse_pad`, `move_playingcard_away`, `place_phone_stand`) y 3 tareas "anchor" de arranque en frío (Easy-3: `press_stapler`, `click_bell`, `shake_bottle`). El entrenamiento se realiza en modo "zero-SFT", es decir, sin un ajuste supervisado previo específico de robótica: el modelo base se optimiza directamente con recompensas por éxito de tarea. El checkpoint publicado corresponde al paso 200, continuación de un checkpoint previo en el paso 100. No se especifican en la informacion disponible el número de tokens de entrenamiento, la composición detallada del dataset de RL ni si se usó RLHF/DPO adicional.

## Capacidades

- Generación de texto e interacción conversacional multimodal (image-text-to-text) heredada del modelo base Qwen3.5-9B.
- Comprensión de imágenes y observaciones visuales del entorno robótico, necesaria para la toma de decisiones en robótica manipulativa.
- Ejecución de políticas de manipulación robótica en simulación (RoboTwin 2.0) para las 10 tareas entrenadas y transferencia zero-shot a 40 tareas no vistas.
- Razonamiento multi-paso orientado a agentes ("robot-use-agent" según los tags del autor), con planificación de acciones a partir de la observación.
- Aprendizaje por refuerzo con GRPO y capacidad de mejorar iterativamente a partir de recompensas de éxito.
- Comportamiento multi-tarea: el mismo modelo atiende 10 tareas de manipulación sin cabezas específicas por tarea.
- Modo "non-thinking" configurable (`enable_thinking=false`), según la evaluación del autor.
- Capacidades multilingües: no disponibles (idiomas no especificados).
- Tool calling / function calling: no disponible en la model card.
- Capacidades de audio o visión extendida más allá de la modalidad imagen-texto: no disponibles.

## Casos de uso

- Investigación en aprendizaje por refuerzo para robótica: el checkpoint sirve como referencia reproducible de un pipeline GRPO zero-SFT sobre un VLM de 9B, permitiendo estudiar la emergencia de habilidades manipulativas sin datos SFT.
- Simulación de manipulación robótica en RoboTwin 2.0: ejecutar políticas de manipulación para las 10 tareas entrenadas (place_a2b_left, click_bell, etc.) y medir tasas de éxito en el protocolo oficial de 100 semillas.
- Evaluación de transferencia zero-shot: usar el modelo como baseline para medir la generalización a las 40 tareas OOD de RoboTwin 2.0, donde el autor reporta una mejora del 8,7% al 19,5% respecto al base.
- Desarrollo de agentes robóticos con razonamiento visual: el modelo puede integrarse en bucles de agente donde la política recibe observaciones de imagen y texto y emite acciones de manipulación.
- Comparación de estrategias de entrenamiento en robótica: usar este checkpoint (paso 200) frente al paso 100 y frente al base Qwen3.5-9B para analizar la curva de aprendizaje en tareas de manipulación.
- Punto de partida para fine-tuning posterior: al estar bajo Apache 2.0 y en safetensors, investigadores pueden continuar el entrenamiento GRPO o aplicar SFT sobre este checkpoint para nuevas tareas.
- Estudio de compromisos entre rendimiento in-distribution y transferencia OOD: el checkpoint permite analizar por qué algunas tareas OOD mejoran (move_stapler_pad: 5% a 55%) y otras empeoran ligeramente respecto al paso 100 (turn_switch: 41% a 27% en tareas entrenadas).

## Benchmarks y rendimiento

Los resultados siguientes proceden de la model card del autor, evaluados en el protocolo oficial RoboTwin 2.0 `demo_randomized` de 100 semillas, con cuRobo y sin solapamiento con los seeds de entrenamiento/validación, en modo `enable_thinking=false`, 5.000 episodios por modelo.

### Resumen global (50 tareas RoboTwin 2.0)

| Split | Tareas | Base (Qwen3.5-9B) | joint10-step100 | joint10-step200 | Ganancia vs Base |
| --- | ---: | ---: | ---: | ---: | ---: |
| Orig-7 (core entrenadas) | 7 | 9,3% | 38,3% | 43,6% | +34,3% |
| Easy-3 (anchor entrenadas) | 3 | 61,3% | 79,3% | 91,7% | +30,3% |
| Entrenadas (10 in-distribution) | 10 | 24,9% | 50,6% | 58,0% | +33,1% |
| OOD no vistas (zero-shot) | 40 | 8,7% | 15,7% | 19,5% | +10,8% |
| Todas las tareas | 50 | 11,9% | 22,7% | 27,2% | +15,3% |

### Resultados por tarea (10 tareas entrenadas, 100 semillas cada una)

| Tarea | Grupo | Base | joint10-step100 | joint10-step200 | Ganancia vs Base |
| --- | --- | ---: | ---: | ---: | ---: |
| place_a2b_left | Orig-7 | 24% | 68% | 74% | +50% |
| place_container_plate | Orig-7 | 9% | 24% | 36% | +27% |
| beat_block_hammer | Orig-7 | 1% | 11% | 12% | +11% |
| turn_switch | Orig-7 | 12% | 41% | 27% | +15% |
| place_mouse_pad | Orig-7 | 9% | 39% | 36% | +27% |
| move_playingcard_away | Orig-7 | 9% | 51% | 67% | +58% |
| place_phone_stand | Orig-7 | 1% | 34% | 53% | +52% |
| press_stapler | Easy-3 | 84% | 89% | 92% | +8% |
| click_bell | Easy-3 | 60% | 69% | 95% | +35% |
| shake_bottle | Easy-3 | 40% | 80% | 88% | +48% |

### Destacados en tareas OOD no vistas (40 tareas, 100 semillas)

El modelo gana en 24 tareas OOD, empata en 13 y queda por detrás del base en solo 3. Ejemplos de transferencia positiva:

| Tarea OOD | Base | joint10-step100 | joint10-step200 | Δ vs Base |
| --- | ---: | ---: | ---: | ---: |
| move_stapler_pad | 5% | 27% | 55% | +50% |
| place_a2b_right | 21% | 64% | 69% | +48% |
| shake_bottle_horizontally | 46% | 77% | 90% | +44% |
| place_empty_cup | 26% | 56% | 66% | +40% |
| place_object_scale | 26% | 48% | 53% | +27% |
| place_object_stand | 28% | 49% | 52% | +24% |

Además, el autor reporta que el modelo supera el checkpoint SFT `Fast-RUA-9B-SFT` (25,8%) en el conjunto de las 50 tareas (27,2%).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; con 9,41 mil millones de parámetros, en BF16/FP16 requiere del orden de 18-20 GB de VRAM para los pesos, más memoria para el contexto, imágenes y KV cache. En cuantización a 8 bits o 4 bits podría reducirse a aproximadamente 10-12 GB y 6-7 GB respectivamente, pero la model card no documenta una cuantización oficial.
- GPU recomendadas: no disponibles en la model card. Por tamaño de modelo, sería razonable usar GPUs con 24 GB o más (RTX 3090/4090, A5000, L40) para BF16; A100/H100 para despliegue a gran escala o entrenamiento.
- Cabe en consumer GPU: sí, con cuantización (por ejemplo 4 bits en RTX 3090/4090 de 24 GB), aunque no hay datos oficiales de cuantización publicados por el autor.
- Opciones de despliegue: al ser `transformers` + safetensors, puede desplegarse con vLLM, TGI, llama.cpp (si se convierte a GGUF) o Ollama. No se documentan recetas oficiales en la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento RoboTwin 2.0 (50 tareas) | Licencia | Disponibilidad |
| --- | ---: | ---: | ---: | --- | --- |
| fansunqi/RL-Qwen3.5-9B-RoboTwin-joint10-step200 | 9,41B | no disponible | 27,2% | Apache 2.0 | Hugging Face (0 descargas) |
| fansunqi/RL-Qwen3.5-9B-RoboTwin-joint10-step100 | 9,41B | no disponible | 22,7% | Apache 2.0 | Hugging Face |
| Fast-RUA-9B-SFT | 9B | no disponible | 25,8% | no disponible | no disponible |
| Base Qwen/Qwen3.5-9B | 9B | no disponible | 11,9% | Apache 2.0 | Hugging Face |

El modelo evaluado supera al SFT Fast-RUA-9B-SFT en 1,4 puntos porcentuales en el conjunto global y al base Qwen3.5-9B en 15,3 puntos porcentuales, además de continuar la mejora frente al paso 100 (+4,5 puntos).

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos específicos; el modelo hereda los sesgos del VLM base Qwen3.5-9B.
- Riesgo de alucinación: no se reporta explícitamente, pero es un modelo de lenguaje multimodal; en tareas robóticas los fallos de política se manifiestan como fracasos de tarea (tasas de éxito del 27,2% global, muy lejos de un sistema de producción).
- Limitaciones de contexto e idioma: no se especifican ni el contexto máximo ni los idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-9B debe verificar su propia licencia (no confirmada en los datos proporcionados).
- Caveat importante para producción: el modelo está evaluado únicamente en simulación RoboTwin 2.0 y con 10 tareas entrenadas; el rendimiento en mundos reales y en tareas fuera de esas 10 es bajo (19,5% OOD). No se recomienda su uso en robots reales sin una validación exhaustiva.
- El checkpoint `joint10-step200` empeora respecto al paso 100 en algunas tareas entrenadas (turn_switch: 41% a 27%; place_mouse_pad: 39% a 36%) y en varias OOD (grab_roller: 30% a 17%; adjust_bottle: 27% a 19%), lo que indica inestabilidad del entrenamiento GRPO.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación independiente por la comunidad.
- La información de la model card es del propio autor; no hay publicaciones revisadas por pares más allá de la referencia arXiv 2612.06021 citada en los tags.

## Enlaces

- Hugging Face: https://huggingface.co/fansunqi/RL-Qwen3.5-9B-RoboTwin-joint10-step200
- Checkpoint anterior: https://huggingface.co/fansunqi/RL-Qwen3.5-9B-RoboTwin-joint10-step100
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Paper referenciado en tags: arXiv:2612.06021 (el enlace completo no está disponible en la información proporcionada)
