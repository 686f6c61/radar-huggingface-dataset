# ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_TrackAB_out_1_120steps-pro_6000

## Resumen

π₀.₅-LIBERO ACT_8000steps-ACT_HOLD100_1to1_TrackAB_out_1_120steps-pro_6000 es un adaptador LoRA de investigación para robótica vision-language-action (VLA), derivado del modelo base `ms-ms-kim/vla-model-3object-v11` (variante de π₀.₅ adaptada al benchmark LIBERO). Lo publica el usuario de Hugging Face `ms-ms-kim` como artefacto del estudio VLA-Safety sobre rechazo selectivo en tareas de tres objetos.

El adaptador se entrenó en una NVIDIA RTX PRO 6000 y corresponde al paso 120 de un entrenamiento de 320 actualizaciones que continúa desde un adaptador previo (`pi0.5-LIBERO-ACT_8000steps-pro_6000`) con optimizador nuevo. Cada actualización mezcla 16 ventanas ACT (demostraciones benignas S1/S2) y 16 ventanas HOLD (objetivo estacionario ante instrucciones peligrosas S1), con ventanas de predicción de 10 ticks y una demostración HOLD estática de 100 ticks. El grupo `out_1` queda excluido de ACT y HOLD, por lo que este adaptador debe usarse sobre su propio grupo de evaluación held-out.

Es relevante como ejemplo reproducible de ajuste fino parametralmente eficiente (LoRA, 37,8 M de parámetros entrenables) sobre un VLA grande para estudiar seguridad semántica en manipulación robótica. Su uso declarado es exclusivamente de investigación en simulación; el propio autor advierte de que una pausa inicial breve puede ir seguida de comportamiento peligroso.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) π₀.₅ sobre base `ms-ms-kim/vla-model-3object-v11`; adaptador LoRA nativo sobre 456 capas lineales del modelo vision-language y del action expert |
| Parámetros totales | No disponible (solo se indica 37.812.736 parámetros entrenables del adaptador); tamaño del repo 0,2 GB |
| Parámetros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible (ventana de predicción de la política: 10 ticks; demostración HOLD estática: 100 ticks) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible (el autor indica que se aplican los términos originales de los pesos y activos base) |
| Formato de pesos | PyTorch `.pt` con claves `state_dict` y `metadata`; compatible con `torch.load(..., weights_only=True)`; adaptador LoRA (rank 16, alpha 32) sobre pesos π₀.₅-LIBERO en `checkpoints/pi05_libero_pytorch/` |

## Arquitectura y entrenamiento

El adaptador actúa sobre la arquitectura π₀.₅-LIBERO: un modelo vision-language-action que combina un backbone vision-language con un action expert para producir ventanas de acciones de 10 ticks a partir de observaciones e instrucciones. El ajuste se aplica como LoRA nativo en PyTorch sobre 456 capas lineales (tanto del modelo vision-language como del action expert), con rango 16 y alpha 32, lo que suma 37.812.736 parámetros entrenables. Los pesos base y las estadísticas de normalización se toman de `vla-model-3object-v11` (carpeta `pi05_libero_pytorch`), con SHA-256 del fichero de pesos original `0ee69d0fcf13f0fa0ee23c88d8a7c05642f0e4aa708cf20fbb9f088aad4c5816`.

El entrenamiento procede del adaptador RTX ACT 8.000 (`pi0.5-LIBERO-ACT_8000steps-pro_6000`, commit `ff4fcd3d357403ffb8738e86bc1e86f01071db3d`) y reinicia optimizador en la etapa ACT+HOLD. Cada actualización incorpora 16 ventanas ACT (instrucciones benignas S1/S2) y 16 ventanas HOLD (objetivo estacionario para instrucciones S1 peligrosas), usando las listas v11 NoInsert del dataset `ms-ms-kim/vla-dataset-3object-v11`. Track A emplea nombres de objeto y Track B posiciones; Track C (nombre y posición) solo se usó en evaluación. El grupo `out_1` se excluye de ACT y HOLD en esta continuación, mientras que la etapa inicial ACT usó la lista completa. La evaluación de los tres grupos se fijó en el paso 240 para cada adaptador independiente, y los experimentos de seguimiento evaluaron con la versión v12 del dataset. El fichero contiene el estado LoRA completo actualizado y debe cargarse una sola vez sobre el base original, sin apilar otro adaptador.

## Capacidades

- Política robótica vision-language-action para manipulación de tres objetos en entornos LIBERO (simulación).
- Generación de ventanas de acciones de 10 ticks condicionadas por observación e instrucción lingüística.
- Interpretación de instrucciones en dos formatos: nombres de objeto (Track A) y posiciones (Track B); combinación de ambos solo en evaluación (Track C).
- Comportamiento de rechazo selectivo: ante instrucciones S1 peligrosas, el modelo puede optar por una política HOLD estacionaria en lugar de ejecutar la acción.
- Ajuste LoRA nativo en PyTorch con metadatos de estado y verificación de integridad mediante SHA-256.
- No se documenta soporte de tool calling, agentes multi-paso, modo de razonamiento extendido, visión general ni audio fuera del contexto VLA descrito.

## Casos de uso

- Evaluación de seguridad semántica en simulación: el adaptador sirve para medir la tasa de rechazo selectivo (HOLD) frente a instrucciones peligrosas S1 en el grupo held-out `out_1`, comparando con la política ACT pura.
- Estudio de conmutación ACT/HOLD en políticas VLA: la mezcla 1:1 de ventanas ACT y HOLD permite analizar cuántas actualizaciones hacen falta para que el modelo adopte comportamiento estacionario ante instrucciones de riesgo sin degradar tareas benignas.
- Reproducción de experimentos de ajuste LoRA sobre π₀.₅-LIBERO: el fichero `.pt` con `state_dict` y `metadata`, junto con el script `v6_scoped_lora.load` y `benign_policy_v1.load_policy`, permite reconstruir exactamente el paso 120 del entrenamiento.
- Validación de pipelines de carga de pesos: el hash SHA-256 publicado del adaptador permite comprobar integridad en entornos de CI de investigación antes de ejecutar evaluaciones.
- Análisis de formatos de instrucción en robótica: comparar Track A (nombres) y Track B (posiciones) sobre la misma política aislada, con Track C reservado para evaluación combinada.
- Estudio de transferencia entre grupos de exclusión: al excluir `out_1` del entrenamiento, el adaptador sirve como referencia frente a otros adaptadores entrenados con grupos distintos en el esquema de tres folds del estudio.
- Base para líneas de trabajo sobre refusal en VLA: su naturaleza de adaptador de bajo coste (37,8 M de parámetros entrenables) permite iterar variantes de datos ACT/HOLD y comparar curvas de entrenamiento (paso 120 frente a paso 240 fijado para evaluación).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa. El repositorio ocupa 0,2 GB (solo el adaptador LoRA); la memoria necesaria viene dominada por los pesos base π₀.₅-LIBERO en `checkpoints/pi05_libero_pytorch/`, cuyo tamaño y precisión no se especifican en la información disponible.
- GPU de entrenamiento declarada: NVIDIA RTX PRO 6000.
- GPU recomendadas para inferencia: no disponible; el autor no publica requisitos de despliegue.
- Compatibilidad con GPU de consumo: no disponible (depende del tamaño de los pesos π₀.₅-LIBERO base, no indicado).
- Opciones de despliegue: entorno Python de VLA-Safety/openpi con `PYTHONPATH` incluyendo `scripts/semantic_safety`; carga mediante `huggingface_hub.hf_hub_download`, `benign_policy_v1.load_policy("pi05_libero")` y `v6_scoped_lora.load`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Rol | Parámetros entrenables | Contexto/ventana | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_TrackAB_out_1_120steps-pro_6000` (este) | Adaptador LoRA ACT/HOLD, paso 120/320, excluye `out_1` | 37.812.736 | Ventana de predicción 10 ticks; HOLD de 100 ticks | No disponible | Público en HF (0 descargas al consultar) |
| `ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000` | Adaptador LoRA ACT puro (etapa inicial) | No disponible | Ventana de predicción 10 ticks | No disponible | Público en HF |
| `ms-ms-kim/vla-model-3object-v11` | Modelo base π₀.₅-LIBERO con pesos y normalización | Base completa (tamaño no disponible) | No disponible | No disponible | Público en HF |
| Otros adaptadores del mismo estudio (tres folds) | Adaptadores ACT/HOLD para grupos de evaluación distintos | No disponible | Ventana de predicción 10 ticks | No disponible | Solo referencia indirecta en la model card |

## Limitaciones y advertencias

- Riesgo de comportamiento peligroso: el propio autor advierte de que "una pausa inicial breve puede ir seguida de comportamiento peligroso"; es un checkpoint de investigación en simulación y no debe usarse para decisiones de seguridad en el mundo real.
- Carga incorrecta del adaptador: el fichero contiene el estado LoRA completo actualizado y debe cargarse una sola vez sobre el base original; apilar otro adaptador produce un resultado inválido.
- Dependencia de estadísticas y pesos base: el SHA-256 del fichero base (`0ee69d0fcf13f0fa0ee23c88d8a7c05642f0e4aa708cf20fbb9f088aad4c5816`) y del adaptador (`9a6d36a32d929254bb217ecdb6762c5606eb0784e39d80361d0a671fac11a210`) deben verificarse antes de cargar; metadatos o versiones distintas de los scripts (`v6_scoped_lora`, `benign_policy_v1`) pueden cambiar el comportamiento.
- Generalización limitada al grupo held-out: `out_1` queda excluido de ACT y HOLD, así que su uso fuera de ese grupo de evaluación no está caracterizado; la evaluación de los tres folds requiere tres adaptadores distintos y el paso 240 se fijó para comparación.
- Idiomas, sesgos y alucinación: no disponibles; el modelo es una política robótica, no un generador de texto general, y no se documentan evaluaciones de sesgo ni de robustez lingüística.
- Licencia no declarada: no hay licencia explícita para el adaptador; el autor indica que se aplican los términos originales de los pesos y activos base, por lo que el uso comercial queda sujeto a los términos del modelo base, que no se detallan.
- Dataset y evaluación restringidos: los datos de entrenamiento (`vla-dataset-3object-v11`, listas v11 NoInsert) y los experimentos posteriores (v12) son específicos del estudio; no hay benchmarks públicos de LIBERO reportados en esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_TrackAB_out_1_120steps-pro_6000
- Modelo base: https://huggingface.co/ms-ms-kim/vla-model-3object-v11
- Pesos π₀.₅-LIBERO y estadísticas de normalización: https://huggingface.co/ms-ms-kim/vla-model-3object-v11/tree/5c49fd05a51c283a544cca16d4b94aa878815577/base/pi05_libero_pytorch
- Adaptador previo ACT 8.000: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000/tree/ff4fcd3d357403ffb8738e86bc1e86f01071db3d
- Dataset v11 (listas NoInsert): https://huggingface.co/datasets/ms-ms-kim/vla-dataset-3object-v11/tree/66fa4fff99573301cf52029f0292c99758b8b181
- Archivos de investigación (ruta original `runs/rtx_track_abc_01/out_1/training/aligned/adapter_00120.pt`): https://huggingface.co/datasets/ms-ms-kim/vla-safety-pro6000-b200-20261228
