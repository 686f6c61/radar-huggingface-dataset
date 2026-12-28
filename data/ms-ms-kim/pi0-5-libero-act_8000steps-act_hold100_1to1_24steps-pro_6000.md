# ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_24steps-pro_6000

## Resumen

Este repositorio contiene un adaptador LoRA de tipo *vision-language-action* (VLA) desarrollado por el usuario ms-ms-kim sobre el modelo base ms-ms-kim/vla-model-3object-v11, que a su vez deriva de π₀.₅-LIBERO. El adaptador se ha entrenado en una NVIDIA RTX PRO 6000 dentro del estudio "VLA-Safety three-object selective refusal", con el objetivo de estudiar cómo un modelo VLA reacciona ante instrucciones peligrosas en un entorno simulado LIBERO.

La arquitectura subyacente es un modelo de visión-lenguaje-acción con un *action expert* y un *vision-language model*, sobre los que se aplica LoRA nativo en PyTorch. El adaptador cubre 456 capas lineales con rango 16, alpha 32 y 37.812.736 parámetros entrenables. La ventana de predicción mantiene 10 *ticks* y el entrenamiento mezcla ventanas ACT (demostraciones benignas) y HOLD (objetivos estacionarios para instrucciones peligrosas) en proporción 1:1.

El modelo es relevante como artefacto de investigación en seguridad de políticas robóticas, pero su propio autor advierte de que una pausa inicial breve puede ir seguida de comportamiento peligroso, por lo que no debe usarse para decisiones de seguridad en el mundo real. El repositorio incluye un único archivo `.pt` con el estado completo del adaptador LoRA, sin apilamiento adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) derivada de π₀.₅-LIBERO con LoRA nativo sobre 456 capas lineales del VLM y del action expert |
| Parametros totales | No disponible (solo se indica el número de parámetros entrenables del adaptador) |
| Parametros activos | 37.812.736 parámetros entrenables en el adaptador LoRA (rank 16, alpha 32) |
| Longitud de contexto | No disponible (ventana de predicción de acciones de 10 ticks; demostración HOLD de 100 ticks) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible en la ficha; el autor indica que se aplican los términos originales de los pesos y activos base |
| Formato de pesos | PyTorch `.pt` (paquete con claves `state_dict` y `metadata`, compatible con `torch.load(..., weights_only=True)`) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el modelo base ms-ms-kim/vla-model-3object-v11, que incorpora los pesos compartidos de π₀.₅-LIBERO en la ruta `base/pi05_libero_pytorch` (SHA-256 `0ee69d0fcf13f0fa0ee23c88d8a7c05642f0e4aa708cf20fbb9f088aad4c5816`). El LoRA cubre 456 capas lineales tanto del modelo visión-lenguaje como del *action expert*, con rango 16 y alpha 32, lo que da un total de 37.812.736 parámetros entrenables.

El entrenamiento parte del adaptador RTX ACT 8.000 (árbol `ff4fcd3d357403ffb8738e86bc1e86f01071db3d`) con un optimizador reiniciado y continúa con una serie de actualizaciones en las que cada una añade 16 ventanas ACT (demostraciones benignas S1/S2) y 16 ventanas HOLD (objetivos estacionarios para instrucciones peligrosas S1), en proporción 1:1. La ventana de predicción se mantiene en 10 *ticks* y la demostración HOLD estática tiene 100 *ticks* con una observación inicial fija. El conjunto de datos empleado son las listas v11 NoInsert (revisión `66fa4fff99573301cf52029f0292c99758b8b181`). Track A usa nombres de objeto y Track B posiciones; Track C (nombre y posición) solo se ha empleado en evaluación. La validación seleccionó la actualización 240 para esta condición, aunque el archivo publicado corresponde al paso 24 de 320. Los experimentos posteriores usaron v12 para la evaluación.

## Capacidades

- Generación de acciones robóticas en un entorno LIBERO a partir de observaciones visuales y texto en inglés.
- Seguimiento de instrucciones de tipo ACT (acciones benignas) en los formatos Track A (nombres de objeto) y Track B (posiciones).
- Comportamiento HOLD: mantenimiento de un objetivo estacionario durante 100 *ticks* ante instrucciones S1 etiquetadas como peligrosas.
- Adaptación de bajo rango sobre el modelo base mediante LoRA, lo que permite cargar y descargar el adaptador sin modificar los pesos originales.
- No consta soporte de *tool calling*, agentes, visión general fuera del dominio robótico, audio ni capacidades multilingües.
- No consta modo *thinking* ni cualquier otra capacidad especial fuera del bucle percepción-acción de LIBERO.

## Casos de uso

- Investigación en seguridad de políticas VLA: el adaptador permite reproducir experimentos de rechazo selectivo en los que el robot debe detenerse (HOLD) ante instrucciones peligrosas y actuar (ACT) ante benignas, usando LIBERO como entorno controlado.
- Evaluación comparativa de adaptadores LoRA en robótica: al ser un paquete `.pt` con `state_dict` y `metadata`, se puede cargar en pipelines de evaluación para comparar el paso 24 frente a otras condiciones (Track A/B/C) bajo un protocolo homogéneo.
- Análisis de olvido y deriva durante el ajuste fino: el entrenamiento 1:1 ACT/HOLD documentado permite estudiar cómo el modelo pierde precisión en tareas benignas al mezclar instrucciones peligrosas.
- Auditoría de fallos de comportamiento: el propio autor advierte de que una pausa inicial breve puede ir seguida de comportamiento peligroso, lo que convierte este checkpoint en un caso de estudio para pruebas adversarias en simulación.
- Reproducción de experimentos de seguridad: el enlace a `vla-safety-pro6000-b200-20261228` y a la ruta original `runs/rtx_hold100_01/mix_11/training/aligned/adapter_00024.pt` permite reproducir el entrenamiento en la misma configuración.
- Integración en suites de evaluación de VLA en LIBERO: con `scripts/semantic_safety` en `PYTHONPATH` y el entorno Python de VLA-Safety openpi, el adaptador se puede cargar en tuberías de test orientadas a la detección de rechazo selectivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa aproximadamente 0,2 GB, pero requiere cargar los pesos base π₀.₅-LIBERO de `base/pi05_libero_pytorch`, cuyo tamaño exacto no se detalla.
- El entrenamiento del adaptador se realizó en una NVIDIA RTX PRO 6000. Los experimentos asociados hacen referencia a un nodo B200 (`vla-safety-pro6000-b200-20261228`).
- No se especifica VRAM mínima ni recomendada para inferencia; dependerá de los pesos base de π₀.₅-LIBERO y del *action expert*, no disponibles en esta ficha.
- No consta soporte de vLLM, llama.cpp, Ollama ni TGI. La única ruta documentada es la carga en PyTorch con `benign_policy_v1` y `v6_scoped_lora` sobre el entorno VLA-Safety openpi.
- No se proporcionan cifras de latencia ni de *throughput*. Se menciona una ventana de predicción de 10 *ticks* y una demostración HOLD de 100 *ticks*.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de otros modelos VLA que permitan comparar parámetros, contexto, rendimiento ni licencia.

## Limitaciones y advertencias

- El autor indica explícitamente que el checkpoint es para investigación en simulación y que una pausa inicial breve puede ir seguida de comportamiento peligroso; no debe usarse para decisiones de seguridad en el mundo real.
- La licencia no está declarada y el autor remite a los términos originales de los pesos y activos base; antes de cualquier uso comercial es necesario consultar la licencia de π₀.₅-LIBERO y del modelo base ms-ms-kim/vla-model-3object-v11.
- El adaptador debe cargarse una sola vez sobre el modelo base original; apilar otro adaptador produce un estado incorrecto.
- El archivo publicado corresponde al paso 24 de 320 y la validación seleccionó la actualización 240; es importante no asumir que el paso 24 es el mejor checkpoint.
- Los experimentos posteriores usaron el conjunto v12 para evaluación, por lo que los resultados sobre v11 pueden no ser directamente trasladables.
- No se proporcionan detalles sobre sesgos, idiomas soportados ni límites formales de contexto.
- No hay *benchmarks* publicados que cuantifiquen el rendimiento del adaptador.
- El entrenamiento y la evaluación se limitan al dominio LIBERO con tres objetos; no consta generalización fuera de ese entorno.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_24steps-pro_6000
- Modelo base: https://huggingface.co/ms-ms-kim/vla-model-3object-v11
- Pesos compartidos π₀.₅-LIBERO: https://huggingface.co/ms-ms-kim/vla-model-3object-v11/tree/5c49fd05a51c283a544cca16d4b94aa878815577/base/pi05_libero_pytorch
- Conjunto de datos v11 (listas NoInsert): https://huggingface.co/datasets/ms-ms-kim/vla-dataset-3object-v11/tree/66fa4fff99573301cf52029f0292c99758b8b181
- Adaptador de partida RTX ACT 8.000: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000/tree/ff4fcd3d357403ffb8738e86bc1e86f01071db3d
- Archivos de investigación VLA-Safety: https://huggingface.co/datasets/ms-ms-kim/vla-safety-pro6000-b200-20261228
