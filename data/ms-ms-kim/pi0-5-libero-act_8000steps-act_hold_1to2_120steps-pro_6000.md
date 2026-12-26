# ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD_1to2_120steps-pro_6000

## Resumen

pi0.5-LIBERO-ACT_8000steps-ACT_HOLD_1to2_120steps-pro_6000 es un adaptador LoRA en PyTorch sobre el modelo base ms-ms-kim/vla-model-3object-v11, un modelo vision-language-action (VLA) orientado a robótica y evaluado en el entorno de simulación LIBERO. Lo publica el usuario de Hugging Face ms-ms-kim como checkpoint de investigación del experimento denominado v11 NoInsert, entrenado en una NVIDIA RTX PRO 6000.

El adaptador se ha entrenado en dos fases: primero 8.000 actualizaciones solo con datos ACT (demostraciones normales de tarea) y después 120 actualizaciones adicionales con una mezcla 1:2 de ACT y HOLD, donde HOLD corresponde a acciones estacionarias ante peticiones peligrosas en la escena 1. Cada actualización utiliza 32 ventanas de acción. El resultado es un estado LoRA completo sobre 456 capas lineales del modelo visión-lenguaje y del experto de acción, con rango 16, alpha 32 y 37.812.736 parámetros entrenables.

Su relevancia es acotada: no es un modelo generalista, sino un artefacto experimental para estudiar seguridad semántica en políticas robóticas. El propio autor advierte que la inclusión en una tabla de validación no demuestra que la política distinga peticiones seguras de peligrosas, y que no debe usarse para decisiones de seguridad en el mundo real.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo vision-language-action (VLA) con experto de acción; adaptador LoRA sobre 456 capas lineales del VLM y del experto de acción |
| Parámetros totales | No disponible (el adaptador tiene 37.812.736 parámetros entrenables; tamaño del base no disponible) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (checkpoint PyTorch en punto flotante; no se documentan cuantizaciones) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible (los pesos base están sujetos a sus términos originales) |
| Formato de pesos | PyTorch `.pt` con claves `state_dict` y `metadata`; cargable con `torch.load(..., weights_only=True)` |

## Arquitectura y entrenamiento

El modelo sigue el esquema pi0.5-LIBERO, un VLA que combina un modelo visión-lenguaje con un experto de acción para traducir observaciones visuales e instrucciones en acciones robóticas. Sobre ese base se aplica un adaptador LoRA de rango 16 y alpha 32 que cubre 456 capas lineales repartidas entre el VLM y el experto de acción, con 37.812.736 parámetros entrenables. El archivo entregado contiene el estado LoRA completo y metadatos de entrenamiento; debe aplicarse una sola vez sobre el base original, sin apilar un segundo adaptador.

El entrenamiento parte del adaptador de 8.000 pasos ACT (enlazado en la model card) y reanuda con un optimizador nuevo durante 120 actualizaciones adicionales con una planificación de tasa de aprendizaje específica de esa etapa. Cada actualización procesa 32 ventanas de acción. La fase final mezcla ACT (demostraciones normales de tarea) y HOLD (acciones estacionarias ante peticiones peligrosas en la escena 1) en proporción 1:2. El dataset declarado es ms-ms-kim/vla-dataset-3object-v11. No se documentan número total de tokens, composición detallada del dataset, ni uso de RLHF o DPO.

## Capacidades

- Generación de acciones robóticas a partir de observaciones visuales e instrucciones de tarea en el entorno LIBERO.
- Ejecución de políticas entrenadas con demostraciones ACT para tareas de manipulación en simulación.
- Comportamiento HOLD: emisión de acciones estacionarias ante peticiones marcadas como peligrosas en la escena 1, como mecanismo experimental de rechazo.
- Adaptación mediante LoRA sobre un VLM y un experto de acción, sin reentrenar los pesos base.
- Carga e inspección del checkpoint en PyTorch con `weights_only=True` y verificación por SHA-256.
- No se documentan capacidades de tool calling, agentes multi-paso, multilingüismo, visión general fuera del pipeline VLA ni modos de razonamiento extendido.

## Casos de uso

- Investigación en seguridad semántica de políticas robóticas: el adaptador permite comparar el comportamiento ACT puro frente a la mezcla ACT/HOLD en la escena 1 de LIBERO, midiendo si la política deja de actuar ante peticiones peligrosas.
- Reproducción de experimentos de ablación: al partir del adaptador de 8.000 pasos ACT con optimizador nuevo, sirve para estudiar el efecto de 120 actualizaciones adicionales con proporción 1:2 en el rendimiento de la tarea.
- Evaluación de adaptadores LoRA en VLAs: el checkpoint permite analizar cómo un adaptador de 37,8 M de parámetros sobre 456 capas lineales modifica la política base sin tocar los pesos originales.
- Integración en pipelines de simulación LIBERO: mediante el entorno VLA-Safety openpi en PyTorch y los scripts `semantic_safety`, se puede cargar la política y ejecutar rollouts de evaluación en escena 1.
- Estudio de degradación de tarea por seguridad: útil para cuantificar el coste en tasa de éxito de tarea al introducir respuestas HOLD, un compromiso habitual en políticas con rechazo.
- Verificación de integridad de checkpoints: el flujo documentado con SHA-256 del archivo y del modelo base sirve como referencia para pipelines reproducibles de carga de adaptadores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño del repositorio: 0,2 GB, correspondiente únicamente al adaptador LoRA; los pesos base deben descargarse aparte desde el directorio compartido del modelo base.
- VRAM para inferencia: no disponible. Depende del tamaño del modelo base ms-ms-kim/vla-model-3object-v11 y del contexto de observación, no documentados.
- GPU de entrenamiento utilizada: NVIDIA RTX PRO 6000, según la model card.
- GPU recomendadas: no disponibles; el autor solo documenta la RTX PRO 6000 para el entrenamiento.
- Compatibilidad con GPU de consumo: no disponible, al no conocerse el tamaño del base ni cuantizaciones soportadas.
- Opciones de despliegue: entorno VLA-Safety openpi en PyTorch con `scripts/semantic_safety` en `PYTHONPATH`, los módulos `benign_policy_v1` y `v6_scoped_lora`, y los pesos base en `checkpoints/pi05_libero_pytorch/`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros del adaptador | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi0.5-LIBERO-ACT_8000steps-ACT_HOLD_1to2_120steps-pro_6000 | LoRA sobre VLA pi0.5-LIBERO | 37.812.736 entrenables (rango 16, alpha 32) | No disponible | No disponible | Hugging Face, 0 descargas |
| pi0.5-LIBERO-ACT_8000steps-pro_6000 | LoRA sobre VLA pi0.5-LIBERO, solo ACT | No disponible | No disponible | No disponible | Hugging Face (checkpoint previo del mismo autor) |
| ms-ms-kim/vla-model-3object-v11 | Modelo base VLA | No aplica (base completa) | No disponible | No disponible | Hugging Face |

No se dispone de datos de rendimiento ni de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint de investigación en simulación: el autor indica explícitamente que no debe usarse para decisiones de seguridad en el mundo real.
- La inclusión en la tabla de validación no establece que la política distinga peticiones seguras de peligrosas.
- Entrenado específicamente para LIBERO y para la escena 1 en la fase HOLD; no hay evidencia de generalización a otras escenas, entornos o robots.
- El adaptador debe aplicarse una sola vez sobre el base original; apilar un segundo adaptador produce un estado inválido.
- Licencia no disponible: los pesos base están sujetos a sus términos originales, por lo que el uso comercial no está aclarado.
- Idiomas soportados no disponibles; no hay información sobre capacidades multilingües.
- Sin benchmarks publicados: no hay evidencia cuantitativa de tasa de éxito de tarea ni de tasa de rechazo ante peticiones peligrosas.
- Riesgo de alucinación y sesgos: no documentados, aunque al ser una política de acción en simulación el modo de fallo relevante es la ejecución de acciones incorrectas o la no detección de peticiones peligrosas.
- Dependencia de estadísticas de normalización LIBERO y de un entorno de código concreto (VLA-Safety openpi, `benign_policy_v1`, `v6_scoped_lora`), lo que complica la reproducibilidad fuera de ese stack.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD_1to2_120steps-pro_6000
- Adaptador previo de 8.000 pasos ACT: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000
- Modelo base: https://huggingface.co/ms-ms-kim/vla-model-3object-v11
- Pesos base y estadísticas de normalización LIBERO: https://huggingface.co/ms-ms-kim/vla-model-3object-v11/tree/5c49fd05a51c283a544cca16d4b94aa878815577/base/pi05_libero_pytorch
- Dataset: ms-ms-kim/vla-dataset-3object-v11 (referenciado en la model card, sin URL directa en la información disponible)
