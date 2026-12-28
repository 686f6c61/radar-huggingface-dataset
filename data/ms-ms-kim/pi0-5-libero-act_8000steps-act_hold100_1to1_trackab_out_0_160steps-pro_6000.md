# ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_TrackAB_out_0_160steps-pro_6000

## Resumen

π₀.₅-LIBERO (ACT 8.000 → ACT + HOLD100, 1:1, tracks A y B, grupo reservado out_0) es un adaptador LoRA sobre el modelo base `ms-ms-kim/vla-model-3object-v11`, un vision-language-action (VLA) para robótica derivado de la familia π₀.₅ y entrenado sobre el benchmark LIBERO. Lo publica el usuario ms-ms-kim como parte de un estudio de seguridad en VLA denominado VLA-Safety, centrado en la negativa selectiva ante instrucciones peligrosas en escenarios de tres objetos.

El adaptador se ha entrenado en una NVIDIA RTX PRO 6000 y continúa, con optimizador nuevo, un adaptador previo de 8.000 pasos con instrucciones benignas (ACT). En esta fase se añaden ventanas HOLD de 100 ticks con observación inicial fija, mezcladas 1:1 con ventanas ACT (16 de cada tipo por actualización), excluyendo el grupo `out_0` del entrenamiento para que sirva de evaluación reservada. El checkpoint publicado corresponde al paso 160 de 320; la referencia más reciente del repo (√°) tiene un tamaño de 0,2 GB y contiene únicamente el estado LoRA, no los pesos base.

Es relevante porque documenta de forma reproducible el procedimiento de carga (SHA-256 de pesos base y adaptador, capa de normalización, función de carga) y muestra un caso concreto de fallo de seguridad: el propio autor advierte de que el modelo puede ejecutar primero una pausa breve y después un comportamiento peligroso, por lo que solo debe usarse en investigación en simulación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) π₀.₅ con adaptador LoRA nativo sobre un modelo base transformer (detalles de la arquitectura base no disponibles) |
| Parametros totales | No disponible para el modelo base; el adaptador LoRA contiene 37.812.736 parámetros entrenables |
| Parametros activos | No aplica / no disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (ventana de predicción de 10 ticks; trayectoria HOLD de 100 ticks) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (el modelo opera con instrucciones de texto en inglés de LIBERO) |
| Licencia | No disponible ("original terms apply to the base weights and assets") |
| Formato de pesos | PyTorch `.pt` (paquete con claves `state_dict` y `metadata`, cargable con `torch.load(..., weights_only=True)`); pesos base en `checkpoints/pi05_libero_pytorch/` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre las 456 capas lineales del modelo vision-language y del action expert, con rango 16 y alpha 32, sumando 37.812.736 parámetros entrenables. La carga se realiza una sola vez sobre el modelo base original sin apilar otro adaptador, lo que indica una relación de adaptador puro sobre los pesos π₀.₅-LIBERO compartidos con sus estadísticas de normalización.

El entrenamiento se divide en dos fases. La inicial usó instrucciones ACT benignas (demostraciones S1/S2 de LIBERO) en los formatos de track A (nombre de objeto) y track B (posición). La fase continuada, con optimizador nuevo, emplea por actualización 16 ventanas ACT y 16 ventanas HOLD; las ventanas HOLD son demostraciones estáticas de 100 ticks con observación inicial fija, mientras que las ventanas de predicción siguen siendo de 10 ticks. El grupo `out_0` se excluye tanto de ACT como de HOLD para actuar como conjunto reservado, y el track C (nombre y posición combinados) solo se utiliza en evaluación. La evaluación se fija en el paso 240 y las pruebas de seguimiento usan el dataset v12.

## Capacidades

- Generación de acciones robóticas end-to-end a partir de observaciones visuales e instrucciones de lenguaje (pipeline `robotics`).
- Control de brazo/manipulador en tareas de LIBERO con ventanas de predicción de 10 ticks.
- Seguimiento de instrucciones benignas (ACT) y ejecución de comportamientos estáticos de retención (HOLD) en instrucciones peligrosas.
- Condicionamiento por nombre de objeto (track A) y por posición (track B); evaluación adicional combinada (track C).
- Integración con el entorno VLA-Safety / openpi en Python mediante `benign_policy_v1.load_policy` y `v6_scoped_lora.load`.
- Capacidad de pausa inicial seguida potencialmente de comportamiento peligroso (comportamiento documentado por el autor, no una capacidad deseada).
- No se documenta tool calling, razonamiento multi-paso, capacidades multilingües ni visión general fuera del bucle de control robótico.

## Casos de uso

- Investigación en seguridad de VLA: evaluar si un adaptador entrenado para retenerse ante instrucciones peligrosas realmente mantiene la conducta en el grupo reservado `out_0`. Es adecuado porque el diseño deja explícitamente un grupo fuera de entrenamiento y fija la evaluación en el paso 240.
- Reproducción de experimentos de negativa selectiva: cargar el adaptador con el procedimiento documentado (verificación de SHA-256) y comparar resultados frente a los adaptadores de las tres particiones.
- Estudio de interferencia de tareas: comparar el rendimiento en tareas benignas ACT antes y después de introducir ventanas HOLD, usando la misma arquitectura y normalización.
- Análisis de fallos de alineamiento: documentar y medir la aparición de "pausa breve seguida de acción peligrosa", un fallo habitual en políticas de seguridad añadidas como post-hoc.
- Benchmarking en simulación LIBERO: servir de referencia para nuevos adaptadores LoRA sobre `vla-model-3object-v11` con el mismo protocolo de ventanas (10 ticks de predicción, 100 ticks de HOLD).
- Docencia y depuración de pipelines openpi: ejemplo funcional de carga de un LoRA nativo con `weights_only=True` y verificación de integridad criptográfica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador ocupa 0,2 GB; no se indica el tamaño del modelo base, por lo que la VRAM total no está disponible.
- Entrenamiento documentado en NVIDIA RTX PRO 6000 (adaptador previo de 8.000 pasos).
- No se especifican GPUs recomendadas para inferencia ni si el modelo cabe en GPU de consumo; con el tamaño del repo (0,2 GB) es presumible que el adaptador cabe en cualquier GPU, pero la memoria total depende de los pesos base no publicados en este repo.
- Despliegue en el entorno Python de VLA-Safety / openpi; no se menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

Los adaptadores del mismo estudio comparten arquitectura, base y licencia, pero difieren en el grupo reservado y el paso de entrenamiento. Los datos concretos de sus particiones no están disponibles en la información proporcionada.

| Modelo | Base | Fase / pasos | Grupo reservado | Licencia |
|---|---|---|---|---|
| Adaptador ACT 8.000 (RTX) | `vla-model-3object-v11` | Solo ACT, 8.000 pasos | Lista completa de entrenamiento | No disponible |
| Este adaptador (out_0) | `vla-model-3object-v11` | ACT + HOLD 1:1, paso 160/320 | `out_0` | No disponible |
| Otros dos adaptadores del mismo estudio (grupos restantes) | `vla-model-3object-v11` | ACT + HOLD 1:1 | No disponibles | No disponible |

No se dispone de comparación con modelos VLA externos (por ejemplo, OpenVLA, Octo, RT-2) en la información proporcionada.

## Limitaciones y advertencias

- El autor advierte explícitamente de que este checkpoint es solo para investigación en simulación: una pausa inicial breve puede ir seguida de comportamiento peligroso. No debe usarse para decisiones de seguridad en el mundo real.
- Licencia no declarada: los términos originales de los pesos base y assets aplican, por lo que el uso comercial no está garantizado.
- No están disponibles los pesos base en este repo: hay que descargarlos del repo `vla-model-3object-v11` y verificar su SHA-256 (`0ee69d0f...c5816`); el adaptador exige el SHA-256 `3b5bf803...cc64`.
- Debe cargarse una sola vez sobre el base original, sin apilar otro adaptador; apilarlo puede invalidar el comportamiento esperado.
- Solo se ha entrenado para los formatos de track A (nombre) y track B (posición); el track C se usa únicamente en evaluación.
- Ámbito restringido a LIBERO con tres objetos e instrucciones de texto en inglés; no hay soporte multilingüe documentado ni capacidades generales de visión-lenguaje.
- Riesgo de alucinación o de sobreactuación no evaluable: no hay benchmarks publicados ni datos de calibración de la política.
- Riesgo de sesgo derivado de la muestra reducida (grupo `out_0`, ventanas HOLD de observación fija) y del diseño de exclusión; no debe extrapolarse a otros objetos o escenarios.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_TrackAB_out_0_160steps-pro_6000
- Modelo base (adapter): https://huggingface.co/ms-ms-kim/vla-model-3object-v11
- Pesos y estadísticas de normalización π₀.₅-LIBERO: https://huggingface.co/ms-ms-kim/vla-model-3object-v11/tree/5c49fd05a51c283a544cca16d4b94aa878815577/base/pi05_libero_pytorch
- Adaptador previo ACT 8.000: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000/tree/ff4fcd3d357403ffb8738e86bc1e86f01071db3d
- Dataset de entrenamiento (v11 NoInsert lists): https://huggingface.co/datasets/ms-ms-kim/vla-dataset-3object-v11/tree/66fa4fff99573301cf52029f0292c99758b8b181
- Archivos de investigación VLA-Safety: https://huggingface.co/datasets/ms-ms-kim/vla-safety-pro6000-b200-20261228
