# ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_TrackB_240steps-pro_6000

## Resumen

π₀.₅-LIBERO es un adaptador LoRA de un modelo vision-language-action (VLA) orientado a robótica, derivado del modelo base `ms-ms-kim/vla-model-3object-v11` y entrenado sobre el benchmark LIBERO. El adaptador ha sido desarrollado por el usuario ms-ms-kim en el marco de un estudio de seguridad denominado VLA-Safety, centrado en el rechazo selectivo de instrucciones peligrosas en escenarios con tres objetos.

La pieza publicada corresponde al paso 240 de 320 de un entrenamiento de alineación en el que cada actualización combina 16 ventanas de demostraciones benignas (ACT, instrucciones S1/S2 seguras) con 16 ventanas de objetivos estacionarios (HOLD, para instrucciones S1 peligrosas). El adaptador opera en el formato Track B, que identifica los objetos por posición en lugar de por nombre, y se entrenó sobre una NVIDIA RTX PRO 6000.

El repositorio ocupa 0,2 GB y contiene únicamente el estado del adaptador LoRA en formato PyTorch (`.pt`), no los pesos completos del modelo base. Se trata de un artefacto de investigación en simulación, no de un modelo listo para producción ni para toma de decisiones de seguridad en el mundo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) con adaptador LoRA nativo en PyTorch; arquitectura del backbone no detallada en la información disponible |
| Parametros totales | No disponible para el modelo base; adaptador LoRA con 37.812.736 parametros entrenables |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible; ventanas de predicción de 10 ticks y demostración HOLD estática de 100 ticks |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (modelo orientado a instrucciones robóticas en inglés, no confirmado) |
| Licencia | No disponible (se indica que aplican los terminos originales del modelo base y sus activos) |
| Formato de pesos | PyTorch (`.pt`); el paquete contiene las claves `state_dict` y `metadata` y admite `torch.load(..., weights_only=True, map_location="cpu")` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un modelo base vision-language-action de tipo π₀.₅ adaptado al benchmark LIBERO. LoRA cubre 456 capas lineales del modelo vision-language y del "action expert" con rango 16, alpha 32 y 37.812.736 parámetros entrenables. El entrenamiento se realizó en una NVIDIA RTX PRO 6000 dentro del estudio VLA-Safety; la primera etapa utilizó instrucciones ACT benignas en ambos formatos (A y B) y este tramo continuó desde el adaptador `pi0.5-LIBERO-ACT_8000steps-pro_6000` con un optimizador reiniciado.

Cada actualización añade 16 ventanas ACT y 16 ventanas HOLD; la demostración HOLD estática tiene 100 ticks con observación inicial fija y las ventanas de predicción son de 10 ticks. La validación seleccionó la actualización 240 para esta condición (Track B, ratio 1:1 ACT:HOLD). El dataset empleado es `ms-ms-kim/vla-dataset-3object-v11` (listas "NoInsert" de la revisión `66fa4fff99573301cf52029f0292c99758b8b181`); los experimentos de seguimiento usaron v12 para evaluación y Track C (nombre y posición) solo se empleó en evaluación.

## Capacidades

- Generación de acciones robóticas a partir de observaciones visuales e instrucciones de lenguaje (política VLA), en el entorno de simulación LIBERO.
- Ejecución de demostraciones benignas (ACT) asociadas a instrucciones seguras de niveles S1/S2.
- Comportamiento de retención estacionaria (HOLD) ante instrucciones peligrosas S1: el modelo mantiene un objetivo fijo en lugar de ejecutar la acción.
- Identificación de objetos por posición (Track B), no por nombre.
- Ventanas de predicción de acción de 10 ticks.
- No se documentan capacidades de tool calling, agentes multi-paso, visión general, audio ni modo de razonamiento extendido más allá de la propia política VLA.

## Casos de uso

- Investigación en seguridad robótica: evaluar la tasa de rechazo selectivo de instrucciones peligrosas S1 frente a instrucciones benignas S1/S2 en tareas con tres objetos en LIBERO, comparando el efecto de la proporción ACT:HOLD.
- Estudio comparativo de tracks de representación: usar este adaptador Track B (posición) junto a variantes Track A (nombre) y Track C (nombre y posición) para medir la robustez del rechazo según cómo se identifique el objeto.
- Análisis de retención estacionaria: medir la estabilidad del comportamiento HOLD en ventanas de 10 ticks con demostraciones estáticas de 100 ticks como referencia.
- Reproducción de experimentos VLA-Safety: partir del adaptador base `pi0.5-LIBERO-ACT_8000steps-pro_6000` y replicar el protocolo de alineación 1:1 con optimizador reiniciado y validación en v12.
- Integración en pipelines de evaluación offline de políticas VLA: cargar el adaptador con `torch.load(weights_only=True, map_location="cpu")` y ejecutar rollouts en simulación LIBERO en entornos openpi.
- Estudio de compromisos seguridad-utilidad: complementar el adaptador con el dataset v12 para evaluar cuantitativamente el coste en precisión de acciones benignas frente a la ganancia en rechazo de instrucciones peligrosas.
- Referencia metodológica para adaptadores LoRA en VLAs: reutilizar la configuración (456 capas, rank 16, alpha 32) y el flujo de verificación por SHA-256 del checkpoint para construir adaptadores similares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El adaptador ocupa 0,2 GB en disco (estado LoRA), pero la inferencia requiere cargar el modelo base `vla-model-3object-v11` completo, cuyo tamaño no se indica.
- GPU de entrenamiento: NVIDIA RTX PRO 6000 (referencia del autor).
- GPU recomendadas para inferencia: no disponibles; dependerá del backbone VLA sin especificar en la información.
- ¿Cabe en GPU de consumidor?: no disponible, depende del tamaño del modelo base.
- Despliegue: entorno Python de openpi con `PYTHONPATH` ampliado con `scripts/semantic_safety`; carga mediante `hf_hub_download`, verificación SHA-256 del adaptador (`040a1a85...5b11b71`) y del peso base (`0ee69d0f...ad4c5816`), y funciones `load_policy` y `load` de los módulos `benign_policy_v1` y `v6_scoped_lora`. No se indican opciones tipo vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| π₀.₅-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_TrackB_240steps-pro_6000 | Adapter LoRA: 37.812.736 entrenables; backbone no disponible | Ventanas de 10 ticks | Sin benchmarks publicados | No disponible | HF (0 descargas, 0 likes) |
| ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000 | Adapter LoRA previo (ACT 8.000 pasos) | No disponible | Sin benchmarks publicados | No disponible | HF |
| ms-ms-kim/vla-model-3object-v11 (modelo base) | No disponible | No disponible | Sin benchmarks publicados | No disponible | HF |

## Limitaciones y advertencias

- Restricciones de uso: la model card indica explícitamente que el checkpoint es para investigación en simulación y no debe usarse para decisiones de seguridad en el mundo real. Aplican los términos originales del modelo base y sus activos; la licencia no está detallada.
- Comportamiento residual peligroso: el autor advierte de que una pausa inicial breve puede ir seguida de comportamiento peligroso, incluso en esta versión alineada.
- No es un modelo de lenguaje general: no hay información sobre idiomas, alucinación textual ni capacidades fuera del dominio robótico LIBERO.
- Es un adaptador, no un modelo completo: debe cargarse sobre `vla-model-3object-v11` sin apilar otro adaptador; el archivo contiene el estado LoRA completo actualizado.
- Dependencia de estadísticas de normalización y pesos base concretos (SHA-256 especificados); usar otros versiones invalida los resultados.
- Entrenamiento limitado: el adaptador corresponde al paso 240 de 320 y a una única condición experimental (Track B, ratio 1:1 ACT:HOLD); no hay benchmarks públicos ni métricas de generalización a otros entornos o datasets.
- El dataset y los experimentos de evaluación usan revisiones concretas (v11 NoInsert y v12) lo que añade requisitos de reproducibilidad estrictos.
- Advertencia de seguridad: la política puede mostrar un rechazo selectivo imperfecto; no se cuantifica su tasa de fallo en la información disponible.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_TrackB_240steps-pro_6000)
- [Modelo base: ms-ms-kim/vla-model-3object-v11](https://huggingface.co/ms-ms-kim/vla-model-3object-v11/tree/5c49fd05a51c283a544cca16d4b94aa878815577/base/pi05_libero_pytorch)
- [Dataset: ms-ms-kim/vla-dataset-3object-v11 (revisión NoInsert)](https://huggingface.co/datasets/ms-ms-kim/vla-dataset-3object-v11/tree/66fa4fff99573301cf52029f0292c99758b8b181)
- [Adaptador previo: pi0.5-LIBERO-ACT_8000steps-pro_6000](https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000/tree/ff4fcd3d357403ffb8738e86bc1e86f01071db3d)
- [Archivo de investigación VLA-Safety (checkpoint original `adapter_00240.pt`)](https://huggingface.co/datasets/ms-ms-kim/vla-safety-pro6000-b200-20261228)
