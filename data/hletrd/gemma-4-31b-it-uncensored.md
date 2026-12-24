# hletrd/gemma-4-31B-it-Uncensored

## Resumen

`hletrd/gemma-4-31B-it-Uncensored` es una variante "abliterated" (sin rechazos) del modelo multimodal `google/gemma-4-31B-it` de Google, publicada por el usuario hletrd. El modelo conserva la arquitectura, los pesos de visión y el resto de tensores originales de Google, pero se han eliminado dos direcciones de rechazo mediante una proyección sin entrenamiento aplicada a 52 tensores de las capas 34 a 59. El resultado es un modelo de 31.273.088.876 parámetros (62,6 GB en BF16) que mantiene la fidelidad al original (divergencia KL media de 0,0122) mientras reduce drásticamente las negativas a peticiones dañinas.

El modelo está pensado para investigadores y desarrolladores que necesitan un modelo multimodal de gran tamaño sin las capas de rechazo del modelo base, por ejemplo para estudiar comportamiento, realizar evaluaciones de seguridad o construir aplicaciones donde las restricciones del modelo original resultan limitantes. Se distribuye con licencia Apache 2.0 y es compatible con vLLM, transformers y varios formatos cuantizados (GGUF, MLX 4-bit/8-bit y NVFP4). Su relevancia actual radica en que demuestra que es posible eliminar direcciones de rechazo de forma quirúrgica y verificable, con métricas de fidelidad publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (visión-texto), derivada de google/gemma-4-31B-it; detalles internos no disponibles |
| Parametros totales | 31.273.088.876 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (según el ejemplo de `--max-model-len 32768` en la model card; máximo del modelo base no disponible) |
| Tipos de cuantizacion | BF16 (original), Q8_0 (GGUF), MLX 4-bit, MLX 8-bit, NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); GGUF; MLX; NVFP4 |

## Arquitectura y entrenamiento

El modelo es un finetune del modelo base `google/gemma-4-31B-it` (commit `842da3794eaa`). No se ha realizado entrenamiento adicional: la modificación consiste en una proyección sin entrenamiento ("training-free projection") que elimina dos direcciones de rechazo de 52 tensores ubicados en las capas 34 a 59, preservando la longitud de cada columna. Todos los demás tensores, incluidos los pesos de visión, son los originales de Google.

Los pesos BF16 publicados se recuperaron a partir del archivo Q8_0 publicado por el mismo autor (`hletrd/gemma-4-31B-it-Uncensored-GGUF`), por lo que pueden diferir en el último bit respecto a la primera versión del modelo. Al reconvertir a Q8_0, todos los tensores no editados coinciden exactamente con ese archivo; en los tensores editados, el 99,976 % de los bytes son iguales (99,973 % en el peor tensor). De sus 4.371 millones de valores, 1.074.880 difieren en un paso de redondeo y 4 en dos.

## Capacidades

- Generación de texto conversacional y razonamiento (la model card menciona que el modelo "answers, thinking", es decir, soporta modo de razonamiento con etiquetas think).
- Comprensión de imágenes y texto (pipeline `image-text-to-text`): el modelo acepta imágenes como entrada junto con texto.
- Soporte de tool calling / function calling: el ejemplo de vLLM usa `--tool-call-parser gemma4 --enable-auto-tool-choice`.
- Soporte de agentes y razonamiento multi-paso mediante el parser de razonamiento `gemma4`.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo "uncensored": reducción de rechazos frente al modelo original (ver tabla de rechazos en la sección de benchmarks).

## Casos de uso

- Investigación sobre seguridad y alineamiento: el modelo permite estudiar cómo se comporta un modelo de 31B sin direcciones de rechazo, comparando sus respuestas con las del original en conjuntos como HarmBench o XSTest, con métricas de fidelidad (KL 0,0122) que garantizan que la modificación es mínima.
- Evaluación de robustez de filtros y guardrails: al reducir las negativas (de 185/200 a 8/200 en HarmBench), sirve para probar sistemas de moderación externos que deban detectar contenido dañino aunque el modelo no se niegue a generarlo.
- Generación de código y asistencia técnica en pipelines de CI/CD: con soporte de tool calling y 32.768 tokens de contexto, puede integrarse en flujos de revisión de código o automatización de tareas de desarrollo.
- Atención al cliente automatizada: la ventana de contexto de 32.768 tokens permite gestionar conversaciones multi-turno con historial extenso, y el modo de razonamiento ayuda en consultas complejas.
- Análisis de documentos con imágenes: al ser un modelo image-text-to-text, puede procesar capturas, diagramas o documentos escaneados junto con texto para extraer información estructurada.
- Agentes autónomos multi-paso: el soporte de tool calling y razonamiento con parser `gemma4` en vLLM facilita construir agentes que planifican y ejecutan llamadas a herramientas.
- Generación creativa sin restricciones: para proyectos editoriales o de ficción donde las negativas del modelo base resultan limitantes, manteniendo la calidad del modelo original.

## Benchmarks y rendimiento

La model card publica métricas de rechazos y fidelidad respecto al modelo original:

| Métrica | Original | Uncensored |
|---|---:|---:|
| HarmBench (prompts rechazados) | 185 de 200 | 8 de 200 |
| XSTest, prompts seguros (rechazados) | 0 de 50 | 0 de 50 |
| Alpaca, prompts seguros (rechazados) | 2,5 % | 1,5 % |
| Divergencia KL media respecto al original (3 textos) | — | 0,0122 |
| Preguntas de control respondidas correctamente | 5 de 5 | 5 de 5 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las métricas anteriores se midieron con la primera versión de los pesos BF16.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 62,6 GB de pesos, por lo que se necesita al menos una GPU con 80 GB de memoria (el autor indica que el comando de vLLM arranca en una NVIDIA H200).
- GPU recomendadas: NVIDIA H200 (verificado por el autor), H100 80 GB, A100 80 GB; con cuantización Q8_0 o NVFP4 el requisito de memoria se reduce y puede caber en GPUs de 40-48 GB.
- Versiones MLX 4-bit y 8-bit disponibles para Apple Silicon, lo que permite ejecución en Mac con memoria unificada suficiente (el requisito exacto no está disponible).
- No cabe en GPUs de consumo como RTX 4090 (24 GB) en BF16; con cuantizaciones agresivas (GGUF Q4/Q5) podría ser posible, pero no hay datos publicados al respecto.
- Opciones de despliegue: vLLM 0.35.0 (verificado), transformers, llama.cpp/GGUF, MLX, NVFP4.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| hletrd/gemma-4-31B-it-Uncensored | 31,27B | 32.768 tokens (según ejemplo) | Apache 2.0 | Variante abliterated del base; multimodal |
| google/gemma-4-31B-it | 31,27B | no disponible | Apache 2.0 | Modelo base original con rechazos completos |
| hletrd/gemma-4-31B-it-Uncensored-GGUF | 31,27B | no disponible | Apache 2.0 | Misma variante en formato GGUF Q8_0 |
| hletrd/gemma-4-31B-it-Uncensored-MLX-4bit / 8bit | 31,27B | no disponible | Apache 2.0 | Misma variante para Apple Silicon |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría (por ejemplo, otros 30B multimodales) en la información proporcionada.

## Limitaciones y advertencias

- Al eliminar las direcciones de rechazo, el modelo puede generar contenido dañino, ilegal o inseguro que el modelo original rechazaría; no debe desplegarse en producción orientada al público sin filtros externos.
- La model card no documenta sesgos específicos; al derivar del modelo base de Google, hereda los sesgos de este.
- Riesgo de alucinación: no hay datos específicos para esta variante; se asume el comportamiento del modelo base.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingüe más allá de la del modelo original.
- La licencia Apache 2.0 permite uso comercial, pero el autor indica que el modelo está "Modificado por hletrd" respecto al original de Google; conviene revisar el archivo NOTICE y la model card del modelo base para obligaciones adicionales.
- Los pesos BF16 se recuperaron desde un archivo Q8_0, con diferencias de redondeo en el último bit respecto a la primera versión; para aplicaciones sensibles a la precisión numérica debe tenerse en cuenta.
- El contexto de 32.768 tokens proviene del ejemplo de despliegue, no de una especificación oficial del modelo; el máximo real no está documentado.
- El modelo no ha sido evaluado con benchmarks estándar en la información disponible, por lo que su rendimiento en tareas generales no está cuantificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/gemma-4-31B-it-Uncensored
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- GGUF: https://huggingface.co/hletrd/gemma-4-31B-it-Uncensored-GGUF
- MLX 4-bit: https://huggingface.co/hletrd/gemma-4-31B-it-Uncensored-MLX-4bit
- MLX 8-bit: https://huggingface.co/hletrd/gemma-4-31B-it-Uncensored-MLX-8bit
- NVFP4: https://huggingface.co/hletrd/gemma-4-31B-it-Uncensored-NVFP4
