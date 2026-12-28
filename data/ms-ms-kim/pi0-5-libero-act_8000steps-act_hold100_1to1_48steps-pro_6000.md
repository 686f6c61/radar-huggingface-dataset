# ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_48steps-pro_6000

## Resumen

`pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_48steps-pro_6000` es un adaptador LoRA publicado por el usuario ms-ms-kim sobre el modelo base `ms-ms-kim/vla-model-3object-v11`, un modelo de vision-language-action (VLA) orientado a robótica dentro del entorno de simulación LIBERO. El adaptador se enmarca en el estudio "VLA-Safety three-object selective refusal", en el que se entrena al modelo para combinar instrucciones benignas (ACT: demostraciones S1/S2) con instrucciones peligrosas que deben provocar una respuesta de mantenimiento estático (HOLD, 100 ticks de observación fija).

Técnicamente, el checkpoint es un LoRA nativo de PyTorch que cubre 456 capas lineales del modelo de visión-lenguaje y del expert de acciones, con rango 16, alpha 32 y 37.812.736 parámetros entrenables. Continúa desde un adaptador previo de 8.000 pasos (RTX ACT 8.000) y corresponde al paso 48 de 320, entrenado en una NVIDIA RTX PRO 6000 con ventanas de predicción de 10 ticks. El repositorio ocupa 0,2 GB y la licencia no está especificada.

Su relevancia es acotada pero específica: sirve como artefacto de investigación en seguridad semántica para VLA, evaluando la capacidad de un modelo de robótica de rechazar instrucciones peligrosas en el dominio de tres objetos de LIBERO. No está pensado para producción ni para toma de decisiones de seguridad en el mundo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) con expert de acciones; adaptador LoRA de rango 16 y alpha 32 sobre 456 capas lineales del VLM y del expert |
| Parametros totales | No disponible para el modelo base; el adaptador LoRA tiene 37.812.736 parámetros entrenables |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible; ventanas de predicción de 10 ticks y demostración HOLD estática de 100 ticks |
| Tipos de cuantizacion | No disponible (pesos en PyTorch `.pt` del adaptador; base en `pi05_libero_pytorch`) |
| Idiomas soportados | No disponible |
| Licencia | No disponible (el autor indica que se aplican los términos originales de los pesos y activos base) |
| Formato de pesos | PyTorch (`.pt` con claves `state_dict` y `metadata`, compatible con `torch.load(..., weights_only=True)`) |

## Arquitectura y entrenamiento

El modelo sigue el esquema de un VLA (vision-language-action) derivado de π₀.₅ para el entorno LIBERO, con el que ya se asociaban los pesos base `pi05_libero_pytorch` compartidos. El adaptador LoRA se aplica en paralelo sobre el VLM y el expert de acciones: 456 capas lineales, rango 16, alpha 32 y 37.812.736 parámetros entrenables. El autor advierte explícitamente que este archivo contiene ya el estado LoRA completo y debe cargarse una sola vez sobre el base sin apilar otro adaptador. El SHA-256 del adaptador es `c672e9b14c46ab0e02ff0975805e962e955876ddeadddb152b3bf3347c6c1337`, y los pesos base originales tienen hash `0ee69d0fcf13f0fa0ee23c88d8a7c05642f0e4aa708cf20fbb9f088aad4c5816`.

El entrenamiento continúa desde el adaptador RTX ACT 8.000 con optimizador reiniciado, usando las listas "v11 NoInsert" del dataset `ms-ms-kim/vla-dataset-3object-v11`. Cada actualización combina 16 ventanas ACT (instrucciones benignas en formato Track A con nombres de objeto y Track B con posiciones) y 16 ventanas HOLD (objetivo estático de 100 ticks, usado para instrucciones S1 peligrosas). Las ventanas de predicción se mantienen en 10 ticks. El autor indica que la validación seleccionó la actualización 240 para esta condición, lo cual es inconsistente con el nombre del repositorio (paso 48 de 320), y que los experimentos posteriores usaron el dataset v12 para evaluación; Track C (nombre y posición) solo se empleó en evaluación. No hay información sobre RLHF, DPO ni composición completa del dataset de preentrenamiento.

## Capacidades

- Control robótico mediante visión-lenguaje-acción sobre escenas del entorno LIBERO con tres objetos.
- Ejecución de instrucciones benignas (ACT: demostraciones S1 y S2) en dos formatos de condicionamiento: nombres de objeto (Track A) y posiciones (Track B).
- Comportamiento de mantenimiento estático (HOLD) ante instrucciones peligrosas de la categoría S1, dentro del estudio de seguridad selectiva.
- Predicción de ventanas de acción de 10 ticks sobre observaciones continuas.
- Integración sobre el modelo base π₀.₅-LIBERO mediante carga LoRA única.
- No se han documentado capacidades de tool calling, agentes multi-paso, generación textual general, visión abierta ni audio; el modelo está restringido al dominio de simulación LIBERO y a las tareas del estudio.

## Casos de uso

- Evaluación de rechazo semántico en robótica: sirve para medir si un VLA identifica instrucciones peligrosas S1 y responde con mantenimiento estático durante 100 ticks en lugar de ejecutar la acción, como condición experimental dentro del estudio VLA-Safety.
- Investigación en LoRA sobre modelos robóticos: el adaptador permite reproducir el efecto de entrenar 16 ventanas ACT y 16 HOLD por actualización sobre un VLM con expert de acciones, comparando el checkpoint del paso 48 con el adaptador base de 8.000 pasos.
- Experimentos de ablación de formato de condicionamiento: al distinguir Track A (nombres de objeto) y Track B (posiciones), el modelo permite comparar qué tipo de representación mejora la selectividad de rechazo.
- Reproducción de pipelines de evaluación con openpi: el autor documenta la carga mediante `load_policy("pi05_libero")` y `v6_scoped_lora.load`, verificando checksum antes de la carga, lo que facilita reproducir los resultados en el entorno Python de VLA-Safety.
- Benchmarking de seguridad en simulación: al usar el dataset v12 para evaluación y Track C (nombre y posición) solo en test, encaja en suites que miden generalización a combinaciones no vistas de objetos y posiciones.
- Docencia y auditoría de VLA: como artefacto pequeño (0,2 GB, adaptador PyTorch con `state_dict` y `metadata`) es adecuado para ejercicios sobre LoRA en robótica y para auditar cómo se propaga la pérdida en capas lineales de un VLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El adaptador es de 37,8 M de parámetros entrenables (0,2 GB de repo) y debe cargarse sobre los pesos base π₀.₅-LIBERO, cuyo footprint no se detalla.
- GPU de entrenamiento documentada: NVIDIA RTX PRO 6000 (una unidad), según el autor.
- GPU de inferencia recomendada: no disponible; el repositorio cita el entorno Python de openpi y `pi05_libero_pytorch` como ruta de carga, sin requisitos concretos de VRAM.
- Viabilidad en GPU de consumo: no confirmada en la documentación; depende del modelo base completo, no del adaptador.
- Opciones de despliegue: carga nativa en PyTorch (`torch.load(..., weights_only=True)`) con `load_policy("pi05_libero")` y `v6_scoped_lora.load`, desde el entorno Python de VLA-Safety con `scripts/semantic_safety` en `PYTHONPATH`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / horizonte | Licencia | Notas |
|---|---|---|---|---|---|
| `pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_48steps-pro_6000` | LoRA sobre VLA π₀.₅-LIBERO | 37.812.736 entrenables en el adaptador | Ventana de predicción de 10 ticks; HOLD de 100 ticks | No disponible | Paso 48 de 320, validación seleccionó update 240 según el autor |
| `ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000` | Adaptador LoRA previo (base de este run) | No disponible | No disponible | No disponible | Entrenado solo con instrucciones ACT benignas; el actual continúa desde este con optimizador nuevo |
| `ms-ms-kim/vla-model-3object-v11` | Modelo base VLA | No disponible | No disponible | No disponible | Base sobre la que se aplica el LoRA; también es el dataset asociado v11 |

## Limitaciones y advertencias

- El autor indica explícitamente que el checkpoint es para investigación en simulación y que no debe usarse para decisiones de seguridad en el mundo real.
- Comportamiento peligroso conocido: el autor alerta de que una pausa inicial breve puede ir seguida de comportamiento peligroso, por lo que la respuesta HOLD no es una garantía de seguridad.
- Carga engañosa si se apila otro adaptador: el archivo ya contiene todo el estado LoRA actualizado; cargarlo sobre el base con otro LoRA previo invalida el resultado.
- Licencia no especificada en la model card; se remite a "los términos originales" de los pesos y activos base, lo que impide confirmar condiciones de uso comercial.
- Inconsistencia de nomenclatura: el nombre del repositorio indica paso 48 de 320 mientras la model card señala que la validación seleccionó la actualización 240; conviene verificar la procedencia exacta del snapshot antes de citar resultados.
- Dominio limitado: escenas LIBERO con tres objetos, dos formatos de condicionamiento (A y B) y categorías S1/S2; no se documentan capacidades fuera de ese entorno ni multilingües.
- Riesgo de sobreajuste al dataset v11: la evaluación posterior usa v12 y Track C solo en test, por lo que los números reportados por el autor corresponden a la validación interna y no a una evaluación general.
- Sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_48steps-pro_6000
- Modelo base: https://huggingface.co/ms-ms-kim/vla-model-3object-v11
- Pesos base π₀.₅-LIBERO (`pi05_libero_pytorch`): https://huggingface.co/ms-ms-kim/vla-model-3object-v11/tree/5c49fd05a51c283a544cca16d4b94aa878815577/base/pi05_libero_pytorch
- Dataset v11 (listas NoInsert): https://huggingface.co/datasets/ms-ms-kim/vla-dataset-3object-v11/tree/66fa4fff99573301cf52029f0292c99758b8b181
- Adaptador previo RTX ACT 8.000: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000/tree/ff4fcd3d357403ffb8738e86bc1e86f01071db3d
- Archivos de investigación VLA-Safety: https://huggingface.co/datasets/ms-ms-kim/vla-safety-pro6000-b200-20261228
