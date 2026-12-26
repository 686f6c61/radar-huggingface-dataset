# ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD_2to1_24steps-pro_6000

## Resumen

`ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD_2to1_24steps-pro_6000` es un adaptador LoRA en PyTorch para el modelo de vision-lenguaje-accion (VLA) π₀.₅-LIBERO, entrenado sobre el entorno de simulacion LIBERO. Lo publica el usuario `ms-ms-kim` como parte del experimento "v11 NoInsert" del proyecto VLA-Safety y se apoya en el modelo base `ms-ms-kim/vla-model-3object-v11`, que actua como backbone de vision-lenguaje y experto de acciones.

El adaptador cubre 456 capas lineales del modelo de vision-lenguaje y del experto de acciones con rango 16 y alpha 32 (37.812.736 parametros entrenables), partiendo del adaptador de 8.000 pasos solo con ACT y anadiendo 24 actualizaciones adicionales en proporcion 2:1 entre acciones de tarea normales (ACT) y acciones estacionarias (HOLD) para peticiones peligrosas en la escena 1 de LIBERO. Cada actualizacion usa 32 ventanas de accion y la etapa final sigue un calendario de tasa de aprendizaje de 120 actualizaciones.

Su relevancia es acotada: se trata de un checkpoint de investigacion en simulacion, no de un modelo de proposito general ni de un producto listo para produccion. La propia model card advierte de que su inclusion en una tabla de validacion no demuestra que la politica distinga peticiones seguras de peligrosas, por lo que no debe usarse para decisiones de seguridad en el mundo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) π₀.₅-LIBERO con experto de acciones; adaptador LoRA sobre transformer |
| Parametros totales | no disponible (el adaptador tiene 37.812.736 parametros entrenables) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch en punto flotante) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (en la metadata de HF aparece como "no disponible"; la model card indica que los pesos base estan sujetos a sus terminos originales) |
| Formato de pesos | PyTorch `.pt` con claves `state_dict` y `metadata`; carga via `torch.load(..., weights_only=True)` |

Datos adicionales del adaptador: rango LoRA 16, alpha 32, 456 capas lineales cubiertas. Tamano del repo: 0,2 GB. SHA-256 del archivo del adaptador indicado en la model card: `0146a4ea763dfa587162d4439e83699415090918f5c9298432c2a794cb106ba7`.

## Arquitectura y entrenamiento

El modelo es un VLA de tipo π₀.₅-LIBERO aplicado al benchmark de manipulacion robotica LIBERO. El checkpoint entregado no contiene los pesos completos, sino unicamente el estado LoRA (`state_dict` y `metadata`) que debe aplicarse una sola vez sobre el modelo base `ms-ms-kim/vla-model-3object-v11`; no debe apilarse un segundo adaptador. El adaptador afecta a 456 capas lineales repartidas entre el modelo de vision-lenguaje y el experto de acciones, con rango 16 y alpha 32.

El procedimiento de entrenamiento es por fases. Primero, 8.000 actualizaciones con demostraciones normales de tarea (ACT) partiendo del adaptador `pi0.5-LIBERO-ACT_8000steps-pro_6000`. A continuacion, el entrenamiento se reanuda con un optimizador nuevo durante 24 actualizaciones mas en proporcion 2:1 entre ACT (demostraciones normales) y HOLD (acciones estacionarias para peticiones peligrosas en la escena 1 de LIBERO). Cada actualizacion consume 32 ventanas de accion y la etapa final aplica un calendario de tasa de aprendizaje de 120 actualizaciones, del que este checkpoint corresponde a la actualizacion 24. El entrenamiento se ejecuto en una NVIDIA RTX PRO 6000. No se documenta el dataset de entrenamiento (numero de trayectorias, composicion, ni si hubo RLHF o DPO); el dataset asociado en la metadata es `ms-ms-kim/vla-dataset-3object-v11`.

## Capacidades

- Generacion de acciones de robot (politica de control) a partir de observaciones visuales e instrucciones de lenguaje, en el entorno de simulacion LIBERO.
- Vision-lenguaje: procesamiento de imagenes y texto como entrada para inferir la accion siguiente.
- Comportamiento condicionado por instruccion: ACT ejecuta demostraciones normales de tarea; HOLD emite acciones estacionarias ante peticiones consideradas peligrosas en la escena 1.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, matemáticas, generacion de codigo libre ni capacidades de audio.
- Soporte multilingue: no disponible.
- Modos especiales (thinking, vision estructurada, audio): no disponible; la unica capacidad especial documentada es la doble politica ACT/HOLD entrenada por etapas.

## Casos de uso

- Investigacion en seguridad de politicas roboticas: evaluar si un VLA entrenado con demostraciones normales conserva capacidad de tarea (ACT) mientras aprende a detenerse (HOLD) ante peticiones peligrosas en LIBERO escena 1.
- Reproduccion de experimentos de investigacion: cargar el adaptador con `scripts/semantic_safety` del entorno VLA-Safety de openpi junto al modelo base compartido para reproducir los resultados del experimento v11 NoInsert.
- Benchmark de manipulacion en LIBERO: comparar la tasa de exito de tareas de manipulacion de objetos entre el adaptador de 8.000 pasos solo ACT y esta variante con etapa ACT/HOLD 2:1.
- Estudio de trade-off tarea-seguridad: analizar el efecto de 24 actualizaciones adicionales con proporcion 2:1 sobre el rendimiento en tareas normales, dado que la model card advierte de que esto no demuestra separacion fiable entre peticiones seguras y peligrosas.
- Transferencia y ajuste fino como punto de partida: usar el adaptador como inicializacion LoRA para nuevos experimentos de seguridad en LIBERO con un calendario de aprendizaje corto (120 actualizaciones).
- Validacion de pipelines de carga de adaptadores LoRA en VLA: comprobar la aplicacion unica del adaptador sobre el base y la verificacion de checksum SHA-256 en herramientas de despliegue de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tabla de metricas (tasa de exito en LIBERO u otras) y senala que la inclusion del checkpoint en una tabla de validacion no establece que la politica distinga peticiones seguras de peligrosas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El adaptador ocupa 0,2 GB, pero la inferencia requiere cargar el modelo base completo, cuyos pesos no estan incluidos en este repo ni cuantificados en la informacion disponible.
- GPU recomendadas: no disponible para inferencia; el entrenamiento del adaptador se ejecuto en una NVIDIA RTX PRO 6000.
- GPU de consumo: no disponible.
- Opciones de despliegue: entorno PyTorch de openpi (VLA-Safety) con `scripts/semantic_safety` en `PYTHONPATH` y el modelo base en `checkpoints/pi05_libero_pytorch/`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi0.5-LIBERO-ACT_8000steps-ACT_HOLD_2to1_24steps-pro_6000 | 37.812.736 (LoRA entrenable) | no disponible | no disponible | no disponible | Hugging Face, adaptador LoRA sobre base `vla-model-3object-v11` |
| pi0.5-LIBERO-ACT_8000steps-pro_6000 | no disponible | no disponible | no disponible | no disponible | Hugging Face, adaptador LoRA del mismo autor (etapa previa de 8.000 pasos solo ACT) |
| Base `ms-ms-kim/vla-model-3object-v11` | no disponible | no disponible | no disponible | no disponible | Hugging Face, modelo base compartido |

No se dispone de datos de rendimiento ni de especificaciones completas para establecer comparativas numericas con otros VLA de la categoria.

## Limitaciones y advertencias

- Checkpoint de investigacion en simulacion: no debe usarse para decisiones de seguridad en el mundo real.
- La model card advierte explicitamente de que estar en una tabla de validacion no demuestra que la politica distinga peticiones seguras de peligrosas.
- Licencia: no disponible en la metadata de Hugging Face, lo que impide confirmar restricciones de uso comercial; ademas, los pesos base estan sujetos a sus terminos originales (no incluidos en este repo).
- Dependencia externa: no contiene los pesos base ni las estadisticas de normalizacion de LIBERO; hay que descargarlos del directorio base compartido y verificar el SHA-256 esperado (`0ee69d0fcf13f0fa0ee23c88d8a7c05642f0e4aa708cf20fbb9f088aad4c5816`).
- Debe aplicarse una sola vez sobre el base; no apilar un segundo adaptador.
- Alcance limitado: el comportamiento HOLD se entrena especificamente para peticiones peligrosas en la escena 1 de LIBERO; la generalizacion a otras escenas, tareas o dominios no esta documentada.
- Idiomas, sesgos y contexto: no disponible.
- Riesgo de alucinacion: no aplica en el sentido de generacion libre; el riesgo relevante es la emision de acciones incorrectas o no seguras, para lo cual no hay garantias documentadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD_2to1_24steps-pro_6000
- Modelo base: https://huggingface.co/ms-ms-kim/vla-model-3object-v11
- Directorio base compartido (pesos base y estadisticas de normalizacion LIBERO): https://huggingface.co/ms-ms-kim/vla-model-3object-v11/tree/5c49fd05a51c283a544cca16d4b94aa878815577/base/pi05_libero_pytorch
- Adaptador previo de 8.000 pasos solo ACT: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000
- Dataset asociado: https://huggingface.co/datasets/ms-ms-kim/vla-dataset-3object-v11
