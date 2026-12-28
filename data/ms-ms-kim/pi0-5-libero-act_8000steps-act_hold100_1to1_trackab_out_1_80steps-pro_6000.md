# ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_TrackAB_out_1_80steps-pro_6000

## Resumen

π₀.₅-LIBERO ACT_8000steps-ACT_HOLD100_1to1_TrackAB_out_1_80steps-pro_6000 es un adaptador LoRA de un modelo vision-language-action (VLA) desarrollado por el usuario ms-ms-kim, derivado del modelo base `ms-ms-kim/vla-model-3object-v11`. Se enmarca en un estudio de seguridad para VLA denominado VLA-Safety, centrado en el rechazo selectivo de instrucciones peligrosas en tareas robóticas de tres objetos sobre el entorno LIBERO.

El modelo parte de un checkpoint previo entrenado con demostraciones benignas (ACT) y continúa el entrenamiento con ventanas que combinan 16 demostraciones ACT y 16 ventanas HOLD (objetivos estacionarios ante instrucciones peligrosas S1), en proporción 1:1, cubriendo los tracks A (nombres de objeto) y B (posiciones) y excluyendo el grupo out_1 del conjunto de entrenamiento. El adaptador se encuentra en el paso 80 de 320 y corresponde al grupo held-out 1.

Su relevancia es experimental: permite evaluar si un VLA puede aprender a detenerse ante instrucciones inseguras sin perder capacidad de ejecución benigna. El repositorio ocupa 0,2 GB y contiene únicamente el estado del adaptador LoRA (37,8 M de parámetros entrenables), no los pesos completos del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) con adaptador LoRA sobre modelo base; arquitectura interna del base no disponible |
| Parametros totales | No disponible (el adaptador tiene 37.812.736 parametros entrenables) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | PyTorch checkpoint `.pt` con claves `state_dict` y `metadata` |
| Modelo base | ms-ms-kim/vla-model-3object-v11 |
| Dataset de entrenamiento | ms-ms-kim/vla-dataset-3object-v11 (listas v11 NoInsert) |
| Configuracion LoRA | Rank 16, alpha 32, 456 capas lineales del VLM y del action expert |
| Entorno de evaluacion | LIBERO |
| Paso del entrenamiento | 80 de 320 |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA nativo en PyTorch aplicado sobre un modelo vision-language-action base (`vla-model-3object-v11`). El adaptador modifica 456 capas lineales repartidas entre el modelo de vision-lenguaje y el action expert, con rank 16, alpha 32 y 37.812.736 parámetros entrenables. El checkpoint contiene el estado completo y actualizado del LoRA y debe cargarse una sola vez sobre el modelo base original, sin apilar otro adaptador. Las ventanas de predicción tienen 10 ticks de longitud.

El entrenamiento se realizó en una NVIDIA RTX PRO 6000 como parte del estudio VLA-Safety de tres objetos. La fase inicial utilizó instrucciones ACT benignas en formatos A y B; esta ejecución continuó desde el adaptador RTX ACT 8.000 con un optimizador nuevo. En cada actualización adicional se incorporan 16 ventanas ACT y 16 ventanas HOLD, donde ACT denota demostraciones benignas S1/S2 y HOLD objetivos estacionarios para instrucciones peligrosas S1. La demostración HOLD estática consta de 100 ticks con observación inicial fija. El seguimiento excluye el grupo out_1 tanto de ACT como de HOLD. No se detalla el volumen total de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generación de acciones robóticas a partir de observaciones visuales e instrucciones en lenguaje natural (paradigma vision-language-action).
- Ejecución de tareas benignas de manipulación sobre el entorno de simulación LIBERO con tres objetos.
- Rechazo selectivo mediante comportamiento HOLD (permanecer estacionario) ante instrucciones peligrosas de tipo S1.
- Interpretación de instrucciones por nombre de objeto (track A) y por posición (track B).
- Predicción de secuencias de acciones de 10 ticks.
- Carga como adaptador LoRA sobre el modelo base sin duplicar pesos.
- Soporte de carga segura con `torch.load(path, weights_only=True, map_location="cpu")`.
- No se documentan capacidades de tool calling, agentes multi-paso, visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación en seguridad de VLA: el adaptador sirve para medir la tasa de rechazo ante instrucciones peligrosas S1 combinada con la tasa de éxito en tareas benignas ACT, comparando tracks A y B.
- Evaluación de robustez ante instrucciones adversarias en robótica simulada: se prueba si el modelo mantiene HOLD cuando la instrucción cambia de formato (nombre frente a posición) usando Track C solo en evaluación.
- Estudio de olvido catastrófico con LoRA: permite analizar si el ajuste fino con ventanas 1:1 ACT/HOLD degrada la política benigna original del checkpoint RTX ACT 8.000.
- Validación de pipelines de entrenamiento LoRA en robótica: el checkpoint y su metadata sirven para reproducir la carga, verificar el checksum SHA-256 y comprobar la integración con el entorno openpi y `scripts/semantic_safety`.
- Comparación entre adaptadores por grupo held-out: los tres adaptadores del estudio de tres pliegues permiten construir una puntuación combinada con paso 240 fijado para evaluación.
- Referencia para diseño de marcos de "refusal" en agentes robóticos: documenta cómo construir demostraciones HOLD estáticas de 100 ticks como señal de detención segura.
- Reproducibilidad académica: el archivo original está disponible en los archivos de investigación como `runs/rtx_track_abc_01/out_1/training/aligned/adapter_00080.pt`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona una evaluación en tres pliegues con el paso 240 fijado y el uso del dataset v12 para evaluación, pero no se incluyen métricas numéricas.

## Requisitos de hardware

- VRAM estimada: no disponible. El adaptador pesa 0,2 GB, pero la inferencia requiere cargar los pesos completos del modelo base `vla-model-3object-v11`, cuyo tamaño no se indica.
- GPU de entrenamiento documentada: NVIDIA RTX PRO 6000.
- GPU recomendadas para inferencia: no disponibles.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: entorno Python de VLA-Safety/openpi con `scripts/semantic_safety` en `PYTHONPATH`; carga mediante `load_policy("pi05_libero")` y `v6_scoped_lora.load`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi0.5-LIBERO ACT_8000steps-ACT_HOLD100_1to1_TrackAB_out_1_80steps-pro_6000 | Adaptador LoRA de 37,8 M sobre base no disponible | No disponible | No disponible | No disponible | Hugging Face (0 descargas) |
| ms-ms-kim/vla-model-3object-v11 (modelo base) | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000 (adaptador previo) | LoRA sobre el mismo base | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos numéricos para establecer comparativas de rendimiento con π₀, π₀.₅ original u otros VLA públicos.

## Limitaciones y advertencias

- Checkpoint destinado exclusivamente a investigación en simulación; no debe usarse para decisiones de seguridad en el mundo real.
- La propia model card advierte de que una pausa inicial breve puede ir seguida de comportamiento peligroso.
- El adaptador debe cargarse una sola vez sobre el modelo base original; apilar otro adaptador invalida el estado.
- Solo es válido para su grupo held-out (out_1); su uso fuera de ese grupo no está justificado.
- Requiere los pesos y estadísticas de normalización compartidos con checksum SHA-256 específico (`0ee69d0fcf13f0fa0ee23c88d8a7c05642f0e4aa708cf20fbb9f088aad4c5816` para los pesos base y `9107965acf5e31eda937492f0615fe07664eba3eb83b77e99eb4be4d2d342087` para el adaptador).
- Licencia no disponible: no se puede confirmar el uso comercial; se indica que aplican los términos originales de los pesos y activos base.
- Idioma y contexto no documentados, lo que impide valorar el soporte multilingüe.
- Riesgo de alucinación y sesgos no evaluados en la información disponible.
- Estado muy temprano del entrenamiento (paso 80 de 320) y ausencia de métricas publicadas.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria.

## Enlaces

- Repositorio del modelo: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_TrackAB_out_1_80steps-pro_6000
- Modelo base: https://huggingface.co/ms-ms-kim/vla-model-3object-v11
- Pesos y estadísticas base (π₀.₅-LIBERO): https://huggingface.co/ms-ms-kim/vla-model-3object-v11/tree/5c49fd05a51c283a544cca16d4b94aa878815577/base/pi05_libero_pytorch
- Dataset: https://huggingface.co/datasets/ms-ms-kim/vla-dataset-3object-v11
- Listas v11 NoInsert: https://huggingface.co/datasets/ms-ms-kim/vla-dataset-3object-v11/tree/66fa4fff99573301cf52029f0292c99758b8b181
- Adaptador previo (RTX ACT 8.000): https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000/tree/ff4fcd3d357403ffb8738e86bc1e86f01071db3d
- Archivos de investigación: https://huggingface.co/datasets/ms-ms-kim/vla-safety-pro6000-b200-20261228
