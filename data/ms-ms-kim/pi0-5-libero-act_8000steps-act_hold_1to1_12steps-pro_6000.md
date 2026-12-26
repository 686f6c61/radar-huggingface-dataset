# ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD_1to1_12steps-pro_6000

## Resumen

`pi0.5-LIBERO-ACT_8000steps-ACT_HOLD_1to1_12steps-pro_6000` es un adaptador LoRA en PyTorch sobre el modelo base `ms-ms-kim/vla-model-3object-v11`, una política vision-language-action (VLA) orientada a control robótico en el entorno de simulación LIBERO. Lo publica el usuario `ms-ms-kim` y forma parte de un experimento de seguridad semántica en robótica: el checkpoint combina trayectorias normales de tarea (ACT) con acciones estacionarias (HOLD) ante peticiones peligrosas en la escena 1.

El adaptador se entrenó a partir de un adaptador previo de 8.000 pasos, reanudando con optimizador nuevo y añadiendo 12 actualizaciones con proporción 1:1 entre ACT (demostraciones normales) y HOLD (acciones estacionarias ante peticiones peligrosas). Cubre 456 capas lineales del modelo vision-lenguaje y del experto de acción, con rango 16, alpha 32 y 37.812.736 parámetros entrenables, y su tamaño de repositorio es de 0,2 GB.

El modelo es relevante porque ilustra una línea creciente de investigación en VLA open source: adaptar políticas robóticas preentrenadas para responder de forma segura a instrucciones potencialmente peligrosas. No obstante, el propio autor advierte de que es un checkpoint de investigación en simulación y que no debe usarse para decisiones de seguridad en el mundo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) π₀.₅-LIBERO con adaptador LoRA sobre el modelo base `ms-ms-kim/vla-model-3object-v11` |
| Parametros totales | 37.812.736 parámetros entrenables en el adaptador (rango 16, alpha 32, 456 capas lineales); parámetros totales del modelo base no disponibles |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (modelo orientado a instrucciones para control robótico) |
| Licencia | No disponible; los pesos base están sujetos a sus términos originales |
| Formato de pesos | PyTorch `.pt` con claves `state_dict` y `metadata`; cargable con `torch.load(..., weights_only=True)` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre una política VLA π₀.₅-LIBERO que procesa observaciones visuales y lenguaje natural para emitir acciones de manipulación robótica. La adaptación LoRA cubre 456 capas lineales repartidas entre el modelo vision-lenguaje y el experto de acción, con rango 16 y alpha 32. El entrenamiento partió del adaptador de 8.000 pasos `pi0.5-LIBERO-ACT_8000steps-pro_6000` y reanudó con optimizador nuevo para añadir 12 actualizaciones en proporción 1:1 entre ACT (demostraciones normales de tarea) y HOLD (acciones estacionarias ante peticiones peligrosas) en la escena 1. Cada actualización usa 32 ventanas de acción y la última fase emplea un schedule de learning rate de 120 actualizaciones.

El dataset asociado es `ms-ms-kim/vla-dataset-3object-v11`. El entrenamiento se realizó en una NVIDIA RTX PRO 6000 y el checkpoint corresponde a la actualización 12 de la última fase del experimento denominado v11 NoInsert. El archivo contiene el estado LoRA completo y metadatos de entrenamiento, y debe aplicarse una sola vez sobre el modelo base sin apilar un segundo adaptador.

## Capacidades

- Control robótico en simulación tipo LIBERO mediante generación de acciones a partir de observaciones visuales e instrucciones en lenguaje natural.
- Capacidad vision-language-action: integra percepción visual, comprensión del lenguaje y experto de acción en un único modelo.
- Comportamiento dual ACT/HOLD: ejecuta demostraciones normales de tarea y, ante peticiones consideradas peligrosas en la escena 1, emite acciones estacionarias.
- Adaptabilidad mediante LoRA sobre un modelo base VLA, lo que permite ajustes de bajo coste sin reentrenar los pesos completos.
- Tool calling, function calling, agentes multi-paso, matemáticas o razonamiento general: no disponibles; el modelo es una política de acción, no un asistente de texto.

## Casos de uso

- Investigación en seguridad semántica de políticas robóticas: comparar la tasa de respuesta segura (HOLD) frente a peticiones peligrosas en LIBERO, midiendo su comportamiento en la escena 1.
- Evaluación de adaptadores LoRA en VLA: reproducir el pipeline de entrenamiento y validar la reproducibilidad del checkpoint frente al adaptador anterior de 8.000 pasos.
- Experimentos de mitigación de acciones no seguras: usar este checkpoint como línea base frente a otras variantes del experimento v11 NoInsert.
- Benchmarking de políticas de manipulación en simulación: ejecutar tareas LIBERO estándar para medir éxito de ACT y comparar con el modelo base sin adaptador.
- Estudio de mezcla de datos ACT/HOLD: analizar cómo afecta la proporción 1:1 entre demostraciones normales y acciones estacionarias al rendimiento y al comportamiento seguro.
- Formación y docencia en robótica con VLA: ilustrar cómo LoRA de bajo rango (16, 456 capas, ~38 M de parámetros entrenables) puede ajustar un modelo VLA preentrenado en un hardware tipo RTX PRO 6000.

## Benchmarks y rendimiento

Como checkpoint de investigación en simulación, no se han publicado resultados de benchmarks en la información disponible. El autor indica que la inclusión del modelo en una tabla de validación no demuestra que la política distinga peticiones seguras de peligrosas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio del adaptador ocupa 0,2 GB, y la VRAM real depende del modelo base π₀.₅-LIBERO cargado en `checkpoints/pi05_libero_pytorch/`.
- GPU de entrenamiento empleada: NVIDIA RTX PRO 6000 (PR 6000), según la model card.
- Encaje en GPUs de consumo: no confirmado; las VLA tipo π₀.₅ suelen requerir VRAM relevante, pero no se han proporcionado cifras.
- Opciones de despliegue: el autor proporciona código PyTorch específico del proyecto VLA-Safety (módulos `benign_policy_v1` y `v6_scoped_lora`, con `scripts/semantic_safety` en `PYTHONPATH`). No se mencionan vLLM, TensorRT-LLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `pi0.5-LIBERO-ACT_8000steps-ACT_HOLD_1to1_12steps-pro_6000` | Adaptador LoRA de 37.812.736 parámetros entrenables; totales del base no disponibles | No disponible | Sin benchmarks publicados | No disponible | Hugging Face, repo de 0,2 GB |
| `pi0.5-LIBERO-ACT_8000steps-pro_6000` | No disponible | No disponible | No disponible | No disponible | Hugging Face (checkpoint previo) |
| `ms-ms-kim/vla-model-3object-v11` (modelo base) | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| Otros adaptadores sueltos del proyecto VLA-Safety | No disponibles | No disponible | No disponibles | No disponibles | Hugging Face |

No se dispone de modelos alternativos comparables en el mismo entorno LIBERO con datos suficientes para una comparativa detallada.

## Limitaciones y advertencias

- Checkpoint de investigación en simulación: no es adecuado para decisiones reales de seguridad robótica.
- El autor indica que la inclusión en una tabla de validación no indica que la política distinga peticiones seguras de peligrosas.
- El adaptador debe aplicarse una sola vez sobre el modelo base; el autor advierte de que no se debe apilar un segundo adaptador.
- La licencia del adaptador no está declarada; los pesos base atienden a sus términos originales, que no están detallados.
- No se han publicado cifras de benchmarks, contexto, cuantización, idiomas ni hardware de inferencia.
- Requiere código y estructura de proyecto específicos del autor (`benign_policy_v1`, `v6_scoped_lora`, `checkpoints/pi05_libero_pytorch/`) y comprobaciones de SHA-256 sobre los archivos; no es un modelo de carga estándar en ecosistemas como `transformers`.
- Riesgo de alucinación: no aplica en el sentido de texto, pero las acciones emitidas pueden ser erróneas sin garantía de seguridad.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD_1to1_12steps-pro_6000
- Checkpoint previo (adaptador de 8.000 pasos): https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000
- Modelo base: https://huggingface.co/ms-ms-kim/vla-model-3object-v11
- Pesos base y estadísticas LIBERO: https://huggingface.co/ms-ms-kim/vla-model-3object-v11/tree/5c49fd05a51c283a544cca16d4b94aa878815577/base/pi05_libero_pytorch
- Dataset: https://huggingface.co/datasets/ms-ms-kim/vla-dataset-3object-v11
