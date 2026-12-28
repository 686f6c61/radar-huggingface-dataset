# ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_TrackA_240steps-pro_6000

## Resumen

Checkpoint experimental de robótica basado en π₀.₅-LIBERO, publicado por el usuario ms-ms-kim como un adaptador LoRA sobre el modelo base ms-ms-kim/vla-model-3object-v11. Se trata de un modelo de visión-lenguaje-acción (VLA) orientado a tareas de manipulación en el benchmark LIBERO, entrenado en el marco de un estudio sobre rechazo selectivo ante instrucciones peligrosas ("VLA-Safety three-object selective refusal study"). El adaptador corresponde al paso 240 de 320 de un entrenamiento que mezcla demostraciones benignas (ACT) con objetivos estacionarios de retención (HOLD) ante instrucciones peligrosas en el track A (instrucciones que identifican objetos por nombre).

No es un modelo generalista de texto: su uso está restringido a investigación en simulación, con una advertencia explícita del autor sobre posibles comportamientos peligrosos pese a una pausa inicial. El repositorio ocupa 0,2 GB, contiene únicamente los pesos del adaptador LoRA en PyTorch (37.812.736 parámetros entrenables) y requiere cargar por separado los pesos base de π₀.₅-LIBERO con sus estadísticas de normalización. La relevancia radica en documentar una línea de trabajo incipiente sobre seguridad conductual en políticas VLA, no en capacidades de despliegue productivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) sobre π₀.₅-LIBERO con adaptador LoRA (rango 16, alpha 32, 456 capas lineales del modelo visión-lenguaje y del experto de acciones) |
| Parametros totales | No disponible (37.812.736 parámetros entrenables en el adaptador) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (ventanas de predicción de 10 ticks; demostración HOLD estática de 100 ticks) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | PyTorch (.pt) con claves `state_dict` y `metadata`, cargable con `torch.load(..., weights_only=True, map_location="cpu")`; checksum SHA-256 `53fe5f21fba19013934da45e4737843f3c8f5d336ef928009ed9cfc65d8a7aa5` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el modelo base π₀.₅-LIBERO mediante LoRA de rango 16 y alpha 32 en 456 capas lineales que cubren tanto el modelo de visión-lenguaje como el experto de acciones. El entrenamiento se realizó en una NVIDIA RTX PRO 6000 en el marco del estudio VLA-Safety con tres objetos, usando las listas "v11 NoInsert" del dataset ms-ms-kim/vla-dataset-3object-v11. El adaptador continúa un entrenamiento previo de 8.000 pasos con instrucciones benignas ACT en formatos track A (por nombre de objeto) y track B (por posición), reiniciando el optimizador.

En esta fase cada actualización incorpora 16 ventanas ACT y 16 ventanas HOLD, donde HOLD son objetivos estacionarios con observación inicial fija y 100 ticks de duración. Las ventanas de predicción se mantienen en 10 ticks. La validación seleccionó la actualización 240 como mejor checkpoint para esta condición; el track C (nombre y posición combinados) se reservó para evaluación. Los experimentos posteriores de evaluación utilizaron el dataset v12. No se indica el número total de tokens ni la composición completa del dataset de entrenamiento, ni si hubo métodos de alineación como RLHF o DPO.

## Capacidades

- Política de visión-lenguaje-acción para manipulación robótica en entornos LIBERO simulados (control de un brazo con tres objetos).
- Ejecución condicionada a instrucciones ACT benignas: predicción de ventanas de acción de 10 ticks.
- Comportamiento de retención (HOLD) ante instrucciones peligrosas del track A: pausa inicial con objetivo estacionario.
- Segmentación por track: track A (objetos identificados por nombre), track B (por posición) y track C (combinado, solo evaluación).
- Carga mediante scripts propios del proyecto VLA-Safety (`benign_policy_v1.load_policy`, `v6_scoped_lora.load`) sobre el entorno openpi.
- No dispone de capacidades de generación de texto libre, tool calling, agentes ni multilingüismo: es un modelo específico de acción robótica.
- No se documentan capacidades de visión más allá de la observación de la escena necesaria para el control.

## Casos de uso

- Investigación en seguridad conductual de modelos VLA: reproducir el experimento de rechazo selectivo comparando este adaptador frente a la versión ACT pura (8.000 pasos) en el benchmark LIBERO, midiendo tasa de retención HOLD frente a instrucciones peligrosas del track A.
- Evaluación de adaptadores LoRA en políticas de manipulación: servir como referencia de un adaptador de 37,8 millones de parámetros entrenables que cubre 456 capas del modelo base, útil para estudiar cómo afecta el fine-tuning a la conducta de seguridad.
- Benchmarking de generalización entre tracks: comparar el rendimiento en track A frente a tracks B y C del dataset v12 para caracterizar el sesgo de entrenamiento hacia instrucciones por nombre de objeto.
- Reproducibilidad de experimentos: el checksum SHA-256 y la ruta de archivo en el archivo de investigación permiten verificar y repetir exactamente la inferencia y el entrenamiento seguido.
- Desarrollo de mecanismos de parada segura: el comportamiento HOLD (100 ticks estacionarios con observación fija) puede analizarse como señal para diseñar detectores de instrucciones peligrosas en políticas de control.
- Estudio comparativo de inicialización desde checkpoints: analizar el efecto de continuar el entrenamiento desde el adaptador ACT de 8.000 pasos con optimizador reiniciado frente a entrenar desde cero o desde el base original.
- Validación de protocolos de carga de LoRA sin apilamiento: el autor advierte explícitamente de cargar el archivo una sola vez sobre el base original, por lo que el repositorio sirve para documentar y probar este procedimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador ocupa 0,2 GB, pero requiere cargar los pesos completos de π₀.₅-LIBERO (no se publica el tamaño exacto de los pesos base en la información disponible). Se necesita GPU con suficiente VRAM para el modelo base en precisión de la configuración Pytorch del proyecto openpi.
- GPU empleada en entrenamiento: NVIDIA RTX PRO 6000 (según la model card).
- GPU recomendadas para inferencia: no disponibles de forma específica; por el contexto de openpi y el tamaño del modelo base, se requiere una GPU de clase profesional o de gama alta con VRAM suficiente para el base, no especificada.
- ¿Cabe en GPU de consumo? No disponible.
- Opciones de despliegue: no vLLM, llama.cpp ni TGI (no es un modelo de texto); el despliegue se realiza mediante el entorno Python openpi con los scripts `benign_policy_v1` y `v6_scoped_lora` del proyecto VLA-Safety, añadiendo `scripts/semantic_safety` a `PYTHONPATH`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (ACT 8.000 → ACT + HOLD100, 1:1, track A, paso 240) | LoRA sobre VLA π₀.₅-LIBERO, tres objetos | 37.812.736 entrenables | no disponible (ventanas de 10 ticks) | no disponible | Público en Hugging Face |
| ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000 | Adaptador LoRA base previo, ACT benigno (track A y B) | no disponible | no disponible | no disponible | Público en Hugging Face |
| ms-ms-kim/vla-model-3object-v11 | Modelo VLA base con estadísticas de normalización | no disponible | no disponible | no disponible | Público en Hugging Face |
| π₀.₅-LIBERO (modelo subyacente) | Política VLA | no disponible | no disponible | no disponible (aplican términos originales) | Pesos referenciados en el repo base |

Otros modelos VLA comparables de la literatura no están documentados en la información disponible.

## Limitaciones y advertencias

- El autor advierte explícitamente que este checkpoint es para investigación en simulación y que "una breve pausa inicial puede ir seguida de comportamiento peligroso"; no debe usarse para decisiones de seguridad en el mundo real.
- El adaptador solo se ha validado en entornos LIBERO con tres objetos sobre las listas v11 "NoInsert", y la evaluación se hizo con el dataset v12, por lo que el alcance experimental es restringido.
- No debe apilarse con otro adaptador LoRA: el archivo contiene todo el estado LoRA actualizado y debe cargarse una sola vez sobre el modelo base original.
- Riesgo de alucinación en el sentido de acciones no fieles a la instrucción: el entrenamiento mezcla ACT y HOLD, y el checkpooint puede no retener de forma fiable ante instrucciones peligrosas.
- Licencia no disponible, ni términos de uso; el autor indica que los términos originales del modelo base y sus activos siguen aplicándose.
- Sesgos conocidos y comportamiento idiomático: no disponibles; el modelo no procesa lenguaje natural generalista ni cadenas de texto, sino instrucciones cortas de tarea con nombres de objeto.
- Dependencia de scripts concretos del proyecto VLA-Safety (no estándar en pipelines); no hay integración estándar con frameworks de inferencia de texto.
- Sin datos de benchmarks ni cifras de rendimiento, por lo que no se puede evaluar objetivamente su calidad frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_TrackA_240steps-pro_6000
- Adaptador base (ACT 8.000 pasos): https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000/tree/ff4fcd3d357403ffb8738e86bc1e86f01071db3d
- Pesos base y estadísticas de normalización: https://huggingface.co/ms-ms-kim/vla-model-3object-v11/tree/5c49fd05a51c283a544cca16d4b94aa878815577/base/pi05_libero_pytorch
- Dataset v11: https://huggingface.co/datasets/ms-ms-kim/vla-dataset-3object-v11/tree/66fa4fff99573301cf52029f0292c99758b8b181
- Archivo de investigación (dataset con rutas de entrenamiento): https://huggingface.co/datasets/ms-ms-kim/vla-safety-pro6000-b200-20261228
