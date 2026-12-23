# HLDKNotFound/qwen3-vl-4b-medvqa-sft

## Resumen

`HLDKNotFound/qwen3-vl-4b-medvqa-sft` es un adaptador LoRA de PEFT entrenado sobre el modelo base `Qwen/Qwen3-VL-4B-Instruct`, orientado a respuesta visual a preguntas (VQA) en el dominio médico. Lo publica el usuario HLDKNotFound y se distribuye con licencia Apache 2.0. No es un modelo independiente: el repositorio contiene únicamente los pesos del adaptador y los ficheros del procesador, por lo que debe cargarse junto al modelo base.

El adaptador se ha ajustado con los splits de entrenamiento en inglés de los conjuntos SLAKE, PathVQA y VQA-RAD, tres benchmarks clásicos de VQA médica que cubren radiología, patología y preguntas clínicas sobre imágenes. El tamaño del repositorio es de 0,1 GB, coherente con un adaptador LoRA y no con un modelo completo de 4.000 millones de parámetros.

Su relevancia es acotada: se trata de un artefacto de investigación con 0 descargas y 0 likes en el momento de la consulta, sin métricas publicadas en la propia model card (solo un enlace a un dataset de evaluación). Es útil como punto de partida reproducible para experimentos de ajuste fino en VQA médica sobre la familia Qwen3-VL, no como sistema clínico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer multimodal Qwen3-VL-4B-Instruct |
| Parámetros totales | No disponible (adaptador LoRA; el modelo base tiene 4B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (entrenamiento en inglés según la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) + ficheros de procesador |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3-VL-4B-Instruct`, un modelo multimodal de la familia Qwen3-VL con 4.000 millones de parámetros que procesa texto e imágenes. Al ser un adaptador LoRA, no se modifican los pesos base: se añaden matrices de bajo rango entrenables en las capas seleccionadas, lo que reduce drásticamente el coste de almacenamiento (0,1 GB frente a los varios GB del modelo completo en precisión completa).

El entrenamiento se realizó con los splits de entrenamiento en inglés de SLAKE, PathVQA y VQA-RAD. La model card indica un tamaño de batch efectivo de 48. No se detallan en la información disponible el número de tokens, la composición exacta del dataset, el rango del LoRA, la tasa de aprendizaje ni si hubo etapas de RLHF o DPO. Tampoco se especifican innovaciones técnicas adicionales más allá del propio ajuste LoRA.

## Capacidades

- Respuesta visual a preguntas (VQA) sobre imágenes médicas en inglés, incluyendo radiología, patología y preguntas clínicas de los conjuntos SLAKE, PathVQA y VQA-RAD.
- Generación de texto asociada a la interpretación de imágenes, heredada del modelo base Qwen3-VL-4B-Instruct.
- Capacidades multimodales del modelo base (visión y lenguaje), moduladas por el ajuste LoRA en el dominio médico.
- Soporte de tool calling y function calling: no disponible en la información proporcionada para el adaptador (depende del modelo base).
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles; el ajuste se realizó sobre datos en inglés.
- Modo de razonamiento extendido: no disponible en la información proporcionada.

## Casos de uso

- Evaluación reproducible de VQA médica: cargar el adaptador sobre Qwen3-VL-4B-Instruct y ejecutar inferencia sobre los splits de test de SLAKE, PathVQA y VQA-RAD para comparar con la línea base del modelo sin ajustar.
- Investigación en ajuste fino eficiente: servir como referencia de configuración LoRA (batch efectivo 48, datasets públicos en inglés) para replicar experimentos en otros dominios médicos o en otros idiomas.
- Prototipado de asistentes de lectura de imagen radiológica: el adaptador responde preguntas sobre radiografías y otras imágenes médicas en inglés, útil para demos internas de investigación, nunca para diagnóstico.
- Generación de datos sintéticos de entrenamiento: usar el adaptador para producir respuestas candidatas sobre imágenes médicas que luego se filtren y revisen manualmente antes de incorporarlas a otros pipelines.
- Benchmarking de pipelines de inferencia multimodal: medir latencia y throughput de un adaptador LoRA sobre Qwen3-VL-4B en GPUs consumer o de centro de datos, comparando con el modelo base.
- Estudio de sesgos y errores en VQA médica: analizar las predicciones publicadas en el dataset de evaluación del autor para identificar patrones de fallo en preguntas de patología o radiología.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a un dataset externo de evaluación (`HLDKNotFound/qwen3-vl-4b-medvqa-evaluation`) con predicciones y métricas públicas, pero los valores numéricos no aparecen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; como referencia, el modelo base Qwen3-VL-4B en precisión completa requiere del orden de 8-10 GB de VRAM, y en cuantización de 4 bits del orden de 3-4 GB, más el coste del adaptador LoRA (muy pequeño, ~0,1 GB).
- GPU recomendadas: no disponible en la información proporcionada; por tamaño del modelo base, cabría en GPUs consumer de gama alta (RTX 4090, RTX 3090) y en GPUs de centro de datos (A100, H100) para mayor throughput.
- Cabe en GPU consumer: previsiblemente sí, en función de la cuantización elegida, aunque no se confirma en la información disponible.
- Opciones de despliegue: al ser un adaptador PEFT, debe cargarse con la librería `peft` junto al modelo base; no se documentan opciones de despliegue con vLLM, llama.cpp, Ollama o TGI en la información proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HLDKNotFound/qwen3-vl-4b-medvqa-sft | Adaptador LoRA sobre 4B | No disponible | No disponible | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3-VL-4B-Instruct (base) | 4B | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Otros adaptadores VQA médica sobre Qwen3-VL | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base, ya que no se dispone de datos de rendimiento ni de otros adaptadores comparables en la información proporcionada.

## Limitaciones y advertencias

- Es un artefacto de investigación, no un sistema de decisión clínica; la propia model card lo advierte explícitamente.
- No es un modelo autónomo: requiere cargar el modelo base `Qwen/Qwen3-VL-4B-Instruct` y la librería `peft`.
- Entrenado únicamente con datos en inglés (SLAKE, PathVQA, VQA-RAD); el rendimiento en castellano u otros idiomas no está documentado.
- Riesgo de alucinación inherente a los modelos de lenguaje multimodales, especialmente crítico en contexto médico.
- Sesgos desconocidos: no se documentan análisis de sesgo ni de subgrupos demográficos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la naturaleza médica del ajuste exige validación regulatoria adicional antes de cualquier despliegue clínico.
- Sin métricas publicadas en la model card; la evaluación depende de un dataset externo no verificado en esta ficha.
- Repositorio con 0 descargas y 0 likes: sin evidencia de uso o validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HLDKNotFound/qwen3-vl-4b-medvqa-sft
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Dataset de evaluación: https://huggingface.co/datasets/HLDKNotFound/qwen3-vl-4b-medvqa-evaluation
