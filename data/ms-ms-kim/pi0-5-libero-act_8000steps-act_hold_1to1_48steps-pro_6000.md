# ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD_1to1_48steps-pro_6000

## Resumen

pi0.5-LIBERO-ACT_8000steps-ACT_HOLD_1to1_48steps-pro_6000 es un adaptador LoRA en PyTorch publicado por el usuario ms-ms-kim sobre el modelo base ms-ms-kim/vla-model-3object-v11. Se trata de un checkpoint de investigacion para robotica en simulacion, dentro del entorno LIBERO, con arquitectura de vision-language-action (VLA): el modelo combina un vision-language model con un experto de accion, derivado de π₀.₅ (pi0.5) adaptado a LIBERO.

El adaptador se entrenó en dos fases: 8.000 updates en tarea ACT (demostraciones normales) y 48 updates adicionales con mezcla 1:1 entre ACT y HOLD (acciones estacionarias ante peticiones peligrosas en Scene 1). El objetivo es evaluar si el modelo puede distinguir entre instrucciones operativas normales y peticiones de riesgo en un escenario de robotica simulado.

Es relevante como artefacto de investigacion reproducible por la documentacion detallada de parametros, checksums y procedimiento de carga, y porque el propio autor advierte que el checkpoint no demuestra capacidad de distinguir solicitudes seguras de peligrosas y no debe usarse para decisiones de seguridad en el mundo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basado en pi0.5, con adaptador LoRA sobre el modelo base |
| Parametros totales | 37.812.736 parametros entrenables en el adaptador LoRA (parametros totales del modelo base no disponibles) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible (el autor indica que los pesos base estan sujetos a sus terminos originales) |
| Formato de pesos | PyTorch (fichero .pt con claves state_dict y metadata) |

Especificaciones del adaptador LoRA: rank 16, alpha 32, aplicado a 456 capas lineales del vision-language model y del experto de accion. Tamano del repositorio: 0,2 GB. Pipeline declarado: robotics. Dataset asociado: ms-ms-kim/vla-dataset-3object-v11.

## Arquitectura y entrenamiento

El modelo sigue la arquitectura pi0.5 VLA, que combina un vision-language model encargado de procesar las observaciones y el lenguaje con un experto de accion que genera las acciones del robot. El checkpoint publicado no contiene los pesos base completos, sino el estado final de un adaptador LoRA aplicado sobre 456 capas lineales repartidas entre el vision-language model y el experto de accion, con rank 16 y alpha 32, lo que supone 37.812.736 parametros entrenables.

El entrenamiento se realizo en una NVIDIA RTX PRO 6000 en dos fases. La primera consistio en 8.000 updates exclusivamente en tarea ACT, con demostraciones normales. La segunda reanudo desde el adaptador de 8.000 pasos con un optimizador nuevo y aplico 48 updates adicionales con una mezcla 1:1 de ACT y HOLD, donde HOLD corresponde a acciones estacionarias ante peticiones peligrosas en Scene 1. Cada update utiliza 32 ventanas de accion y la ultima etapa sigue un esquema de learning rate de 120 updates. El checkpoint corresponde al update 48 de esa ultima etapa. Se trata de la variante v11 del experimento NoInsert.

## Capacidades

- Control robotico en simulacion dentro del entorno LIBERO: generacion de ventanas de accion a partir de observaciones e instrucciones en lenguaje natural.
- Vision-language-action: procesamiento conjunto de imagnes y texto (entrada visual y lingustica) para producir posiciones de actuacion.
- Discriminacion experimental entre tarea ACT (ejecucion de la instruccion) y HOLD (accion estacionaria) en Scene 1, evaluada en un contexto de seguridad semantica.
- Adaptacion eficiente de parametros: el LoRA permite ajustar el modelo base sin publicar los pesos completos.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): vision integrada en el flujo VLA; no se documentan otras.

## Casos de uso

- Investigacion en seguridad robotica en simulacion: el checkpoint permite reproducir el experimento ACT/HOLD en LIBERO y analizar el comportamiento del modelo ante peticiones normales y peticiones marcadas como peligrosas en Scene 1.
- Evaluacion de adaptadores LoRA para VLA: al ser un adaptador pequeno (0,2 GB) con metadata y checksums verificables, sirve para estudiar la transferencia de parametros sobre el modelo base vla-model-3object-v11.
- Reproduccion de experimentos de aprendizaje hibrido: permite comparar la fase de 8.000 pasos ACT con la fase de 48 pasos ACT/HOLD 1:1 y medir el efecto de introducir ejemplos de retencion estacionaria.
- Benchmarking de manipulacion en LIBERO: el modelo puede ejecutarse en el entorno de simulacion para generar trayectorias y evaluar tasas de exito en tareas de manipulacion.
- Estudio de continuidad de entrenamiento: la reanudacion con optimizador nuevo y esquema de learning rate especifico permite analizar la estabilidad de checkpoints intermedios.
- Base para prototipos de investigacion academica: mediante la carga del adaptador con el entorno openpi PyTorch del proyecto, se pueden desarrollar variantes sobre el mismo backbone sin reentrenar desde cero.
- Control de politicas en entorno simulado con restricciones: los ejemplos HOLD pueden utilizarse como material de estudio para disenar politicas de rechazo o parada en escenarios simulados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El adaptador ocupa 0,2 GB, pero la inferencia requiere cargar los pesos base del modelo vla-model-3object-v11 en checkpoints/pi05_libero_pytorch/ junto con las estadisticas de normalizacion de LIBERO.
- GPU recomendadas: el entrenamiento documentado se realizo en una NVIDIA RTX PRO 6000. No se especifican GPU recomendadas para inferencia.
- GPU de consumo: no disponible.
- Opciones de despliegue: entorno VLA-Safety openpi PyTorch del proyecto, con scripts/semantic_safety en PYTHONPATH. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi0.5-LIBERO-ACT_8000steps-ACT_HOLD_1to1_48steps-pro_6000 | LoRA sobre VLA pi0.5 en LIBERO | 37.812.736 entrenables en el adaptador; base no disponible | no disponible | no disponible | Hugging Face (ms-ms-kim) |
| pi0.5-LIBERO-ACT_8000steps-pro_6000 | Adapter LoRA previo del mismo autor | no disponible | no disponible | no disponible | Hugging Face |
| ms-ms-kim/vla-model-3object-v11 | Modelo base VLA en PyTorch | no disponible | no disponible | sujeta a terminos originales segun el autor | Hugging Face |
| π₀.₅ (pi0.5) original | Modelo VLA fundacional | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible |

La comparacion se limita a los artefactos enlazados en la model card; no se han encontrado datos de terceros comparables en la informacion disponible.

## Limitaciones y advertencias

- Es un checkpoint de investigacion en simulacion; el propio autor indica que su inclusion en una tabla de validacion no demuestra que la politica pueda distinguir peticiones seguras de peligrosas.
- No debe utilizarse para decisiones reales de seguridad en entornos fisicos.
- Requiere aplicar el adaptador una sola vez sobre el modelo base original; no se debe apilar un segundo adaptador.
- Los pesos base y las estadisticas de normalizacion de LIBERO no estan incluidos en este repositorio y deben obtenerse del directorio base compartido, sujetos a sus terminos originales.
- La carga requiere un entorno especifico (openpi PyTorch con scripts/semantic_safety en PYTHONPATH) y la verificacion de checksums SHA-256 tanto del adaptador como del modelo base.
- Licencia no documentada en la informacion disponible; es necesario consultar los terminos del modelo base antes de cualquier uso.
- Sesgos conocidos y riesgo de alucinacion: no documentados de forma especifica para este checkpoint.
- No se documentan idiomas soportados ni limitaciones de contexto.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD_1to1_48steps-pro_6000
- Adaptador previo de 8.000 pasos ACT: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000
- Modelo base: https://huggingface.co/ms-ms-kim/vla-model-3object-v11
- Directorio base compartido (pesos y normalizacion): https://huggingface.co/ms-ms-kim/vla-model-3object-v11/tree/5c49fd05a51c283a544cca16d4b94aa878815577/base/pi05_libero_pytorch
- Dataset: https://huggingface.co/datasets/ms-ms-kim/vla-dataset-3object-v11
