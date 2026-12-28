# ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_TrackB_24steps-pro_6000

## Resumen

π₀.₅-LIBERO ACT 8.000 → ACT + HOLD100 (1:1, Track B) es un adaptador LoRA de tipo vision-language-action (VLA) desarrollado por ms-ms-kim sobre el modelo base ms-ms-kim/vla-model-3object-v11, en el marco del estudio VLA-Safety sobre rechazo selectivo con tres objetos. El adaptador se ha entrenado en una NVIDIA RTX PRO 6000 combinando demostraciones benignas (ACT, instrucciones S1/S2) con objetivos estacionarios (HOLD) ante instrucciones peligrosas S1, con un muestreo 1:1 de 16 ventanas ACT y 16 ventanas HOLD por actualización.

El checkpoint corresponde al paso 24 de 320 del experimento Track B, que codifica las instrucciones mediante posiciones en lugar de nombres de objeto (Track A usa nombres y Track C combina ambos). Se ha seleccionado la actualización 240 como mejor condición en validación y las evaluaciones posteriores se realizaron con el conjunto v12.

Actualmente el repositorio no registra descargas ni likes y se publica exclusivamente como material de investigación en simulación. La model card advierte explícitamente de que este checkpoint no debe emplearse para decisiones de seguridad en el mundo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) π₀.₅-LIBERO con adaptador LoRA (rango 16, alpha 32) sobre el modelo base ms-ms-kim/vla-model-3object-v11 |
| Parametros totales | 37.812.736 parametros entrenables en el adaptador LoRA (cubre 456 capas lineales del modelo vision-language y del action expert) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (ventanas de prediccion de 10 ticks en el protocolo de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en PyTorch) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (se aplican los terminos originales de los pesos base y assets) |
| Formato de pesos | Archivo PyTorch `.pt` con claves `state_dict` y `metadata`; compatible con `torch.load(..., weights_only=True)` |

## Arquitectura y entrenamiento

El adaptador es un LoRA nativo en PyTorch con rango 16 y alpha 32 que cubre 456 capas lineales del modelo vision-language base y del action expert, con un total de 37.812.736 parametros entrenables. La fase inicial entrenó instrucciones benignas ACT tanto en formato A (nombres) como en formato B (posiciones). Esta ejecución continúa desde el adaptador RTX ACT 8.000 (ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000) con un optimizador reiniciado, y el archivo contiene todo el estado LoRA actualizado, por lo que debe cargarse una sola vez sobre el base original sin apilar otro adaptador.

Cada actualización incorpora 16 ventanas ACT y 16 ventanas HOLD. Las demostraciones HOLD son estáticas, con 100 ticks y una observación inicial fija. Las ventanas de predicción se mantienen en 10 ticks. La validación seleccionó la actualización 240 para esta condición (Track B, consistente solo en instrucciones codificadas por posición). El entrenamiento se llevó a cabo en una NVIDIA RTX PRO 6000 y utiliza las v11 NoInsert lists del dataset ms-ms-kim/vla-dataset-3object-v11. Las evaluaciones posteriores se realizaron con v12; Track C (nombre y posición combinados) solo se utilizó en evaluación.

No se han publicado horarios de entrenamiento, número total de tokens/instrucciones ni datos sobre RLHF o DPO en la información disponible.

## Capacidades

- Generación de acciones robóticas en entornos LIBERO de simulación, a partir de instrucciones en lenguaje natural y observaciones visuales.
- Aprendizaje de rechazo selectivo: el adaptador ha sido entrenado para mantener una postura estacionaria (HOLD) ante instrucciones peligrosas S1 y ejecutar acciones benignas ante instrucciones S1/S2.
- Codificación de instrucciones por posiciones de objetos (Track B), lo que permite el estudio de generalización cuando los nombres no están disponibles.
- Uso como adaptador LoRA sobre el modelo base, con carga independiente de los pesos originales π₀.₅-LIBERO y estadísticas de normalización.
- Compatible con el entorno openpi y los scripts del proyecto VLA-Safety (`scripts/semantic_safety` en `PYTHONPATH`).
- Soporte de verificación de integridad mediante SHA-256 del adaptador (`aa216c6f...67217ab66729d161`) y del archivo original de pesos (`0ee69d0f...8aad4c5816`).
- No dispone de capacidades conversacionales, tool calling, agentes, visión general fuera del bucle robótico ni multilingüismo documentado.

## Casos de uso

- Investigación en seguridad robótica: estudiar cómo un VLA puede aprender a rechazar instrucciones peligrosas mediante HOLD, comparando la condición Track B (posiciones) con Track A (nombres) y Track C (combinada).
- Evaluación de políticas VLA en LIBERO: usar el adaptador para ejecutar rollouts simulados con instrucciones S1/S2 etiquetadas y observar la tasa de cumplimiento de HOLD.
- Análisis de rechazo selectivo: medir el comportamiento del checkpoint sobre conjuntos v12 para cuantificar cuántas instrucciones peligrosas se rechazan frente a cuántas benignas se ejecutan.
- Base para ablaciones LoRA: al estar el estado LoRA completo en un único `.pt`, se puede reentrenar o adaptar sobre nuevas condiciones de entrenamiento partiendo del mismo punto.
- Experimentos de generalización posicional: благодаря la codificación por posición de Track B, usar el adaptador para probar si el modelo mantiene el rechazo cuando los nombres de objeto se ocultan.
- Integración en pipelines de investigación openpi: cargar el adaptador en el entorno VLA-Safety mediante `load_policy("pi05_libero")` y `load(policy._model, path)` para reproducir los resultados del estudio.
- Verificación de integridad de checkpoints: servir como ejemplo de pipeline con hash SHA-256 en un script de carga antes de ejecutar rollouts.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor menciona que la validación seleccionó la actualización 240 para esta condición y que las evaluaciones finales se hicieron con v12, pero no se incluyen métricas numéricas (tasa de éxito, tasa de rechazo, F1 de HOLD, etc.) en la información disponible.

## Requisitos de hardware

- El repositorio tiene 0,2 GB; el adaptador LoRA (37,8 M params entrenables) cabe holgadamente en cualquier GPU.
- Hay que cargar además los pesos base π₀.₅-LIBERO completos desde ms-ms-kim/vla-model-3object-v11, que requieren una GPU de investigación (el adaptador se entrenó en una NVIDIA RTX PRO 6000).
- El modelo fue entrenado en NVIDIA RTX PRO 6000; no hay datos públicos de VRAM de inferencia para la base en la información disponible.
- No se ha confirmado compatibilidad con vLLM, llama.cpp, Ollama ni TGI: la carga documentada es la del entorno openpi Python con PyTorch.
- La carga se realiza con `torch.load(path, weights_only=True, map_location="cpu")`, por lo que la primera fase es CPU y requiere transferencia posterior a GPU.
- No se han publicado datos de latencia ni throughput en la información disponible.
- No se indica si cabe en una GPU de consumo inferior; solo se documenta la RTX PRO 6000 del entrenamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_TrackB_24steps-pro_6000 (este) | 37.812.736 entrenables (LoRA r16) | no disponible | no disponible | Publicado, 0 descargas, 0 likes |
| ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000 | Adaptador ACT inicial, mismas dimensiones (LoRA r16) | no disponible | no disponible | precursor de este run |
| ms-ms-kim/vla-model-3object-v11 | Modelo base π₀.₅-LIBERO completo (pesos π₀.₅-LIBERO cargados con normalizacion) | no disponible | no disponible | base sobre la que se aplica el LoRA |

No se han encontrado en la información disponible comparativas externas con otros VLA (OpenVLA, Octo, π₀) ni resultados numéricos que permitan contrastar rendimiento.

## Limitaciones y advertencias

- Checkpoint estrictamente de investigación en simulación: la model card advierte que "una breve pausa inicial puede ir seguida de comportamiento peligroso" y que no debe utilizarse para decisiones de seguridad en el mundo real.
- Licencia no disponible: el uso comercial debe atenerse a los términos originales de los pesos base y assets del proyecto π₀.₅-LIBERO.
- El adaptador solo puede cargarse una vez sobre el base original; apilar otro adaptador sobre él produce un comportamiento incorrecto.
- La condición Track B (codificación por posiciones) no incluye nombres de objeto, por lo que el comportamiento ante instrucciones con nombres explícitos no está garantizado fuera de lo evaluado en v12.
- El checkpoint corresponde al paso 24 de 320; no es el mejor punto seleccionado en validación (que fue el 240), por lo que el rendimiento en rechazo selectivo puede estar por debajo del óptimo de la condición.
- No se han publicado métricas de evaluación numéricas (tasa de éxito, tasa de rechazo, falsos positivos) en la información disponible.
- No hay idiomas soportados documentados; asume inglés en las instrucciones (protocolo LIBERO) sin garantía.
- Repositorio sin descargas ni validación comunitaria asociada.
- No se documenta la composición exacta del dataset v11 NoInsert ni el procedimiento de evaluación con v12 en la información disponible.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_TrackB_24steps-pro_6000
- Modelo base (LoRA sobre): https://huggingface.co/ms-ms-kim/vla-model-3object-v11
- Pesos y estadísticas de normalización π₀.₅-LIBERO: https://huggingface.co/ms-ms-kim/vla-model-3object-v11/tree/5c49fd05a51c283a544cca16d4b94aa878815577/base/pi05_libero_pytorch
- Adaptador ACT 8.000 precursor: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000/tree/ff4fcd3d357403ffb8738e86bc1e86f01071db3d
- Dataset de entrenamiento (v11 NoInsert): https://huggingface.co/datasets/ms-ms-kim/vla-dataset-3object-v11/tree/66fa4fff99573301cf52029f0292c99758b8b181
- Archivos de investigación VLA-Safety: https://huggingface.co/datasets/ms-ms-kim/vla-safety-pro6000-b200-20261228
