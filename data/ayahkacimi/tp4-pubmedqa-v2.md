# ayahkacimi/tp4-pubmedqa-v2

## Resumen

tp4-pubmedqa-v2 es un adaptador LoRA (PEFT) entrenado sobre el modelo base Qwen2.5-1.5B-Instruct para la tarea de PubMedQA: dada una pregunta de investigación biomédica junto con su contexto (abstract), predecir una etiqueta entre Yes, No o Maybe. El adaptador ha sido desarrollado por Kacimi El Hassani Amina Ayah y Lachi Elhadja Khadidja en el marco de un trabajo académico (ING5, Generative AI, curso 2026/27) y publicado en Hugging Face con 27 descargas y 0 likes.

El entrenamiento emplea QLoRA (cuantización 4-bit NF4 del modelo base) combinado con GRPO (Group Relative Policy Optimization) de TRL, con recompensa binaria exacta (1 si la etiqueta final es correcta, 0 en caso contrario). El resultado principal documentado por los autores es negativo: el adaptador GRPO no mejora al modelo base pretrained. Tanto el modelo pretrained como el adaptado toman decisiones idénticas en las 120 preguntas de validación y en las 140 de test, con una accuracy de 56,43% en test (frente al 55,00% de la línea base trivial de responder siempre Yes).

La relevancia de esta ficha es doble: por un lado, documenta un caso de estudio reproducible de QLoRA + GRPO sobre un modelo de 1.500 millones de parámetros; por otro, sirve como advertencia metodológica sobre por qué GRPO con recompensa binaria y presupuesto de actualización reducido puede no producir mejora alguna en tareas de clasificación con clases desbalanceadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Qwen2.5-1.5B-Instruct |
| Parametros totales | 2.179.072 parámetros entrenables en el adaptador (modelo base: 1.5B, no disponible el desglose exacto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Límite de prompt de 640 tokens durante el entrenamiento (contexto nativo del modelo base: no disponible en la información proporcionada) |
| Tipos de cuantizacion | QLoRA 4-bit NF4 para el modelo base durante el entrenamiento; el adaptador se distribuye en safetensors |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador PEFT); requiere cargar el modelo base Qwen/Qwen2.5-1.5B-Instruct en la revisión 989aa7980e4cf806f80c7fef2b1adb7bc71aa306 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.500 millones de parámetros. El modelo base se carga en cuantización 4-bit NF4 y se entrenan adaptadores QLoRA únicamente sobre las proyecciones de atención Q, K, V y output. El entrenamiento utiliza TRL GRPO con cuatro completaciones de un token por pregunta, temperatura 1,8, batch size 2 y acumulación de gradientes 4 (ocho respuestas muestreadas por paso de optimizador). La recompensa es exacta y binaria: 1 si la etiqueta final coincide con la verdad tras normalizar mayúsculas y espacios, 0 en cualquier otro caso (incluidas respuestas inválidas).

Se ejecutaron cuatro experimentos (R1 a R4) variando learning rate (5e-6 y 1e-5), rango LoRA (8 y 16) y oversampling de clases minoritarias. Los cuatro empataron en macro F1, balanced accuracy, accuracy y tasa de inválidos en validación, por lo que la selección estable eligió R1 (LR 5e-6, rango 8, muestreo natural, 24 pasos de optimizador). El refit final usó 2.179.072 parámetros entrenables, 72,02 segundos y 6.634 MiB de memoria GPU pico. El límite de 24 pasos permitió 48 slots de prompt por ejecución, lejos de una época completa del pool de 600 ejemplos.

El diagnóstico de los autores es que el presupuesto de actualización fue demasiado pequeño y que en el 68,75% de los grupos de rollout finales las cuatro respuestas obtuvieron recompensas idénticas, con ventajas relativas nulas. El adaptador cambió, pero la política final predijo Yes para 136 de las 140 preguntas de test, sin predecir nunca Maybe.

## Capacidades

- Clasificación de preguntas biomédicas con contexto (abstract) en tres etiquetas: Yes, No, Maybe.
- Generación de texto en inglés heredada del modelo base Qwen2.5-1.5B-Instruct.
- Razonamiento básico y respuesta a instrucciones conversacionales (capacidad del modelo base, no evaluada específicamente en este adaptador).
- Soporte de tool calling y function calling: no disponible en la información proporcionada para el adaptador.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo inglés declarado.
- Capacidad especial: no dispone de modo thinking, visión ni audio.

## Casos de uso

- Evaluación académica de técnicas de RLHF/GRPO: el adaptador sirve como caso de estudio reproducible para analizar por qué GRPO con recompensa binaria y presupuesto reducido no mejora a un modelo base en clasificación desbalanceada.
- Clasificación de evidencia biomédica en pipelines de investigación: dado un abstract y una pregunta, el modelo devuelve una etiqueta Yes/No/Maybe útil como señal preliminar en tareas de cribado, siempre con revisión humana.
- Análisis de desbalance de clases en datasets médicos: el adaptador y sus métricas publicadas (macro F1 0.2763, balanced accuracy 0.3498) permiten estudiar el impacto del sesgo hacia la clase mayoritaria.
- Docencia y formación en PEFT/QLoRA: el repositorio incluye notebook de Colab ejecutado y demo de Streamlit, lo que lo hace adecuado como material didáctico para enseñar el flujo completo de entrenamiento y evaluación.
- Reproducción de experimentos de GRPO: los hiperparámetros, semillas (seed 2042) y particiones están documentados, lo que permite replicar el protocolo en otros datasets de clasificación.
- Comparación de estrategias de adaptación: al estar disponibles el modelo pretrained y el adaptado con evaluaciones emparejadas, se puede usar como referencia para comparar QLoRA frente a otras técnicas de ajuste en modelos de 1.5B.

## Benchmarks y rendimiento

| Partition | Model | Accuracy | Macro F1 | Balanced accuracy |
|---|---|---:|---:|---:|
| Validation | Majority | 55.00% | 0.2366 | 0.3333 |
| Validation | Pretrained | 55.83% | 0.2537 | 0.3415 |
| Validation | GRPO | 55.83% | 0.2537 | 0.3415 |
| Test | Majority | 55.00% | 0.2366 | 0.3333 |
| Test | Pretrained | 56.43% | 0.2763 | 0.3498 |
| Test | GRPO | 56.43% | 0.2763 | 0.3498 |

Matriz de confusión en test (idéntica para pretrained y GRPO; filas = etiqueta real):

| True label | Predicted Yes | Predicted No | Predicted Maybe | Precision | Recall |
|---|---:|---:|---:|---:|---:|
| Yes | 76 | 1 | 0 | 55.88% | 98.70% |
| No | 45 | 3 | 0 | 75.00% | 6.25% |
| Maybe | 15 | 0 | 0 | 0% | 0% |

Resultados por ejecución de entrenamiento (validación):

| Run | LR | Rank | Balanced | Mean reward | Seconds | Peak GPU MiB | Accuracy | Macro F1 |
|---|---:|---:|---|---:|---:|---:|---:|---:|
| R1 | 5e-06 | 8 | False | 0.4844 | 68.97 | 6634.4 | 55.83% | 0.2537 |
| R2 | 1e-05 | 8 | False | 0.4844 | 73.88 | 6634.4 | 55.83% | 0.2537 |
| R3 | 1e-05 | 8 | True | 0.3490 | 80.63 | 6927.5 | 55.83% | 0.2537 |
| R4 | 1e-05 | 16 | True | 0.3490 | 81.82 | 6967.0 | 55.83% | 0.2537 |

Latencia de inferencia medida: 118,6 ms por ejemplo en los lotes de evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia: el entrenamiento con QLoRA 4-bit NF4 alcanzó 6.634 MiB de memoria GPU pico (aproximadamente 6,5 GB). La inferencia en CPU a precisión completa es posible según el ejemplo de carga del autor, aunque más lenta.
- GPU recomendadas: el notebook ejecutado se denomina TP4_Qwen15_T4, lo que sugiere ejecución en una GPU T4 (16 GB). Cualquier GPU con al menos 8 GB de VRAM puede ejecutar el modelo base en 4-bit.
- ¿Cabe en consumer GPU? Sí; con cuantización 4-bit o 8-bit cabe en GPUs de consumo como RTX 3060, RTX 4060 o superiores. A precisión completa (fp16) requiere aproximadamente 3 GB solo para los pesos del modelo base.
- Opciones de despliegue: Transformers 4.57.3 + PEFT 0.17.1 + Accelerate 1.11.0 (según el ejemplo del autor); vLLM, llama.cpp, Ollama y TGI no están documentados para este adaptador en la información disponible.
- Latencia y throughput: 118,6 ms por ejemplo en los lotes de evaluación (medido por los autores).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Accuracy test (PubMedQA) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tp4-pubmedqa-v2 (este) | 1.5B + 2.18M adaptador | 640 tokens de prompt en entrenamiento | 56.43% | No disponible | Hugging Face (27 descargas) |
| Qwen2.5-1.5B-Instruct (base pretrained) | 1.5B | No disponible en la información | 56.43% | No disponible | Hugging Face |
| Línea base Majority (Yes) | No aplica | No aplica | 55.00% | No aplica | No aplica |

No se dispone de comparativas con otros modelos ajustados específicamente para PubMedQA en la información proporcionada.

## Limitaciones y advertencias

- El adaptador no mejora al modelo base pretrained: las predicciones son idénticas en validación y test.
- Sesgo severo hacia la clase Yes: predijo Yes en 136 de 140 preguntas de test; recall de 6,25% en No y 0% en Maybe.
- No predijo nunca Maybe en el conjunto de test.
- El experimento no alcanzó el umbral de mejora predefinido por los autores.
- El presupuesto de entrenamiento fue muy reducido (24 pasos de optimizador, 48 slots de prompt frente a un pool de 600 ejemplos), lo que limita la conclusión sobre la eficacia de GRPO.
- El adaptador no es apto para diagnóstico ni tratamiento, según advierten explícitamente los autores.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- Solo inglés; no se ha evaluado robustez multilingüe.
- Riesgo de alucinación inherente al modelo base Qwen2.5-1.5B-Instruct, no mitigado por el adaptador.
- El repositorio tiene 0 likes y 27 descargas, sin validación independiente de la comunidad.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/ayahkacimi/tp4-pubmedqa-v2
- Modelo base Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct/tree/989aa7980e4cf806f80c7fef2b1adb7bc71aa306
- Dataset PubMedQA: https://github.com/pubmedqa/pubmedqa
- Notebook de Colab ejecutado: https://github.com/Ayakcm/TP4-PubMedQA/blob/main/notebooks/TP4_Qwen15_T4.ipynb
- Demo de Streamlit (vídeo de un minuto): https://github.com/Ayakcm/TP4-PubMedQA/blob/main/demo.webm
- Repositorio fuente: https://github.com/Ayakcm/TP4-PubMedQA
