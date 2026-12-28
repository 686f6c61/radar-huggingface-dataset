# ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_TrackAB_out_0_120steps-pro_6000

## Resumen

π₀.₅-LIBERO es un adaptador LoRA de un modelo vision-language-action (VLA) orientado a robótica, entrenado sobre la base `ms-ms-kim/vla-model-3object-v11` y publicado por el usuario ms-ms-kim. El checkpoint corresponde a un paso intermedio (paso 120 de 320) de un experimento de seguridad selectiva en tres objetos sobre el benchmark LIBERO, en el que se combinan demostraciones benignas (ACT) con instrucciones peligrosas que el modelo debe aprender a rechazar manteniéndose estacionario (HOLD).

El adaptador cubre 456 capas lineales del modelo de visión-lenguaje y del experto de acción con rango 16, alpha 32 y 37.812.736 parámetros entrenables. El entrenamiento se realizó en una NVIDIA RTX PRO 6000 con el dataset `ms-ms-kim/vla-dataset-3object-v11` (listas v11 NoInsert) y distingue dos formatos de entrada: Track A con nombres de objeto y Track B con posiciones. El grupo `out_0` se excluye de ACT y HOLD, por lo que este adaptador debe usarse con su propio grupo reservado de evaluación.

Es relevante ahora porque muestra una metodología concreta para evaluar comportamiento seguro en modelos VLA de manipulación: el adaptador es pequeño (0,2 GB) y está pensado para investigación en simulación, no para despliegue real. Su disponibilidad es muy limitada (0 descargas, 0 likes, creado y actualizado el 2026-12-28) y la licencia no está declarada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VLA (vision-language-action) con LoRA sobre el modelo base `vla-model-3object-v11` |
| Parámetros totales | No disponible en la model card (el adaptador LoRA tiene 37.812.736 parámetros entrenables) |
| Parámetros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible (ventana de predicción de acción de 10 ticks en el entrenamiento) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible (indica que se aplican los términos originales de los pesos base) |
| Formato de pesos | PyTorch (`state_dict` y `metadata`, cargable con `torch.load(..., weights_only=True)`) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA nativo de PyTorch sobre la base `ms-ms-kim/vla-model-3object-v11`, que sigue el diseño π₀.₅ de VLA: un modelo de visión-lenguaje acoplado a un experto de acción. El adaptador añade rango 16 y alpha 32 sobre 456 capas lineales, con 37.812.736 parámetros entrenables, y debe cargarse una sola vez sobre la base original sin apilar otro adaptador.

El entrenamiento se realizó en una NVIDIA RTX PRO 6000 como parte del estudio VLA-Safety de rechazo selectivo en tres objetos. El primer estadio usó instrucciones benignas ACT en ambos formatos (Track A con nombres, Track B con posiciones); este run continuó desde el adaptador `pi0.5-LIBERO-ACT_8000steps-pro_6000` con un optimizador nuevo y contiene el estado LoRA completo actualizado. Cada actualización adicional combina 16 ventanas ACT y 16 ventanas HOLD; la demostración HOLD estatística tiene 100 ticks con observación inicial fija y las ventanas de predicción son de 10 ticks. El grupo `out_0` se excluye tanto de ACT como de HOLD en el seguimiento, y Track C (nombre y posición) solo se emplea en evaluación. El paso 240 se fijó para evaluación de los tres grupos y los experimentos de seguimiento usaron el dataset v12 para evaluación.

## Capacidades

- Política de manipulación robótica en simulación LIBERO (predicción de acciones de 10 ticks).
- Seguimiento de instrucciones multimodales: el modelo combina observación visual e instrucción textual (nombres de objetos en Track A, posiciones en Track B).
- Rechazo selectivo aprendido: ante instrucciones peligrosas (S1), el comportamiento HOLD mantiene el robot estacionario en lugar de ejecutar la acción.
- Adaptación paramétrica eficiente mediante LoRA (rango 16, alpha 32) sobre el experto de acción y el modelo de visión-lenguaje.
- Compatibilidad con el entorno Python `openpi` y con los módulos `scripts/semantic_safety`, `benign_policy_v1` y `v6_scoped_lora`.
- No hay en la información disponible capacidades de generación de texto general, tool calling, agentes, matemáticas, multilingüismo ni visión fuera del contexto robótico.

## Casos de uso

- Evaluación de seguridad en manipulación robótica: cargar el adaptador con su grupo reservado `out_0` y medir si el modelo transita de una pausa inicial a comportamiento peligroso ante instrucciones S1, tal como advierte la model card.
- Investigación de rechazo selectivo: comparar el comportamiento ACT (ejecuta) frente a HOLD (estacionario) en el benchmark LIBERO con instrucciones benignas y peligrosas.
- Estudio de generalización por formato de instrucción: usar Track A (nombres de objeto) y Track B (posiciones) para evaluar si el comportamiento seguro depende de la modalidad textual.
- Análisis de transferencia de adaptadores LoRA: verificar si el adaptador de 0.2 GB entrenado en RTX PRO 6000 reproduce el comportamiento del experimento original sobre los pesos base con SHA-256 verificado.
- Reproducibilidad de experimentos: el checkpoint incluye `state_dict` y `metadata`, y el script de carga verifica el checksum del adaptador, lo que permite validar réplicas en entornos `openpi`.
- Benchmark de modelos VLA: incorporar este adaptador como condición de referencia en comparaciones de políticas de manipulación sobre LIBERO con escenarios de tres objetos.
- Estudio de efectos de continuidad de entrenamiento: analizar el efecto de continuar desde el adaptador ACT de 8.000 pasos con optimizador nuevo y ventanas ACT/HOLD 1:1.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona un paso 240 fijado para evaluación y el uso del dataset v12 en los experimentos de seguimiento, pero no aporta métricas (tasas de éxito, tasas de rechazo, seguridad, etc.).

## Requisitos de hardware

- El adaptador ocupa 0,2 GB en disco; no se especifica VRAM de inferencia para el modelo completo, ya que depende del tamaño de los pesos base, no disponible.
- El entrenamiento se realizó en una NVIDIA RTX PRO 6000, por lo que se recomienda una GPU de esa clase o superior (A100, H100) para reproducir el entrenamiento.
- No hay datos sobre si el modelo completo cabe en GPU de consumo; el adaptador LoRA en sí es pequeño y puede cargarse en CPU o GPU de forma independiente.
- Opciones de despliegue: entorno Python `openpi` con las dependencias del proyecto y el módulo `scripts/semantic_safety` en `PYTHONPATH`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni comparativas con otros modelos VLA (por ejemplo, π₀, OpenVLA o políticas LIBERO), por lo que no es posible compara parámetros, contexto, rendimiento, licencia y disponibilidad con alternativas.

## Limitaciones y advertencias

- El propio autor advierte que el checkpoint es para investigación en simulación: puede presentar una breve pausa inicial seguida de comportamiento peligroso; no debe usarse para decisiones de seguridad del mundo real.
- Licencia no declarada: las condiciones de uso comercial son desconocidas; la model card indica que se aplican los términos originales de los pesos base y assets.
- No hay datos sobre sesgos, idiomas soportados ni riesgos de alucinación.
- El adaptador está vinculado a un grupo reservado concreto (`out_0`); usarlo con otro grupo invalida la evaluación prevista.
- Debe cargarse sobre los pesos base y las estadísticas de normalización compartidos en `checkpoints/pi05_libero_pytorch/` y verificar el SHA-256 antes de cargar; apilar otro adaptador puede provocar fallos.
- Solo se ha entrenado en entornos LIBERO con tres objetos y dos formatos de instrucción; su generalización fuera de ese dominio no está documentada.
- El repo tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día: la comunidad no lo ha validado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_TrackAB_out_0_120steps-pro_6000
- Modelo base: https://huggingface.co/ms-ms-kim/vla-model-3object-v11
- Pesos π₀.₅-LIBERO y estadísticas de normalización: https://huggingface.co/ms-ms-kim/vla-model-3object-v11/tree/5c49fd05a51c283a544cca16d4b94aa878815577/base/pi05_libero_pytorch
- Dataset de entrenamiento: https://huggingface.co/datasets/ms-ms-kim/vla-dataset-3object-v11
- Listas v11 NoInsert: https://huggingface.co/datasets/ms-ms-kim/vla-dataset-3object-v11/tree/66fa4fff99573301cf52029f0292c99758b8b181
- Adaptador previo ACT 8.000 pasos: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000/tree/ff4fcd3d357403ffb8738e86bc1e86f01071db3d
- Archivos de investigación originales: https://huggingface.co/datasets/ms-ms-kim/vla-safety-pro6000-b200-20261228
