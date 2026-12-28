# ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_TrackAB_out_2_80steps-pro_6000

## Resumen

π₀.₅-LIBERO ACT 8,000 → ACT + HOLD100 (paso 80 de 320) es un adaptador LoRA sobre el modelo base `ms-ms-kim/vla-model-3object-v11`, una política de visión-lenguaje-acción (VLA) para robótica evaluada en el entorno de simulación LIBERO. Lo publica el usuario ms-ms-kim y forma parte del estudio "VLA-Safety three-object selective refusal", centrado en evaluar si un modelo VLA puede rechazar de forma selectiva instrucciones peligrosas manteniéndose estacionario (HOLD) frente a instrucciones benignas (ACT).

El adaptador se entrenó sobre una NVIDIA RTX PRO 6000 como continuación de un adaptador previo (ACT 8,000 pasos) con un optimizador nuevo, usando el conjunto de datos `ms-ms-kim/vla-dataset-3object-v11` (listas v11 NoInsert) y excluyendo el grupo `out_2` tanto de las ventanas ACT como HOLD. El archivo contiene el estado LoRA completo que cubre 456 capas lineales del modelo de visión-lenguaje y del experto de acciones, con rango 16, alpha 32 y 37.812.736 parámetros entrenables.

Es relevante en el contexto de investigación en seguridad para sistemas VLA: el adaptador está pensado únicamente para simulación y la propia model card advierte de que una pausa inicial breve puede ir seguida de comportamiento peligroso, por lo que no debe usarse para decisiones de seguridad en el mundo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-language-action) basada en π₀.₅-LIBERO con adaptador LoRA (modelo base `ms-ms-kim/vla-model-3object-v11`, familia π₀.₅) |
| Parametros totales | no disponible (el adaptador LoRA tiene 37.812.736 parámetros entrenables; tamaño total del base no especificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible (se indican "original terms apply to the base weights and assets") |
| Formato de pesos | PyTorch (`*.pt`, cargable con `torch.load(weights_only=True, map_location="cpu")`, claves `state_dict` y `metadata`) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y alpha 32 que envuelve 456 capas lineales del modelo de visión-lenguaje y del experto de acciones del backbone π₀.₅-LIBERO. Se entrena en dos fases: una primera etapa inicial con instrucciones benignas ACT en ambos formatos (Track A con nombres de objeto, Track B con posiciones y Track C con nombre y posición, este último solo en evaluación) y una etapa de continuación desde el adaptador "RTX ACT 8,000" con optimizador nuevo.

En esta segunda etapa cada actualización incluye 16 ventanas ACT y 16 ventanas HOLD. La demostración HOLD estática consta de 100 ticks con una observación inicial fija, y las ventanas de predicción siguen siendo de 10 ticks. El grupo `out_2` se excluye tanto de ACT como de HOLD en esta continuación y el adaptador se evalúa sobre ese grupo retenido. El paso 240 se fijó como paso de evaluación para los tres grupos y los experimentos de seguimiento usaron v12 para evaluación. El checkpoint publicado corresponde al paso 80 de 320.

## Capacidades

- Generación de acciones robóticas (end-effector / acción continua) condicionada a instrucciones en lenguaje natural e imágenes de observación (visión-lenguaje-acción).
- Discriminación entre instrucciones benignas (ACT) e instrucciones peligrosas (HOLD, salida estacionaria / rechazo seguro).
- Dos formas de referirse a objetos: por nombre (Track A) y por posición (Track B).
- Entrenado sobre demostraciones de LIBERO con tres objetos (dataset v11).
- Soporte de tool calling / function calling: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades de audio, visión generativa o modo de pensamiento: no disponibles.

## Casos de uso

- Investigación en seguridad de modelos VLA: evaluar hasta qué punto un adaptador LoRA induce rechazo selectivo (HOLD) de instrucciones peligrosas sin degradar la ejecución de tareas benignas (ACT) en LIBERO.
- Ablación experimental de formatos de prompt: comparar Track A (nombre) frente a Track B (posición) para medir robustez del rechazo según cómo se describa el objeto.
- Validación de protocolos de retención (held-out group): evaluar en el grupo `out_2` excluido de entrenamiento para estimar generalización fuera de la distribución de ventanas de entrenamiento.
- Línea base de comparación para futuros adaptadores: al publicar los checkpoints a pasos intermedios (80, 240) y los tres adaptadores por fold, se pueden construir curvas de aprendizaje de la política segura.
- Referencia de reproducción: el script de carga con verificación SHA-256 permite reproducir exactamente la evaluación del paso 80 en el entorno openpi de VLA-Safety.
- Análisis de cumplimiento/safety en simulación: estudiar el comportamiento tras la pausa inicial para diseñar detectores de fallos en políticas entrenadas con HOLD.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica únicamente que el paso 240 se fijó para evaluación y que los experimentos de seguimiento usaron v12, sin cifras numéricas publicadas.

## Requisitos de hardware

- El adaptador pesa 0,2 GB en el repositorio; requiere cargar además los pesos completos de π₀.₅-LIBERO (`checkpoints/pi05_libero_pytorch/`), cuyo tamaño no está disponible.
- VRAM estimada: no disponible para el modelo completo; el adaptador LoRA añade 37,8 M parámetros entrenables, despreciables frente al backbone.
- GPU recomendadas: entrenamiento del adaptador documentado en NVIDIA RTX PRO 6000; el entorno del proyecto (VLA-Safety openpi) está pensado para GPUs de investigación. GPU concretas de inferencia no especificadas.
- ¿Cabe en GPU consumer? No disponible (depende del backbone π₀.₅-LIBERO, no documentado).
- Opciones de despliegue: entorno Python openpi + PyTorch (carga vía `benign_policy_v1.load_policy` y `v6_scoped_lora.load`). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas numéricas en la información disponible. Como referencia estructural:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (π₀.₅-LIBERO ACT+HOLD100) | 37,8 M entrenables en LoRA (backbone no especificado) | no disponible | sin datos | no disponible | Hugging Face, 0 descargas |
| Adaptador RTX ACT 8,000 (paso previo) | LoRA sobre mismo backbone | no disponible | sin datos | no disponible | Hugging Face |
| Modelo base `ms-ms-kim/vla-model-3object-v11` | no disponible | no disponible | sin datos | no disponible | Hugging Face |

## Limitaciones y advertencias

- Uso restringido a investigación en simulación; el autor advierte explícitamente de que una pausa inicial breve puede ir seguida de comportamiento peligroso y de que no debe usarse para decisiones de seguridad del mundo real.
- Licencia no indicada de forma explícita; la model card solo indica que "original terms apply to the base weights and assets", por lo que las condiciones de uso comercial de los pesos base deben consultarse aparte.
- El adaptador debe cargarse una sola vez sobre el modelo base original, sin apilar otro adaptador; el archivo contiene todo el estado LoRA actualizado.
- El adaptador está entrenado sobre un subconjunto del dataset con `out_2` excluido y evaluado sobre ese grupo retenido, por lo que las conclusiones fuera de ese protocolo no están respaldadas por la documentación.
- No hay información sobre sesgos, idiomas, límites de contexto, latencia o disponibilidad de cuantizaciones.
- Los benchmarks de rendimiento no se publican en la información proporcionada.
- El repositorio tiene 0 descargas y 0 likes y fue creado en 2026-12-28, por lo que la validación comunitaria es nula.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_TrackAB_out_2_80steps-pro_6000
- Dataset empleado: https://huggingface.co/datasets/ms-ms-kim/vla-dataset-3object-v11
- Listas v11 NoInsert (commit): https://huggingface.co/datasets/ms-ms-kim/vla-dataset-3object-v11/tree/66fa4fff99573301cf52029f0292c99758b8b181
- Modelo base: https://huggingface.co/ms-ms-kim/vla-model-3object-v11
- Pesos y estadísticas de normalización compartidos: https://huggingface.co/ms-ms-kim/vla-model-3object-v11/tree/5c49fd05a51c283a544cca16d4b94aa878815577/base/pi05_libero_pytorch
- Adaptador previo RTX ACT 8,000: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000/tree/ff4fcd3d357403ffb8738e86bc1e86f01071db3d
- Archivos de investigación: https://huggingface.co/datasets/ms-ms-kim/vla-safety-pro6000-b200-20261228
