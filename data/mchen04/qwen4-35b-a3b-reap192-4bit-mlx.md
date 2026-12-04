# mchen04/Qwen4-35B-A3B-REAP192-4bit-MLX

## Resumen

Qwen4-35B-A3B-REAP192-4bit-MLX es una conversión cuantizada a 4 bits del modelo multimodal Qwen/Qwen4-35B-A3B, empaquetada en formato MLX para su ejecución en Apple Silicon mediante la librería mlx-vlm. El autor de la conversión es el usuario mchen04, mientras que el modelo base original es de la familia Qwen4 de Alibaba. El objetivo es hacer viable un modelo MoE de gran tamano en hardware de consumo con memoria unificada limitada, en concreto un M4 Mac mini de 24 GiB.

La variante aplica una poda de expertos REAP-192 (aproximadamente un 25% de expertos eliminados) y cuantización afín de 4 bits con tamano de grupo 64, manteniendo las compuertas en 8 bits. La tabla de embeddings n-grama PLE se mantiene en un almacén externo mapeado en memoria (mmap) de 11,92 GiB, de modo que no consume memoria de GPU cableada. El resultado es un checkpoint de 26,92 GiB en disco con un peso residente de 14,96 GiB.

El modelo conserva tanto la comprensión de texto como la de imágenes y se distribuye bajo licencia Apache 2.0. Es relevante porque demuestra que un MoE de 35B con capacidades de visión puede ejecutarse en un equipo de escritorio de gama alta de Apple con velocidades de decodificación de en torno a 35-39 tokens por segundo, algo que las variantes sin podar no consiguen en ese mismo hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (vision-language), base Qwen4-35B-A3B |
| Parametros totales | 27.425.871.763 (checkpoint cuantizado); base nominal 35B |
| Parametros activos | no disponible (el modelo base es A3B, pero el dato exacto no se detalla) |
| Longitud de contexto | no disponible (evaluado hasta 4096 tokens) |
| Tipos de cuantizacion | 4-bit afín, group size 64, compuertas 8-bit; PLE en mmap 4-bit gs=32 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), almacén PLE externo en `ple-store.json` / `ple-q4.rows` |
| Bits efectivos por peso (residente) | 4,687 |
| Bits efectivos por peso (incl. PLE) | 4,821 |
| Tamano en disco | 26,92 GiB |
| Peso residente | 14,96 GiB |
| PLE externo | 11,92 GiB |
| Poda de expertos | REAP-192 (25% de expertos podados) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) y capacidades de visión-lenguaje, orientado a tareas image-text-to-text. Esta conversión no reentrena el modelo: parte de la revisión fijada `849378c8db0d4537b7c6731738147378729d8920` del repositorio Qwen/Qwen4-35B-A3B y aplica sobre ella una poda de expertos REAP-192, que elimina en torno al 25% de los expertos, seguida de cuantización afín de 4 bits con group size 64 y compuertas en 8 bits.

La innovación técnica principal es la gestión de la tabla de embeddings n-grama PLE, que se mantiene en un almacén externo mapeado en memoria con un único descriptor de fichero (`ple-q4.rows`). Esto permite que los pesos residentes en GPU se mantengan por debajo de 15 GiB y que el conjunto quepa en un M4 Mac mini de 24 GiB, respetando un preflight que exige que los pesos residentes no superen el 85% de la RAM total. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto en modo multimodal y solo texto con el mismo checkpoint cargado.
- Comprensión de imágenes (image-text-to-text): descripción de imágenes, respuesta a preguntas visuales, OCR y conteo de objetos.
- Razonamiento y respuesta a preguntas de texto (evaluado con 10 preguntas held-out, 9/10 correctas).
- Capacidades de matemáticas y código: la suite de calidad incluye perplejidad sobre prosa, código y matemáticas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Asistente visual local en escritorio: el modelo puede describir imágenes y responder preguntas sobre ellas en un M4 Mac mini, con 4/4 aciertos en la suite de visión held-out (color, forma, OCR y conteo), lo que lo hace adecuado para prototipos de accesibilidad o catalogación de imágenes sin conexión a la nube.
- Procesamiento de documentos con OCR: dado que supera pruebas de OCR en imágenes generadas, puede emplearse para extraer texto de capturas y digitalizar documentos en un flujo local con 4096 tokens de contexto evaluados.
- Generación de texto en local para privacidad: con 14,96 GiB residentes y decodificación de unos 38 tokens/s, es viable para redactar borradores o resumir contenido sin enviar datos a servicios externos.
- Evaluación de modelos MoE en Apple Silicon: sirve como referencia reproducible para investigadores que quieran medir latencia, throughput y perplejidad de un MoE multimodal cuantizado en hardware de consumo.
- Chat multi-turno con contexto moderado: el rendimiento se mantiene estable entre 128 y 4096 tokens (38,7 a 34,8 tok/s de decodificación), lo que permite conversaciones con historial sin degradación severa.
- Prototipado de pipelines image-text-to-text con mlx-vlm: la API de carga y generación documentada permite integrar el modelo en scripts de Python para experimentación rápida en macOS.
- Inferencia en entornos con memoria unificada limitada: el diseño con PLE externo en mmap evita consumir memoria de GPU cableada, útil para equipos de 24 GiB donde otras variantes no caben.

## Benchmarks y rendimiento

Resultados medidos por el autor en un M4 Mac mini de 24 GiB con decodificación greedy:

| Metrica | Valor |
|---|---|
| Perplejidad held-out (seed 42) | 3,690 |
| QA de texto held-out | 9/10 (90,0%) |
| QA de visión held-out | 4/4 (100,0%) |
| Memoria MLX pico | 17,32 GiB |

Rendimiento por contexto (mediana, min-max):

| Contexto | Prompt tok/s | Decode tok/s | Tokens generados | Memoria pico | Errores |
|---|---|---|---|---|---|
| 128 | 269,1 (268,4-269,4) | 38,7 (38,7-38,8) | 64 | 15,95 GiB | 0 |
| 1024 | 344,0 (343,6-344,0) | 38,6 (38,6-38,6) | 64 | 16,69 GiB | 0 |
| 4096 | 336,9 (336,8-336,9) | 34,8 (34,7-34,8) | 64 | 17,32 GiB | 0 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: 17,32 GiB de pico MLX en contexto de 4096; 14,96 GiB de pesos residentes más el almacén PLE externo de 11,92 GiB en disco mapeado.
- Hardware de referencia: Apple M4 Mac mini con 24 GiB de memoria unificada, macOS 26.2, arm64.
- Cabe en GPU de consumo: sí, en Apple Silicon con al menos 24 GiB de memoria unificada; no está pensado para GPUs NVIDIA/AMD.
- El preflight rechaza variantes que superen el 85% de la RAM total (20,40 GiB de 24,00 GiB) y el límite de working set de Metal (18.186 MB / 17,76 GiB).
- Variantes no viables en 24 GiB: 4-bit sin podar (19,20 GiB residentes, OOM), 6-bit y 8-bit sin podar, REAP-192 6-bit/8-bit, REAP-128 8-bit.
- Variante descartada por calidad: 2-bit sin podar (cabe en 11,04 GiB y 43,14 tok/s, pero PPL 1312,34 y 0/10 en QA de texto).
- Despliegue: mlx-vlm (requiere main, probado en commit `f7fcdbe30c6258aee2c4cc0455f61ecfa0bd3c0d`), mlx 0.32.5, transformers 5.26.0, tiktoken, xgrammar y torchvision.
- Throughput: decodificación de 34,8-38,7 tok/s y prompt de 269-344 tok/s según contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-REAP192-4bit-MLX | 27,4B (checkpoint) | no disponible (evaluado a 4096) | PPL 3,690; 38,7 tok/s en M4 | apache-2.0 | Hugging Face (mlx) |
| Qwen/Qwen4-35B-A3B (base) | 35B nominales | no disponible | no disponible | apache-2.0 | Hugging Face |
| Variante 4-bit sin podar | no disponible | no disponible | no ejecutable en 24 GiB (OOM) | apache-2.0 | no publicada |
| Variante 2-bit sin podar | no disponible | no disponible | PPL 1312,34; 0/10 QA texto | apache-2.0 | no publicada |

No se dispone de datos de benchmarks comparables con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La poda REAP-192 elimina en torno al 25% de los expertos, lo que puede degradar capacidades respecto al modelo base sin podar; no se ofrecen métricas comparativas directas frente al original.
- La cuantización a 4 bits introduce pérdida de precisión; la perplejidad held-out de 3,690 debe interpretarse solo en el contexto de la suite del autor.
- El modelo requiere hardware Apple Silicon y la librería mlx-vlm en su rama main, con versiones muy concretas de dependencias; no es portable a otros stacks sin conversión.
- El almacén PLE externo depende de ficheros mmap (`ple-store.json`, `ple-q4.rows`) que deben estar presentes y accesibles; su gestión incorrecta puede romper la carga.
- La variante 2-bit fue descartada por calidad (PPL 1312,34, 0/10 en QA de texto), lo que evidencia sensibilidad a cuantizaciones agresivas.
- No hay información sobre sesgos, idiomas soportados ni riesgo de alucinación específico de esta conversión.
- El estado del commit de publicación figura como `pending` y el repositorio tiene 0 descargas y 0 likes, por lo que la validación por la comunidad es inexistente.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Qwen4-35B-A3B para uso comercial en producción.

## Enlaces

- Hugging Face: https://huggingface.co/mchen04/Qwen4-35B-A3B-REAP192-4bit-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Librería mlx-vlm: no disponible en la información proporcionada
- Paper o blog del método REAP: no disponible en la información proporcionada
- Repositorio de MLX: no disponible en la información proporcionada
