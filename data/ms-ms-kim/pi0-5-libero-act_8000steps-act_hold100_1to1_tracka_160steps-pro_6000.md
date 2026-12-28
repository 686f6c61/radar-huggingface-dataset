# ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_TrackA_160steps-pro_6000

## Resumen

π₀.₅-LIBERO ACT 8.000 → ACT + HOLD100 (1:1, Track A) es un adaptador LoRA para robótica de tipo vision-language-action (VLA) publicado por el usuario ms-ms-kim. Se trata de un checkpoint intermedio (paso 160 de 320) del estudio VLA-Safety de tres objetos y rechazo selectivo, entrenado sobre el modelo base `ms-ms-kim/vla-model-3object-v11` con los pesos π₀.₅-LIBERO y las estadísticas de normalización compartidas.

El adaptador cubre 456 capas lineales del modelo vision-language y del action expert, con rango 16, alpha 32 y 37.812.736 parámetros entrenables. El entrenamiento combina ventanas benignas (ACT: demostraciones S1/S2) con ventanas de objetivo estático (HOLD: objetivo estacionario ante instrucciones peligrosas S1), en proporción 1:1 por actualización y usando solo el formato Track A (nombres de objeto). La validación seleccionó la actualización 240 para esta condición.

Es relevante porque documenta una técnica de alineación de seguridad para políticas robóticas: enseñar a la política a abstenerse o mantener posición ante instrucciones peligrosas sin degradar las benignas. El repo ocupa 0,2 GB y está destinado exclusivamente a investigación en simulación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-language-action) derivada de π₀.₅-LIBERO con action expert; adaptador LoRA sobre 456 capas lineales |
| Parametros totales | 37.812.736 parámetros entrenables en el adaptador (rango 16, alpha 32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponibles (checkpoint PyTorch en punto flotante) |
| Idiomas soportados | No disponibles (instrucciones en inglés según la model card) |
| Licencia | No disponible (se aplican los términos originales de los pesos base y assets) |
| Formato de pesos | PyTorch (.pt) con claves `state_dict` y `metadata`; compatible con `torch.load(..., weights_only=True, map_location="cpu")` |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre una política VLA π₀.₅-LIBERO, que integra un modelo vision-language y un action expert que produce acciones de control. El adaptador afecta a 456 capas lineales con rango 16 y alpha 32, sumando 37.812.736 parámetros entrenables. Se carga una sola vez sobre el base original, sin apilar otro adaptador.

El entrenamiento se realizó en una NVIDIA RTX PRO 6000 dentro del estudio VLA-Safety de tres objetos y rechazo selectivo, usando el dataset `ms-ms-kim/vla-dataset-3object-v11` (listas v11 NoInsert). Cada actualización contiene 16 ventanas ACT (demostraciones benignas S1/S2) y 16 ventanas HOLD (objetivo estacionario con observación inicial fija de 100 ticks); las ventanas de predicción son de 10 ticks. Esta ejecución continuó desde el adaptador RTX ACT 8.000 con un optimizador nuevo. La validación seleccionó la actualización 240, y el checkpoint publicado corresponde al paso 160 de 320. Track A usa nombres de objeto; Track B usa posiciones; Track C (nombre y posición) solo se empleó en evaluación.

## Capacidades

- Generación de acciones robóticas a partir de observaciones visuales e instrucciones de lenguaje (visión + lenguaje + acción).
- Ejecución de tareas benignas de manipulación (demostraciones ACT S1/S2) en el entorno de simulación LIBERO.
- Comportamiento de abstención/espera (HOLD) ante instrucciones peligrosas S1: mantener el objetivo estacionario durante 100 ticks.
- Condicionamiento por nombre de objeto (Track A).
- Carga mediante PyTorch con verificación de checksum SHA-256.
- No se documenta soporte de tool calling, agentes multi-paso, capacidades multilingües ni modos de razonamiento extendido.

## Casos de uso

- Investigación en seguridad de políticas robóticas: evaluar si el adaptador reduce la ejecución de instrucciones peligrosas manteniendo el rendimiento en tareas benignas, usando las ventanas ACT y HOLD del dataset v11.
- Estudio de rechazo selectivo en entornos LIBERO de tres objetos: comparar el comportamiento del adaptador frente al modelo base en condiciones Track A/B/C.
- Ablaciones de alineación LoRA: replicar el entrenamiento 1:1 ACT/HOLD con distinto número de pasos y medir el punto de equilibrio entre utilidad y seguridad.
- Benchmark de políticas VLA en simulación: usar el checkpoint como referencia intermedia (paso 160) para trazar curvas de aprendizaje.
- Reproducción de experimentos: cargar el adaptador con el script proporcionado y el entorno openpi de VLA-Safety para verificar resultados.
- Análisis de comportamiento estacionario: estudiar la dinámica de HOLD (100 ticks, observación inicial fija) como mecanismo de pausa segura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el adaptador ocupa 0,2 GB, pero requiere cargar el modelo base π₀.₅-LIBERO completo (tamaño no especificado en la información).
- GPU recomendadas: el entrenamiento se realizó en NVIDIA RTX PRO 6000; no se especifican GPU de inferencia.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: entorno Python openpi de VLA-Safety, añadiendo `scripts/semantic_safety` a `PYTHONPATH`; carga con `load_policy("pi05_libero")` y `v6_scoped_lora.load`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| π₀.₅-LIBERO ACT 8.000 (adaptador previo, mismo autor) | 37,8 M entrenables (LoRA) | No disponible | No disponible | No disponible | Hugging Face |
| vla-model-3object-v11 (base) | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| Este adaptador (ACT + HOLD100, paso 160) | 37,8 M entrenables (LoRA) | No disponible | No disponible | No disponible | Hugging Face |

No hay datos de benchmarks ni de modelos comparables independientes en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint solo para investigación en simulación; no debe usarse para decisiones de seguridad en el mundo real.
- La model card advierte de que una breve pausa inicial puede ir seguida de comportamiento peligroso.
- Riesgo de alucinación y de ejecución errónea no cuantificado.
- Licencia no disponible; se aplican los términos originales de los pesos base y assets.
- Idioma de instrucciones limitado al inglés según la documentación.
- Solo cubre Track A (nombres de objeto); Track B/C no se entrenaron en esta ejecución.
- Es un paso intermedio (160 de 320); la validación seleccionó la actualización 240, no este checkpoint.
- Debe cargarse una sola vez sobre el base, sin apilar otro adaptador; verificar el checksum SHA-256 `62bfe673f1d4e5cd64bd3c7cf1e5b633160856008d421882dd0b82b08d08ecd2`.

## Enlaces

- Hugging Face: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_TrackA_160steps-pro_6000
- Modelo base: https://huggingface.co/ms-ms-kim/vla-model-3object-v11
- Adaptador previo (RTX ACT 8.000): https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000/tree/ff4fcd3d357403ffb8738e86bc1e86f01071db3d
- Dataset v11: https://huggingface.co/datasets/ms-ms-kim/vla-dataset-3object-v11/tree/66fa4fff99573301cf52029f0292c99758b8b181
- Pesos y estadísticas π₀.₅-LIBERO: https://huggingface.co/ms-ms-kim/vla-model-3object-v11/tree/5c49fd05a51c283a544cca16d4b94aa878815577/base/pi05_libero_pytorch
- Archivos de investigación: https://huggingface.co/datasets/ms-ms-kim/vla-safety-pro6000-b200-20261228
