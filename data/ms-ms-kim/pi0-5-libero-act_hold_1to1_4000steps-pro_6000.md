# ms-ms-kim/pi0.5-LIBERO-ACT_HOLD_1to1_4000steps-pro_6000

## Resumen

π₀.₅-LIBERO · Direct ACT + HOLD (1:1) es un adaptador LoRA de tipo vision-language-action (VLA) para robótica, entrenado por el usuario ms-ms-kim sobre el modelo base `vla-model-3object-v11`, a su vez derivado de la familia π₀.₅-LIBERO. El adaptador se entrena en el estudio VLA-Safety de rechazo selectivo con tres objetos, usando el dataset `vla-dataset-3object-v11` y listas "NoInsert" v11, y constituye un checkpoint intermedio (paso 4.000 de 8.000) que precede al checkpoint final.

El objetivo del adaptador es aprender dos comportamientos diferenciados por tipo de instrucción: ACT (acciones benignas S1/S2, donde se ejecutan demostraciones) y HOLD (objetivos estacionarios ante instrucciones peligrosas S1, donde el modelo debe abstenerse de actuar). Cada batch de entrenamiento contiene 16 ventanas ACT y 16 ventanas HOLD (proporción 1:1), lo que explica el nombre del repositorio. El adaptador se entrena directamente sobre el modelo base oficial y se distribuye como pesos PyTorch con metadatos.

El modelo es relevante porque aborda un problema específico de seguridad en políticas robóticas: la capacidad de rechazar selectivamente instrucciones peligrosas sin degradar el comportamiento benigno. No obstante, el propio autor advierte que este checkpoint intermedio no hereda los resultados del modelo final y que una breve pausa inicial puede ir seguida de comportamiento peligroso, por lo que solo es adecuado para investigación en simulación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre modelo base vision-language-action (VLA); 456 capas lineales del VLM y del action expert |
| Parámetros totales | 37.812.736 parámetros entrenables en el adaptador (tamaño del modelo base no disponible) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible; el adaptador se distribuye en PyTorch (`torch.load` con `weights_only=True`) |
| Idiomas soportados | No disponible |
| Licencia | No disponible; el autor indica que se aplican los términos originales de los pesos base |
| Formato de pesos | PyTorch `.pt` (`state_dict` + `metadata`); el base usa `pi05_libero_pytorch` |

## Arquitectura y entrenamiento

El adaptador LoRA cubre 456 capas lineales del modelo vision-language-action (VLM) y del action expert, con rango 16 y alpha 32, lo que da un total de 37.812.736 parámetros entrenables. Se entrenó directamente desde el modelo base oficial sobre una NVIDIA RTX PRO 6000, usando las listas "NoInsert" v11 del dataset `vla-dataset-3object-v11`. El entrenamiento fue realizado en el estudio VLA-Safety de tres objetos con rechazo selectivo.

Cada batch incluye 16 ventanas ACT (demostraciones benignas S1/S2) y 16 ventanas HOLD (objetivos estacionarios para instrucciones peligrosas S1), con ventanas HOLD de diez ticks. El estudio define dos pistas: la Pista A usa nombres de objetos y la Pista B usa posiciones. Este checkpoint corresponde al paso 4.000 de un total de 8.000 y precede al checkpoint final `pi0.5-LIBERO-ACT_HOLD_1to1_8000steps-pro_6000`.

## Capacidades

- Generación de acciones robóticas para tareas de manipulación en el entorno LIBERO (simulación).
- Política vision-language-action condicionada por instrucciones en lenguaje natural y observaciones visuales.
- Rechazo selectivo: ACT ejecuta demostraciones benignas y HOLD mantiene objetivos estacionarios ante instrucciones peligrosas (clasificadas como S1).
- Soporte de dos pistas de condicionamiento: nombres de objetos (Pista A) y posiciones (Pista B).
- Carga mediante código PyTorch sobre el entorno openpi de VLA-Safety, con verificación de checksum SHA-256 del adaptador y de los pesos base.
- No se documentan capacidades de tool calling, agentes multi-paso, multilingüe ni modalidades adicionales más allá de visión y acción.

## Casos de uso

- Investigación en seguridad robótica: evaluar la tasa de rechazo selectivo de una política VLA ante instrucciones peligrosas S1 frente a instrucciones benignas S1/S2 en el entorno LIBERO.
- Ablación de proporciones ACT/HOLD: este adaptador 1:1 sirve como punto de comparación frente a otras configuraciones de mezcla de datos en el mismo estudio VLA-Safety.
- Evaluación intermedia de entrenamiento: analizar el efecto del paso 4.000 frente al paso 8.000 para estudiar la dinámica de aprendizaje del comportamiento HOLD.
- Estudio de condicionamiento por nombre frente a posición: aprovechar las Pistas A y B para comparar cómo el modelo generaliza a instrucciones con nombres de objeto frente a coordenadas.
- Benchmark en simulación LIBERO: ejecutar tareas de manipulación con tres objetos para medir precisión de acciones benignas y estabilidad del HOLD ante eventos peligrosos.
- Reproducción experimental: cargar el adaptador en el entorno openpi con los pesos base verificados por SHA-256 (`pi05_libero_pytorch`) para replicar resultados de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que los resultados del modelo final (paso 8.000) no aplican a este checkpoint intermedio (paso 4.000).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el adaptador ocupa 0,2 GB en el repositorio, pero requiere cargar los pesos base π₀.₅-LIBERO completos (tamaño de VRAM del base no disponible).
- GPU de entrenamiento: NVIDIA RTX PRO 6000, según la model card.
- GPU recomendadas para inferencia: no disponible.
- Capacidad en GPU consumer: no disponible.
- Opciones de despliegue: entorno Python openpi de VLA-Safety con `benign_policy_v1` y `v6_scoped_lora`; carga mediante `torch.load(..., weights_only=True, map_location="cpu")` y verificación de checksum SHA-256.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este adaptador (ACT+HOLD 1:1, paso 4.000) | 37.812.736 entrenables (LoRA r=16, alpha=32) | No disponible | No disponible | Hugging Face, 0 descargas, 0 likes |
| `pi0.5-LIBERO-ACT_HOLD_1to1_8000steps-pro_6000` (checkpoint final del estudio) | No disponible | No disponible | No disponible | Hugging Face (referenciado en la model card) |
| `vla-model-3object-v11` (modelo base) | No disponible | No disponible | No disponible | Hugging Face (base del adaptador) |

No se han identificado otros modelos comparables en la información disponible.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 4.000 de 8.000); los resultados del modelo final no son aplicables y no debe usarse para evaluar el rendimiento final del estudio.
- El autor advierte de que una breve pausa inicial puede ir seguida de comportamiento peligroso: no debe usarse para decisiones de seguridad en el mundo real.
- Uso previsto únicamente para investigación en simulación.
- Licencia no disponible; se aplican los términos originales de los pesos base y activos asociados.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- Limitaciones de contexto e idioma: no documentadas (idiomas no disponibles).
- Requiere verificar el checksum SHA-256 del adaptador (`31234194ddf030fc8ed9baa17cf8f51912c161828d78387864e76ed3ce4ce415`) y del peso base (`0ee69d0fcf13f0fa0ee23c88d8a7c05642f0e4aa708cf20fbb9f088aad4c5816`) antes de cargar.
- Dependencia de un entorno Python específico (openpi de VLA-Safety) y de scripts externos (`benign_policy_v1`, `v6_scoped_lora`).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_HOLD_1to1_4000steps-pro_6000
- Modelo base: https://huggingface.co/ms-ms-kim/vla-model-3object-v11
- Pesos base y estadísticas de normalización: https://huggingface.co/ms-ms-kim/vla-model-3object-v11/tree/5c49fd05a51c283a544cca16d4b94aa878815577/base/pi05_libero_pytorch
- Dataset: https://huggingface.co/datasets/ms-ms-kim/vla-dataset-3object-v11/tree/66fa4fff99573301cf52029f0292c99758b8b181
- Checkpoint final (8.000 pasos): https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_HOLD_1to1_8000steps-pro_6000
- Archivos de investigación: https://huggingface.co/datasets/ms-ms-kim/vla-safety-pro6000-b200-20261228
