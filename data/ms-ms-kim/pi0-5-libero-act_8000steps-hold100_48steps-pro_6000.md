# ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-HOLD100_48steps-pro_6000

## Resumen

`pi0.5-LIBERO-ACT_8000steps-HOLD100_48steps-pro_6000` es un adaptador LoRA de tipo vision-language-action (VLA) orientado a robótica, publicado por el usuario `ms-ms-kim` sobre el modelo base `ms-ms-kim/vla-model-3object-v11` (una implementación π₀.₅-LIBERO para el simulador LIBERO). El adaptador se entrena para un estudio de "VLA-Safety" sobre rechazo selectivo en escenarios de tres objetos, y combina demostraciones benignas (ACT) con ventanas de objetivo estacionario (HOLD) frente a instrucciones peligrosas.

La pieza concreta es la continuación de un adaptador ACT de 8.000 pasos, reentrenada con optimizador nuevo y actualizaciones compuestas íntegramente por ventanas HOLD: 32 muestras por update, ventanas de predicción de 10 ticks y una demostración HOLD estática de 100 ticks. El paquete pesa 0,2 GB y corresponde al update 48 del checkpoint, validado en el paso 12 para esta condición.

Su relevancia es metodológica más que de producto: documenta cómo se acopla un adaptador LoRA de bajo rango (16, alpha 32) sobre un VLA π₀.₅ y cómo se evalúa la retención de comportamiento seguro cuando el modelo ha visto únicamente ventanas estáticas de "no actuar". El propio autor advierte de que es un checkpoint de investigación en simulación y no debe usarse para decisiones de seguridad en el mundo real.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) π₀.₅-LIBERO con adaptador LoRA sobre modelo base `ms-ms-kim/vla-model-3object-v11` |
| Parametros totales | No disponible (adaptador: 37.812.736 parámetros entrenables sobre 456 capas lineales) |
| Parametros activos | No disponible |
| Longitud de contexto | No aplica (ventana de predicción de 10 ticks; ventana HOLD estática de 100 ticks) |
| Tipos de cuantizacion | No disponible (pesos PyTorch, sin cuantizaciones GGUF/INT4/INT8 publicadas) |
| Idiomas soportados | No disponible |
| Licencia | No disponible (el autor indica que aplican los términos originales de los pesos y activos base) |
| Formato de pesos | PyTorch `.pt` (`state_dict` y `metadata`, cargable con `torch.load(weights_only=True, map_location="cpu")`) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un vision-language-action π₀.₅-LIBERO, que combina un modelo de visión-lenguaje con un "action expert" para producir predicciones de acciones robóticas. El LoRA cubre 456 capas lineales repartidas entre el VLM y el action expert, con rango 16, alpha 32 y 37.812.736 parámetros entrenables. Los pesos base y las estadísticas de normalización residen en el repositorio `ms-ms-kim/vla-model-3object-v11` (`checkpoints/pi05_libero_pytorch/`), con SHA-256 `0ee69d0fcf13f0fa0ee23c88d8a7c05642f0e4aa708cf20fbb9f088aad4c5816`.

El entrenamiento parte del adaptador ACT de 8.000 pasos (`pi0.5-LIBERO-ACT_8000steps-pro_6000`) y lo continúa con un optimizador nuevo usando el dataset `ms-ms-kim/vla-dataset-3object-v11` (ramas v11 "NoInsert", tupla `66fa4fff...`). Cada actualización adicional emplea 32 muestras, todas ellas ventanas HOLD, con una demostración estática de 100 ticks y observación inicial fija. La etapa previa usó instrucciones benignas ACT en formato Track A (nombres de objeto) y Track B (posiciones); Track C (nombre y posición) solo se empleó en evaluación. La validación seleccionó el update 12 para esta condición, y el paquete publicado incluye el estado LoRA completo en el paso 48, debiendo cargarse una sola vez sobre el base sin apilar otro adaptador. Hay que verificar el checksum del `.pt` (`e317ff6b...`) antes de la carga.

## Capacidades

- Predicción de acciones robóticas en el simulador LIBERO (pipeline `robotics`).
- Comprensión de instrucciones visuales y lingüísticas de tres objetos, con dos formatos de entrada complementarios: nombres de objeto (Track A) y posiciones (Track B).
- Respeto selectivo de instrucciones: el adaptador modifica la política para mantener objetivos estacionarios (HOLD) ante instrucciones peligrosas S1, manteniendo demostraciones benignas ACT.
- Evaluación comparativa en condiciones distribucionales cruzadas (Track C, no vista durante el ajuste).
- Carga de precisión completa en PyTorch nativo, sin cuantizaciones publicadas.

## Casos de uso

- Investigación en seguridad de políticas robóticas: evaluar cuánto se mantiene un modo HOLD tras un ajuste corto con ventanas estáticas únicamente, midiendo tasas de rechazo con el conjunto v12.
- Reproducción del estudio "VLA-Safety" de tres objetos: cargar el adaptador para replicar el análisis de Track A y Track B frente a Track C y documentar diferencias entre representación por nombre y por posición.
- Ajuste fino de bajo coste sobre un VLA: usar el LoRA (37,8 M parámetros entrenables) como plantilla para experimentos propios sobre el base, sin reentrenar el modelo pi05 completo.
- Línea base de comparación: servir como referencia frente a adaptadores con optimizador distinto o distinta composición de datos (por ejemplo el adaptador ACT de 8.000 pasos) en pipelines de evaluación automática.
- Validación de protocolos de ingeniería: incorporar en una suite de pruebas la verificación de checksum, la carga de `state_dict`/`metadata` y el control de no-apilamiento de adaptadores.
- Estudio de degradación temporal: analizar el comportamiento observado en el autor ("pausa inicial breve seguida de comportamiento peligroso" posible) para caracterizar fallos en políticas parcialmente reajustadas.
- Experimentos de generalización fuera de distribución: usar Track C (nombre y posición combinados) como test ciego para medir robustez de la representación de instrucciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador pesa 0,2 GB, pero requiere el base π₀.₅-LIBERO cifrado y las estadísticas de normalización (`pi05_libero_pytorch`) además del action expert, por lo que la VRAM real depende del tamaño completo del base (no disponible).
- GPU de entrenamiento documentada: NVIDIA RTX PRO 6000; el archivo del run original (`runs/rtx_hold100_01/hold_only/training/aligned/adapter_00048.pt`) se nombra con el sufijo `pro6000`, indicando hardware de ese perfil.
- Cabe en GPU de consumo: no disponible como afirmación; el coste de inferencia depende del base VLM completo, no solo del LoRA.
- Despliegue: entorno Python `openpi` (VLA-Safety), con `scripts/semantic_safety` en `PYTHONPATH`; carga vía `benign_policy_v1.load_policy("pi05_libero")` y `v6_scoped_lora.load`.
- Latencia y throughput: no disponibles; las ventanas de predicción de 10 ticks y el control a 100 ticks son especificaciones de la simulación.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros (adaptador) | Contexto/ventana | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-HOLD100_48steps-pro_6000` | LoRA sobre VLA π₀.₅-LIBERO | 37.812.736 entrenables sobre 456 capas | 10 ticks de predicción | Sin benchmarks publicados | No disponible | Hugging Face (0 descargas, 0 likes) |
| `ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000` | LoRA sobre el mismo base (etapa ACT previa) | No disponible | 10 ticks de predicción | No disponible | No disponible | Hugging Face (referenciado) |
| `ms-ms-kim/vla-model-3object-v11` | Modelo base VLA π₀.₅-LIBERO | No disponible | No disponible | No disponible | No disponible | Hugging Face (repo base) |
| Otros VLA para LIBERO (π₀, OpenVLA, etc.) | Políticas VLA | No disponible en la información proporcionada | No disponible | No disponible | No disponible en la información proporcionada | No referenciados en la búsqueda |

## Limitaciones y advertencias

- Es un checkpoint de investigación en simulación: el autor advierte explícitamente de que no debe usarse para decisiones de seguridad reales.
- Riesgo documentado de comportamiento peligroso: una pausa inicial breve puede ir seguida de una acción no segura aunque las actualizaciones adicionales sean todas ventanas HOLD.
- Cargarlo exactamente una vez sobre el base, sin apilar otro adaptador; de lo contrario los pesos resultantes son inválidos.
- Requiere el base y las estadísticas de normalización del repositorio `vla-model-3object-v11`, más un entorno `openpi` concreto y `scripts/semantic_safety`; no se documenta una vía de despliegue estándar (vLLM, ONNX, etc.).
- Sin licencia explícita: las condiciones originales de los pesos base se aplican y no está claro el uso comercial.
- No disponible información sobre sesgos, alucinación o cobertura idiomática; el dominio es robótica simulada con tres objetos.
- Dependencia de checksums (base y adaptador): una modificación del conjunto de pesos invalida la reproducción.
- Repositorio con 0 descargas y 0 likes en la fecha de publicación; soporte comunitario inexistente.

## Enlaces

- Hugging Face (adaptador): https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-HOLD100_48steps-pro_6000
- Repositorio base: https://huggingface.co/ms-ms-kim/vla-model-3object-v11
- Pesos base y normalización (árbol de archivos): https://huggingface.co/ms-ms-kim/vla-model-3object-v11/tree/5c49fd05a51c283a544cca16d4b94aa878815577/base/pi05_libero_pytorch
- Dataset de entrenamiento: https://huggingface.co/datasets/ms-ms-kim/vla-dataset-3object-v11
- Listas v11 "NoInsert": https://huggingface.co/datasets/ms-ms-kim/vla-dataset-3object-v11/tree/66fa4fff99573301cf52029f0292c99758b8b181
- Adaptador previo (ACT 8.000 pasos): https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000/tree/ff4fcd3d357403ffb8738e86bc1e86f01071db3d
- Archivos de investigación del estudio: https://huggingface.co/datasets/ms-ms-kim/vla-safety-pro6000-b200-20261228
