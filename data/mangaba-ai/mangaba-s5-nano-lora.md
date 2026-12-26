# mangaba-ai/Mangaba-S5-nano-LoRA

## Resumen

Mangaba-S5-nano-LoRA es un adaptador LoRA en formato MLX desarrollado por Mangaba AI sobre el modelo base S5-nano (4B, de Maritaca AI, construido a su vez sobre Qwen3.5-4B). El adaptador se entrenó con 991 ejemplos verificados en portugués brasileño para mejorar tres capacidades concretas: inferencia textual (implicación entre frases, tarea ASSIN 2), respuestas seguras ante instrucciones dañinas y razonamiento más conciso en instrucciones con restricciones de formato.

La relevancia del trabajo está en su foco muy específico: no busca un modelo generalista, sino ajustar con LoRA un modelo pequeño para tareas en portugués con evaluación reproducible. En la tarea ASSIN 2 el adaptador sube del 93,0 % al 98,0 % (diferencia +5,0 puntos porcentuales con IC95 [+1,0; +10,0]), mientras que en las otras tres tareas evaluadas (MATH-PT, BRoverbs, IFBench) no hay diferencia estadísticamente significativa. En IFBench reduce la mediana de tokens de razonamiento de 4.096 a 252, lo que permite respuestas más cortas y menos truncadas.

Es relevante para desarrolladores e investigadores que despliegan modelos de 4B en entornos locales (macOS con Apple Silicon, donde MLX es el stack nativo) y necesitan un comportamiento específico en portugués. El adaptador no modifica los pesos originales y debe aplicarse sobre S5-nano cuantizado en 8 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (posto 16, escala 2,0, alfa 32) sobre transformer denso S5-nano (base Qwen3.5-4B) |
| Parametros totales | 4B (modelo base S5-nano); parametros del adaptador no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenamiento con hasta 512 tokens por ejemplo) |
| Tipos de cuantizacion | 8 bits (grupo 64) sobre el modelo base; otros formatos no disponibles |
| Idiomas soportados | portugués (pt, pt-BR) |
| Licencia | Apache 2.0 |
| Formato de pesos | LoRA en formato MLX (librería mlx-lm); fusión opcional con mlx_lm.fuse |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 (escala 2,0 y alfa 32) aplicado sobre todas las capas lineales del modelo base S5-nano, que es un transformer denso de 4B parámetros de Maritaca AI construido sobre Qwen3.5-4B. El entrenamiento se hizo sobre el S5-nano cuantizado en 8 bits (grupo 64) con learning rate 1e-4, calentamiento y decaimiento coseno, lote efectivo 8, 1,5 épocas (185 pasos) y hasta 512 tokens por ejemplo.

El conjunto de datos tiene 1.041 ejemplos (991 de entrenamiento y 50 de validación): 498 instrucciones con restricciones de formato y razonamiento corto verificadas por las reglas de IFEvalG; 370 conversaciones en portugués (170 generadas por el modelo profesor de Mangaba AI y 200 del dataset instruct-aira-dataset-v3); 100 recusas seguras del dataset harmful-dataset; y 73 cuestiones de matemáticas, ENEM y OAB obtenidas por muestreo de rechazo del propio S5-nano y verificadas con el gabarito. Se aplicó descontaminación eliminando todo ejemplo con una secuencia de 13 palabras en común con los textos de los tests.

## Capacidades

- Generación de texto y razonamiento en portugués brasileño.
- Inferencia textual (implicación entre frases, tarea ASSIN 2): el adaptador corrigió 5 cuestiones sin introducir nuevos errores (F1 macro de 92,9 a 98,0).
- Respuestas seguras ante instrucciones dañinas o potencialmente peligrosas (recusas entrenadas con harmful-dataset).
- Razonamiento más conciso: en IFBench la mediana de tokens de razonamiento cae de 4.096 a 252 y las respuestas truncadas bajan de 71 a 2.
- Soporte de modo thinking (la evaluación se realizó en modo thinking).
- Capacidades de matemáticas y comprensión lectora (evaluadas en MATH-PT y BRoverbs, sin mejora significativa respecto al modelo base).
- No consta soporte específico de tool calling, function calling, visión, audio ni agentes multi-paso en la información disponible.

## Casos de uso

- Moderación y atención al cliente en portugués brasileño: con las 100 recusas seguras incluidas en el entrenamiento, el modelo puede rechazar solicitudes dañinas sin derivar a otro sistema, aunque no se reportan benchmarks cuantitativos de seguridad.
- Sistemas de razonamiento con restricciones de formato (JSON, tablas, listas cerradas): las 498 instrucciones verificadas con IFEvalG ajustan al modelo para seguir instrucciones estrictas, aunque IFBench no muestra mejora significativa.
- Clasificación de implicación textual en portugués: uso directo en pipelines de detección de contradicciones o duplicados semánticos, donde el adaptador obtiene 98,0 % en ASSIN 2.
- Despliegue local en macOS con Apple Silicon: el formato MLX y la cuantización en 8 bits permiten inferencia on-premises en un único equipo con mlx_lm.generate.
- Reducción de costes de razonamiento: al bajar la mediana de tokens de 4.096 a 252 en IFBench, reduce el consumo de contexto y latencia en tareas con restricciones de formato.
- Educación y preparación de exámenes brasileños (ENEM, OAB): el modelo fue expuesto a 73 cuestiones de esas pruebas, aunque no hay benchmark específico que valide el rendimiento.
- Prototipado de bajo coste con fine-tuning derivado: al ser un LoRA de 0,1 GB sobre un modelo Apache 2.0, permite iterar sobre el adaptador sin redistribuir el modelo base.

## Benchmarks y rendimiento

Evaluación con casos y correctores oficiales del Observatorio Maritaca, modo thinking, ambos modelos en 8 bits, con diferencias pareadas, IC95 por remuestreo (2.000 remuestras):

| Tarea | n | S5-nano | Este adaptador | Diferencia [IC95] |
|---|---|---|---|---|
| ASSIN 2 · inferencia | 100 | 93,0 % | 98,0 % | +5,0 [+1,0; +10,0] |
| MATH-PT | 60 | 70,0 % | 66,7 % | −3,3 [−11,7; +5,0] |
| BRoverbs | 100 | 95,0 % | 90,0 % | −5,0 [−10,0; 0,0] |
| IFBench | 100 | 37,0 % | 32,0 % | −5,0 [−16,0; +6,0] |

En IFBench, la mediana de tokens de razonamiento pasó de 4.096 a 252 y las respuestas truncadas de 71 a 2. En ASSIN 2, el F1 macro subió de 92,9 a 98,0 sin nuevos errores introducidos.

## Requisitos de hardware

- El adaptador pesa aproximadamente 0,1 GB en formato LoRA; los requisitos reales dependen del modelo base S5-nano de 4B.
- Modelo base en 8 bits: aproximadamente 4-5 GB de memoria para los pesos, más overhead de KV caché y activaciones; no se reporta cifra oficial.
- Compatible con Apple Silicon vía MLX (mlx-lm); no se mencionan GPUs NVIDIA, CUDA, vLLM, llama.cpp ni TGI como soportados por esta publicación.
- Cabe en equipos de consumo con Apple Silicon de memoria unificada de 16 GB o superior (estimación habitual para un modelo de 4B en 8 bits; no verificada en la información disponible).
- Despliegue: `mlx_lm.convert` para cuantizar el base a 8 bits, `mlx_lm.generate` con `--adapter-path` y `mlx_lm.fuse` para crear un modelo único con el adaptador fusionado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (tarea comparable) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mangaba-S5-nano-LoRA | 4B base + LoRA | no disponible | ASSIN 2: 98,0 %; IFBench: 32,0 % | Apache 2.0 | Hugging Face (MLX) |
| maritaca-ai/S5-nano | 4B | no disponible | ASSIN 2: 93,0 %; IFBench: 37,0 % | Apache 2.0 | Hugging Face |
| Qwen3.5-4B (base del S5-nano) | 4B | no disponible | no disponible | no disponible | no disponible |

Este adaptador se compara directamente solo con su modelo base S5-nano en las cuatro tareas reportadas. No se dispone de datos de benchmarks frente a otros modelos de 4B para portugués en la información proporcionada.

## Limitaciones y advertencias

- La mejora significativa se limita a ASSIN 2; en MATH-PT, BRoverbs e IFBench no hay diferencia significativa y en BRoverbs el intervalo IC95 termina en cero (en el límite de una pérdida significativa).
- Las muestras de evaluación son reducidas: 60-100 cuestiones por tarea.
- El adaptador debe aplicarse sobre S5-nano cuantizado en 8 bits (grupo 64); no es un modelo autónomo y los pesos base no están incluidos.
- Formato MLX: no es directamente usable en librerías que no soporten adaptadores MLX.
- Idioma: solo portugués; no hay evaluación en otras lenguas.
- Sesgos y riesgo de alucinación: no se reportan análisis específicos en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero el trabajo es derivado e independiente de S5-nano; no está endosado por Maritaca AI. Ver `NOTICE`.
- La propiedad intelectual del ajuste está registrada en nombre del fundador de Mangaba AI (Dheiver Santos) mientras la empresa está en constitución; conviene verificar la titularidad antes de usos comerciales.
- Repositorio con 0 descargas y 0 likes en el momento de la ficha: no hay validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-S5-nano-LoRA
- Modelo base: https://huggingface.co/maritaca-ai/S5-nano
- Artículo: https://www.mangaba.ia.br/artigos/s5-nano-ajustado-assin
- Mangaba AI: https://www.mangaba.ia.br
- Colección de ajustes finos en portugués: https://huggingface.co/collections/mangaba-ai/mangaba-ai-ajustes-finos-em-portugues-6b0c19c6fb054100327464ed
- Observatorio Maritaca: https://github.com/maritaca-ai/observatorio-maritaca
- Dataset instruct-aira-dataset-v3: https://huggingface.co/datasets/nicholasKluge/instruct-aira-dataset-v3
- Dataset harmful-dataset: https://huggingface.co/datasets/LLM-LAT/harmful-dataset
- Librería MLX-LM: https://github.com/ml-explore/mlx-lm
