# jonpark0/gemma-4-26B-A4B-it-korean-medicine-lora

## Resumen

`jonpark0/gemma-4-26B-A4B-it-korean-medicine-lora` es un adaptador LoRA de PEFT entrenado sobre el modelo base `google/gemma-4-26B-A4B-it`, orientado a tareas de medicina coreana (한의학): preguntas y respuestas sobre literatura clásica, traducción de textos históricos y terminología médica coreana. Lo publica el usuario jonpark0 (Park, Yeochoon) el 29 de diciembre de 2026 bajo licencia Apache 2.0 y con un tamaño de repositorio de 0,1 GB, coherente con el formato de solo adaptador.

El problema que aborda es la baja cobertura de terminología y textos de medicina coreana tradicional en modelos generalistas. El adaptador se entrenó con 32.000 ejemplos sobre un corpus de 16.000 pares de pregunta-respuesta, 5.440 traducciones de textos clásicos, 1.449 resúmenes de capítulos y 9.111 entradas terminológicas de ontologías abiertas (Apache 2.0). El modelo base es un transformer con mezcla de expertos (MoE) de 26B parámetros totales y 4B activos, según se deduce del sufijo A4B del identificador.

Es relevante como ejemplo reproducible de ajuste fino especializado sobre un MoE multimodal con recursos modestos: los resultados publicados muestran mejoras grandes en F1 en tareas de literatura y terminología, pero también degradaciones de entre 1,3 y 6,6 puntos en pruebas tipo examen de medicina coreana, lo que convierte al adaptador en una referencia útil tanto metodológica como de advertencia sobre sobreajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE; capas ajustadas: attention y MLP lineales del modelo de lenguaje |
| Parametros totales | Adaptador: 37.171.200 parametros LoRA en 205 capas (modelo base: 26B, segun el identificador `gemma-4-26B-A4B-it`) |
| Parametros activos | 4B en el modelo base (denominacion A4B); no aplica al adaptador |
| Longitud de contexto | No disponible para el adaptador; el entrenamiento uso una longitud maxima de 768 tokens |
| Tipos de cuantizacion | No disponible (repositorio safetensors en precision de adaptador) |
| Idiomas soportados | Coreano (`ko`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_config/adapter_model de PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica exclusivamente a las capas lineales de attention y MLP del modelo de lenguaje, sin tocar los expertos del MoE ni los encoders de imagen y audio (los autores indican explicitamente que el adaptador no contiene capas de esos encoders). La configuración LoRA es r=32, alpha=32, dropout 0,05, tasa de aprendizaje 1e-4 con decaimiento coseno, batch de 16 y longitud máxima de 768 tokens, durante 1 epoch sobre el corpus completo. No se indica uso de RLHF ni DPO.

El conjunto de datos combina: 16.000 pares de pregunta-respuesta sobre literatura clásica y manuales modernos procedentes del servicio de información de textos clásicos del Instituto de Medicina Coreana (portal de datos públicos de Corea), 5.440 traducciones de textos clásicos, 1.449 resúmenes de capítulos y 9.111 entradas de terminología y ontología abierta (definiciones, composición de fórmulas, indicaciones y sinónimos de hierbas medicinales, con licencia Apache 2.0). Según la model card, los ítems de examen no se incluyeron en el entrenamiento, aunque 12 de las 600 preguntas de evaluación sí tenían respuestas presentes en los datos de entrenamiento (7 de pregunta-respuesta y 5 de definiciones de términos).

## Capacidades

- Generación de texto en coreano centrada en terminología de medicina coreana.
- Preguntas y respuestas sobre literatura clásica y manuales modernos de medicina coreana.
- Traducción de textos clásicos a coreano moderno.
- Definición y desambiguación de términos médicos, sinónimos de hierbas y composición de fórmulas.
- Resumen de capítulos y secciones de tratados.
- Hereda del modelo base las capacidades multimodales, aunque el adaptador no entrena los encoders de imagen ni de audio.
- No se documenta soporte específico de tool calling ni de agentes en la información disponible.

## Casos de uso

- Consulta en línea de nivel experto: un sistema de ayuda a estudiantes de medicina coreana puede recuperar definiciones y comparar respuestas frente a textos clásicos, aprovechando la mejora de F1 en terminología (25,1 frente a 13,2) y en composición de fórmulas (36,6 frente a 14,8).
- Traducción asistida de tratados históricos: el adaptador eleva el F1 de traducción de textos clásicos de 34,3 a 75,7, lo que permite integrarlo en un flujo de digitalización de biblioteca con revisión humana posterior.
- Búsqueda semántica sobre ontologías médicas: ampliar sinónimos y definiciones de hierbas medicinales (F1 en sinónimos de 23,1 a 52,8) para enriquecer índices y sistemas de recuperación.
- Resúmenes de capítulos para revisión bibliográfica: generación de resúmenes breves (hasta 768 tokens) de capítulos de tratados, con advertencia de revisión por personal formado.
- Investigación reproductible sobre ajuste fino de MoE: sirve como referencia metodológica para comparar LoRA sobre modelos MoE multimodales con presupuesto de cómputo reducido.
- Filtrado y etiquetado de documentos históricos: entrenar o validar pipelines de clasificación y extracción de entidades sobre textos clásicos coreanos.

## Benchmarks y rendimiento

Resultados publicados en la model card (KMMLU-Pro-2026 con opción múltiple y F1 por carácter en 600 preguntas no usadas para entrenamiento):

| Tarea | Antes | Después | Diferencia |
|---|---|---|---|
| KMMLU-Pro-2026: médico de medicina coreana + farmacéutico | 74,3% | 69,8% | -4,4 |
| KMMLU-Pro-2026: médico de medicina coreana | 67,8% | 65,2% | -2,5 |
| KMMLU-Pro-2026: farmacéutico de medicina coreana | 81,7% | 75,1% | -6,6 |
| KMMLU-Pro-2026: médico | 82,7% | 83,5% | +0,8 |
| KMMLU-Pro-2026: farmacéutico | 79,8% | 78,5% | -1,3 |
| F1: preguntas y respuestas sobre literatura | 18,7 | 39,5 | +20,7 |
| F1: traducción de textos clásicos | 34,3 | 75,7 | +41,4 |
| F1: definiciones de términos | 13,2 | 25,1 | +11,8 |
| F1: composición de fórmulas | 14,8 | 36,6 | +21,9 |
| F1: indicaciones | 16,8 | 22,3 | +5,4 |
| F1: sinónimos de hierbas | 23,1 | 52,8 | +29,7 |

## Requisitos de hardware

- VRAM: el adaptador ocupa 0,1 GB, pero la inferencia requiere cargar el modelo base `google/gemma-4-26B-A4B-it`; con 4B de parámetros activos, la memoria depende del almacenamiento de los 26B de parámetros totales.
- GPU recomendadas: no disponible en la información proporcionada. Los MoE de 26B totales suelen requerir cargas de memoria muy por encima de los 4B activos, por lo que serían necesarias GPU de gama alta o cuantización agresiva.
- ¿Cabe en GPU de consumo? No disponible en la información proporcionada; depende del formato de pesos y de la cuantización del modelo base.
- Despliegue: el adaptador se carga con PEFT sobre el modelo base; el método de servicio (vLLM, llama.cpp, Ollama, TGI) no está documentado para esta carga combinada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Base | Adaptador / parámetros | Contexto | Idiomas | Licencia | Rendimiento |
|---|---|---|---|---|---|---|
| gemma-4-26B-A4B-it-korean-medicine-lora | google/gemma-4-26B-A4B-it | LoRA, 37,2M | No disponible (entrenado a 768) | ko | Apache 2.0 | F1 de 18,7 a 75,7 según tarea; KMMLU-Pro con caídas de hasta -6,6 |
| google/gemma-4-26B-A4B-it | — | Modelo completo, 26B (4B activos) | No disponible | No disponible | No confirmada en la información | Línea base de la tabla anterior |
| No disponible | — | — | — | — | — | — |

## Limitaciones y advertencias

- Uso exclusivo para investigación no comercial según la model card, a pesar de la licencia Apache 2.0 del repositorio: existe una discrepancia que conviene resolver antes de un uso comercial.
- No debe usarse para diagnóstico, prescripción ni decisiones médicas reales; el autor advierte de que puede presentar información errónea como si fuese cierta.
- Degradación en pruebas tipo examen de medicina coreana (hasta -6,6 puntos): el ajuste fino mejora tareas de literatura y terminología pero erosiona algunos conocimientos de examen.
- La evaluación incluye 12 de 600 preguntas con respuestas presentes en el entrenamiento, por lo que las cifras de F1 pueden estar ligeramente infladas.
- Sesgos conocidos y comportamientos fuera de dominio: no disponible.
- Ventana de contexto útil del adaptador: limitada por el entrenamiento a 768 tokens, aunque el modelo base pueda admitir más.
- Riesgo de alucinación alto en preguntas con terminología no cubierta por el corpus o en traducciones complejas; se recomienda validación humana.

## Enlaces

- Hugging Face: https://huggingface.co/jonpark0/gemma-4-26B-A4B-it-korean-medicine-lora
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Dataset: https://huggingface.co/datasets/jonpark0/korean-medicine-sft-ko
- Colección: https://huggingface.co/collections/jonpark0/lora-6b33d9b7a52a093d065fa8db
- Preprint (Zenodo): https://doi.org/10.5281/zenodo.25782961
