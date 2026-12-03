# cheongbowen07/pi05-rc-stock

## Resumen

π₀.₅ (Pi05) es un modelo vision-language-action (VLA) desarrollado por Physical Intelligence y empaquetado para el ecosistema LeRobot de Hugging Face. Su propósito es la generalización en mundo abierto: ejecutar tareas de manipulación robótica de horizonte largo en entornos reales no vistos durante el entrenamiento, combinando demostraciones de robots con datos multimodales a gran escala. Este checkpoint concreto (`cheongbowen07/pi05-rc-stock`) es un fine-tune del modelo base, pensado para servir como punto de partida sobre el que ajustar políticas específicas de cada caso de uso.

El modelo se construye sobre `google/paligemma-3b-pt-224` como backbone vision-language, con 3.616.757.520 parámetros totales (aproximadamente 3,6 mil millones) y pesos en formato safetensors. La cabeza de acción utiliza flow matching para generar acciones continuas a partir de imágenes multivista, estado propioceptivo del robot y, opcionalmente, una instrucción en lenguaje natural.

Es relevante porque representa la integración de un modelo VLA de investigación puntera en un pipeline de entrenamiento e inferencia accesible (`lerobot-train`, `lerobot-record`), aunque con limitaciones importantes: solo se libera la cabeza de flow matching, no el resto de componentes del trabajo original (predicción de subtareas, tokenización de acciones o RL), y la inferencia no está habilitada en el Hub. El idioma declarado es únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) sobre backbone PaliGemma-3B con cabeza de acción por flow matching |
| Parametros totales | 3.616.757.520 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el ejemplo de entrenamiento usa bfloat16) |
| Idiomas soportados | en |
| Licencia | gemma |
| Formato de pesos | safetensors |
| Modelo base | google/paligemma-3b-pt-224 |
| Entradas | imagenes multivista, propiocepcion/estado, instruccion de lenguaje opcional |
| Salidas | acciones continuas |
| Objetivo de entrenamiento | flow matching |
| Tamano del repo | 14,5 GB |
| Libreria | lerobot |
| Pipeline | robotics |

## Arquitectura y entrenamiento

La arquitectura es un VLA que combina un backbone vision-language (PaliGemma-3B preentrenado en 224 píxeles) con una cabeza de acción entrenada mediante flow matching, que produce acciones continuas. El modelo acepta como entrada imágenes de múltiples vistas de cámara, el estado propioceptivo del robot y, opcionalmente, una instrucción en lenguaje natural; la salida es un vector de acciones continuas. Según la model card, se co-entrena con demostraciones de robot y datos multimodales a gran escala para lograr generalización en mundo abierto y ejecución de tareas de horizonte largo.

La implementación de LeRobot sigue el código de referencia original de Physical Intelligence (`openpi`) para mantener compatibilidad. Es importante señalar que esta versión solo soporta la cabeza de acción por flow matching para entrenamiento e inferencia; otros componentes del trabajo original (predicción de subtareas, tokenización de acciones, RL) no fueron liberados upstream y no están incluidos, aunque el equipo de LeRobot indica que trabaja en incorporarlos. No se dispone de datos sobre número de tokens de entrenamiento, composición exacta del dataset ni detalles de RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de acciones continuas para control robótico a partir de observaciones visuales multivista y estado propioceptivo.
- Condicionamiento por instrucción en lenguaje natural (opcional) para especificar la tarea a ejecutar.
- Generalización en mundo abierto: el modelo está diseñado para operar en entornos reales no vistos durante el entrenamiento.
- Ejecución de tareas de horizonte largo (long-horizon) según la descripción del trabajo original.
- Aprendizaje por imitación (imitation learning) como paradigma de entrenamiento y ajuste.
- Fine-tuning sobre casos de uso específicos mediante `lerobot-train`, con flags para `chunk_size`, `n_action_steps`, `max_action_tokens` y `gradient_checkpointing`.
- No se documenta soporte de tool calling, function calling, agentes multi-paso ni capacidades de audio en la información disponible.
- Capacidades multilingües: no disponibles; el modelo declara únicamente inglés.

## Casos de uso

- Manipulación robótica de precisión en laboratorio: ajustar el checkpoint sobre un dataset propio de demostraciones (por ejemplo, tareas de pick-and-place con un brazo SO-100) y desplegar la política resultante con `lerobot-record` para evaluar episodios reales.
- Investigación en generalización VLA: usar el modelo como base para estudiar transferencia a entornos no vistos, aprovechando su co-entrenamiento con datos multimodales a gran escala.
- Automatización de tareas de ensamblaje: fine-tuning con demostraciones específicas de montaje de piezas, donde la entrada multivista permite al modelo razonar sobre la geometría de la escena.
- Clasificación y manipulación de objetos en almacén: entrenar sobre grabaciones de cámaras cenital y lateral para tareas de recogida y colocación en contenedores, como el ejemplo de "introducir un ladrillo de Lego en la caja transparente" de la model card.
- Base para pipelines de investigación en imitación: servir como punto de partida reproducible para comparar variantes de flow matching frente a otras cabezas de acción dentro del ecosistema LeRobot.
- Evaluación de políticas en simulación y realidad: usar el flujo `lerobot-record` con robots SO-100 follower para medir éxito de la política antes de escalar a hardware más complejo.
- Prototipado de asistentes robóticos con instrucción en lenguaje: condicionar la política con comandos en inglés para tareas domésticas simples en entornos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 3,6 mil millones de parámetros, en bfloat16 se requieren aproximadamente 7,2 GB solo para pesos, más memoria para activaciones y buffers de imagen multivista; en la práctica, se recomienda al menos 16 GB de VRAM para inferencia cómoda.
- GPU recomendadas: A100, H100 o L40S para entrenamiento y fine-tuning con batch razonable; RTX 4090 (24 GB) viable para fine-tuning con `gradient_checkpointing=true` y batch pequeño (el ejemplo oficial usa `batch_size=4`).
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 (24 GB) y potencialmente en GPUs de 16 GB para inferencia; para entrenamiento se recomienda 24 GB o más.
- Opciones de despliegue: LeRobot (`PI05Policy`, `lerobot-train`, `lerobot-record`) y la implementación de referencia `openpi` de Physical Intelligence. No se documenta soporte de vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| π₀.₅ (este checkpoint) | 3,6 B | no disponible | VLA robótica | gemma | Hugging Face (LeRobot) |
| π₀ (Physical Intelligence) | no disponible | no disponible | VLA robótica | no disponible | Referencia en `openpi` |
| OpenVLA | no disponible | no disponible | VLA robótica | no disponible | Hugging Face |
| RT-2 (Google DeepMind) | no disponible | no disponible | VLA robótica | no disponible | No público |

No se dispone de datos suficientes en la información proporcionada para una comparación cuantitativa de rendimiento entre estos modelos.

## Limitaciones y advertencias

- Solo se libera la cabeza de acción por flow matching; no están incluidos la predicción de subtareas, la tokenización de acciones ni el RL del trabajo original, lo que limita la reproducibilidad completa.
- El modelo declara únicamente inglés; las instrucciones en otros idiomas pueden degradar el comportamiento.
- La inferencia está marcada como `inference: false` en el Hub, por lo que no se puede usar directamente a través de la API de Hugging Face.
- Riesgo de alucinación y de acciones incorrectas en entornos no representados en los datos de entrenamiento; la generalización en mundo abierto no garantiza robustez en dominios muy distintos.
- Licencia Gemma: existen restricciones de uso comercial y obligaciones de atribución; es necesario revisar los términos de la licencia Gemma antes de un despliegue en producción.
- El checkpoint es un fine-tune de un tercero (`cheongbowen07`), no el modelo oficial de Physical Intelligence; su calidad y sesgos dependen del dataset de ajuste, que no se documenta.
- No hay información sobre sesgos demográficos, geográficos o de otro tipo en la model card.
- El tamaño del repo (14,5 GB) y la dependencia de `lerobot[pi]` desde Git implican un coste de instalación y mantenimiento no trivial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cheongbowen07/pi05-rc-stock
- Paper original (π₀.₅): https://huggingface.co/papers/2504.16054
- Implementación de referencia (openpi): https://github.com/Physical-Intelligence/openpi
- LeRobot (Hugging Face): https://github.com/huggingface/lerobot
- Documentación de instalación de LeRobot: https://huggingface.co/docs/lerobot/installation
- Script de evaluación `lerobot-record`: https://github.com/huggingface/lerobot/blob/main/src/lerobot/scripts/lerobot_record.py
- Modelo base: https://huggingface.co/google/paligemma-3b-pt-224
