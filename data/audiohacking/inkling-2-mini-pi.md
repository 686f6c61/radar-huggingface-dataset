# audiohacking/Inkling-2-Mini-pi

## Resumen

Inkling-2-Mini-pi es un checkpoint derivado de thinkingmachines/Inkling-2-Mini, un modelo de arquitectura Mixture-of-Experts (MoE) multimodal con pipeline image-text-to-text. En concreto, se trata de un merge que integra el adaptador LoRA de harness-hub/Inkling-2-Mini-pi-adapted directamente en los pesos del modelo base, generando un checkpoint autónomo que cualquier motor de inferencia puede servir sin necesidad de soporte para LoRA en tiempo de ejecución.

El adaptador fue entrenado con aprendizaje por refuerzo para mejorar el comportamiento del modelo como motor detrás del agente de programación pi, en el nivel de esfuerzo de razonamiento `high`. Según la model card, el adaptador mantiene la misma precisión que el modelo base con un presupuesto de tiempo holgado, pero reduce entre un 22% y un 33% las llamadas a herramientas y alrededor de un 40% los tokens de salida por tarea resuelta, además de sumar 13 puntos en Terminal-Bench 2.1 con un límite de una hora por tarea.

El resultado es un modelo de 26.388.646.440 parámetros totales (formato safetensors) orientado a agentes de código, con licencia Apache-2.0 y un tamaño de repositorio de 20,2 GB. Es relevante para equipos que despliegan agentes de programación y quieren un checkpoint listo para servir en motores estándar, sin la complejidad operativa de gestionar adaptadores LoRA por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal, transformer con vision encoder; etiqueta `inkling2_loop` |
| Parametros totales | 26.388.646.440 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pesos de expertos enrutados en NVFP4 y MXFP8 (formato del modelo base); build MLX oQ4e disponible por separado; tag `8-bit` y `modelopt` |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16 tras el merge, con expertos en NVFP4/MXFP8); build MLX aparte |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un transformer MoE multimodal con 24 capas y un vision encoder, según se deduce de la descripción del merge (el adaptador se aplica sobre las proyecciones de atención de las 24 capas). Los expertos enrutados conservan sus formatos cuantizados NVFP4 y MXFP8 del release original, mientras que el tokenizer, la plantilla de chat y el draft DSpark (`mtp.safetensors`, usado para decodificación especulativa) son los del modelo base.

El adaptador LoRA tiene rango 32 y alpha 64, y se aplicó sobre las proyecciones de atención de todas las capas. El merge se realizó como `W += (alpha / r) * B @ A` con escala 2.0 en float32 y redondeo posterior a BF16, escribiendo el resultado en los cuatro tensores correspondientes de cada capa: `wq_du`, `wk_dv`, `wv_dv` y `wo_ud`. El adaptador se entrenó con aprendizaje por refuerzo para mejorar el rendimiento del modelo como motor del agente pi en esfuerzo de razonamiento `high`. No se dispone de información sobre el número de tokens de entrenamiento ni la composición del dataset del modelo base.

## Capacidades

- Generación de texto y razonamiento multimodal (entrada de imagen y texto), dado el pipeline image-text-to-text.
- Comportamiento como agente de programación detrás de pi, con esfuerzo de razonamiento `high`.
- Uso eficiente de herramientas: según la model card, entre un 22% y un 33% menos llamadas a herramientas y alrededor de un 40% menos tokens de salida por tarea resuelta.
- Razonamiento multi-paso y resolución de tareas de terminal (mejora de +13 puntos en Terminal-Bench 2.1 con límite de una hora).
- Decodificación especulativa mediante el draft DSpark incluido en `mtp.safetensors`.
- Compatibilidad con endpoints (`endpoints_compatible`).
- Capacidades multilingües: no disponible.

## Casos de uso

- Agente de programación autónomo: servir el modelo detrás del agente pi para tareas de edición de código y ejecución de comandos, aprovechando la reducción de llamadas a herramientas y tokens de salida que reporta el adaptador.
- Automatización de tareas en terminal: usar el modelo para resolver tareas de línea de comandos de hasta una hora, escenario en el que el adaptador mejora 13 puntos en Terminal-Bench 2.1.
- Despliegue en motores sin soporte LoRA: al ser un checkpoint con el adaptador ya fusionado, puede servirse en cualquier motor estándar de transformers sin gestión de adaptadores.
- Pipelines de CI/CD con agentes: integrar el modelo como paso de resolución automática de fallos o parches, beneficiándose del menor consumo de tokens por tarea.
- Asistentes con entrada de imágenes: al ser image-text-to-text, puede procesar capturas de pantalla o diagramas junto con texto en flujos de soporte técnico.
- Inferencia en Apple silicon: usar la build MLX oQ4e-mtp para ejecutar el modelo cuantizado en equipos Mac.
- Evaluación comparativa de agentes: emplear el checkpoint como referencia reproducible del efecto del RL sobre el comportamiento agéntico frente al modelo base.

## Benchmarks y rendimiento

La model card reporta los siguientes datos del adaptador (no del checkpoint fusionado de forma independiente):

| Benchmark | Resultado reportado |
|---|---|
| Terminal-Bench 2.1 (límite 1 hora/tarea) | +13 puntos frente al modelo base |
| Precisión general | misma que el modelo base con presupuesto de tiempo holgado |
| Llamadas a herramientas por tarea resuelta | 22-33% menos |
| Tokens de salida por tarea resuelta | ~40% menos |

No se han publicado resultados absolutos de benchmarks (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; con 26.388.646.440 parámetros, en BF16 serían necesarios del orden de 52 GB solo para pesos, aunque los expertos en NVFP4/MXFP8 reducen el peso real del repositorio a 20,2 GB.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: no confirmado; la build MLX oQ4e-mtp está pensada para Apple silicon.
- Opciones de despliegue: transformers (librería declarada), motores compatibles con endpoints; MLX para Apple silicon.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Inkling-2-Mini-pi | 26.388.646.440 | no disponible | Apache-2.0 | Adaptador RL fusionado para el agente pi |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | no disponible | Modelo base sin adaptador |
| harness-hub/Inkling-2-Mini-pi-adapted | no disponible | no disponible | no disponible | Adaptador LoRA original, requiere soporte LoRA |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- No hay datos publicados sobre sesgos del modelo ni sobre su comportamiento en dominios sensibles.
- Riesgo de alucinación inherente a los modelos generativos; no cuantificado en la información disponible.
- El adaptador está optimizado para el agente pi en esfuerzo `high`; su ventaja puede no trasladarse a otros agentes o configuraciones.
- Los benchmarks reportados provienen de la model card del adaptador y no de una evaluación independiente del checkpoint fusionado.
- Idiomas soportados y longitud de contexto no documentados, lo que dificulta planificar despliegues multilingües o con contexto largo.
- Aunque la licencia es Apache-2.0, conviene verificar las condiciones del modelo base y de los datos de entrenamiento del adaptador antes de uso comercial.
- El merge se redondeó a BF16, por lo que puede haber diferencias numéricas menores frente a servir el adaptador LoRA por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/audiohacking/Inkling-2-Mini-pi
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Adaptador LoRA original: https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted
- Build MLX para Apple silicon: https://huggingface.co/audiohacking/Inkling-2-Mini-pi-oQ4e-mtp
- Repositorio del agente pi: https://github.com/earendil-works/pi
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
