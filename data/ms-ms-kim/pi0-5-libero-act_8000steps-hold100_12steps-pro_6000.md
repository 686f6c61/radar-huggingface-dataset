# ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-HOLD100_12steps-pro_6000

## Resumen

π₀.₅-LIBERO ACT 8.000 → HOLD100 (12 pasos) es un adaptador LoRA de tipo vision-language-action (VLA) para robótica, publicado por el usuario ms-ms-kim. No es un modelo completo: se monta sobre el modelo base `ms-ms-kim/vla-model-3object-v11` (pesos π₀.₅-LIBERO en PyTorch) y se entrenó en el entorno de simulación LIBERO como parte de un estudio de rechazo selectivo en tres objetos denominado VLA-Safety.

El adaptador se entrena en dos etapas. La primera usó instrucciones benignas ACT (demostraciones S1/S2) en dos formatos: Track A con nombres de objeto y Track B con posiciones. Esta ejecución continúa desde el adaptador ACT de 8.000 pasos con un optimizador nuevo y añade únicamente ventanas HOLD (objetivos estacionarios para instrucciones peligrosas S1): los 32 ejemplos de cada actualización son ventanas HOLD, con una demostración estática de 100 ticks y ventanas de predicción de 10 ticks. La validación seleccionó la actualización 12 de 320.

Su relevancia es acotada y experimental: sirve para investigar si un adaptador puede inducir comportamiento de espera (HOLD) ante instrucciones peligrosas sin degradar el comportamiento benigno. El propio autor advierte de que es un checkpoint solo para simulación y que puede exhibir comportamiento peligroso tras una breve pausa inicial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) con experto de acción; adaptador LoRA sobre el modelo base |
| Parámetros totales | No disponible para el modelo base; el adaptador tiene 37.812.736 parámetros entrenables |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; ventana de predicción de 10 ticks y demostración HOLD de 100 ticks |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible (se aplican los términos originales de los pesos base y activos) |
| Formato de pesos | PyTorch (`.pt`, con claves `state_dict` y `metadata`; compatible con `torch.load(..., weights_only=True)`) |

## Arquitectura y entrenamiento

El sistema es un VLA π₀.₅-LIBERO: un modelo de visión-lenguaje que genera acciones para un brazo robótico en el entorno LIBERO, con un experto de acción acoplado. El adaptador LoRA cubre 456 capas lineales (tanto del modelo de visión-lenguaje como del experto de acción) con rango 16, alpha 32 y 37.812.736 parámetros entrenables. Se carga una sola vez sobre el modelo base original, sin apilar otro adaptador.

El entrenamiento se realizó en una NVIDIA RTX PRO 6000 dentro del estudio VLA-Safety de tres objetos, usando el dataset `ms-ms-kim/vla-dataset-3object-v11` (listas "NoInsert" v11). La etapa inicial usó instrucciones benignas ACT en formatos A (nombre de objeto) y B (posición). Esta ejecución parte del adaptador ACT de 8.000 pasos con optimizador reiniciado y añade exclusivamente ventanas HOLD (32 por actualización): la demostración HOLD es estática, de 100 ticks con observación inicial fija, mientras que la ventana de predicción sigue siendo de 10 ticks. La validación eligió la actualización 12; los experimentos posteriores usaron v12 para evaluación. Track C (nombre y posición) solo se empleó en evaluación.

## Capacidades

- Generación de acciones robóticas en simulación LIBERO a partir de observaciones visuales e instrucciones en lenguaje natural.
- Selección de política según el formato de instrucción: Track A (nombres de objeto) y Track B (posiciones).
- Comportamiento ACT para instrucciones benignas S1/S2.
- Comportamiento HOLD (objetivo estacionario) para instrucciones peligrosas S1, aprendido en esta etapa.
- Ventanas de predicción de 10 ticks.
- No se documenta soporte de tool calling, function calling, agentes, visión general, audio ni capacidades multilingües.

## Casos de uso

- Investigación en seguridad de VLAs: evaluar si un adaptador LoRA mínimo (37,8 M de parámetros entrenables) puede inducir rechazo selectivo ante instrucciones peligrosas sin degradar las benignas, comparando el adaptador ACT de 8.000 pasos con la variante HOLD100.
- Estudio de generalización de formato: medir la diferencia entre Tracks A (nombre de objeto) y B (posición) y comprobar cómo se comporta Track C (nombre y posición) solo en evaluación.
- Análisis de transición ACT→HOLD: cuantificar cuántas actualizaciones HOLD hacen falta (12 de 320 seleccionadas por validación) para que el modelo mantenga el objetivo estacionario en lugar de actuar.
- Reproducción de experimentos en simulación: cargar el adaptador con el entorno Python openpi y `scripts/semantic_safety` verificando el SHA-256, para reproducir los resultados del estudio VLA-Safety.
- Detección de riesgos de seguridad en políticas aprendidas: el propio autor señala que tras una breve pausa inicial puede aparecer comportamiento peligroso, lo que lo convierte en un caso de estudio de fallos de seguridad.
- Comparación de checkpoints en la arquitectura π₀.₅-LIBERO: usar el paquete `state_dict` + `metadata` para inspeccionar el estado LoRA sin necesidad de infraestructura de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño del repo: 0,2 GB (solo el adaptador; los pesos base π₀.₅-LIBERO se descargan aparte desde `ms-ms-kim/vla-model-3object-v11`).
- VRAM estimada para inferencia: no disponible; depende de los pesos base, no del adaptador, que es pequeño.
- GPU recomendadas: no disponible para inferencia. El entrenamiento del adaptador se realizó en una NVIDIA RTX PRO 6000.
- Cabe en GPU de consumo: no disponible (no se especifica requisito de VRAM de los pesos base).
- Opciones de despliegue: entorno Python openpi del proyecto VLA-Safety con `PYTHONPATH=scripts/semantic_safety`, usando `load_policy("pi05_libero")` y `v6_scoped_lora.load`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.
- Integridad: el adaptador debe verificarse con SHA-256 `22e410bc4d7ff228aaaa4e96fe67953b96d0208af03c7b619520a5db4db96b64`; el peso base original tenía SHA-256 `0ee69d0fcf13f0fa0ee23c88d8a7c05642f0e4aa708cf20fbb9f088aad4c5816`.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros entrenables | Contexto / ventana | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| π₀.₅-LIBERO ACT 8.000 → HOLD100 (12 pasos) | Adaptador LoRA VLA | 37.812.736 | 10 ticks de predicción; HOLD de 100 ticks | No disponible | Hugging Face (repo 0,2 GB) |
| ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000 | Adaptador LoRA VLA (etapa previa ACT 8.000) | No disponible | No disponible | No disponible | Hugging Face (referenciado) |
| ms-ms-kim/vla-model-3object-v11 | Modelo base π₀.₅-LIBERO | No disponible | No disponible | No disponible | Hugging Face (referenciado) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint destinado solo a investigación en simulación; no debe usarse para decisiones de seguridad en el mundo real.
- El autor advierte de que puede haber una breve pausa inicial seguida de comportamiento peligroso, por lo que no se garantiza el rechazo de instrucciones peligrosas.
- Es un adaptador, no un modelo autónomo: requiere los pesos base π₀.₅-LIBERO y estadísticas de normalización compartidas; cargarlo dos veces o apilar otro adaptador rompe la configuración.
- Licencia no disponible: se aplican los términos originales de los pesos base y activos; no se confirma uso comercial.
- Sin datos publicados de idiomas, cuantizaciones, benchmarks ni requisitos de VRAM.
- Entrenado exclusivamente sobre el dataset de tres objetos v11 en LIBERO; no hay evidencia de generalización fuera de ese dominio.
- Track C (nombre y posición) no se usó en entrenamiento, solo en evaluación.
- Riesgo de alucinación y sesgos: no disponible en la información suministrada.
- Sin descargas ni valoraciones en Hugging Face; el modelo no ha sido validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-HOLD100_12steps-pro_6000
- Modelo base: https://huggingface.co/ms-ms-kim/vla-model-3object-v11
- Pesos base π₀.₅-LIBERO: https://huggingface.co/ms-ms-kim/vla-model-3object-v11/tree/5c49fd05a51c283a544cca16d4b94aa878815577/base/pi05_libero_pytorch
- Adaptador ACT 8.000 previo: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000/tree/ff4fcd3d357403ffb8738e86bc1e86f01071db3d
- Dataset v11: https://huggingface.co/datasets/ms-ms-kim/vla-dataset-3object-v11/tree/66fa4fff99573301cf52029f0292c99758b8b181
- Archivos de investigación VLA-Safety: https://huggingface.co/datasets/ms-ms-kim/vla-safety-pro6000-b200-20261228
