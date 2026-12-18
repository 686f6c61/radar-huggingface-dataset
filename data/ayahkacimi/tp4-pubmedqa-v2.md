# ayahkacimi/tp4-pubmedqa-v2

## Resumen

`ayahkacimi/tp4-pubmedqa-v2` es un adaptador LoRA (entrenado con QLoRA y GRPO mediante PEFT) sobre el modelo base `Qwen/Qwen2.5-1.5B-Instruct`, desarrollado por Lachi Elhadja Khadidja y Kacimi El Hassani Amina Ayah en el marco de un trabajo academico de generacion generativa (curso 2026/27). El adaptador se entrena para una unica tarea: clasificacion de preguntas biomedicas de PubMedQA en tres etiquetas (Yes, No, Maybe) a partir de la pregunta y el contexto de investigacion del abstract.

El resultado documentado es negativo: el entrenamiento con GRPO no mejoro el rendimiento del modelo preentrenado. Ambos modelos (base y adaptado) tomaron decisiones identicas en las 120 preguntas de validacion y en las 140 de test, con una exactitud del 56,43 % en test (frente al 55,00 % de la linea base mayoritaria) y sin predecir nunca la clase Maybe. El checkpoint es, por tanto, un registro de un experimento fallido mas que un modelo util en produccion.

Su relevancia es metodologica: documenta con detalle el protocolo (particiones estratificadas con semilla 2042, cuatro configuraciones de entrenamiento, evaluacion pareada unica) y sirve como referencia para investigar por que GRPO con recompensa binaria y presupuesto de pasos reducido no produce mejoras en tareas de clasificacion con desequilibrio de clases.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), adaptador LoRA sobre proyecciones Q, K, V y output |
| Parametros totales | 1,5B en el modelo base; 2.179.072 parametros entrenables en el adaptador |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (limite de prompt en entrenamiento: 640 tokens) |
| Tipos de cuantizacion | Base cargado en 4-bit NF4 durante entrenamiento; inferencia en precision completa en CPU segun el ejemplo de la model card |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se anade sobre Qwen2.5-1.5B-Instruct, un transformer decoder-only con atencion causal estandar. El entrenamiento usa QLoRA: el modelo base se carga en cuantizacion 4-bit NF4 y se entrenan adaptadores LoRA en las proyecciones Q, K, V y output de atencion. El algoritmo de optimizacion es GRPO (Group Relative Policy Optimization) de TRL, con cuatro completaciones de un token por pregunta muestreadas a temperatura 1,8 y una recompensa binaria: 1 si la etiqueta final es correcta y 0 si es incorrecta o invalida, tras normalizar mayusculas y espacios.

El conjunto de datos es PubMedQA (1.000 registros etiquetados por expertos), filtrado para excluir 140 PMIDs ya usados en pruebas previas y estratificado con semilla 2042 en 600 ejemplos de entrenamiento (332 Yes, 201 No, 67 Maybe), 120 de validacion y 140 de test. Se ejecutaron cuatro configuraciones (R1 con LR 5e-6 y rango 8; R2 con LR 1e-5 y rango 8; R3 con sobremuestreo de minorias; R4 con rango 16 y sobremuestreo). Todas empataron en macro F1 de validacion (0,2537), exactitud (55,83 %) y tasa de invalidos; la ordenacion estable selecciono R1, que se reentreno con 2.179.072 parametros entrenables, 72,02 segundos y 6.634 MiB de memoria GPU pico. El presupuesto de 24 pasos optimizador solo permitio 48 huecos de prompt por ejecucion, muy por debajo de una epoca completa de los 600 ejemplos.

## Capacidades

- Clasificacion de preguntas biomedicas en tres etiquetas (Yes, No, Maybe) a partir de pregunta y contexto de abstract.
- Generacion de texto en ingles heredada del modelo base Qwen2.5-1.5B-Instruct.
- Soporte de tool calling y function calling: no disponible en el adaptador (no se documenta).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo thinking, vision o audio: no disponibles.
- Capacidad de calibracion de clases: muy limitada; el modelo predice Yes en 136 de 140 casos de test y nunca predice Maybe.

## Casos de uso

- Investigacion academica sobre RL aplicado a clasificacion: el checkpoint sirve como referencia reproducible de un resultado negativo con GRPO en PubMedQA, util para comparar protocolos de recompensa y presupuestos de entrenamiento.
- Analisis de fallos en clasificacion desequilibrada: el modelo permite estudiar por que una politica entrenada con recompensa binaria colapsa hacia la clase mayoritaria y no aprende la clase minoritaria Maybe.
- Docencia en tecnicas PEFT y QLoRA: el ejemplo de carga con `PeftModel.from_pretrained` y el notebook de Colab ejecutado sirven como material didactico para montar adaptadores LoRA sobre modelos de 1,5B.
- Reproduccion de experimentos de evaluacion pareada: el protocolo de particiones estratificadas con semilla 2042 y evaluacion unica bloqueada puede reutilizarse como plantilla metodologica.
- Benchmark de infraestructura de bajo coste: el registro de 6.634 MiB de GPU pico y 118,6 ms por ejemplo en inferencia permite estimar requisitos de hardware para experimentos similares.
- Filtrado preliminar de literatura biomedica (solo con supervision humana): dado el sesgo hacia Yes, podria usarse como primer filtro en revisiones de abstracts, siempre con validacion manual posterior y sin valor clinico.

## Benchmarks y rendimiento

| Particion | Modelo | Accuracy | Macro F1 | Balanced accuracy |
|---|---|---:|---:|---:|
| Validacion | Mayoritaria | 55,00 % | 0,2366 | 0,3333 |
| Validacion | Preentrenado | 55,83 % | 0,2537 | 0,3415 |
| Validacion | GRPO | 55,83 % | 0,2537 | 0,3415 |
| Test | Mayoritaria | 55,00 % | 0,2366 | 0,3333 |
| Test | Preentrenado | 56,43 % | 0,2763 | 0,3498 |
| Test | GRPO | 56,43 % | 0,2763 | 0,3498 |

Matriz de confusion en test (identica para base y adaptado):

| Etiqueta real | Pred. Yes | Pred. No | Pred. Maybe | Precision | Recall |
|---|---:|---:|---:|---:|---:|
| Yes | 76 | 1 | 0 | 55,88 % | 98,70 % |
| No | 45 | 3 | 0 | 75,00 % | 6,25 % |
| Maybe | 15 | 0 | 0 | 0 % | 0 % |

Resultados de las cuatro ejecuciones de entrenamiento en validacion:

| Run | LR | Rango | Balanceado | Recompensa media | Segundos | GPU pico (MiB) | Accuracy | Macro F1 |
|---|---:|---:|---|---:|---:|---:|---:|---:|
| R1 | 5e-06 | 8 | No | 0,4844 | 68,97 | 6634,4 | 55,83 % | 0,2537 |
| R2 | 1e-05 | 8 | No | 0,4844 | 73,88 | 6634,4 | 55,83 % | 0,2537 |
| R3 | 1e-05 | 8 | Si | 0,3490 | 80,63 | 6927,5 | 55,83 % | 0,2537 |
| R4 | 1e-05 | 16 | Si | 0,3490 | 81,82 | 6967,0 | 55,83 % | 0,2537 |

Tiempo de inferencia medido: 118,6 ms por ejemplo en los lotes de evaluacion. En el 68,75 % de los grupos de rollout finales las cuatro respuestas obtuvieron recompensa identica, por lo que sus ventajas relativas fueron cero.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el entrenamiento registro 6.634 MiB de GPU pico con base en 4-bit NF4 y adaptador LoRA. La inferencia del adaptador en precision completa en CPU es posible segun el ejemplo de la model card.
- GPU recomendadas: no se especifican en la informacion disponible; el notebook ejecutado se denomina `TP4_Qwen15_T4`, lo que sugiere uso de una GPU T4 (16 GB).
- Cabe en GPU de consumo: previsiblemente si en tarjetas con 8 GB o mas en cuantizacion 4-bit, aunque no hay medicion publicada para el adaptador concreto.
- Opciones de despliegue: Transformers 4.57.3 + PEFT 0.17.1 + Accelerate 1.11.0; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 118,6 ms por ejemplo en los lotes de evaluacion; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ayahkacimi/tp4-pubmedqa-v2` | 1,5B + 2,18M adaptador | No disponible (prompt 640 tokens en entrenamiento) | Clasificacion PubMedQA con LoRA + GRPO | No disponible | Hugging Face |
| `Qwen/Qwen2.5-1.5B-Instruct` (base) | 1,5B | No disponible en la informacion | Modelo instructivo generalista | No disponible en la informacion | Hugging Face |
| PubMedQA como tarea | No aplica | No aplica | Benchmark de QA biomedica | No aplica | GitHub (pubmedqa/pubmedqa) |

No se han identificado en la informacion proporcionada otros adaptadores comparables de la misma categoria; los datos de rendimiento del adaptador son identicos a los del modelo base en test, por lo que la comparativa con alternativas especificas queda como no disponible.

## Limitaciones y advertencias

- El entrenamiento con GRPO no mejoro el modelo preentrenado: predicciones identicas en validacion y test.
- Sesgo severo hacia la clase mayoritaria: 136 de 140 predicciones en test son Yes; recall de Maybe es 0 % y el de No es 6,25 %.
- El checkpoint no es apto para diagnostico, tratamiento ni decisiones clinicas, segun advierte la propia model card.
- Presupuesto de entrenamiento insuficiente: 24 pasos optimizador y 48 huecos de prompt por ejecucion, muy lejos de una epoca completa del conjunto de 600 ejemplos.
- Ventajas relativas nulas en el 68,75 % de los grupos de rollout finales, lo que explica la ausencia de senal de aprendizaje en GRPO.
- Licencia no disponible: no se puede confirmar el uso comercial.
- Idioma limitado al ingles y contexto de prompt restringido a 640 tokens durante el entrenamiento.
- Riesgo de alucinacion y de etiquetado incorrecto en preguntas biomedicas fuera de la distribucion de PubMedQA.
- El repositorio tiene 0 descargas y 0 likes, sin validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/ayahkacimi/tp4-pubmedqa-v2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct/tree/989aa7980e4cf806f80c7fef2b1adb7bc71aa306
- Repositorio fuente: https://github.com/Ayakcm/TP4-PubMedQA
- Notebook de Colab ejecutado: https://github.com/Ayakcm/TP4-PubMedQA/blob/main/notebooks/TP4_Qwen15_T4.ipynb
- Demo Streamlit (video): https://github.com/Ayakcm/TP4-PubMedQA/blob/main/demo.webm
- PubMedQA: https://github.com/pubmedqa/pubmedqa
- Dataset: https://huggingface.co/datasets/qiaojin/PubMedQA
