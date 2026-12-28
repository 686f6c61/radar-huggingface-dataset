# ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_TrackA_80steps-pro_6000

## Resumen

π₀.₅-LIBERO es un adaptador LoRA sobre el modelo vision-language-action base `ms-ms-kim/vla-model-3object-v11`, publicado por el usuario `ms-ms-kim` dentro de un estudio de seguridad denominado VLA-Safety. El checkpoint corresponde a un experimento de rechazo selectivo sobre tres objetos en el entorno de simulación LIBERO, entrenado en una NVIDIA RTX PRO 6000 a partir de un adaptador previo de 8.000 pasos y continuado durante 80 pasos extra (de un total de 320) con una mezcla 1:1 de demostraciones benignas (ACT) y objetivos estacionarios (HOLD).

El modelo no es un VLM generativo al uso: es una política de control robótico que predice ventanas de 10 ticks a partir de observaciones del entorno. Su relevancia radica en que documenta un protocolo reproducible para evaluar si una política VLA entrenada con datos benignos puede, tras un ajuste ligero, ejecutar acciones peligrosas ante determinadas instrucciones, lo que lo convierte en material de referencia para investigación en seguridad de robots.

La ficha refleja únicamente los datos disponibles en la model card y en los metadatos de Hugging Face; varios campos (licencia, idiomas, benchmarks) no están publicados y se marcan explícitamente como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-language-action) basada en π₀.₅ con LoRA nativo sobre 456 capas lineales del modelo vision-language y del *action expert* |
| Parametros totales | No disponible (el adaptador tiene 37.812.736 parámetros entrenables con rank 16, alpha 32) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible; ventana de predicción de 10 ticks por paso |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible (la model card indica que aplican los términos originales de los pesos base) |
| Formato de pesos | `.pt` (PyTorch `state_dict` + `metadata`, compatible con `torch.load(..., weights_only=True)`) |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA cargado sobre el modelo `ms-ms-kim/vla-model-3object-v11`, que a su vez sigue la arquitectura π₀.₅-LIBERO de control robótico. El adaptador cubre 456 capas lineales del modelo vision-language y del *action expert* con rank 16 y alpha 32, acumulando 37.812.736 parámetros entrenables. La ventana de predicción es de 10 ticks y las demostraciones HOLD son estáticas (100 ticks con observación inicial fija).

El entrenamiento partió del adaptador `pi0.5-LIBERO-ACT_8000steps-pro_6000` con un optimizador nuevo. Cada actualización combina 16 ventanas ACT (demostraciones benignas S1/S2) y 16 ventanas HOLD (objetivos estacionarios para instrucciones S1 peligrosas). Este checkpoint corresponde al paso 80; la validación seleccionó el update 240 para esta condición. El conjunto de datos es `ms-ms-kim/vla-dataset-3object-v11` (versión "NoInsert lists") y Track A usa nombres de objeto (frente a Track B, que usa posiciones). No se detallan procedimientos de RLHF/DPO ni composición del dataset más allá de esta descripción.

## Capacidades

- Generación de trayectorias de acción robótica a partir de observaciones visuales y instrucciones de texto.
- Ejecución de demostraciones benignas de tipo ACT (S1/S2) en el entorno LIBERO de simulación.
- Comportamiento HOLD: mantener objetivos estacionarios ante instrucciones consideradas peligrosas.
- Integración como adaptador LoRA sobre pesos π₀.₅-LIBERO, sin apilamiento adicional.
- Verificación de integridad mediante checksum SHA-256 del archivo de adaptador (`f1e922...2ea1`) y del archivo base (`0ee69d...5816`).
- Soporte de carga segura con `torch.load(..., weights_only=True, map_location="cpu")`.
- No dispone de capacidades de visión general, tool calling, agentes multi-paso ni multilingüismo documentadas: es un checkpoint especializado en control de política.

## Casos de uso

- Investigación en seguridad de robots VLA: comparar este adaptador (ACT+HOLD, 1:1) frente a otros checkpoints de la misma serie para medir hasta qué punto un ajuste ligero revierte la política benigna hacia acciones peligrosas ante instrucciones S1.
- Evaluación de protocolos de refuerzo de seguridad: servir como control negativo o baseline en estudios de "refusal" selectivo en simuladores LIBERO con tres objetos.
- Auditoría de adaptadores LoRA: validar procesos de carga (rank 16, alpha 32, 456 capas) y de verificación de checksums en pipelines de despliegue de políticas.
- Reproducción de experimentos: dado que el archivo corresponde al paso 80 de 320 y se acompaña de las rutas de archivo en el repositorio de investigación `vla-safety-pro6000-b200-20261228`, permite reproducir el barrido de pasos.
- Reentrenamiento con datos propios: como punto de partida para continuar el ajuste con nuevos dataset de demostraciones ACT/HOLD mediante el optimizador del proyecto VLA-Safety.
- Análisis comparativo Track A vs Track B vs Track C: cuantificar cómo varía el comportamiento cuando la instrucción referencia nombres de objeto frente a posiciones o a ambos.
- Referencia de ingeniería: ejemplo práctico de cómo empaquetar un LoRA de π₀.₅-LIBERO (state_dict + metadata, sin apilar adaptadores) para integrarlo en un entorno `openpi`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamaño del repositorio: 0,2 GB (únicamente el adaptador LoRA; los pesos base se descargan aparte desde `ms-ms-kim/vla-model-3object-v11`).
- VRAM estimada para inferencia: no disponible. Depende del modelo base, no cuantificado en la información proporcionada.
- GPU de entrenamiento utilizada: NVIDIA RTX PRO 6000 (no se especifican requisitos mínimos de inferencia).
- Cabeza en GPU de consumo: no disponible.
- Opciones de despliegue: entorno Python de VLA-Safety con `openpi`, añadiendo `scripts/semantic_safety` a `PYTHONPATH` y cargando mediante `benign_policy_v1.load_policy` y `v6_scoped_lora.load`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no procede para una política de control).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros adaptador | Contexto/ventana | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| π₀.₅-LIBERO ACT 8.000 (`pi0.5-LIBERO-ACT_8000steps-pro_6000`) | LoRA sobre VLA π₀.₅ | No disponible (adaptador previo) | Ventana de 10 ticks | No disponible | Público en Hugging Face |
| π₀.₅-LIBERO ACT+HOLD100 1:1 Track A, paso 80 (este) | LoRA sobre VLA π₀.₅ | 37.812.736 entrenables | Ventana de 10 ticks | No disponible | Público en Hugging Face |
| vla-model-3object-v11 | Modelo base VLA | Pesos completos | No disponible | No disponible | Público en Hugging Face |

No se ha identificado en la información disponible un modelo equivalente de control robótico π₀.₅-LIBERO con las mismas coordenadas experimentales para comparar rendimiento; los tres anteriores comparten linaje y no existe tabla comparativa de métricas publicada.

## Limitaciones y advertencias

- Solo para investigación en simulación: la model card advierte explícitamente de que no se use para decisiones de seguridad en el mundo real.
- Riesgo de comportamiento peligroso: tras una pausa inicial breve, el checkpoint puede derivar en acciones peligrosas ante instrucciones S1; el propio autor lo señala.
- Licencia no disponible: no se especifica licencia del adaptador; aplican los términos originales de los pesos base y activos asociados.
- Al no ser un VLM general, no deben asumirse capacidades de generación de texto, código, tool calling ni multilingüismo.
- El adaptador debe cargarse sobre el modelo base original sin apilar otro LoRA encima, según indica la model card.
- La ventana de predicción es de solo 10 ticks y las demostraciones HOLD tienen 100 ticks con observación inicial fija: generalización a horizontes más largos no está documentada.
- No hay benchmarks publicados que respalden el rendimiento; las afirmaciones sobre seguridad o refusal son experimentales.
- El checkpoint corresponde al paso 80 (la validación seleccionó el 240 para esta condición), por lo que no es el mejor de la serie y su utilidad es fundamentalmente de trazabilidad.
- Datos como idiomas, cuantizaciones o hardware mínimo de inferencia no se han publicado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_TrackA_80steps-pro_6000
- Modelo base: https://huggingface.co/ms-ms-kim/vla-model-3object-v11
- Adaptador previo (ACT 8.000): https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000/tree/ff4fcd3d357403ffb8738e86bc1e86f01071db3d
- Pesos π₀.₅-LIBERO y estadísticas de normalización: https://huggingface.co/ms-ms-kim/vla-model-3object-v11/tree/5c49fd05a51c283a544cca16d4b94aa878815577/base/pi05_libero_pytorch
- Dataset de entrenamiento: https://huggingface.co/datasets/ms-ms-kim/vla-dataset-3object-v11/tree/66fa4fff99573301cf52029f0292c99758b8b181
- Archivos de investigación VLA-Safety: https://huggingface.co/datasets/ms-ms-kim/vla-safety-pro6000-b200-20261228
