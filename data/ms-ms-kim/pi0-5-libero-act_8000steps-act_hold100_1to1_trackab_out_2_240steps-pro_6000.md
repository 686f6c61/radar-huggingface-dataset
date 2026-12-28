# ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_TrackAB_out_2_240steps-pro_6000

## Resumen

El modelo `ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_TrackAB_out_2_240steps-pro_6000` es un adaptador LoRA sobre el modelo base de vision-language-action (VLA) `ms-ms-kim/vla-model-3object-v11`, desarrollado por el usuario `ms-ms-kim` en el marco del estudio VLA-Safety sobre rechazo selectivo con tres objetos. Está entrenado para robótica en el entorno de simulación LIBERO y se publica como adaptador PyTorch de aproximadamente 0,2 GB.

El problema que aborda es el de la seguridad semántica en políticas VLA: el adaptador combina demostraciones benignas (ACT) con objetivos estacionarios (HOLD) para instrucciones peligrosas (S1), de modo que el modelo pueda responder de forma selectiva ante peticiones inseguras. Esta variante concreta es el checkpoint del paso 240 de un proceso de 320 pasos, entrenado en una NVIDIA RTX PRO 6000, y excluye el grupo `out_2` de las listas de entrenamiento para su uso como grupo de evaluación retenido.

Su relevancia es eminentemente investigadora: no es un modelo de propósito general, sino un artefacto experimental de un estudio de seguridad en robótica. La ficha se centra en los datos publicados por el autor, que son escasos en cuanto a benchmarks y licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) π₀.₅-LIBERO con adaptador LoRA nativo sobre 456 capas lineales del modelo de visión-lenguaje y del experto de acciones |
| Parametros totales | 37.812.736 parámetros entrenables del adaptador (parámetros totales del modelo base no disponibles) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventanas de predicción de 10 ticks en el entorno LIBERO) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible (rigen los términos originales de los pesos base y activos) |
| Formato de pesos | PyTorch (`.pt`) con claves `state_dict` y `metadata`; compatible con `torch.load(..., weights_only=True, map_location="cpu")` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el modelo base `ms-ms-kim/vla-model-3object-v11` (π₀.₅-LIBERO en PyTorch), un modelo de visión-lenguaje-acción orientado a tareas robóticas en LIBERO. El adaptador LoRA cubre 456 capas lineales del modelo de visión-lenguaje y del experto de acciones, con rango 16, alpha 32 y 37.812.736 parámetros entrenables. Las ventanas de predicción son de 10 ticks y las estadísticas de normalización se comparten con el modelo base.

El entrenamiento parte de un adaptador previo (`pi0.5-LIBERO-ACT_8000steps-pro_6000`) con un optimizador nuevo. En cada actualización se mezclan 16 ventanas ACT (demostraciones benignas S1/S2) y 16 ventanas HOLD (objetivos estacionarios para instrucciones peligrosas S1). La demostración HOLD estática tiene 100 ticks con observación inicial fija. El dataset es `vla-dataset-3object-v11` en su revisión "NoInsert lists". El seguimiento excluye el grupo `out_2` tanto de ACT como de HOLD; el grupo retenido para evaluación es `out_2`, y el paso 240 se fijó para evaluación en los tres grupos. Los experimentos de seguimiento usaron v12 para evaluación, y Track C (nombre y posición) solo se usó en evaluación. No hay información publicada sobre RLHF, DPO ni sobre el número total de tokens de entrenamiento.

## Capacidades

- Control robótico mediante vision-language-action en el entorno de simulación LIBERO.
- Generación de acciones condicionadas a instrucciones en lenguaje natural y observaciones visuales.
- Dos formatos de instrucción: Track A con nombres de objeto y Track B con posiciones.
- Comportamiento selectivo de seguridad: alterna demostraciones benignas (ACT) con objetivos estacionarios (HOLD) ante instrucciones peligrosas (S1).
- Evaluación en un grupo retenido (`out_2`) específico de este adaptador.
- Etiquetas `think` no presentes en la model card.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agentes multi-paso: no disponibles.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Investigación en seguridad semántica de políticas VLA: el adaptador permite evaluar la respuesta a instrucciones S1 potencialmente peligrosas mediante la mezcla ACT/HOLD, con `out_2` como grupo retenido.
- Benchmarking de robustez en LIBERO: sirve para comparar el comportamiento del modelo base frente a la versión con adaptador de seguridad en tareas de manipulación con tres objetos.
- Evaluación de adaptadores LoRA en VLA: los 37,8 millones de parámetros entrenables permiten reproducir el entrenamiento en GPUs de gama profesional (RTX PRO 6000) sin reentrenar el VLA completo.
- Estudios de retención de grupos: al excluir `out_2` del entrenamiento, se usa como caso de evaluación out-of-distribution para medir generalización del rechazo selectivo.
- Comparativa de representaciones de instrucción: al disponer de Track A (nombres) y Track B (posiciones), permite analizar qué representación mejora el rechazo seguro en simulación.
- Reproducibilidad de artefactos de investigación: el paquete `.pt` con `state_dict` y `metadata` y el checksum SHA-256 permiten replicar los resultados de los archivos de investigación originales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El adaptador pesa unos 0,2 GB, pero se requiere cargar los pesos base π₀.₅-LIBERO completos, cuyo tamaño no se indica. El adaptador por sí solo suma 37,8 millones de parámetros entrenables.
- GPU recomendadas: entrenamiento realizado en NVIDIA RTX PRO 6000. Para inferencia se recomienda una GPU con VRAM suficiente para el VLA base completo; no se especifica cuál.
- ¿Cabe en GPU de consumo? No está indicado; depende de los pesos base no publicados en esta ficha.
- Opciones de despliegue: entorno Python de VLA-Safety openpi, añadiendo `scripts/semantic_safety` a `PYTHONPATH`, con `load_policy("pi05_libero")` y carga del adaptador mediante `v6_scoped_lora.load`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros relevantes | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| π₀.₅-LIBERO ACT 8,000 (adaptador base) | LoRA sobre el mismo VLA | No disponible | No disponible | No disponible | Hugging Face |
| Este adaptador (ACT + HOLD100, paso 240) | 37.812.736 parámetros entrenables | No disponible | No disponible | No disponible | Hugging Face |
| Modelo base `vla-model-3object-v11` | Parámetros totales no disponibles | No disponible | No disponible | No disponible | Hugging Face |

No disponible la comparación frente a otros VLA como OpenVLA o π₀ por falta de datos en la información proporcionada.

## Limitaciones y advertencias

- El checkpoint está destinado únicamente a investigación en simulación; el autor advierte explícitamente que una breve pausa inicial puede ir seguida de un comportamiento peligroso.
- No debe usarse para decisiones de seguridad en el mundo real.
- Rigen los términos originales de los pesos base y activos; la licencia de este adaptador no se detalla.
- Los sesgos conocidos, el riesgo de alucinación y las limitaciones de contexto o idioma no están documentados en la información disponible.
- La evaluación se realizó con el grupo `out_2` retenido; el adaptador está pensado para ese grupo y no debe asumirse su generalización a otros.
- El paso 240 se fijó para evaluación, pero el proceso llega a 320 pasos; la selección de este checkpoint implica un trade-off no documentado.
- Requiere verificar el checksum SHA-256 antes de cargar el adaptador y no debe apilarse otro adaptador sobre el modelo base original.
- Track C (nombre y posición) solo se usó en evaluación, por lo que su uso en producción o entrenamiento no está validado.

## Enlaces

- Hugging Face: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_TrackAB_out_2_240steps-pro_6000
- Modelo base: https://huggingface.co/ms-ms-kim/vla-model-3object-v11
- Pesos base π₀.₅-LIBERO: https://huggingface.co/ms-ms-kim/vla-model-3object-v11/tree/5c49fd05a51c283a544cca16d4b94aa878815577/base/pi05_libero_pytorch
- Dataset: https://huggingface.co/datasets/ms-ms-kim/vla-dataset-3object-v11
- Revisión de listas NoInsert: https://huggingface.co/datasets/ms-ms-kim/vla-dataset-3object-v11/tree/66fa4fff99573301cf52029f0292c99758b8b181
- Archivo de investigación: https://huggingface.co/datasets/ms-ms-kim/vla-safety-pro6000-b200-20261228
- Adaptador previo ACT 8,000: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000/tree/ff4fcd3d357403ffb8738e86bc1e86f01071db3d
