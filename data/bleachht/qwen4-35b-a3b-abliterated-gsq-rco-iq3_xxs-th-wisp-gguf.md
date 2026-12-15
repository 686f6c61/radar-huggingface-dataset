# bleachht/Qwen4-35B-A3B-abliterated-GSQ-RCO-IQ3_XXS-TH-Wisp-GGUF

## Resumen

Este repositorio contiene una cuantización GGUF IQ3_XXS del modelo Qwen4-35B-A3B, un transformer de tipo Mixture of Experts (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos, desarrollado originalmente por Qwen. La versión aquí publicada es una variante "abliterated" (sin mecanismos de rechazo) producida por SC117 a partir del trabajo de cuantización GSQ-RCO de ISTA-DASLab, sobre la que el autor bleachht ha aplicado un parche en el espacio de pesos mediante la herramienta Wisp para corregir la generación en tailandés.

El modelo resuelve el problema de la degradación de salida en tailandés cuando se usan cuantizaciones agresivas: el parche suprime tokens de escrituras extranjeras espurias (hanzi, vietnamita, malayo/indonesio, cirílico), artefactos de glitch BPE (camelCase, subpalabras inglesas a mitad de sílaba) y fugas de razonamiento no etiquetadas tras el cierre de las etiquetas think, preservando los términos extranjeros intencionales dentro de paréntesis, comillas, tablas y bloques de código.

Es relevante porque ofrece un modelo multimodal (image-text-to-text) de 35B en un archivo de 15,66 GB (shard 1) con calidad reportada del 100,2 % respecto al modelo BF16 en promedio de tareas a 3,25 bits por peso, ejecutable en hardware de consumo con velocidades de hasta ~170 tokens/s en una configuración Strata.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer con visión |
| Parámetros totales | 35B (35.000 millones) |
| Parámetros activos | 3B (3.000 millones) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | IQ3_XXS (3,25 bpw), Q8_0 (cabeza de salida), IQ4_NL (opción de shard 2), BF16 (mmproj) |
| Idiomas soportados | tailandés (th), inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (2 shards; shard 2 = tabla n-grama separada) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 35B parámetros totales y 3B activos por token, lo que permite inferencia con coste computacional de un modelo de 3B. Incluye capacidad de visión mediante un proyector multimodal (mmproj en BF16, 902 MB). La cuantización GSQ-RCO IQ3_XXS de ISTA-DASLab emplea una tabla n-grama externa (shard 2) que reside en RAM del sistema y no en VRAM, y que según ISTA reporta un 100,2 % del promedio de tareas del modelo BF16 a 3,25 bits por peso.

La abliteración de SC117 aplica una modificación de rango 2 sobre los 78 escritores residuales en las capas 8 a 33, con una tasa reportada de ~5-10 % de rechazos en su build UD (no re-testada en este repositorio). El parche Wisp v3.5 actúa únicamente sobre el tensor `output.weight` (cabeza de salida), calculado a partir de la cabeza BF16 de Qwen/Qwen4-35B-A3B y escrito como Q8_0; el cambio relativo de `output.weight` es 0,272 y los otros 910 tensores son idénticos byte a byte al archivo de SC117. El parche añade reglas de máscara: tokens Han reciben un `B[i,0] = -1.2` adicional y tokens de escrituras extranjeras duras un `B[i,1] = -6.0` adicional.

## Capacidades

- Generación de texto multilingüe en tailandés, inglés y chino.
- Razonamiento y cadena de pensamiento (etiquetas think), con corrección de fugas de razonamiento no etiquetadas tras el cierre.
- Comprensión de imágenes (pipeline image-text-to-text) mediante el proyector mmproj incluido.
- Generación de código (preserva bloques de código y términos extranjeros dentro de ellos).
- Modo sin censura (abliterated): reduce rechazos en consultas que el modelo base podría declinar.
- Corrección de artefactos de tokenización BPE en tailandés (glitch de camelCase, puntuación pegada, subpalabras inglesas a mitad de sílaba).
- Supresión de tokens de escrituras extranjeras no intencionales (hanzi, vietnamita, malayo/indonesio, cirílico).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente en tailandés: el parche Wisp elimina la contaminación con caracteres chinos y artefactos BPE que degradan la salida en cuantizaciones agresivas, permitiendo respuestas limpias en tailandés con un modelo de 15,66 GB ejecutable en hardware de consumo.
- Generación de código en producción: el parche preserva los términos extranjeros dentro de bloques de código, por lo que el modelo mantiene identificadores y sintaxis correctos mientras genera explicaciones en tailandés.
- Procesamiento de documentos con imágenes: el pipeline image-text-to-text con el mmproj incluido permite extraer y describir contenido de capturas, formularios o documentos escaneados en tailandés, inglés o chino.
- Asistente de razonamiento local: el modo think permite cadenas de razonamiento multi-paso, y el parche corrige las fugas de razonamiento no etiquetadas tras el cierre de las etiquetas think, mejorando la estructura de la respuesta.
- Despliegue en hardware de consumo: con 3B parámetros activos y 15,66 GB de shard 1, el modelo cabe en GPUs de gama alta de consumo (RTX 4090, RTX 40) y alcanza ~170 tokens/s en configuración Strata, adecuado para prototipado e investigación local.
- Investigación sobre abliteración y cuantización: el repositorio documenta recetas Wisp, logs de parche y comparativas v3.5 vs v3.3, útil para estudiar el efecto de parches en el espacio de pesos sobre la calidad de modelos cuantizados.
- Generación de contenido sin restricciones: la variante abliterated reduce rechazos, adecuada para entornos de investigación donde se necesita evaluar el comportamiento del modelo sin filtros de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona que ISTA reporta un 100,2 % del promedio de tareas del modelo BF16 a 3,25 bpw, y que SC117 reporta ~5-10 % de rechazos para su receta de abliteración en el build UD, pero no se incluyen tablas de MMLU, HumanEval, GSM8K ni similares. El repositorio incluye un archivo `eval/v35-vs-v33-basalt.txt` con resultados de test v3.5 vs v3.3 en Basalt-RTX40 y `eval/ab-report.txt` con respuestas antes/después de la prueba A/B en tailandés, pero sus cifras no se detallan en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: ~15,66 GB para el shard 1 (IQ3_XXS) más ~0,9 GB para el mmproj BF16; la tabla n-grama (shard 2) de 21,76 GB (Q8_0, recomendada) o 11,52 GB (IQ4_NL) reside en RAM del sistema, nunca en VRAM.
- GPU recomendadas: no se especifican modelos concretos; la model card menciona pruebas en "Basalt-RTX40" y una velocidad de ~170 tokens/s en configuración Strata.
- Cabe en GPU de consumo: sí, con 15,66 GB de shard 1 más el mmproj, es viable en GPUs de 24 GB o superiores (RTX 4090, RTX 40 de gama alta); en GPUs de 16 GB requeriría gestión cuidadosa de memoria.
- Opciones de despliegue: GGUF compatible con llama.cpp, Ollama y otros runners GGUF; la model card menciona Strata como runtime principal. No se mencionan vLLM ni TGI.
- Latencia y throughput estimados: ~170 tokens/s en configuración Strata (según la model card); no se detallan latencias.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bleachht/Qwen4-35B-A3B-abliterated-GSQ-RCO-IQ3_XXS-TH-Wisp-GGUF | 35B totales / 3B activos | no disponible | 100,2 % del BF16 (reportado por ISTA para la base GSQ-RCO) | Apache 2.0 | Hugging Face, 5.084 descargas |
| bleachht/OpenUncensored-Qwen4-35B-A3B-Uncensored-TH-Wisp-GGUF | 35B totales / 3B activos | no disponible | no disponible | Apache 2.0 | Hugging Face (Q5_K_M, 43 GB) |
| SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF | 35B totales / 3B activos | no disponible | ~5-10 % rechazos (build UD) | Apache 2.0 | Hugging Face |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B totales / 3B activos | no disponible | 100,2 % del BF16 a 3,25 bpw | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | referencia BF16 | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- La abliteración reduce rechazos pero no se ha re-testado en este repositorio; la tasa de ~5-10 % corresponde al build UD de SC117, no a este archivo.
- El parche Wisp actúa solo sobre `output.weight`; no corrige problemas de razonamiento, conocimiento o sesgos en el resto de la red.
- La tabla n-grama (shard 2) no está incluida y debe descargarse por separado de ISTA-DASLab; sin ella el modelo no funciona correctamente.
- La opción IQ4_NL de shard 2 ahorra ~10 GB de RAM pero ISTA reporta ~+0,66 % de PPL frente a Q8_0.
- Los resultados de calidad se midieron en la primera release; el archivo re-parcheado (v3.5) solo se ha probado en velocidad.
- El modelo está orientado a tailandés, inglés y chino; el rendimiento en otros idiomas no está documentado.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y las variantes abliterated pueden heredar restricciones de sus respectivas fuentes; verificar antes de producción.
- El tamaño del repo es de 47,9 GB, lo que incluye múltiples recetas y logs además de los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/bleachht/Qwen4-35B-A3B-abliterated-GSQ-RCO-IQ3_XXS-TH-Wisp-GGUF
- Modelo base SC117: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Modelo base ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Hermano Q5_K_M: https://huggingface.co/bleachht/OpenUncensored-Qwen4-35B-A3B-Uncensored-TH-Wisp-GGUF
- Herramienta Wisp: https://github.com/centillex-labs/wisp
- Receta Wisp v3.5: https://huggingface.co/centillex/Qwen4-35B-A3B-GSQ-RCO-TH-GGUF
- Discusión #1: https://huggingface.co/bleachht/Qwen4-35B-A3B-abliterated-GSQ-RCO-IQ3_XXS-TH-Wisp-GGUF/discussions/1
- Commit Wisp 219b7e2: https://github.com/centillex-labs/wisp/commit/219b7e2
- Commit Wisp ede6a40: https://github.com/centillex-labs/wisp/commit/ede6a40
