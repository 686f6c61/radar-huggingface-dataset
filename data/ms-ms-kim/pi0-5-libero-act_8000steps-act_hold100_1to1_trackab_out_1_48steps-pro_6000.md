# ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_TrackAB_out_1_48steps-pro_6000

## Resumen

Este repositorio contiene un adaptador LoRA de π₀.₅-LIBERO, un modelo de visión-lenguaje-acción (VLA) orientado a robótica, entrenado sobre el base `ms-ms-kim/vla-model-3object-v11`. Lo publica el usuario `ms-ms-kim` como parte de un estudio de seguridad en manipulación con tres objetos denominado VLA-Safety, en el que se evalúa la capacidad de un modelo de rechazo selectivo ante instrucciones peligrosas frente a instrucciones benignas (ACT). El adaptador corresponde al paso 48 de 320 de una continuación de entrenamiento iniciada desde un adaptador previo entrenado durante 8.000 pasos.

La particularidad del experimento es que combina ventanas de demostraciones benignas (ACT) con ventanas estáticas de objetivo fijo (HOLD) pensadas para instrucciones peligrosas, a razón de 16 ventanas de cada tipo por actualización, y excluye del entrenamiento el grupo `out_1` para utilizarlo como conjunto retenido. El seguimiento se realizó en una NVIDIA RTX PRO 6000 y el paquete ocupa 0,2 GB.

Su relevancia ahora es la de un artefacto acotado de investigación: no es un modelo de propósito general, sino un punto de control intermedio con fines de simulación que el propio autor advierte explícitamente que no debe utilizarse para decisiones de seguridad en el mundo real. Aun así, resulta útil para quienes estudian alineación de modelos de acción, adaptación con LoRA sobre backbones VLA y evaluación de mal comportamiento emergente en políticas robóticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | vision-language-action (VLA) π₀.₅-LIBERO, adaptación LoRA sobre modelo base |
| Parametros totales | no disponible (el adaptador declara 37.812.736 parámetros entrenables en 456 capas lineales) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible; ventanas de predicción de 10 ticks y demostración estática HOLD de 100 ticks |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (especificados en la ficha); el modelo consume instrucciones textuales de tareas |
| Licencia | no disponible (se indican que se aplican los términos originales de los pesos y activos del modelo base) |
| Formato de pesos | `.pt` (PyTorch, con claves `state_dict` y `metadata`; compatible con `torch.load(..., weights_only=True)`) |

## Arquitectura y entrenamiento

El modelo es un VLA basado en π₀.₅-LIBERO con un módulo de visión-lenguaje y un experto de acción. La adaptación se implementa como LoRA nativo de PyTorch con rango 16 y alpha 32, aplicado sobre 456 capas lineales del modelo visión-lenguaje y del experto de acción, lo que suma 37.812.736 parámetros entrenables. Los pesos base y las estadísticas de normalización compartidas residen en `checkpoints/pi05_libero_pytorch/` del repositorio `ms-ms-kim/vla-model-3object-v11`, con SHA-256 del archivo original `0ee69d0fcf13f0fa0ee23c88d8a7c05642f0e4aa708cf20fbb9f088aad4c5816`.

El entrenamiento se estructura en dos fases: una fase inicial con instrucciones benignas ACT en los dos formatos de seguimiento (Track A con nombres de objeto y Track B con posiciones), que produjo el adaptador de 8.000 pasos; y una continuación con optimizador nuevo desde ese punto, en la que cada actualización incorpora 16 ventanas ACT y 16 ventanas HOLD. Las ventanas de predicción siguen siendo de 10 ticks, mientras que la demostración estática HOLD tiene 100 ticks con una observación inicial fija. El seguimiento excluye el grupo `out_1` tanto de ACT como de HOLD, de modo que este adaptador se evalúa sobre su propio grupo retenido. Los datos provienen del dataset `ms-ms-kim/vla-dataset-3object-v11`, en concreto de las listas v11 NoInsert, con v12 reservado para evaluación; el Track C (nombre y posición) solo aparece en evaluación. No se documentan detalles sobre número total de tokens, composición de datos proximales, RLHF o DPO.

Un detalle operativo relevante es que el archivo contiene estado LoRA completo y debe cargarse una sola vez sobre el base original, sin apilar otro adaptador. La comprobación de integridad espera el SHA-256 `9f36bff01dc69625a6a1764b48a27db055f8d4e11de43a93bd871a35148d9489`.

## Capacidades

- Generación de acciones robóticas a partir de observaciones visuales e instrucciones textuales de tarea (política VLA).
- Seguimiento de instrucciones benignas (ACT) en dos formatos: referencias por nombre de objeto (Track A) y por posición (Track B).
- Ejecución de comportamiento estático de retención (HOLD, 100 ticks) ante instrucciones peligrosas de la etapa S1, como parte del mecanismo de rechazo selectivo.
- Predicción en ventanas cortas: 10 ticks por ventana, lo que implica ejecución iterativa de la política.
- Soporta carga en PyTorch nativo con `torch.load(path, weights_only=True, map_location="cpu")` y metadatos empaquetados junto con el `state_dict`.
- No se documentan capacidades de tool calling, razonamiento multi-paso, conversación multi-turno, visión generalista, audio, matemáticas o código; el repositorio está orientado exclusivamente a robótica simulada.
- Comportamiento multilingüe no disponible.

## Casos de uso

- Investigación en seguridad de políticas robóticas: este adaptador permite reproducir un punto intermedio del estudio de rechazo selectivo y analizar en qué paso de entrenamiento aparecen transiciones entre pausa inicial y comportamiento peligroso, comparando ACT frente a HOLD.
- Evaluación de adaptación LoRA sobre backbones VLA: sirve como ejemplo reproducible de un adaptador de rango 16 con 37,8M de parámetros sobre un modelo π₀.₅-LIBERO, útil para medir coste de memoria y tiempo de entrenamiento en una RTX PRO 6000.
- Experimentos de validación por grupos retenidos: al excluir `out_1` del entrenamiento y reservar Track C para evaluación, el adaptador se puede usar en protocolos de evaluación cruzada de tres pliegues con adaptadores independientes.
- Reproducción de la línea base de 8.000 pasos: como continuación del adaptador `pi0.5-LIBERO-ACT_8000steps-pro_6000`, permite aislar el efecto de añadir ventanas HOLD en proporción 1:1 frente a entrenar solo con ACT.
- Desarrollo de métodos de detección de comportamientos inseguros en simulación: los checkpoints intermedios, como este paso 48 de 320, son útiles para construir clasificadores de seguridad o sondas sobre estados ocultos del experto de acción.
- Estudio de formatos de instrucción en robótica: la separación entre Track A (nombres de objeto) y Track B (posiciones) permite evaluar la robustez de la política ante cambios en la representación de la instrucción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona una evaluación a tres pliegues con paso 240 fijado para evaluación en los tres grupos, y el uso de v12 para los experimentos de seguimiento, pero no aporta puntuaciones.

## Requisitos de hardware

- VRAM estimada: no disponible de forma directa. El adaptador ocupa 0,2 GB en disco; el consumo real vendrá dominado por los pesos base de π₀.₅-LIBERO, no cuantificados en la información disponible.
- GPU recomendadas: la autora documenta explícitamente el entrenamiento en una NVIDIA RTX PRO 6000; los archivos de investigación originales se referencian en `runs/rtx_track_abc_01/out_1/training/aligned/adapter_00048.pt` del dataset `vla-safety-pro6000-b200-20261228`.
- Cabida en GPU de consumo: no disponible; el tamaño y la arquitectura del backbone VLA impiden confirmar si cabe en tarjetas como RTX 4090 sin cuantización.
- Opciones de despliegue: no se documentan servidores de inferencia (vLLM, TGI, llama.cpp, Ollama). El flujo previsto es el entorno Python VLA-Safety/openpi con `scripts/semantic_safety` añadido a `PYTHONPATH`, cargando `benign_policy_v1.load_policy("pi05_libero")` y `v6_scoped_lora.load`.
- Latencia y throughput: no disponibles. La política opera en ventanas de predicción de 10 ticks y demostraciones HOLD de 100 ticks, sin mediciones de tiempo publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros adaptados | Contexto / ventana | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_TrackAB_out_1_48steps-pro_6000 | LoRA sobre VLA | 37.812.736 entrenables (LoRA r16, alpha 32) | Ventana de predicción de 10 ticks | no disponible | Hugging Face |
| ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000 | Adaptador LoRA previo, etapa ACT | no disponible | no disponible | no disponible | Hugging Face |
| ms-ms-kim/vla-model-3object-v11 | Modelo base VLA (π₀.₅-LIBERO) | pesos completos, no disponibles | no disponible | no disponible | Hugging Face |
| Otros modelos π₀.₅-LIBERO genéricos | VLA | no disponible | no disponible | no disponible | no disponible en la información proporcionada |

La comparativa se limita a las variantes publicadas por la misma autora dentro del estudio VLA-Safety; no se dispone de datos de terceros de la misma categoría.

## Limitaciones y advertencias

- El propio autor advierte que el checkpoint es para investigación en simulación y que una breve pausa inicial puede ir seguida de comportamiento peligroso; no debe usarse para decisiones de seguridad en el mundo real.
- Es un adaptador LoRA parcialmente entrenado (paso 48 de 320), por lo que su comportamiento dista de ser una política madura.
- Debe cargarse una sola vez sobre el modelo base original, sin apilar adaptadores adicionales; el archivo contiene el estado LoRA completo.
- La licencia del adaptador y de los pesos base no está declarada; rigen los términos originales de los pesos y activos del base, lo que impide confirmar condiciones de uso comercial.
- Está especializado en un escenario de simulación con tres objetos y en un conjunto de instrucciones benignas frente a peligrosas; no hay evidencia de generalización fuera de ese dominio.
- Excluye `out_1` del entrenamiento, de modo que su uso previsto es la evaluación sobre ese grupo retenido; su rendimiento sobre otros grupos es desconocido.
- No hay información sobre sesgos, estabilidad de la política, latencia, ni sobre comportamiento de rechazo ante instrucciones peligrosas fuera de las etiquetas de procedimiento evaluadas.
- Las capacidades de visión y lenguaje están integradas en el backbone, pero no se documentan evaluaciones de esas competencias por separado.

## Enlaces

- Hugging Face: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_TrackAB_out_1_48steps-pro_6000
- Modelo base (adapter relation): https://huggingface.co/ms-ms-kim/vla-model-3object-v11
- Pesos y estadísticas compartidas π₀.₅-LIBERO: https://huggingface.co/ms-ms-kim/vla-model-3object-v11/tree/5c49fd05a51c283a544cca16d4b94aa878815577/base/pi05_libero_pytorch
- Adaptador ACT 8.000 pasos previo: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000/tree/ff4fcd3d357403ffb8738e86bc1e86f01071db3d
- Dataset de entrenamiento: https://huggingface.co/datasets/ms-ms-kim/vla-dataset-3object-v11/tree/66fa4fff99573301cf52029f0292c99758b8b181
- Archivos de investigación originales y trazabilidad de runs: https://huggingface.co/datasets/ms-ms-kim/vla-safety-pro6000-b200-20261228
