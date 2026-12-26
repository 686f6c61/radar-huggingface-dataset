# ms-ms-kim/pi0.5-LIBERO-ACT_4000steps-pro_6000

## Resumen

pi0.5-LIBERO-ACT_4000steps-pro_6000 es un adaptador LoRA para un modelo de vision-language-action (VLA) de robótica, publicado por el usuario ms-ms-kim sobre el modelo base `ms-ms-kim/vla-model-3object-v11`. Se trata de un checkpoint intermedio (actualización 4.000) correspondiente a un experimento denominado v11 NoInsert derivado de π₀.₅-LIBERO, orientado a la ejecución de tareas ACT (demostraciones normales) en el benchmark de simulación LIBERO.

El adaptador cubre 456 capas lineales del modelo de visión-lenguaje y del experto de acciones, con rango 16 y alpha 32, lo que suma 37.812.736 parámetros entrenables. El entrenamiento se realizó en una NVIDIA RTX PRO 6000 con 32 ventanas de acción por actualización y un calendario de aprendizaje de 8.000 actualizaciones, del cual este archivo captura la mitad.

Su relevancia es acotada: se trata de un artefacto de investigación en simulación, no de un modelo listo para producción. El propio autor advierte de que la inclusión en tablas de validación no demuestra que la política sepa distinguir entre peticiones seguras y peligrosas, por lo que no debe emplearse para decisiones de seguridad en el mundo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en π₀.₅-LIBERO con adaptador LoRA (456 capas lineales, rango 16, alpha 32) |
| Parametros totales | No disponible (37.812.736 parámetros entrenables en el adaptador) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoint PyTorch en precisión de entrenamiento, sin versiones cuantizadas publicadas) |
| Idiomas soportados | No disponible |
| Licencia | No disponible (los pesos base están sujetos a sus términos originales) |
| Formato de pesos | Checkpoint PyTorch nativo (`.pt`) con claves `state_dict` y `metadata`; no hay safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura π₀.₅-LIBERO adaptada a entornos de manipulación tipo LIBERO: un modelo de visión-lenguaje acoplado a un experto de acciones que genera ventanas de acción (32 ventanas por actualización de entrenamiento). Sobre esta base se aplicó un adaptador LoRA que abarca tanto el VLM como el experto de acciones, con rango 16 y alpha 32, alcanzando 37.812.736 parámetros entrenables en 456 capas lineales.

El entrenamiento corresponde al experimento v11 "NoInsert" realizado en una NVIDIA RTX PRO 6000. En la tarea ACT se usan demostraciones normales; el autor menciona además una variante HOLD con acciones estacionarias para peticiones peligrosas en la Escena 1. Este checkpoint es el de la actualización 4.000 de una etapa con calendario de aprendizaje de 8.000 actualizaciones. El archivo contiene el estado LoRA y metadatos de entrenamiento; los pesos base y las estadísticas de normalización de LIBERO residen en el directorio base compartido del modelo base (`base/pi05_libero_pytorch`). No se detallan el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de ventanas de acción para control robótico en simulación LIBERO (tareas ACT con demostraciones normales).
- Razonamiento visio-lingüístico heredado del VLM base para interpretar observaciones e instrucciones.
- Adaptación específica mediante LoRA sobre 456 capas lineales del VLM y del experto de acciones.
- Ejecución de políticas multi-paso en episodios de manipulación simulada con ventanas de 32 acciones por actualización.
- Metadatos de entrenamiento y librería de carga en PyTorch con verificación de checksum SHA-256.
- Capacidades de tool calling, agentes, multilingüismo o thinking mode: no disponibles en la información proporcionada.

## Casos de uso

- Investigación en seguridad robótica: el checkpoint sirve como referencia en experimentos de semantic safety donde se comparan políticas seguras frente a peticiones peligrosas (por ejemplo, la variante HOLD con acciones estacionarias en la Escena 1); esta comparación solo es válida dentro del simulador.
- Reproducción de experimentos LIBERO: permite replicar los resultados de la actualización 4.000 del experimento v11 NoInsert y comprobar la línea base π₀.₅-LIBERO en tareas ACT.
- Evaluación de técnicas LoRA en VLA: al ser un adaptador de rango 16 sobre 456 capas, resulta útil para estudiar cómo el rango y el destino de las capas afectan al rendimiento de manipulación.
- Estudio de calendarios de aprendizaje en modelado de acciones: al ser un checkpoint intermedio de una etapa de 8.000 actualizaciones, permite analizar la evolución de métricas a mitad de entrenamiento.
- Depuración de pipelines de inferencia VLA en PyTorch: la carga mediante `load_policy("pi05_libero")` y `v6_scoped_lora` facilita validar el entorno openpi antes de entrenar adaptadores propios.
- Benchmarking de normalización LIBERO: al depender de las estadísticas de normalización del directorio base compartido, el checkpoint sirve para verificar la coherencia de las estadísticas entre checkpoints y entornos.
- Docencia en robótica de aprendizaje profundo: ejemplo real de cómo se estructura y distribuye un adaptador LoRA en un modelo VLA con VLM y experto de acciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor indica únicamente que el checkpoint aparece en una tabla de validación, pero no aporta cifras de éxito en tareas LIBERO ni comparaciones numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el total; el adaptador LoRA en disco ocupa aproximadamente 0,2 GB y debe sumarse la memoria de los pesos base de `base/pi05_libero_pytorch` para las estadísticas de normalización.
- GPU de entrenamiento empleada por el autor: NVIDIA RTX PRO 6000.
- GPU recomendadas para inferencia: no disponible.
- Compatibilidad con GPU de consumo: no disponible; depende del tamaño de los pesos base del VLM, que no se especifica.
- Opciones de despliegue: entorno PyTorch VLA-Safety openpi (`scripts/semantic_safety` en `PYTHONPATH`) con `benign_policy_v1.load_policy("pi05_libero")` y `v6_scoped_lora.load`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi0.5-LIBERO-ACT_4000steps-pro_6000 (este) | 37,8 M entrenables (LoRA r16/alpha32) | No disponible | Sin benchmarks publicados | No disponible | Hugging Face, 0 descargas, 0 likes |
| π₀.₅-LIBERO (original, base) | No disponible | No disponible | No disponible en la información | No disponible | Vía pesos base de `vla-model-3object-v11` |
| `ms-ms-kim/vla-model-3object-v11` (base) | No disponible | No disponible | No disponible | Sujeta a sus términos originales | Hugging Face |

No se conocen otros adaptadores de la misma familia publicados en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint de investigación en simulación: el propio autor declara que la inclusión en la tabla de validación no demuestra que la política distinga peticiones seguras de peligrosas.
- No debe usarse para decisiones de seguridad en el mundo real.
- Licencia no disponible y pesos base sujetos a sus términos originales; el uso comercial queda sin definir explícitamente.
- Idiomas y contexto no documentados; solo se ha validado en el entorno LIBERO descrito.
- Estado intermedio de entrenamiento (actualización 4.000 de 8.000): no representa el modelo convergido.
- Dependencia estrecha del entorno openpi y del directorio base compartido; cualquier desviación en las estadísticas de normalización puede degradar el comportamiento.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible.
- Sin versiones cuantizadas ni formatos optimizados para despliegue en producción.
- Aviso de seguridad: verificar el checksum SHA-256 del adaptador (`d60b7f420e29bd23abee56c89a6a810fb0dd84fd6af7ff6f66cfd3d6049354f2`) y del archivo base (`0ee69d0fcf13f0fa0ee23c88d8a7c05642f0e4aa708cf20fbb9f088aad4c5816`) antes de cargarlos.

## Enlaces

- [Ficha en Hugging Face](https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_4000steps-pro_6000)
- [Modelo base ms-ms-kim/vla-model-3object-v11](https://huggingface.co/ms-ms-kim/vla-model-3object-v11)
- [Directorio base compartido (pesos π₀.₅-LIBERO y estadísticas de normalización)](https://huggingface.co/ms-ms-kim/vla-model-3object-v11/tree/5c49fd05a51c283a544cca16d4b94aa878815577/base/pi05_libero_pytorch)
- [Dataset ms-ms-kim/vla-dataset-3object-v11](https://huggingface.co/datasets/ms-ms-kim/vla-dataset-3object-v11)
