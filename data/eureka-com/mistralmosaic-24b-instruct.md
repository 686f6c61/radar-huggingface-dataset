# Eureka-COM/MistralMosaic-24B-Instruct

## Resumen
MistralMosaic-24B-Instruct es un modelo de chat de investigación publicado por Eureka-COM que sustituye la atención de las 40 capas de Mistral-Small-24B-Instruct-2501 por las memorias del mecanismo Two-stage Memory Mosaics+, propuesto por Zhang y Bottou en el artículo "Open-world AI: a tale of three requirements" (arXiv:2610.20782). El modelo se destila del propio Mistral-Small-24B-Instruct-2501 como profesor sobre 99.876.864 tokens, de los cuales una cuarta parte son conversaciones, partiendo de las memorias ya entrenadas de la versión anterior MistralMosaic-24B-v2.

La arquitectura mantiene intactos los FFN, embeddings y normalizaciones del modelo base, mientras que cada bloque de atención se reemplaza por tres memorias: una memoria corta de atención ventaneada a 256 tokens (copia congelada de los pesos de atención del profesor, con base RoPE 10⁸), una memoria larga de tipo asociativo Mosaics que lee el documento actual excepto los últimos 64 tokens, y una memoria de clúster que lee documentos anteriores del mismo input. El resultado es un modelo de 31.145.308.800 parámetros reales (frente a los 24B nominales del profesor) con licencia Apache 2.0, orientado a investigación y no a producción.

La relevancia del modelo es fundamentalmente experimental: demuestra que es posible sustituir la atención por memorias asociativas entrenadas manteniendo una pérdida cercana a la del profesor en texto (ratio 1.0102) y en japonés (1.0442), pero con una debilidad explícita y medida en el uso de información situada más allá de los 256 tokens anteriores en una conversación (recuperación de un dato del primer turno en 6-7 de 20 casos frente a 20/20 del profesor).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención sustituida por Two-stage Memory Mosaics+ (memoria corta ventaneada, memoria larga asociativa y memoria de clúster) |
| Parametros totales | 31.145.308.800 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como cifra oficial; la memoria corta cubre 256 tokens y las memorias larga y de clúster cubren el documento actual y documentos previos del input |
| Tipos de cuantizacion | BF16, GGUF desde BF16 hasta Q2_K (14 archivos publicados) |
| Idiomas soportados | Inglés y japonés (la model card declara en y ja; las tags incluyen ar) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16, ~62,3 GB) y GGUF |

## Arquitectura y entrenamiento
El modelo parte de Mistral-Small-24B-Instruct-2501 y reemplaza cada bloque de atención por las tres memorias de Two-stage Memory Mosaics+. La memoria corta es una atención ventaneada sobre los últimos 256 tokens cuyos pesos se copian del profesor y se mantienen congelados, incluyendo la base RoPE de 10⁸ y las 32 cabezas originales. La memoria larga y la memoria de clúster son memorias asociativas Mosaics entrenadas: la primera lee el documento actual salvo los últimos 64 tokens y la segunda lee documentos anteriores dentro del mismo input. Los FFN, embeddings y normas permanecen sin cambios respecto al profesor. El repositorio incluye el código oficial de facebookresearch/MemoryMosaics sin modificar (commit c2ca0e8) y verifica su SHA-256 antes de importarlo, por lo que requiere trust_remote_code.

El entrenamiento consistió en una destilación del profesor sobre 99.876.864 tokens, un 25 % de ellos conversaciones, partiendo de las memorias entrenadas de MistralMosaic-24B-v2. Se midió la pérdida relativa al profesor sobre datos no usados en entrenamiento en cuatro conjuntos: clústeres reservados del corpus de texto (ratio 1.0102), conversaciones (0.9331), Wikipedia en japonés (1.0442) y Wikipedia en inglés (1.1696). Los umbrales fijados antes del entrenamiento eran ≤1.03 en texto, ≤1.05 en japonés, ≤1.10 en inglés y ≤1.03 en conversaciones; el conjunto de Wikipedia en inglés no alcanzó su umbral y se mantuvo en 1.17-1.19 durante todo el entrenamiento. El ratio inferior a 1 en conversaciones se atribuye a que el alumno se entrenó con chats de las mismas fuentes y el profesor no, y los autores no lo interpretan como una mejora conversacional.

## Capacidades
- Generación de texto conversacional en inglés y japonés con la plantilla de chat del profesor, incluido su system prompt por defecto.
- Razonamiento y respuesta a instrucciones heredados del modelo base Mistral-Small-24B-Instruct-2501 en las partes no sustituidas (FFN, embeddings, normas).
- Procesamiento de entradas con múltiples documentos mediante la memoria de clúster, que permite condicionar la generación en documentos anteriores del mismo input.
- Memoria de trabajo de 256 tokens exactos para el contexto inmediato de la conversación.
- No se documenta soporte de tool calling ni function calling en la información disponible.
- No se documenta modo thinking ni capacidades de visión o audio.
- No se documentan capacidades de agente ni razonamiento multi-paso más allá de lo heredado del profesor.

## Casos de uso
- Investigación sobre arquitecturas alternativas a la atención: el modelo sirve como banco de pruebas reproducible para estudiar el intercambio entre atención ventaneada y memorias asociativas entrenadas, con puntos de control intermedios a 30M, 60M y 100M tokens.
- Experimentos de destilación con sustitución de módulos: permite analizar cómo se degrada o se conserva el conocimiento del profesor al reemplazar solo la atención, manteniendo FFN y embeddings intactos.
- Evaluación de memorias asociativas en documentos largos: la memoria de clúster puede emplearse para estudiar la recuperación de información entre documentos de un mismo input, un escenario distinto al de la ventana de contexto tradicional.
- Generación de texto en japonés para tareas de investigación lingüística: con un ratio de pérdida de 1.0442 frente al profesor en Wikipedia japonesa, es adecuado para estudios comparativos de calidad entre arquitecturas en ese idioma.
- Reproducción de resultados académicos: los umbrales, conjuntos de evaluación y comprobaciones de chat (C1, C2, C3) están documentados, lo que facilita replicar el protocolo en trabajos sobre Memory Mosaics.
- Despliegue ligero con llama.cpp para pruebas: los 14 archivos GGUF publicados, con Q4_K_M en 18,7 GB y solo un 1,9 % más de perplejidad que BF16, permiten ejecutar el modelo en hardware de gama alta de consumo para experimentación.

## Benchmarks y rendimiento
Los datos publicados son ratios de pérdida frente al profesor (1.00 = misma pérdida que Mistral-Small-24B-Instruct-2501) sobre datos no usados en entrenamiento:

| Tokens entrenados | Clústeres reservados de texto | Chats (primer chat de cada fila) | Wikipedia japonesa | Wikipedia inglesa |
|---|---|---|---|---|
| 0 (memorias de v2, resto de pesos de Instruct) | 1.0244 | 1.0422 | 1.0592 | 1.1731 |
| 30M | 1.0184 | 0.9540 | 1.0520 | 1.1798 |
| 60M | 1.0164 | 0.9376 | 1.0484 | 1.1707 |
| 100M (este modelo) | 1.0102 | 0.9331 | 1.0442 | 1.1696 |

Comprobaciones de chat tras el entrenamiento sobre 20 chats reservados (10 en inglés, 10 en japonés), decodificación greedy y hasta 1.024 tokens:

| Comprobación | Este modelo | Profesor | Umbral | Resultado |
|---|---|---|---|---|
| C1 Respuesta no vacía que termina en EOS | 18/20 | 20/20 | ≥18 | supera |
| C2 Pérdida del profesor sobre las respuestas del modelo dividida por la del profesor sobre las suyas | 1.0876 | — | ≤1.15 | supera |
| C3 Recordar un número del primer turno tras otros turnos (528 / 1.217 / 3.246 tokens después, 20 cada uno) | 7 / 6 / 6 de 20 | 20/20/20 | solo informativo | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware
- Pesos en BF16: aproximadamente 62,3 GB, por lo que la inferencia en precisión completa requiere al menos 64 GB de VRAM o descarga a CPU.
- Cuantización Q4_K_M: 18,7 GB, con un aumento de perplejidad del 1,9 % respecto a BF16; cabe en GPUs de consumo con 24 GB de VRAM (RTX 3090, RTX 4090) mediante llama.cpp.
- Se publican 14 archivos GGUF desde BF16 hasta Q2_K, todos verificados con una comprobación de 5 chats.
- GPU recomendadas para BF16: A100 80 GB, H100 80 GB o configuraciones multi-GPU; para cuantizaciones intermedias, GPUs de 24-48 GB.
- Opciones de despliegue: transformers 5.x (construido con 5.22.2) con accelerate para device_map y trust_remote_code obligatorio; llama.cpp con el lanzador de una línea incluido en el repositorio GGUF.
- No se publican datos de latencia ni throughput en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MistralMosaic-24B-Instruct | 31.145.308.800 | Memoria corta de 256 tokens más memorias larga y de clúster | Apache 2.0 | Hugging Face (safetensors y GGUF) | Pérdida relativa al profesor de 1.0102 en texto y 1.0442 en japonés; debilidad medida en recuperación más allá de 256 tokens |
| Mistral-Small-24B-Instruct-2501 (profesor) | 24B nominales | No disponible en la información proporcionada | Apache 2.0 | Hugging Face | Referencia de calidad: 20/20 en la prueba de recuperación de un dato del primer turno |
| MistralMosaic-24B-v2 | No disponible en la información proporcionada | No disponible | No disponible en la información proporcionada | Hugging Face | Versión previa cuyas memorias sirven de punto de partida; ratios de pérdida de 1.0244 en texto y 1.0592 en japonés antes del nuevo entrenamiento |

## Limitaciones y advertencias
- Debilidad principal documentada: el modelo usa mucho peor que el profesor la información dicha más de 256 tokens antes en una conversación. En la prueba C3 recupera un número del primer turno en 7, 6 y 6 de 20 casos a 528, 1.217 y 3.246 tokens de distancia, frente a 20/20 del profesor.
- La memoria corta está congelada a 256 tokens, por lo que no puede copiar contexto del system prompt de conversaciones anteriores cuando este supera esa ventana, a diferencia del profesor.
- Wikipedia en inglés no alcanzó el umbral fijado antes del entrenamiento: se mantuvo en ratios de 1.17-1.19 durante todo el proceso.
- El ratio de pérdida inferior a 1 en conversaciones (0.9331) no debe interpretarse como una mejora conversacional sobre el profesor, según los propios autores.
- Es un modelo de investigación, no un modelo listo para producción; la model card no documenta evaluaciones de seguridad, sesgos ni alineación.
- Soporte limitado de idiomas: inglés y japonés; las tags incluyen árabe pero la model card solo declara en y ja.
- Requiere trust_remote_code y ejecuta código de terceros (MemoryMosaics, commit c2ca0e8) verificado por SHA-256 antes de importarlo.
- No se documentan capacidades de tool calling, agentes, visión ni audio, por lo que no debe asumirse su disponibilidad.
- La licencia Apache 2.0 permite uso comercial, pero la naturaleza experimental y las debilidades de recuperación de contexto desaconsejan su uso en producción sin evaluación propia.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Eureka-COM/MistralMosaic-24B-Instruct
- Versión GGUF: https://huggingface.co/Eureka-COM/MistralMosaic-24B-Instruct-GGUF
- Versión previa v2: https://huggingface.co/Eureka-COM/MistralMosaic-24B-v2
- Modelo base: https://huggingface.co/mistralai/Mistral-Small-24B-Instruct-2501
- Código oficial de Memory Mosaics: https://github.com/facebookresearch/MemoryMosaics
- Artículo "Open-world AI: a tale of three requirements": arXiv:2610.20782
- Referencia adicional: arXiv:2507.03285
- Referencia adicional: arXiv:2405.06394
