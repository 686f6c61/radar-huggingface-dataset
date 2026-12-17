# mangaba-ai/Mangaba-S5-nano-LoRA

## Resumen

Mangaba-S5-nano-LoRA es un adaptador LoRA en formato MLX publicado por Mangaba AI sobre el modelo base S5-nano de Maritaca AI (4B parámetros, licencia Apache 2.0, construido a su vez sobre Qwen3.5-4B). El adaptador se entrenó con 991 ejemplos en portugués para mejorar el rendimiento en tareas de inferencia textual, razonamiento con restricciones de formato y conversación en portugués, manteniendo los pesos originales del modelo base sin modificar.

El adaptador se distribuye como pesos LoRA (0,1 GB) que deben aplicarse sobre S5-nano cuantizado en 8 bits mediante MLX, la librería de Apple para ejecución local de modelos en silicio Apple. Su relevancia radica en que demuestra un ajuste eficiente con muy pocos datos (991 ejemplos) que mejora de forma estadísticamente significativa una tarea concreta (ASSIN 2, inferencia textual en portugués: de 93,0% a 98,0%) sin degradar de forma significativa otras tres tareas evaluadas, y con una reducción notable de la longitud del razonamiento generado.

El modelo está orientado exclusivamente al idioma portugués y su uso está pensado para entornos con Apple Silicon (MLX). No es un modelo autónomo: requiere descargar y cuantizar el modelo base S5-nano antes de aplicar el adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (adaptador LoRA sobre S5-nano, basado en Qwen3.5-4B) |
| Parametros totales | 4B (modelo base); adaptador LoRA de rango 16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (grupo 64) en MLX; el adaptador se aplica sobre el base cuantizado |
| Idiomas soportados | Portugues (pt) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (adaptador LoRA); el base en safetensors/MLX tras conversion |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16, escala 2,0 (alfa 32) aplicado sobre todas las capas lineales del modelo base S5-nano (4B parámetros, derivado de Qwen3.5-4B). El entrenamiento se realizó sobre el S5-nano cuantizado en 8 bits (grupo 64) con una tasa de aprendizaje de 1e-4, calentamiento y decaimiento coseno, lote efectivo de 8, 1,5 épocas (185 pasos) y hasta 512 tokens por ejemplo.

El conjunto de datos consta de 1.041 ejemplos (991 de entrenamiento y 50 de validación): 498 instrucciones con restricciones de formato y razonamiento corto verificadas con las reglas de IFEvalG, 370 conversaciones en portugués (170 generadas por un modelo profesor de Mangaba y 200 del dataset Aira v3), 100 recusas seguras del dataset harmful-dataset y 73 cuestiones de matemáticas, ENEM y OAB obtenidas por muestreo de rechazo del propio S5-nano y verificadas con la respuesta correcta. Se aplicó descontaminación eliminando todo ejemplo con una secuencia de 13 palabras en común con los textos de los tests.

La innovación principal es el ajuste con datos muy reducidos y verificación automática, que logra una mejora estadísticamente significativa en inferencia textual (ASSIN 2) y reduce drásticamente la longitud del razonamiento (mediana de 4.096 a 252 tokens en IFBench, respuestas cortadas de 71 a 2).

## Capacidades

- Generación de texto en portugués con razonamiento en modo thinking.
- Inferencia textual y razonamiento lógico en portugués (tarea ASSIN 2).
- Instrucciones con restricciones de formato (estilo IFEvalG): listas, longitud, formato específico.
- Conversación multi-turno en portugués.
- Matemáticas básicas y problemas de ENEM y OAB.
- Recusas seguras ante peticiones dañinas (entrenado con harmful-dataset).
- Razonamiento más conciso que el modelo base (menor consumo de tokens de pensamiento).
- No se documentan capacidades de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Evaluación de inferencia textual en portugués: el adaptador mejora la precisión en la tarea ASSIN 2 (de 93,0% a 98,0%), por lo que es adecuado para sistemas que necesitan determinar si una frase se deduce de otra en textos en portugués.
- Asistentes conversacionales en portugués: entrenado con 370 conversaciones en portugués, puede gestionar diálogos multi-turno en ese idioma con respuestas más concisas que el modelo base.
- Generación con restricciones de formato: los 498 ejemplos de instrucciones con restricciones permiten usarlo en pipelines que requieren salidas estructuradas (listas, longitudes concretas, formatos específicos).
- Filtrado seguro en producción: incluye 100 ejemplos de recusas seguras, útil como capa de moderación en aplicaciones en portugués.
- Resolución de problemas matemáticos escolares: entrenado con 73 cuestiones de ENEM y OAB, adecuado para tutores educativos en portugués.
- Ejecución local en Apple Silicon: al estar en formato MLX y cuantizado en 8 bits, permite desplegar el modelo en Mac con chip Apple para inferencia privada sin conexión.
- Investigación sobre ajuste eficiente: el adaptador sirve como caso de estudio reproducible de LoRA con pocos datos y evaluación pareada con intervalos de confianza.

## Benchmarks y rendimiento

Evaluación con los casos y correctores oficiales del Observatorio Maritaca, modo thinking, mismas preguntas para ambos modelos (ambos en 8 bits), diferencia pareada con IC95 por remuestreo (2.000 remuestras):

| Tarea | n | S5-nano | Este adaptador | Diferencia [IC95] |
|---|---|---|---|---|
| ASSIN 2 · inferencia | 100 | 93,0% | 98,0% | +5,0 [+1,0; +10,0] |
| MATH-PT | 60 | 70,0% | 66,7% | −3,3 [−11,7; +5,0] |
| BRoverbs | 100 | 95,0% | 90,0% | −5,0 [−10,0; 0,0] |
| IFBench | 100 | 37,0% | 32,0% | −5,0 [−16,0; +6,0] |

En ASSIN 2 el adaptador corrigió 5 cuestiones y no pasó a errar ninguna (F1 macro de 92,9 a 98,0). Ningún ejemplo del ASSIN entró en el entrenamiento. En IFBench la mediana de tokens de razonamiento cayó de 4.096 a 252 y las respuestas cortadas pasaron de 71 a 2.

## Requisitos de hardware

- VRAM estimada: el modelo base S5-nano (4B) cuantizado en 8 bits ocupa aproximadamente 4-5 GB de memoria; el adaptador LoRA añade un tamaño mínimo (repo de 0,1 GB).
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4) con memoria unificada suficiente; el formato MLX está optimizado para chips Apple. No se documentan requisitos para GPU NVIDIA.
- Cabe en consumer GPU: sí, en equipos Apple con al menos 8 GB de memoria unificada; en NVIDIA sería necesario convertir a otro formato (no documentado).
- Opciones de despliegue: MLX-LM (mlx_lm.convert para cuantizar el base a 8 bits, mlx_lm.generate con --adapter-path, o mlx_lm.fuse para fundir el adaptador). No se documentan opciones vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mangaba-S5-nano-LoRA (sobre S5-nano) | 4B | no disponible | ASSIN 2: 98,0%; MATH-PT: 66,7%; BRoverbs: 90,0%; IFBench: 32,0% | Apache 2.0 | Hugging Face (MLX) |
| S5-nano (modelo base) | 4B | no disponible | ASSIN 2: 93,0%; MATH-PT: 70,0%; BRoverbs: 95,0%; IFBench: 37,0% | Apache 2.0 | Hugging Face |
| Qwen3.5-4B (base del S5-nano) | 4B | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- La mejora significativa se limita a una sola tarea (ASSIN 2); en las otras tres tareas evaluadas no hay diferencia significativa y en BRoverbs el intervalo de confianza llega a cero (al límite de una pérdida significativa).
- Las muestras de evaluación son reducidas (60-100 cuestiones por tarea), por lo que la potencia estadística es limitada.
- Soporte exclusivo de portugués; no está entrenado ni evaluado para otros idiomas.
- Requiere el modelo base S5-nano y la librería MLX; no es un modelo autónomo ni se distribuyen los pesos completos.
- Dependencia de Apple Silicon para el formato MLX; no se documentan alternativas para GPU NVIDIA.
- Riesgo de alucinación inherente a modelos de 4B, no cuantificado en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo no está endosado por Maritaca AI y el trabajo es derivado e independiente.
- La titularidad del ajuste está registrada a nombre del fundador (Dheiver Santos) hasta la constitución del CNPJ de Mangaba AI, lo que puede afectar a la claridad legal en producción.
- No se documentan capacidades de tool calling, agentes, visión ni audio.

## Enlaces

- Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-S5-nano-LoRA
- Modelo base S5-nano: https://huggingface.co/maritaca-ai/S5-nano
- Artículo de Mangaba AI: https://www.mangaba.ia.br/artigos/s5-nano-ajustado-assin
- Observatorio Maritaca: https://github.com/maritaca-ai/observatorio-maritaca
- Dataset Aira v3: https://huggingface.co/datasets/nicholasKluge/instruct-aira-dataset-v3
- Dataset harmful-dataset: https://huggingface.co/datasets/LLM-LAT/harmful-dataset
- MLX-LM: https://github.com/ml-explore/mlx-lm
- Web de Mangaba AI: https://www.mangaba.ia.br
