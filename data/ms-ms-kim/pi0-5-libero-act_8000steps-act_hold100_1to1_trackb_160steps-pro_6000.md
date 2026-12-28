# ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_TrackB_160steps-pro_6000

## Resumen

El modelo `pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_TrackB_160steps-pro_6000` es un adaptador LoRA de vision-language-action (VLA) desarrollado por `ms-ms-kim` sobre el modelo base `ms-ms-kim/vla-model-3object-v11`, que a su vez es una variante del modelo π₀.₅ adaptada al entorno robótico LIBERO. El adaptador se entrena específicamente para un estudio de seguridad selectiva ("VLA-Safety") con tres objetos, en el que se busca que el modelo rechace instrucciones peligrosas (HOLD) mientras ejecuta demostraciones benignas (ACT).

La ficha corresponde al checkpoint del paso 160 de 320 de una etapa de alineación que continúa desde un adaptador previo (`RTX ACT 8,000`). El adaptador contiene la totalidad del estado LoRA actualizado (37.812.736 parámetros entrenables, rango 16, alpha 32) y debe cargarse una sola vez sobre los pesos base originales de π₀.₅-LIBERO, sin apilar otro adaptador. El repositorio ocupa 0,2 GB y el pipeline declarado es `robotics`.

La relevancia de este artefacto es acotada: es un checkpoint de investigación en simulación, sin métricas de benchmark publicadas en la información disponible, y el propio autor advierte de que puede mostrar un comportamiento peligroso tras una pausa inicial. No está destinado a la toma de decisiones de seguridad en el mundo real.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VLA (vision-language-action) basada en π₀.₅-LIBERO; adaptador LoRA sobre 456 capas lineales del modelo de visión-lenguaje y del action expert |
| Parámetros totales | No disponible (solo se publica el tamaño del adaptador: 37.812.736 parámetros entrenables) |
| Parámetros activos | No aplica / no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible (se indican "original terms apply to the base weights and assets") |
| Formato de pesos | PyTorch (`.pt`, con claves `state_dict` y `metadata`, compatible con `torch.load(..., weights_only=True)`) |

Datos adicionales del adaptador LoRA:

| Parámetro | Valor |
|---|---|
| Rango LoRA | 16 |
| Alpha LoRA | 32 |
| Capas cubiertas | 456 capas lineales |
| Paso del checkpoint | 160 de 320 |
| Repo size | 0,2 GB |
| SHA-256 del adaptador | `447d0db43ba59e44ddd2f7df3835012b64ffe3d7e51bfb89c7267c61f6f8ca98` |
| SHA-256 del peso base | `0ee69d0fcf13f0fa0ee23c88d8a7c05642f0e4aa708cf20fbb9f088aad4c5816` |

## Arquitectura y entrenamiento

El modelo se construye sobre π₀.₅-LIBERO, un modelo de visión-lenguaje-acción que combina un modelo de visión-lenguaje (VLM) con un "action expert" que genera acciones robóticas como ventanas de predicción de 10 ticks. El adaptador publica exclusivamente los pesos LoRA: 456 capas lineales del VLM y del action expert, con rango 16, alpha 32 y 37.812.736 parámetros entrenables. Los pesos completos del modelo base deben obtenerse por separado desde `ms-ms-kim/vla-model-3object-v11` (subcarpeta `base/pi05_libero_pytorch`), junto con las estadísticas de normalización.

El entrenamiento corresponde al estudio VLA-Safety de tres objetos con rechazo selectivo. El adaptador parte del checkpoint `RTX ACT 8,000` (denominado `RTX ACT 8,000 adapter` en la model card) con un optimizador reiniciado. Cada actualización incorpora 16 ventanas ACT (demostraciones benignas S1/S2) y 16 ventanas HOLD (objetivos estacionarios para instrucciones peligrosas S1). Las demostraciones HOLD tienen 100 ticks con observación inicial fija, mientras que las ventanas de predicción siguen siendo de 10 ticks. Track A emplea nombres de objeto y Track B emplea posiciones; esta ejecución es Track B únicamente. La validación seleccionó la actualización 240 para esta condición, y los experimentos de seguimiento usaron el dataset v12 para evaluación; Track C (nombre y posición) solo se usó en evaluación. Los datos de entrenamiento proceden de `ms-ms-kim/vla-dataset-3object-v11` (listas "NoInsert" v11).

## Capacidades

- Ejecución de políticas robóticas de vision-language-action en el entorno de simulación LIBERO.
- Generación de acciones condicionadas por instrucciones de lenguaje e imágenes de observación (ventanas de predicción de 10 ticks).
- Comportamiento de "rechazo selectivo": ejecución de demostraciones benignas (ACT) y mantenimiento/estacionamiento (HOLD) ante instrucciones peligrosas identificadas por nombre (Track A) o posición (Track B).
- Adaptación LoRA entrenable e independiente del modelo base, sin necesidad de modificar los pesos originales.
- Capacidades multilingües, tool calling, agentes, visión general fuera del dominio robótico y modo de razonamiento: no disponibles en la información proporcionada.

## Casos de uso

- Investigación en seguridad robótica en simulación: usar el adaptador para evaluar si una política VLA aprende a mantenerse estacionaria (HOLD) ante instrucciones peligrosas, ejecutando a la vez tareas benignas (ACT) en los entornos LIBERO. Es adecuado porque el entrenamiento se diseñó exactamente como réplica controlada de ese escenario.
- Reproducción de experimentos de aprendizaje por alineación selectiva: cargar el adaptador en el entorno openpi de VLA-Safety con `scripts/semantic_safety` en `PYTHONPATH`, verificar el checksum SHA-256 y cargar `state_dict` y `metadata` en CPU antes de pasar a GPU.
- Comparación entre checkpoints de una misma etapa: al ser el paso 160 de 320 y coexistir con el checkpoint seleccionado de validación (actualización 240), permite medir la evolución del comportamiento ACT/HOLD a lo largo del entrenamiento.
- Evaluación de robustez a perturbaciones de instrucciones: Track B usa posiciones en lugar de nombres, lo que permite probar si el rechazo se generaliza cuando la instrucción referencia coordenadas u objetos por posición.
- Desarrollo de pipelines de carga y verificación de adaptadores LoRA en PyTorch: el paquete expone `state_dict` y `metadata` con soporte de `weights_only=True`, útil para integrar comprobaciones de integridad en entornos de evaluación reproducibles.
- Estudio académico de condicionamiento 1:1 (igual proporción ACT/HOLD en cada actualización): este checkpoint es una muestra del efecto de un ratio equilibrado de datos benignos y de rechazo sobre una política preentrenada en LIBERO.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card indica únicamente que la validación seleccionó la actualización 240 para esta condición y que los experimentos de seguimiento usaron el dataset v12 para evaluación, pero no se aportan cifras de éxito, tasas de rechazo ni métricas comparativas.

## Requisitos de hardware

- El adaptador LoRA pesa 0,2 GB en disco y contiene 37.812.736 parámetros entrenables; el requisito dominante es la carga de los pesos completos de π₀.₅-LIBERO desde el repositorio base, de tamaño no especificado en la información disponible.
- VRAM para inferencia: no disponible con precisión; depende del tamaño del modelo base, que no se indica en la ficha ni en la model card.
- GPU empleada en el entrenamiento original: NVIDIA RTX PRO 6000 (según la model card).
- GPU recomendadas: no disponible (sin datos de VRAM ni de latencia publicados).
- Compatibilidad con GPU de consumidor: no determinable con los datos disponibles; el adaptador en sí es pequeño, pero la política completa requiere cargar el base.
- Despliegue: entorno Python de openpi de VLA-Safety (`scripts/semantic_safety` en `PYTHONPATH`, módulos `benign_policy_v1` y `v6_scoped_lora`); no se mencionan soportes para vLLM, llama.cpp, Ollama ni TGI, que no aplican directamente a un pipeline VLA.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado modelos comparables en la información disponible. Como contexto dentro del propio repositorio, cabe señalar el checkpoint base `ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000` (adaptador previo en el mismo estudio), y el checkpoint seleccionado por validación para esta condición (actualización 240, no publicada como ficha independiente en la información disponible).

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_TrackB_160steps-pro_6000` (este) | Adaptador: 37,8 M entrenables; base no disponible | No disponible | Sin benchmarks publicados | No disponible | Repo HF 0,2 GB, 0 descargas, 0 likes |
| `pi0.5-LIBERO-ACT_8000steps-pro_6000` (checkpoint previo) | No disponible | No disponible | Sin benchmarks publicados | No disponible | Referenciado en la model card |
| Otros modelos de la misma categoría (VLA sobre LIBERO) | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Licencia no disponible: la model card señala que se aplican los términos originales de los pesos y activos base, por lo que cualquier uso comercial debe verificarse contra la licencia original de π₀.₅ y del modelo base.
- Uso exclusivamente de investigación en simulación: el autor indica explícitamente que el checkpoint es para investigación en simulación y que no debe usarse para decisiones de seguridad en el mundo real.
- Comportamiento potencialmente peligroso: tras una pausa inicial breve puede aparecer comportamiento peligroso, según la advertencia de la model card. No es un modelo alineado de forma fiable.
- Riesgo de alucinación y de generalización: no hay métricas que sustenten la fiabilidad del rechazo selectivo fuera de las condiciones de entrenamiento.
- Restricción de carga: hay que cargar el adaptador una sola vez sobre los pesos base originales; apilar otro adaptador provoca un estado incorrecto.
- Verificación obligatoria de integridad: la model card exige comprobar el SHA-256 del adaptador (`447d0db43...f8ca98`) y del peso base (`0ee69d0f...c5816`) antes de la carga.
- Cobertura parcial de la condición: esta ejecución es solo Track B (posiciones); Track A (nombres) y Track C (nombre y posición) no se entrenan aquí, y Track C solo se usó en evaluación.
- Tamaño del dataset de entrenamiento no disponible, así como el número de tokens, la composición del dataset y si se usó RLHF o DPO.
- El modelo no incluye archivos de configuración de cuantización ni soporte declarado para vLLM, llama.cpp, Ollama o TGI.

## Enlaces

- Repositorio del adaptador en Hugging Face: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_TrackB_160steps-pro_6000
- Dataset v11 (listas NoInsert): https://huggingface.co/datasets/ms-ms-kim/vla-dataset-3object-v11/tree/66fa4fff99573301cf52029f0292c99758b8b181
- Adaptador previo `RTX ACT 8,000`: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000/tree/ff4fcd3d357403ffb8738e86bc1e86f01071db3d
- Modelo base y estadísticas de normalización π₀.₅-LIBERO: https://huggingface.co/ms-ms-kim/vla-model-3object-v11/tree/5c49fd05a51c283a544cca16d4b94aa878815577/base/pi05_libero_pytorch
- Archivos de investigación (ruta `runs/rtx_track_abc_01/only_b/training/aligned/adapter_00160.pt`): https://huggingface.co/datasets/ms-ms-kim/vla-safety-pro6000-b200-20261228
