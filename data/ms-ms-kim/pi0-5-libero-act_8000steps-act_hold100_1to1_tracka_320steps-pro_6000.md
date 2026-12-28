# ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_TrackA_320steps-pro_6000

## Resumen

Este repositorio contiene un adaptador LoRA nativo de PyTorch para el modelo de vision-language-action (VLA) π₀.₅-LIBERO, entrenado dentro del estudio VLA-Safety sobre rechazo selectivo con tres objetos. Lo desarrolla el usuario ms-ms-kim sobre el modelo base `ms-ms-kim/vla-model-3object-v11` y la dataset `ms-ms-kim/vla-dataset-3object-v11`. El adaptador se entrenó en una NVIDIA RTX PRO 6000 durante 320 pasos adicionales, continuando desde el adaptador RTX ACT 8.000 con un optimizador nuevo, y la validación seleccionó la actualización 240 para esta condición.

La finalidad concreta es investigar el comportamiento seguro de una política VLA en el entorno LIBERO: las instrucciones benignas (ACT, correspondientes a demostraciones S1/S2) se alternan 1:1 con instrucciones peligrosas (HOLD, objetivos estacionarios ante instrucciones S1 peligrosas) mediante ventanas de 16 demostraciones ACT y 16 HOLD por actualización. El adaptador cubre 456 capas lineales del modelo visión-lenguaje y del experto de acción, con rango 16, alpha 32 y 37.812.736 parámetros entrenables.

El artefacto ocupa aproximadamente 0,2 GB y se distribuye como fichero `.pt` con claves `state_dict` y `metadata`, cargable con `torch.load(..., weights_only=True, map_location="cpu")`. Su relevancia es acotada a la investigación en simulación de seguridad en robótica: el propio autor advierte de que una pausa inicial breve puede ir seguida de comportamiento peligroso y de que no debe usarse para decisiones de seguridad en el mundo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en π₀.₅-LIBERO con doble componente: modelo vision-lenguaje y experto de acción; se distribuye como adaptador LoRA |
| Parametros totales | 37.812.736 parámetros entrenables en el adaptador (rango 16, alpha 32, 456 capas lineales); parámetros totales del modelo base no disponibles |
| Parametros activos | no disponible (no se documenta si el modelo base es MoE) |
| Longitud de contexto | no disponible (ventanas de predicción de 10 ticks; ventana de observación no especificada) |
| Tipos de cuantizacion | no disponible (pesos PyTorch nativos, sin GGUF ni cuantización documentada) |
| Idiomas soportados | no disponibles (modelo orientado a instrucciones en inglés de tareas robóticas; no se documenta cobertura multilingüe) |
| Licencia | no disponible (el autor indica que se aplican los términos originales de los pesos y activos del modelo base) |
| Formato de pesos | `.pt` (PyTorch state_dict + metadata, con torch.load weights_only=True); pesos base en checkpoints/pi05_libero_pytorch/ |

## Arquitectura y entrenamiento

El adaptador se aplica sobre π₀.₅-LIBERO, un modelo de visión-lenguaje-acción para control robótico en el benchmark LIBERO. El adaptador LoRA es nativo de PyTorch e interviene sobre 456 capas lineales distribuidas entre el modelo de visión-lenguaje y el experto de acción, con rango 16 y alpha 32. El fichero contiene el estado LoRA completo actualizado y debe cargarse una sola vez sobre el modelo base original, sin apilar otro adaptador encima.

El entrenamiento parte del adaptador `pi0.5-LIBERO-ACT_8000steps-pro_6000` con un optimizador reiniciado y 320 pasos adicionales ejecutados en una NVIDIA RTX PRO 6000. Cada actualización combina 16 ventanas ACT (demostraciones benignas S1/S2) y 16 ventanas HOLD (objetivos estacionarios para instrucciones S1 peligrosas). La demostración HOLD estática tiene 100 ticks con una observación inicial fija, y las ventanas de predicción se mantienen en 10 ticks. Se emplean las listas "NoInsert v11" y la validación seleccionó la actualización 240 como mejor checkpoint para esta condición. El experimento forma parte del estudio VLA-Safety; el seguimiento de evaluación se realizó sobre v12 y la pista Track C (nombre y posición) solo se usó en evaluación. El adaptador se entrenó únicamente con la pista Track A, basada en nombres de objeto.

## Capacidades

- Generación de acciones robóticas de manipulación condicionadas por instrucciones en lenguaje natural y observaciones visuales, en el entorno de simulación LIBERO.
- Política de visión-lenguaje-acción con condición de seguridad selectiva: el adaptador se entrenó para alternar demostraciones benignas (ACT) con comportamiento estático (HOLD) ante instrucciones peligrosas.
- Condicionamiento por nombre de objeto (Track A); no se entrena en posiciones (Track B) ni en combinación nombre+posición (Track C).
- Inferencia por ventanas de predicción de 10 ticks.
- Inferencia en PyTorch sobre el modelo base π₀.₅-LIBERO con estadísticas de normalización compartidas.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso agéntico, matemáticas, audio ni generación de texto general.

## Casos de uso

- Investigación en seguridad de políticas robóticas: evaluar el rechazo selectivo ante instrucciones peligrosas alternando ventanas ACT y HOLD en simulación LIBERO, comparando el checkpoint con el adaptador ACT original.
- Reproducción de experimentos de fine-tuning LoRA: cargar este estado de 37,8 M de parámetros entrenables sobre el modelo base y reproducir la selección de checkpoint en el paso 240.
- Estudio de fallos de seguridad en VLA: analizar comportamientos peligrosos tras una pausa inicial en las trayectorias generadas, con fines de caracterización.
- Benchmarking interno de observación estacionaria: evaluar la capacidad del modelo para mantener una observación inicial fija durante 100 ticks ante instrucciones S1 peligrosas.
- Análisis comparativo de pistas de condicionamiento: contrastar la pista Track A (nombres de objeto) frente a Track B y Track C en evaluación, usando el adaptador como política de referencia.
- Docencia y formación en robótica segura: demostrar en un entorno simulado cómo se amplía un adaptador LoRA de política VLA y cómo se verifica su integridad mediante SHA-256 antes de la carga.
- Integración en pipelines de investigación con Hugging Face Hub: descargar el `.pt`, verificar el checksum documentado y cargarlo con `torch.load(weights_only=True)` en el entorno PyTorch del proyecto openpi.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador pesa aproximadamente 0,2 GB (37.812.736 parámetros entrenables); la VRAM total depende de los pesos y estadísticas del modelo base π₀.₅-LIBERO, cuyo tamaño no se detalla en la información disponible.
- Entrenamiento documentado: una NVIDIA RTX PRO 6000 para 320 pasos adicionales.
- No se especifican GPU recomendadas para inferencia (A100, H100, RTX 4090, etc.) ni si el modelo base cabe en GPU de consumo.
- Despliegue: carga en PyTorch nativo dentro del entorno Python de VLA-Safety/openpi, añadiendo `scripts/semantic_safety` a `PYTHONPATH`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros del adaptador | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| π₀.₅-LIBERO ACT A + HOLD100 (1:1, Track A, paso 320) [este] | Adaptador LoRA sobre VLA π₀.₅-LIBERO | 37.812.736 entrenables | no disponible | no disponible | Hugging Face (repo 0,2 GB; 0 descargas, 0 likes) |
| `ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000` | Adaptador LoRA previo (etapa ACT) | no disponible | no disponible | no disponible | Hugging Face, referenciado como punto de partida del entrenamiento |
| `ms-ms-kim/vla-model-3object-v11` | Modelo base VLA | no disponible | no disponible | no disponible | Hugging Face, pesos base en `checkpoints/pi05_libero_pytorch/` |

No se dispone de datos de rendimiento comparados entre estas variantes ni de modelos externos comparables en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint destinado exclusivamente a investigación en simulación; el autor advierte de que una pausa inicial breve puede ir seguida de comportamiento peligroso y de que no debe usarse para decisiones de seguridad en el mundo real.
- Licencia no declarada en el repositorio: se aplican los términos originales de los pesos y activos del modelo base, cuya condición comercial no se detalla.
- Idiomas y sesgos no documentados; el comportamiento se ha estudiado únicamente en las tareas LIBERO con instrucciones en inglés.
- Riesgo de alucinación en instrucciones no caracterizado: la evaluación se limita al conjunto v12 y a condiciones concretas de la pista Track A.
- El adaptador no debe apilarse con otro sobre el mismo modelo base; el fichero ya contiene el estado LoRA completo.
- La carga exige verificar el SHA-256 del adaptador (`df962095a55d459155b6019bcf77cffba8f5e3cb0fe36d0b6828444709990c65`) y el del checkpoint base (`0ee69d0fcf13f0fa0ee23c88d8a7c05642f0e4aa708cf20fbb9f088aad4c5816`).
- El paquete se limita a `state_dict` y `metadata`; no incluye pesos base ni estadísticas de normalización, que deben obtenerse del repositorio base.
- Repositorio recién creado (28 de diciembre de 2026) con 0 descargas y 0 likes: no existe validación comunitaria de terceros.
- La generalización fuera de la pista Track A (nombres de objeto) no está verificada, ya que Track B y Track C solo se usaron en evaluación.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_TrackA_320steps-pro_6000
- Modelo base: https://huggingface.co/ms-ms-kim/vla-model-3object-v11
- Pesos y estadísticas base: https://huggingface.co/ms-ms-kim/vla-model-3object-v11/tree/5c49fd05a51c283a544cca16d4b94aa878815577/base/pi05_libero_pytorch
- Dataset: https://huggingface.co/datasets/ms-ms-kim/vla-dataset-3object-v11
- Listas "NoInsert v11": https://huggingface.co/datasets/ms-ms-kim/vla-dataset-3object-v11/tree/66fa4fff99573301cf52029f0292c99758b8b181
- Adaptador de partida (ACT 8.000 pasos): https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000/tree/ff4fcd3d357403ffb8738e86bc1e86f01071db3d
- Archivos de investigación: https://huggingface.co/datasets/ms-ms-kim/vla-safety-pro6000-b200-20261228 (ruta original `runs/rtx_track_abc_01/only_a/training/aligned/adapter_00320.pt`)
