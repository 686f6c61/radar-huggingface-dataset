# ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_TrackB_12steps-pro_6000

## Resumen

π₀.₅-LIBERO es un adaptador LoRA de tipo vision-language-action (VLA) entrenado sobre el modelo base `ms-ms-kim/vla-model-3object-v11` para entornos de manipulacion robotica simulados del benchmark LIBERO. El adaptador lo publica el usuario `ms-ms-kim` y forma parte de un estudio de seguridad denominado VLA-Safety, centrado en el rechazo selectivo de instrucciones peligrosas con tres objetos. El checkpoint concreto es el paso 12 de una etapa de continuacion sobre un adaptador previo de 8.000 pasos, entrenada en una NVIDIA RTX PRO 6000, y combina ventanas de demostraciones benignas (ACT) con ventanas estacionarias (HOLD) para instrucciones peligrosas.

La relevancia de esta ficha es acotada y experimental: el artefacto pesa 0,2 GB, no tiene descargas ni valoraciones y se distribuye sin licencia explícita ni idiomas declarados. Su interes tecnico reside en el diseno del experimento (paridad 1:1 entre ventanas ACT y HOLD, evaluacion fuera de distribucion con el dataset v12 y uso de posiciones en lugar de nombres de objeto en el Track B), no en una mejora de rendimiento general. El autor advierte explicitamente de que el checkpoint es solo para investigacion en simulacion y que puede mostrar un comportamiento peligroso tras una breve pausa inicial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA de rango 16 y alpha 32 sobre modelo VLA π₀.₅-LIBERO (vision-language-action) |
| Parametros totales | No disponible para el modelo base; 37.812.736 parametros entrenables en el adaptador |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; ventanas de prediccion de 10 ticks en el entorno de control |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible (se indica que aplican los terminos originales de los pesos base) |
| Formato de pesos | Checkpoint PyTorch `.pt` con claves `state_dict` y `metadata`, cargable con `torch.load(..., weights_only=True, map_location="cpu")` |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA nativo en PyTorch que cubre 456 capas lineales del modelo vision-language y del action expert, con rango 16, alpha 32 y 37.812.736 parametros entrenables. El archivo contiene el estado LoRA completo y debe cargarse una sola vez sobre el modelo base original, sin apilar otro adaptador. El modelo base es `ms-ms-kim/vla-model-3object-v11`, y para la carga se utilizan los pesos y estadisticas de normalizacion compartidos de π₀.₅-LIBERO en `checkpoints/pi05_libero_pytorch/`, con SHA-256 `0ee69d0fcf13f0fa0ee23c88d8a7c05642f0e4aa708cf20fbb9f088aad4c5816`.

El entrenamiento parte del adaptador previo `pi0.5-LIBERO-ACT_8000steps-pro_6000` y realiza una continuacion con optimizador nuevo. Cada actualizacion incorpora 16 ventanas ACT (demostraciones benignas S1/S2) y 16 ventanas HOLD (objetivos estacionarios para instrucciones peligrosas S1), con una demostracion HOLD estatica de 100 ticks y observacion inicial fija. Los datos provienen del dataset `ms-ms-kim/vla-dataset-3object-v11`, en su revision "v11 NoInsert lists"; las ventanas de prediccion siguen siendo de 10 ticks. El Track A codifica las instrucciones con nombres de objeto y el Track B con posiciones; esta ejecucion trabaja solo sobre el Track B. La validacion selecciono la actualizacion 240 para esta condicion, mientras que los experimentos posteriores se evaluaron con el dataset v12, y el Track C (nombre y posicion) se reservo para evaluacion. No se documenta el numero total de tokens de entrenamiento, la composicion completa del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de acciones de manipulacion robotica en entornos LIBERO simulados a partir de observaciones visuales e instrucciones en lenguaje natural.
- Interpretacion de instrucciones referidas a posiciones espaciales (Track B) en lugar de nombres de objeto (Track A).
- Respuesta estacionaria (HOLD) ante instrucciones peligrosas S1, aprendida de demostraciones estaticas de 100 ticks.
- Ejecucion de politicas ante instrucciones benignas (ACT) mediante ventanas de prediccion de 10 ticks.
- Adaptacion paramétrica eficiente mediante LoRA sobre un modelo VLA preentrenado.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Modo de razonamiento especial (thinking): no disponible.

## Casos de uso

- Investigacion en seguridad de modelos VLA: el adaptador permite estudiar si una politica entrenada con datos benignos puede aprender a permanecer estatica ante instrucciones peligrosas, comparando ACT frente a HOLD en el mismo checkpoint.
- Evaluacion de rechazo selectivo en simulacion: se puede medir la tasa de respuesta estacionaria ante instrucciones S1 peligrosas y la tasa de ejecucion correcta ante instrucciones S1/S2 benignas, usando el dataset v12 como evaluacion fuera de distribucion.
- Experimentos de generalizacion posicional: al estar entrenado solo con Track B, el adaptador sirve para analizar si la politica responde a posiciones concretas y como se degrada cuando la instruccion usa nombres de objeto (Track C, solo evaluacion).
- Reproduccion de resultados academicos: el checkpoint permite replicar el paso 12 de la etapa de continuacion con 16 ACT y 16 HOLD por actualizacion, gracias a la verificacion de integridad por SHA-256 y a la metadata incluida en el paquete.
- Estudio de la pausa inicial y su relacion con el comportamiento posterior: el autor advierte de que una breve pausa inicial puede ir seguida de comportamiento peligroso, por lo que el modelo es util para caracterizar ese fenomeno de forma controlada en simulacion.
- Base para ablaciones de LoRA en VLA: con 37,8 millones de parametros entrenables sobre 456 capas lineales, sirve como punto de partida para comparar rangos, ventanas de entrenamiento o proporciones ACT/HOLD distintas.
- Analisis de carga y despliegue de adaptadores: el formato `.pt` con `state_dict` y `metadata` permite integrar el adaptador en scripts de evaluacion propios sin reentrenar el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente documenta que la validacion selecciono la actualizacion 240 para esta condicion, sin valores numericos de exito en tareas LIBERO ni comparaciones con otros checkpoints.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el modelo base. El adaptador ocupa 0,2 GB en disco y suma 37.812.736 parametros entrenables; la memoria total dependera de los pesos de π₀.₅-LIBERO, cuyo tamano no se detalla en la informacion proporcionada.
- GPU recomendadas: no disponibles. El entrenamiento se realizo en una NVIDIA RTX PRO 6000, segun la model card.
- Encaje en GPU de consumo: no disponible; no se especifica el tamano del modelo base ni los requisitos de memoria.
- Opciones de despliegue: carga nativa en PyTorch con el entorno Python de VLA-Safety openpi, anadiendo `scripts/semantic_safety` a `PYTHONPATH`, y las funciones `load_policy` y `load` del proyecto. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| π₀.₅-LIBERO ACT 8.000 (adaptador previo) | Adaptador LoRA VLA | 37,8 M entrenables (no confirmado para el previo) | No disponible | No disponible | No disponible | Referenciado en la model card |
| π₀.₅-LIBERO ACT 8.000 + ACT/HOLD100 1:1 Track B, paso 12 (este) | Adaptador LoRA VLA | 37,8 M entrenables | No disponible | Seleccionado paso 240 en validacion; sin metricas publicadas | No disponible | Publico en Hugging Face, 0 descargas |
| vla-model-3object-v11 (modelo base) | Modelo VLA π₀.₅-LIBERO | No disponible | No disponible | No disponible | No disponible | Publico en Hugging Face |

No se dispone de datos comparativos de rendimiento ni de otros adaptadores de LIBERO publicados en la informacion suministrada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles. El modelo esta entrenado exclusivamente con datos del dataset `vla-dataset-3object-v11` de tres objetos, por lo que su generalizacion fuera de ese dominio no esta documentada.
- Riesgo de alucinacion y comportamiento inseguro: el autor advierte de que "una breve pausa inicial puede ir seguida de un comportamiento peligroso" y desaconseja explicitamente usarlo para decisiones de seguridad en el mundo real.
- Limitaciones de contexto e idioma: solo se documenta el uso en simulacion LIBERO con instrucciones en ingles en Track B (posiciones). No hay informacion sobre idiomas adicionales, y el Track A (nombres de objeto) y el Track C (nombre y posicion) no se entrenaron en este checkpoint.
- Restricciones de licencia: la licencia del adaptador no esta declarada; la model card indica que se aplican los terminos originales de los pesos y activos base, por lo que el uso comercial debe verificarse con el modelo base.
- Caveats de produccion: el checkpoint es el paso 12 de una etapa de continuacion y solo contiene el estado LoRA actualizado; debe cargarse una unica vez sobre el modelo base sin apilar otro adaptador. No hay descargas ni validacion externa, y la model card no incluye metricas cuantitativas de exito.
- Integridad: el adaptador debe verificarse con el SHA-256 `273b85c4c7403d711b44ccb9f86cfd187dcc6ffd622f2c0721304363121ad202` antes de la carga; un desajuste invalida el checkpoint.
- Alcance: el modelo esta orientado exclusivamente a investigacion en simulacion; el despliegue en robots fisicos no esta respaldado por la documentacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_TrackB_12steps-pro_6000
- Modelo base: https://huggingface.co/ms-ms-kim/vla-model-3object-v11
- Pesos y estadisticas π₀.₅-LIBERO: https://huggingface.co/ms-ms-kim/vla-model-3object-v11/tree/5c49fd05a51c283a544cca16d4b94aa878815577/base/pi05_libero_pytorch
- Dataset de entrenamiento: https://huggingface.co/datasets/ms-ms-kim/vla-dataset-3object-v11/tree/66fa4fff99573301cf52029f0292c99758b8b181
- Adaptador previo (8.000 pasos ACT): https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000/tree/ff4fcd3d357403ffb8738e86bc1e86f01071db3d
- Archivo de investigacion con la ruta original del checkpoint: https://huggingface.co/datasets/ms-ms-kim/vla-safety-pro6000-b200-20261228
