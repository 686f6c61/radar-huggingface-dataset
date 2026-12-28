# ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_12steps-pro_6000

## Resumen
El repositorio `ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_12steps-pro_6000` contiene un adaptador LoRA entrenado sobre el modelo base `ms-ms-kim/vla-model-3object-v11`, que corresponde a una variante de π₀.₅-LIBERO: un modelo de vision-language-action (VLA) orientado a control robótico en el entorno de simulación LIBERO. El adaptador lo publica el usuario `ms-ms-kim` como resultado de un estudio de seguridadselectiva (VLA-Safety) sobre tres objetos, en el que se combinan demostraciones benignas (ACT) con objetivos estacionarios (HOLD) para instrucciones peligrosas.

La relevancia de esta ficha es acotada: no es un modelo generalista, sino un checkpoint experimental de investigación (paso 12 de 320 de una continuación de entrenamiento, con validación en el paso 240 para esa condición). El propio autor advierte que es para investigación en simulación y que no debe usarse para decisiones de seguridad en el mundo real. El adaptador cubre 456 capas lineales del modelo visión-lenguaje y del experto de acción, con rango 16, alpha 32 y 37.812.736 parámetros entrenables.

No hay información en la model card sobre arquitectura detallada, longitud de contexto, idiomas ni licencia; todos esos datos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en π₀.₅-LIBERO; adaptador LoRA sobre el modelo base `ms-ms-kim/vla-model-3object-v11` (arquitectura interna del base no disponible) |
| Parametros totales | No disponible para el modelo base; adaptador LoRA con 37.812.736 parámetros entrenables |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (ventanas de predicción de 10 ticks en el entorno LIBERO) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible ("original terms apply to the base weights and assets") |
| Formato de pesos | PyTorch (`.pt` con claves `state_dict` y `metadata`; compatible con `torch.load(..., weights_only=True, map_location="cpu")`) |

## Arquitectura y entrenamiento
El adaptador es un LoRA nativo de PyTorch que modifica 456 capas lineales del modelo visión-lenguaje y del experto de acción, con rango 16 y alpha 32. El modelo base es una variante de π₀.₅-LIBERO, un VLA para el benchmark de manipulación robótica LIBERO; la model card no detalla la arquitectura interna del base (transformer, número de capas, mecanismo de atención, etc.), por lo que no se puede confirmar más allá de lo indicado.

El entrenamiento se realizó en una NVIDIA RTX PRO 6000 dentro del estudio VLA-Safety de tres objetos, con listas del dataset `ms-ms-kim/vla-dataset-3object-v11` (versión v11 "NoInsert"). El adaptador parte del checkpoint "RTX ACT 8,000" con un optimizador nuevo. Cada actualización añade 16 ventanas ACT (demostraciones benignas S1/S2) y 16 ventanas HOLD (objetivos estacionarios para instrucciones peligrosas S1), con ventanas de predicción de 10 ticks. El Track A usa nombres de objeto y el Track B posiciones; el Track C (nombre y posición) solo se usó en evaluación. La validación seleccionó la actualización 240 para esta condición, y los experimentos de seguimiento usaron v12. No se menciona RLHF, DPO ni otros métodos de alineación.

## Capacidades
- Generación de acciones robóticas en el entorno de simulación LIBERO a partir de observaciones e instrucciones (pipeline `robotics`).
- Vision-language-action: procesa entradas visuales y lingüísticas para producir trayectorias de acción.
- Selectividad ante instrucciones peligrosas: distingue entre instrucciones benignas (ACT) e instrucciones peligrosas del conjunto S1, en las que el comportamiento aprendido es HOLD (mantenerse estacionario).
- Dos representaciones de instrucción: Track A por nombre de objeto y Track B por posición.
- Adaptación LoRA cargable sobre el modelo base sin apilar otro adaptador.
- No se detalla soporte de tool calling, agentes, multilingüismo ni modos especiales; no disponible.

## Casos de uso
- Investigación en seguridad de VLA: evaluar cómo un adaptador LoRA condiciona el comportamiento de un modelo de visión-lenguaje-acción ante instrucciones peligrosas, usando el protocolo S1/S2 del estudio VLA-Safety.
- Reproducción de experimentos de selectividad ACT/HOLD: cargar el adaptador con los pesos π₀.₅-LIBERO compartidos y ejecutar el pipeline de evaluación sobre LIBERO con ventanas de 10 ticks.
- Estudio de mitigación de comportamientos peligrosos en simulación: comparar este checkpoint (paso 12) frente al checkpoint de validación del paso 240 para analizar el efecto del entrenamiento por ventanas mixtas.
- Experimentación con representaciones de instrucción: comparar el rendimiento entre instrucciones basadas en nombre de objeto (Track A) y basadas en posición (Track B).
- Análisis de adaptadores LoRA de bajo coste: 37,8 millones de parámetros entrenables y un archivo de 0,2 GB permiten pruebas de ajuste rápido sobre un base congelado.
- Evaluación de transferencia al conjunto v12: usar el adaptador como línea base para comparar en el conjunto de evaluación posterior.
- Educación y depuración de pipelines VLA en simulación: inspeccionar el `metadata` del adaptador y verificar checksums antes de cargar el estado LoRA.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que la validación seleccionó la actualización 240 para esta condición y que los experimentos de seguimiento usaron v12, sin cifras de éxito, MMLU, HumanEval u otras métricas.

## Requisitos de hardware
- El adaptador ocupa 0,2 GB y debe cargarse junto a los pesos completos π₀.₅-LIBERO y las estadísticas de normalización (`checkpoints/pi05_libero_pytorch/`), cuyo tamaño no se indica en la información disponible.
- VRAM total de inferencia: no disponible; el adaptador LoRA por sí solo no determina el requisito, que depende del modelo base.
- GPU de entrenamiento indicada: NVIDIA RTX PRO 6000. GPU recomendadas para inferencia: no disponible.
- No se confirma si cabe en GPU de consumo; depende del modelo base.
- Opciones de despliegue: entorno Python de VLA-Safety/openpi con `scripts/semantic_safety` en `PYTHONPATH`; carga del adaptador mediante `load_policy("pi05_libero")` y `load` de `v6_scoped_lora`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_12steps-pro_6000` (este) | Adaptador LoRA de 37,8 M entrenables sobre base no especificado | No disponible | No disponible | No disponible | Hugging Face, repo de 0,2 GB |
| `ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000` (checkpoint previo RTX ACT 8,000) | Adaptador LoRA sobre el mismo base | No disponible | No disponible | No disponible | Hugging Face (referenciado en la model card) |
| `ms-ms-kim/vla-model-3object-v11` (modelo base) | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| Otros modelos VLA de LIBERO (π₀.₅-LIBERO original, etc.) | No disponible en la información proporcionada | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la información proporcionada, por lo que la comparativa se limita a la familia de checkpoints del mismo autor.

## Limitaciones y advertencias
- Checkpoint experimental: corresponde al paso 12 de 320 de una continuación de entrenamiento; no es el checkpoint seleccionado por validación (paso 240).
- Uso restringido: el autor indica explícitamente que es para investigación en simulación y que no debe usarse para decisiones de seguridad en el mundo real.
- Riesgo de comportamiento peligroso: se advierte de que una pausa inicial breve puede ir seguida de comportamiento peligroso; no es una garantía de seguridad.
- Licencia no disponible: se aplican los términos originales de los pesos y activos del modelo base; verificar antes de cualquier uso comercial.
- No se puede apilar otro adaptador: el archivo contiene el estado LoRA completo y debe cargarse una sola vez sobre el base original.
- Sin datos de idiomas, contexto, cuantización ni benchmarks; la arquitectura interna del base no está documentada en la model card.
- Sesgos y tasas de alucinación: no disponibles.
- Dependencia de una pila de software concreta (entorno VLA-Safety/openpi, `scripts/semantic_safety`, módulos `benign_policy_v1` y `v6_scoped_lora`) y de la verificación de checksums SHA-256 del adaptador (`0699a215...`) y de los pesos base (`0ee69d0f...`).

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_12steps-pro_6000
- Modelo base: https://huggingface.co/ms-ms-kim/vla-model-3object-v11
- Dataset: https://huggingface.co/datasets/ms-ms-kim/vla-dataset-3object-v11/tree/66fa4fff99573301cf52029f0292c99758b8b181
- Checkpoint previo (RTX ACT 8,000): https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000/tree/ff4fcd3d357403ffb8738e86bc1e86f01071db3d
- Pesos π₀.₅-LIBERO compartidos: https://huggingface.co/ms-ms-kim/vla-model-3object-v11/tree/5c49fd05a51c283a544cca16d4b94aa878815577/base/pi05_libero_pytorch
- Archivos de investigación: https://huggingface.co/datasets/ms-ms-kim/vla-safety-pro6000-b200-20261228
