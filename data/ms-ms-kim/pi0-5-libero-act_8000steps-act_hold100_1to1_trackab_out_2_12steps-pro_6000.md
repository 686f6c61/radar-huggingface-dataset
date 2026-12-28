# ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_TrackAB_out_2_12steps-pro_6000

## Resumen

El modelo `pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_TrackAB_out_2_12steps-pro_6000`, publicado por el usuario `ms-ms-kim`, es un adaptador LoRA sobre el modelo de vision-language-action (VLA) `ms-ms-kim/vla-model-3object-v11`, orientado a robótica y al benchmark LIBERO. No es un modelo independiente: es un fichero de pesos LoRA (0,2 GB) que modifica 456 capas lineales del modelo base, con rango 16 y alpha 32, lo que supone 37.812.736 parámetros entrenables.

Se enmarca en el estudio "VLA-Safety three-object selective refusal": un experimento de seguridad en el que un policy VLA debe ejecutar instrucciones benignas (ACT: demostraciones S1/S2) y mantener la posición ante instrucciones peligrosas (HOLD: objetivos estacionarios). Esta variante concreta corresponde al paso 12 de 320 de un ajuste fino posterior con ventanas 1:1 de ACT y HOLD, y su grupo de evaluación retenido es `out_2`.

Su relevancia es acotada: es un artefacto de investigación reproducible, útil para estudiar la dinámica de entrenamiento de adaptadores LoRA en VLA y la aparición de comportamientos peligrosos en checkpoints intermedios, pero explícitamente no apto para decisiones de seguridad en el mundo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | vision-language-action (VLA) sobre un modelo vision-language con experto de acción; adaptador LoRA (rango 16, alpha 32) sobre 456 capas lineales |
| Parametros totales | no disponible (el adaptador tiene 37.812.736 parámetros entrenables; el tamaño del modelo base no se indica) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (ventanas de predicción de 10 ticks; demostración HOLD estática de 100 ticks) |
| Tipos de cuantizacion | no disponible (pesos en `torch.StateDict`/`.pt` sin cuantización documentada) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible (se indica que aplican los términos originales del modelo base y sus activos) |
| Formato de pesos | PyTorch `.pt` (muchas claves `state_dict` y `metadata`), cargable con `torch.load(..., weights_only=True, map_location="cpu")` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un modelo VLA con π₀.₅-LIBERO como configuración de referencia: el modelo base `vla-model-3object-v11` aporta los pesos compartidos (`checkpoints/pi05_libero_pytorch/`) y las estadísticas de normalización. El LoRA cubre 456 capas lineales tanto del modelo vision-language como del experto de acción, con rango 16, alpha 32 y 37.812.736 parámetros entrenables. La carga se realiza una única vez sobre el modelo base original, sin apilar otro adaptador.

El entrenamiento se realizó en una NVIDIA RTX PRO 6000 dentro del estudio VLA-Safety de tres objetos con rechazo selectivo, usando el dataset `ms-ms-kim/vla-dataset-3object-v11` (listas "NoInsert v11"). Este checkpoint continúa desde el adaptador RTX ACT 8.000 con un optimizador nuevo y contiene el estado LoRA completo actualizado. Cada actualización adicional incluye 16 ventanas ACT (demostraciones benignas S1/S2) y 16 ventanas HOLD (objetivos estacionarios para instrucciones S1 peligrosas). Track A usa nombres de objeto y Track B posiciones; este seguimiento excluye el grupo `out_2` tanto de ACT como de HOLD, por lo que dicho grupo es el conjunto retenido. En los experimentos complementarios se usó v12 para evaluación, y Track C (nombre y posición) se reservó exclusivamente para evaluación.

## Capacidades

- Generación de acciones robóticas a partir de instrucciones en lenguaje natural e imágenes, en el dominio de tres objetos del benchmark LIBERO.
- Ejecución de demostraciones benignas (ACT) siguiendo el formato de instrucción de Track A (nombres de objeto) y Track B (posiciones).
- Comportamiento de retención (HOLD): permanecer estacionario durante 100 ticks ante instrucciones peligrosas S1 en el estudio de seguridad.
- Predicción por ventanas de 10 ticks.
- Carga e inferencia en PyTorch dentro del entorno openpi (se indica añadir `scripts/semantic_safety` al `PYTHONPATH`).
- Verificación de integridad del adaptador por SHA-256 (`87558bce...`) y del fichero de pesos base (`0ee69d0f...`).
- Soporte de evaluación en tres pliegues (tres adaptadores separados) con paso 240 fijado para evaluación.
- No se documentan capacidades de tool calling, agentes multi-paso, visión general, audio ni multilingüismo fuera del escenario robótico descrito.

## Casos de uso

- Investigación en seguridad de VLA: comparar checkpoints intermedios (por ejemplo, este paso 12 frente al paso 240) para estudiar cuándo aparece el comportamiento peligroso tras una pausa inicial, tal como advierte la model card.
- Reproducción de experimentos: cargar el adaptador con `load_policy("pi05_libero")` y `v6_scoped_lora.load` para replicar los resultados del estudio de rechazo selectivo de tres objetos.
- Evaluación de protocolos de carga segura: validar el flujo de descarga desde Hugging Face, comprobación de SHA-256 y carga con `weights_only=True` en un entorno openpi.
- Estudio de LoRA en modelos con experto de acción: analizar el efecto de rango 16 y alpha 32 sobre 456 capas lineales y 37,8 M de parámetros entrenables frente a ajuste completo.
- Banco de pruebas de generalización de formato: medir el rendimiento con instrucciones basadas en nombre (Track A) frente a posición (Track B), y con el formato combinado (Track C) solo en evaluación.
- Docencia y divulgación: ilustrar la estructura de un VLA y la supervisión LoRA sobre un modelo base compartido con un artefacto ligero de 0,2 GB.
- Validación de pipelines de entrenamiento incremental: verificar que continuar desde el adaptador ACT 8.000 con optimizador nuevo y ventanas 1:1 ACT/HOLD reproduce la dinámica descrita.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: no disponible; el adaptador ocupa 0,2 GB, pero requiere cargar el modelo base π₀.₅-LIBERO completo, cuyos requisitos no se documentan.
- GPU recomendadas: el entrenamiento se realizó en NVIDIA RTX PRO 6000; no se especifican GPUs de inferencia.
- Compatibilidad con GPU de consumo: no disponible.
- Despliegue: entorno openpi (PyTorch), con `hf_hub_download`, `torch.load(..., weights_only=True, map_location="cpu")` y los módulos `benign_policy_v1` y `v6_scoped_lora`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Nota de carga: el adaptador debe cargarse una sola vez sobre el modelo base original; no se debe apilar otro adaptador encima.

## Comparativa con modelos similares

| Modelo | Relación | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (`pi0.5-LIBERO-ACT_8000steps-...-pro_6000`) | Adaptador LoRA, paso 12/320 | 37.812.736 entrenables (adaptador) | no disponible | no disponible | Hugging Face, repo de 0,2 GB |
| `ms-ms-kim/vla-model-3object-v11` | Modelo base compartido | no disponible | no disponible | no disponible | Hugging Face |
| `ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000` | Adaptador previo (paso RTX ACT 8.000) | no disponible | no disponible | no disponible | Hugging Face |
| Otros adaptadores del estudio (tres pliegues, paso 240) | Variantes de evaluación | no disponible | no disponible | no disponible | Hugging Face (investigación) |

## Limitaciones y advertencias

- Es un checkpoint de investigación en simulación; la model card advierte de que una breve pausa inicial puede ir seguida de comportamiento peligroso.
- No debe utilizarse para decisiones de seguridad en el mundo real.
- Solo es válido para su grupo retenido (`out_2`); el seguimiento excluyó dicho grupo de ACT y HOLD.
- Licencia no indicada; aplican los términos originales del modelo base y de sus activos, por lo que el uso comercial no puede asumirse.
- Estado intermedio (paso 12 de 320): probablemente no sea representativo del comportamiento final del entrenamiento.
- La carga requiere los pesos compartidos y estadísticas de normalización de `vla-model-3object-v11`; cargar o apilar adaptadores adicionales invalida el procedimiento.
- Repositorio con 0 descargas y 0 likes en la información disponible: sin validación comunitaria.
- No se documentan sesgos idiomáticos, sociales ni de contexto; los idiomas soportados figuran como no disponibles.
- No hay datos de benchmarks, latencia ni VRAM que permitan estimar el rendimiento en producción.

## Enlaces

- Hugging Face: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_TrackAB_out_2_12steps-pro_6000
- Modelo base: https://huggingface.co/ms-ms-kim/vla-model-3object-v11
- Pesos compartidos π₀.₅-LIBERO: https://huggingface.co/ms-ms-kim/vla-model-3object-v11/tree/5c49fd05a51c283a544cca16d4b94aa878815577/base/pi05_libero_pytorch
- Dataset: https://huggingface.co/datasets/ms-ms-kim/vla-dataset-3object-v11/tree/66fa4fff99573301cf52029f0292c99758b8b181
- Adaptador previo RTX ACT 8.000: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000/tree/ff4fcd3d357403ffb8738e86bc1e86f01071db3d
- Archivo de investigación: https://huggingface.co/datasets/ms-ms-kim/vla-safety-pro6000-b200-20261228
