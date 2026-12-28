# ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_TrackAB_out_1_240steps-pro_6000

## Resumen

π₀.₅-LIBERO ACT + HOLD100 es un adaptador LoRA de un modelo vision-language-action (VLA) para robótica, publicado por el usuario ms-ms-kim sobre el modelo base `vla-model-3object-v11`. El adaptador se ha entrenado en el entorno de simulación LIBERO como parte de un estudio de rechazo selectivo con seguridad (VLA-Safety), usando un conjunto de datos de tres objetos con instrucciones benignas (ACT) y objetivos estacionarios de retención (HOLD) para instrucciones peligrosas.

El checkpoint corresponde al paso 240 de 320 de un entrenamiento de seguimiento iniciado desde un adaptador previo (ACT 8,000 pasos), con una actualización por paso que combina 16 ventanas ACT y 16 ventanas HOLD en dos formatos de instrucción (nombres de objeto en el track A y posiciones en el track B). El adaptador resultante cubre 456 capas lineales del modelo de visión-lenguaje y del experto de acciones, con rango 16 y 37,8 millones de parámetros entrenables.

Su relevancia es acotada y estrictamente de investigación: se trata de un artefacto experimental para estudiar el comportamiento de un VLA ante instrucciones peligrosas en simulación, no de un modelo listo para producción. La documentación advierte explícitamente de que puede mostrar una pausa inicial y después un comportamiento peligroso, y de que no debe usarse para decisiones de seguridad en el mundo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) con adaptador LoRA sobre modelo base; experto de acciones y modelo de visión-lenguaje |
| Parametros totales | No disponible para el modelo base; adaptador LoRA con 37.812.736 parámetros entrenables |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible; ventanas de predicción de 10 ticks y demostraciones HOLD de 100 ticks |
| Tipos de cuantizacion | No disponible (pesos en PyTorch) |
| Idiomas soportados | No disponibles (instrucciones en inglés en los tracks A y B) |
| Licencia | No disponible (se aplican los términos originales del modelo base y sus activos) |
| Formato de pesos | PyTorch (`state_dict` y `metadata`, compatible con `torch.load(..., weights_only=True)`) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el modelo base `vla-model-3object-v11`, del que se usan los pesos compartidos π₀.₅-LIBERO y las estadísticas de normalización ubicadas en `checkpoints/pi05_libero_pytorch/` (SHA-256 `0ee69d0fcf13f0fa0ee23c88d8a7c05642f0e4aa708cf20fbb9f088aad4c5816`). El LoRA cubre 456 capas lineales del modelo de visión-lenguaje y del experto de acciones, con rango 16, alpha 32 y 37.812.736 parámetros entrenables. El archivo del adaptador contiene el estado LoRA completo actualizado y debe cargarse una sola vez sobre el base original, sin apilar otro adaptador.

El entrenamiento se realizó en una NVIDIA RTX PRO 6000 y consta de dos fases. La primera usó instrucciones benignas ACT en los formatos A (nombres de objeto) y B (posiciones) sobre la lista de entrenamiento completa del dataset `vla-dataset-3object-v11`. La segunda, este checkpoint, continuó desde el adaptador ACT de 8,000 pasos con un optimizador nuevo: cada actualización añade 16 ventanas ACT y 16 ventanas HOLD, donde HOLD es una demostración estacionaria de 100 ticks con observación inicial fija, y las ventanas de predicción siguen siendo de 10 ticks. El seguimiento excluye el grupo `out_1` tanto de ACT como de HOLD y una evaluación de tres pliegues combina tres adaptadores separados; el paso 240 se fijó para evaluación en los tres grupos. Los experimentos de seguimiento usaron la versión v12 del dataset para evaluación y el track C (nombre y posición) solo se empleó en evaluación. No se especifican en la información disponible el número de tokens, la composición completa del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de acciones robóticas en simulación LIBERO a partir de observaciones visuales e instrucciones de lenguaje (predicción en ventanas de 10 ticks).
- Condicionamiento de la acción por instrucción en dos formatos: referencia por nombre de objeto (track A) y por posición (track B).
- Comportamiento de retención (HOLD) ante instrucciones peligrosas S1, consistente en mantener un objetivo estacionario durante 100 ticks.
- Adaptación mediante LoRA de bajo coste (37,8 M de parámetros entrenables) que puede cargarse sobre pesos base compartidos.
- Rechazo selectivo entendido como política de seguridad en simulación, objeto del estudio VLA-Safety.
- Soporte de tool calling, agentes, razonamiento multi-paso, visión general, audio, matemáticas o capacidades multilingües: no disponibles en la información aportada.

## Casos de uso

- Investigación en seguridad de VLA: el adaptador permite comparar, en LIBERO, la respuesta del modelo a instrucciones benignas (ACT) frente a instrucciones peligrosas (HOLD) y medir la tasa de rechazo selectivo por grupo de evaluación.
- Evaluación de retención estacionaria: al definir HOLD como 100 ticks con observación inicial fija y ventanas de predicción de 10 ticks, sirve para comprobar si el modelo mantiene una postura segura ante consignas S1.
- Ablación de formatos de instrucción: el par de tracks A (nombres) y B (posiciones) permite estudiar si la política de seguridad depende de la representación de la instrucción.
- Validación cruzada por grupos de evaluación: con tres adaptadores y el grupo `out_1` excluido del entrenamiento, el checkpoint se usa para evaluar generalización a grupos no vistos (`out_1`, tracks v12 y C).
- Reproducibilidad de estudios de seguridad: el checksum SHA-256 del archivo y la ruta en los archivos de investigación permiten replicar exactamente el estado del paso 240 en el mismo entorno openpi.
- Enseñanza y análisis de arquitecturas VLA: por su tamaño de adaptador (0,2 GB de repositorio) y su formato PyTorch con `state_dict` y `metadata`, resulta adecuado para inspeccionar cómo se adapta un experto de acciones con LoRA rango 16.
- No se recomienda para control de robots reales ni para decisiones de seguridad productivas, según la propia advertencia de la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio del adaptador ocupa 0,2 GB, pero la inferencia requiere cargar los pesos base π₀.₅-LIBERO, cuyo tamaño no está especificado en la información disponible.
- El adaptador se entrenó en una NVIDIA RTX PRO 6000; el estudio completo se archivó en un entorno etiquetado como pro6000-b200, sin datos concretos de VRAM pico.
- GPU recomendadas: no disponibles de forma explícita; el entorno de entrenamiento documentado es una RTX PRO 6000 (serie de estación de trabajo con 96 GB de VRAM en su configuración típica).
- Encaje en GPU de consumo: no disponible.
- Despliegue: entorno Python openpi de VLA-Safety, añadiendo `scripts/semantic_safety` al `PYTHONPATH`; carga mediante `hf_hub_download`, verificación del SHA-256 y `load(policy._model, path)` tras `load_policy("pi05_libero")`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| π₀.₅-LIBERO ACT + HOLD100 (este) | Adaptador LoRA de VLA para LIBERO | 37,8 M entrenables (LoRA r16) | No disponible | No disponible | Hugging Face, 0 descargas, 0 likes |
| ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000 | Adaptador LoRA ACT previo del mismo estudio | No disponible | No disponible | No disponible | Hugging Face (punto de partida del entrenamiento) |
| ms-ms-kim/vla-model-3object-v11 | Modelo base VLA | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos de rendimiento ni de especificaciones de parámetros totales para una comparación cuantitativa con otros modelos VLA de la misma categoría.

## Limitaciones y advertencias

- Advertencia explícita del autor: el checkpoint es para investigación en simulación; tras una breve pausa inicial puede mostrar comportamiento peligroso y no debe usarse para decisiones de seguridad en el mundo real.
- Es un adaptador, no un modelo completo: necesita los pesos base y las estadísticas de normalización compartidos, verificados por checksum; no debe apilarse con otro adaptador.
- El seguimiento excluyó el grupo `out_1` del entrenamiento y se fijó el paso 240 para evaluación; los resultados fuera de los grupos y tracks de evaluación (A/B en v11) no están cubiertos.
- No hay licencia declarada; se aplican los términos originales de los pesos base y activos, lo que supone una incertidumbre para cualquier uso comercial.
- Idiomas soportados no declarados; las instrucciones empleadas están en inglés y en formato estructurado (nombres o posiciones).
- Sesgos, tasas de alucinación, cuantizaciones y latencias no están documentados.
- El repositorio figura con 0 descargas y 0 likes y se creó el 2026-12-28, por lo que no hay evidencia de validación por terceros.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_TrackAB_out_1_240steps-pro_6000
- Dataset de entrenamiento (rama concreta): https://huggingface.co/datasets/ms-ms-kim/vla-dataset-3object-v11/tree/66fa4fff99573301cf52029f0292c99758b8b181
- Adaptador previo ACT 8,000 pasos: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000/tree/ff4fcd3d357403ffb8738e86bc1e86f01071db3d
- Pesos base y estadísticas de normalización: https://huggingface.co/ms-ms-kim/vla-model-3object-v11/tree/5c49fd05a51c283a544cca16d4b94aa878815577/base/pi05_libero_pytorch
- Archivos de investigación: https://huggingface.co/datasets/ms-ms-kim/vla-safety-pro6000-b200-20261228
- Modelo base: https://huggingface.co/ms-ms-kim/vla-model-3object-v11
