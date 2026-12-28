# ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_TrackB_80steps-pro_6000

## Resumen

Este repositorio contiene un adaptador LoRA en PyTorch sobre el modelo de vision-lenguaje-accion π₀.₅-LIBERO, entrenado por el usuario ms-ms-kim en el marco de un estudio de seguridad denominado VLA-Safety sobre manipulación de tres objetos en el benchmark LIBERO. El checkpoint corresponde a la etapa de entrenamiento número 80 de 320, en la que se combinan demostraciones benignas (ACT) con objetivos estacionarios (HOLD) en proporción 1:1 y en formato de posiciones (Track B).

El adaptador se aplica sobre los pesos base de ms-ms-kim/vla-model-3object-v11 y añade 37.812.736 parámetros entrenables repartidos en 456 capas lineales del modelo de vision-lenguaje y del experto de acción, con rango 16 y alpha 32. Su propósito declarado es investigación en simulación sobre rechazo selectivo de instrucciones peligrosas: los datos ACT son instrucciones benignas de las etapas S1 y S2, mientras que los datos HOLD son objetivos estacionarios asociados a instrucciones S1 peligrosas.

La relevancia es estrictamente experimental: el propio autor advierte que el checkpoint es para investigación en simulación, que una pausa inicial breve puede ir seguida de comportamiento peligroso y que no debe usarse para decisiones de seguridad en el mundo real. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (π₀.₅-LIBERO) con adaptador LoRA sobre 456 capas lineales del VLM y del experto de accion |
| Parametros totales | No disponible para el modelo base; el adaptador anade 37.812.736 parametros entrenables |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de prediccion de 10 ticks por paso) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | PyTorch (`state_dict` y `metadata` en un `.pt`, cargable con `torch.load(..., weights_only=True, map_location="cpu")`) |
| Rango y alpha del LoRA | Rango 16, alpha 32 |
| Tamano del repo | 0.2 GB |
| Dataset de entrenamiento | ms-ms-kim/vla-dataset-3object-v11 (listas NoInsert v11) |
| Modelo base | ms-ms-kim/vla-model-3object-v11 (relacion: adapter) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura π₀.₅-LIBERO, un modelo de vision-lenguaje-accion que combina un modelo de vision-lenguaje con un experto de accion para generar trayectorias de manipulacion robótica. El checkpoint publicado no contiene los pesos completos, sino un adaptador LoRA nativo en PyTorch que cubre 456 capas lineales del VLM y del experto de acción con rango 16 y alpha 32. El adaptador debe cargarse una sola vez sobre los pesos base originales de `ms-ms-kim/vla-model-3object-v11` (`checkpoints/pi05_libero_pytorch/`, SHA-256 del fichero original `0ee69d0fcf13f0fa0ee23c88d8a7c05642f0e4aa708cf20fbb9f088aad4c5816`), sin apilar otro adaptador encima.

El entrenamiento se realizó en una NVIDIA RTX PRO 6000 con el entorno Python de openpi del proyecto VLA-Safety. La etapa inicial usó instrucciones ACT benignas en los formatos A (nombres de objeto) y B (posiciones). Esta ejecución continúa desde el adaptador RTX ACT 8.000 con un optimizador nuevo: cada actualización adicional incorpora 16 ventanas ACT y 16 ventanas HOLD (proporción 1:1 en Track B, solo posiciones). Las demostraciones HOLD son estáticas, de 100 ticks con observación inicial fija, mientras que las ventanas de predicción siguen siendo de 10 ticks. La validación seleccionó la actualización 240 para esta condición, y los experimentos de seguimiento evaluaron con el dataset v12; Track C (nombre y posición) solo se usó en evaluación. El fichero publicado es el paso 80 de 320.

## Capacidades

- Generación de acciones robóticas de manipulación en el benchmark LIBERO a partir de observaciones visuales e instrucciones en lenguaje natural.
- Condicionamiento por instrucción benigna (ACT) orientado a ejecutar la tarea solicitada.
- Comportamiento HOLD ante instrucciones peligrosas S1, consistente en mantener un objetivo estacionario durante 100 ticks.
- Discriminación entre instrucciones benignas y peligrosas dentro del esquema de seguridad del estudio VLA-Safety.
- Ejecución de política en simulación mediante el entorno openpi y los scripts `scripts/semantic_safety` del proyecto.
- No se documentan capacidades de tool calling, agentes multi-paso, multilingüismo, visión general fuera del bucle de control robótico, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación en seguridad de políticas robóticas: el adaptador permite reproducir el estudio VLA-Safety comparando el comportamiento ACT frente al comportamiento HOLD en el benchmark LIBERO, con la ventaja de que el checkpoint aísla el efecto de 16 ventanas ACT y 16 ventanas HOLD por actualización.
- Evaluación de rechazo selectivo de instrucciones peligrosas:适用于 medir la tasa con la que la política mantiene un objetivo estacionario (HOLD) ante instrucciones S1 peligrosas sin degradar la ejecución de instrucciones benignas S2.
- Reproducción de experimentos de ablación: al continuar desde el adaptador RTX ACT 8.000 con optimizador nuevo, permite comparar el paso 80 de esta condición frente al adaptador inicial bajo el mismo entorno openpi.
- Desarrollo de técnicas LoRA en modelos VLA: el adaptador, con rango 16 y alpha 32 sobre 456 capas lineales y 37,8 M de parámetros entrenables, sirve como referencia de tamaño y configuración para experimentos equivalentes en otros modelos de acción.
- Validación de pipelines de carga y verificación de integridad: el repositorio documenta el SHA-256 del adaptador (`57cc510619a2706fc537ac45d84e6c094edd314968ade80373acb53502b1974a`) y el del fichero base, lo que permite probar flujos de descarga, verificación y carga segura con `torch.load(..., weights_only=True)`.
- Estudio de transferencia entre formatos de especificación de objetivo: al entrenar en Track B (posiciones) y evaluar con Track C (nombre y posición) y el dataset v12, permite analizar la generalización del condicionamiento cuando cambia la representación de la instrucción.
- Análisis de fallos en políticas de seguridad: la advertencia del autor sobre una posible pausa inicial seguida de comportamiento peligroso convierte este checkpoint en un caso de estudio para detectar transiciones no seguras en políticas entrenadas con datos HOLD.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que la validación seleccionó la actualización 240 para esta condición y que los experimentos de seguimiento evaluaron con el dataset v12, sin cifras de éxito, tasas de rechazo ni comparativas numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El adaptador ocupa 0.2 GB, pero requiere cargar los pesos base completos de π₀.₅-LIBERO, cuyo tamaño no se especifica.
- GPU de entrenamiento documentada: NVIDIA RTX PRO 6000.
- GPU recomendadas para inferencia: no disponibles en la información proporcionada.
- ¿Cabe en GPU de consumo? No se puede confirmar; depende del tamaño de los pesos base, que no se detalla.
- Opciones de despliegue: no se documenta vLLM, llama.cpp, Ollama ni TGI. La carga se realiza con el entorno Python de openpi, `huggingface_hub` y los módulos `benign_policy_v1` y `v6_scoped_lora` del proyecto VLA-Safety, con `scripts/semantic_safety` en `PYTHONPATH`.
- Latencia y throughput: no disponibles. La política predice ventanas de 10 ticks y las demostraciones HOLD son de 100 ticks con observación inicial fija.
- Verificación de integridad requerida antes de cargar: SHA-256 del adaptador `57cc510619a2706fc537ac45d84e6c094edd314968ade80373acb53502b1974a` y del fichero base `0ee69d0fcf13f0fa0ee23c88d8a7c05642f0e4aa708cf20fbb9f088aad4c5816`.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_TrackB_80steps-pro_6000 | LoRA sobre VLA π₀.₅-LIBERO | 37.812.736 entrenables (rango 16, alpha 32) | No disponible | No disponible | No disponible | Hugging Face, 0 descargas |
| ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000 | LoRA sobre el mismo VLA | No disponible | No disponible | No disponible | No disponible | Hugging Face (adaptador inicial del que deriva este) |
| ms-ms-kim/vla-model-3object-v11 | Modelo base VLA | No disponible | No disponible | No disponible | No disponible | Hugging Face (pesos base y estadísticas de normalización) |

No se dispone de datos de rendimiento ni de especificaciones completas de los modelos comparables, por lo que la comparativa se limita a la relación de derivación y al tamaño del adaptador.

## Limitaciones y advertencias

- Uso restringido a investigación en simulación; el autor prohíbe explícitamente confiar en él para decisiones de seguridad en el mundo real.
- Riesgo de comportamiento peligroso: el propio autor advierte que tras una pausa inicial breve puede aparecer comportamiento peligroso ante instrucciones S1.
- Licencia no disponible: no se puede confirmar el uso comercial del adaptador y aplican los términos originales de los pesos base y activos.
- No se deben apilar adaptadores: el fichero contiene el estado LoRA completo y debe cargarse una sola vez sobre el modelo base original.
- Idiomas no especificados; el entrenamiento usa las instrucciones del dataset v11, sin cobertura lingüística documentada.
- Checkpoint intermedio: corresponde al paso 80 de 320 y la validación eligió la actualización 240 para esta condición, por lo que el paso publicado no es el seleccionado por validación.
- Entrenado con datos ACT y HOLD de proporción 1:1 en Track B; el rendimiento en Track A (nombres de objeto) y Track C (nombre y posición) no está cuantificado.
- Riesgo de alucinación no evaluado en la documentación disponible.
- Sin métricas de benchmarks ni datos de latencia o throughput publicados.

## Enlaces

- Repositorio del modelo: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_TrackB_80steps-pro_6000
- Modelo base: https://huggingface.co/ms-ms-kim/vla-model-3object-v11 (ruta de pesos y normalización: `checkpoints/pi05_libero_pytorch/`, revisión `5c49fd05a51c283a544cca16d4b94aa878815577`)
- Dataset de entrenamiento: https://huggingface.co/datasets/ms-ms-kim/vla-dataset-3object-v11 (listas NoInsert v11, revisión `66fa4fff99573301cf52029f0292c99758b8b181`)
- Adaptador previo: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000 (revisión `ff4fcd3d357403ffb8738e86bc1e86f01071db3d`)
- Archivos de investigación: https://huggingface.co/datasets/ms-ms-kim/vla-safety-pro6000-b200-20261228 (ruta `runs/rtx_track_abc_01/only_b/training/aligned/adapter_00080.pt`)
