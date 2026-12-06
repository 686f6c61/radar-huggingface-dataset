# CypherChen/robotwin-smolvla-d2-base-r30k-l0-30k

## Resumen

SmolVLA D2_base_R30k_L0_30k es un checkpoint de un modelo de vision-lenguaje-accion (VLA) entrenado por el usuario CypherChen sobre la base de SmolVLA, un modelo compacto de la familia SmolVLM orientado a control robótico. El modelo resuelve la tarea de manipulación `PlaceObjectBasket_mix200` dentro del entorno de simulación RoboTwin 2.0, es decir, colocar objetos en una cesta a partir de instrucciones en lenguaje natural y observaciones visuales. El checkpoint corresponde al paso 30.000 de entrenamiento (`030000`) de una ejecución denominada `mix200_delta30k`.

Se trata de un artefacto de investigación con un tamaño de repositorio de 0,9 GB en formato safetensors, sin model card detallada, sin licencia declarada y sin métricas publicadas más allá de una tasa de éxito del 70% (7 de 10 episodios) sobre el conjunto de evaluación de la tarea. No hay información sobre arquitectura concreta, número de parámetros, longitud de contexto ni idiomas soportados en la documentación disponible.

Su relevancia es acotada: sirve como referencia reproducible para quienes trabajan con SmolVLA y RoboTwin 2.0 y quieren comparar el efecto del entrenamiento `delta30k` (probablemente acciones en espacio delta con 30.000 pasos) sobre una mezcla de datos de 200 episodios. No es un modelo de propósito general ni un asistente conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (se infiere VLA basado en SmolVLA/SmolVLM, sin confirmar) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura más allá de la pertenencia a la familia SmolVLA, que combina un codificador visual, un modelo de lenguaje compacto y una cabeza de acciones para generar comandos motores a partir de instrucciones y observaciones. El checkpoint se entrenó sobre el dataset `PlaceObjectBasket_mix200`, una mezcla de 200 episodios de la tarea de colocar objetos en una cesta en RoboTwin 2.0. El identificador `delta30k` sugiere representación de acciones en espacio delta y 30.000 pasos de optimización; `R30k_L0_30k` podría indicar rangos o etapas de entrenamiento, pero no se confirma en la model card.

No se especifican número de tokens, composición del dataset, uso de RLHF/DPO ni innovaciones técnicas. La model card solo aporta la ruta de origen del checkpoint (`/home/fengliuhao/yifanChen/RoboTwin2.0-vla/outputs/train/mix200_delta30k/checkpoints/030000`) y una nota del autor advirtiendo de que el mapeo `delta30k_nas10 -> D2_base_R30k_L0_30k` debe verificarse contra `train_config.json`, lo que indica cierta incertidumbre sobre la correspondencia exacta entre el nombre publicado y la configuración de entrenamiento.

## Capacidades

- Generación de acciones robóticas de manipulación condicionadas por instrucción en lenguaje natural y observación visual, limitada a la tarea `PlaceObjectBasket`.
- Control de un brazo robótico en el simulador RoboTwin 2.0 para colocar objetos en una cesta.
- Procesamiento de entrada multimodal (imagen y texto) heredado de la base SmolVLA, aunque no se documenta el esquema exacto de entradas.
- No hay evidencia de soporte de tool calling, function calling ni razonamiento multi-paso.
- No hay información sobre capacidades multilingües; se desconoce el idioma de las instrucciones de entrenamiento.
- No se documentan modos especiales (thinking, visión adicional, audio).

## Casos de uso

- Evaluación comparativa de checkpoints SmolVLA: usar este modelo como referencia del paso 30.000 con acciones delta para medir el efecto de distintas configuraciones de entrenamiento sobre la tasa de éxito en `PlaceObjectBasket`.
- Reproducción de experimentos en RoboTwin 2.0: cargar el checkpoint en el pipeline de evaluación del simulador para verificar el 70% reportado y validar el mapeo de nombres contra `train_config.json`.
- Baseline para fine-tuning en tareas de pick-and-place: partir de estos pesos y adaptarlos a variantes de la tarea (distintos objetos, posiciones de cesta) con un dataset propio.
- Estudio de representación de acciones: comparar el rendimiento del espacio delta (`delta30k`) frente a representaciones absolutas en la misma tarea.
- Docencia y divulgación en robótica con VLA: demostrar en un entorno simulado cómo un modelo compacto de visión-lenguaje-acción ejecuta instrucciones de manipulación.
- Pruebas de robustez en simulación: evaluar la sensibilidad del modelo a variaciones de iluminación, posición inicial del objeto o formulación de la instrucción dentro de RoboTwin 2.0.

## Benchmarks y rendimiento

| Benchmark | Resultado | Contexto |
|---|---|---|
| Tasa de éxito en `PlaceObjectBasket_mix200` | 70% (7/10) | Evaluación reportada por el autor, sin detalle del protocolo |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repositorio ocupa 0,9 GB en safetensors, lo que sugiere un modelo compacto que probablemente quepa en GPUs de consumo, pero no se confirma.
- GPU recomendadas: no disponible. El autor menciona un entorno `lab-5070ti`, lo que apunta a que se entrenó o evaluó en una RTX 5070 Ti.
- Compatibilidad con GPU de consumo: probable por el tamaño del checkpoint, sin confirmar.
- Opciones de despliegue: no documentadas. Al ser un checkpoint de SmolVLA, requeriría el stack de RoboTwin 2.0 o el código de SmolVLA para cargar safetensors; no se indica soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolVLA D2_base_R30k_L0_30k (este) | no disponible | no disponible | PlaceObjectBasket (RoboTwin 2.0) | no disponible | Hugging Face |
| SmolVLA base (original) | no disponible en la informacion | no disponible | Manipulación general | no disponible | Hugging Face |
| Otros checkpoints de RoboTwin 2.0 | no disponible | no disponible | Tareas de manipulación | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Model card mínima: no hay información sobre arquitectura, parámetros, datos de entrenamiento ni licencia, lo que impide evaluar su idoneidad para producción.
- Licencia no declarada: no se puede garantizar el uso comercial; hay que contactar con el autor o revisar la licencia de SmolVLA subyacente.
- Evaluación muy limitada: 10 episodios y una sola tarea; el 70% tiene un intervalo de confianza amplio y no es extrapolable a otras condiciones.
- El propio autor advierte de que el mapeo entre el nombre publicado y la configuración de entrenamiento (`delta30k_nas10 -> D2_base_R30k_L0_30k`) debe verificarse contra `train_config.json`, por lo que la procedencia exacta del checkpoint es incierta.
- Especialización extrema: solo se ha entrenado para `PlaceObjectBasket`; no es un modelo de propósito general ni un asistente.
- Riesgo de sobreajuste al simulador: el rendimiento en el mundo real no está evaluado y probablemente difiera del 70% simulado.
- Sin información sobre sesgos, alucinación o limitaciones idiomáticas; al ser un modelo de acciones, el riesgo principal es la ejecución de movimientos incorrectos, no la generación de texto.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/CypherChen/robotwin-smolvla-d2-base-r30k-l0-30k
- SmolVLA (modelo base de referencia): https://huggingface.co/lerobot/smolvla_base
- RoboTwin 2.0 (entorno de simulación): https://robotwin-platform.github.io/
- Repositorio RoboTwin: https://github.com/RoboTwin-Platform/RoboTwin
- SmolVLM (base multimodal): https://huggingface.co/HuggingFaceTB/SmolVLM-500M-Instruct
