# mutuol/Qwen4-35B-A3B-EXL3

## Resumen

Qwen4-35B-A3B-EXL3 es una compilación cuantizada en formato EXL3 del modelo Qwen4-35B-A3B, desarrollado originalmente por el equipo Qwen (Alibaba). La cuantización la firma el usuario mutuol y está pensada para su uso con ExLlamaV3, el motor de inferencia de alto rendimiento para GPUs. El modelo base es un transformer de tipo mixture-of-experts (MoE) con capacidades multimodales (texto, visión y predicción multi-token, MTP), orientado a tareas conversacionales y de razonamiento.

El interés de esta ficha radica en que ofrece una vía práctica para ejecutar un modelo MoE de gran tamaño en GPUs de consumo. Según la model card, la revisión `main` (expertos enrutados a 5 bits) tiene un pico de VRAM de 23,4 GiB con contexto de 16k, lo que la hace apta para tarjetas de 24 GB, mientras que la revisión `6bit` sube a 27,1 GiB. La descarga de la revisión principal es de 61,5 GiB, con un fichero de embeddings n-gram de 38,1 GiB que conviene mantener en SSD o cargar en RAM.

La licencia es Apache 2.0, lo que facilita su uso comercial. El repositorio tiene 0 descargas y 0 likes en el momento de redactar esta ficha, y fue creado el 9 de diciembre de 2026. Los parámetros totales declarados en los safetensors son 12.543.334.656, un dato que conviene contrastar con el nombre del modelo (35B-A3B) y que se comenta en la sección de limitaciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE), multimodal (texto + visión), con MTP |
| Parámetros totales | 12.543.334.656 (según safetensors); el nombre del modelo indica 35B-A3B |
| Parámetros activos | no disponible (el sufijo A3B sugiere ~3B activos, sin confirmación en la información) |
| Longitud de contexto | 16k y 32k documentados en la model card (configurable vía `-cs`) |
| Tipos de cuantización | EXL3 de precisión mixta: expertos enrutados a 5 bits (`main`) y a 6 bits (`6bit`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3), librería exllamav3 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo mixture-of-experts con capacidades multimodales. La model card de esta cuantización menciona explícitamente texto, visión y MTP (predicción multi-token), y el pipeline declarado es `image-text-to-text`. La cuantización EXL3 aplica precisión mixta: los expertos enrutados se almacenan a 5 bits en la revisión `main` y a 6 bits en la revisión `6bit`, mientras que otras componentes (atención, embeddings, etc.) mantienen mayor precisión. El repositorio incluye un fichero `ngram_embedding.safetensors` de 38,1 GiB, lo que sugiere el uso de una tabla de embeddings n-gram para decodificación especulativa o MTP.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. La model card de esta cuantización no detalla esos aspectos y se limita a describir el proceso de cuantización y el uso con ExLlamaV3. La innovación técnica destacable es la propia cuantización EXL3 de precisión mixta, que permite reducir el peso del modelo a 61,5 GiB (revisión `main`) manteniendo una pérdida de solo -1,0 pp en evaluación de texto frente al modelo sin cuantizar, según los datos del autor.

## Capacidades

- Generación de texto conversacional multi-turno, con formato de prompt `qwen4` (etiquetas `im_start`/`im_end`).
- Razonamiento con modo thinking activable mediante el flag `-think` y etiquetas think.
- Comprensión de imágenes: el pipeline es `image-text-to-text` y la API de Python incluye carga del componente `vision` y obtención de embeddings de imagen.
- Predicción multi-token (MTP) con drafting activable mediante `-mtp`, que puede alterar las salidas.
- Decodificación especulativa basada en tabla de embeddings n-gram (fichero `ngram_embedding.safetensors`), con opción `-ngr` para cargarla en RAM.
- Soporte de tool calling / function calling: no disponible en la información.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información.
- Capacidades multilingües: no disponible en la información.

## Casos de uso

- Asistente conversacional local en GPU de 24 GB: la revisión `main` ocupa 23,4 GiB de pico con 16k de contexto, por lo que puede ejecutarse en una RTX 4090 o similar con ExLlamaV3 y el formato de prompt `qwen4`, ofreciendo conversaciones multi-turno con contexto amplio.
- Análisis de documentos con imágenes: al ser un modelo `image-text-to-text`, puede procesar capturas, diagramas o fotografías junto a texto, usando el componente `vision` para extraer embeddings y responder preguntas sobre el contenido visual.
- Razonamiento con modo thinking en tareas de análisis: activando `-think`, el modelo genera cadenas de razonamiento internas antes de la respuesta, útil para depuración de lógica, explicación de decisiones o resolución de problemas paso a paso.
- Generación asistida por decodificación especulativa: el uso de MTP (`-mtp`) o de la tabla n-gram permite acelerar la generación en producción, a costa de posibles diferencias en la salida, adecuado para entornos donde prima el throughput.
- Despliegue en estaciones de trabajo con 32k de contexto: la revisión `main` sube a 23,8 GiB de pico con 32k, lo que permite resumir documentos largos o mantener conversaciones extensas sin salir de una GPU de 24 GB.
- Prototipado e investigación en cuantización: al ser una build EXL3 de precisión mixta con métricas de degradación publicadas (-1,0 pp en `main`, +0,2 pp en `6bit`), sirve para estudiar el impacto de la cuantización en modelos MoE multimodales.
- Evaluación comparativa de motores de inferencia: al estar atado a ExLlamaV3, permite medir latencia y uso de VRAM frente a otras alternativas de despliegue en el mismo hardware.

## Benchmarks y rendimiento

La model card solo publica la degradación en evaluación de texto frente al modelo sin cuantizar:

| Revisión | Precisión expertos | VRAM pico 16k | VRAM pico 32k | Descarga | Eval texto vs. sin cuantizar |
|---|---|---|---|---|---|
| `main` | 5 bits | 23,4 GiB | 23,8 GiB | 61,5 GiB | -1,0 pp |
| `6bit` | 6 bits | 27,1 GiB | 27,5 GiB | 65,3 GiB | +0,2 pp |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 23,4 GiB (16k) y 23,8 GiB (32k) para `main`; 27,1 GiB (16k) y 27,5 GiB (32k) para `6bit`.
- GPU recomendadas: `main` encaja en tarjetas de 24 GB (RTX 4090, RTX 3090, A10G, L4 de 24 GB); `6bit` requiere 28 GB o más (A100 40 GB, H100, L40S).
- Cabe en GPU de consumo: sí, la revisión `main` en RTX 4090/3090 de 24 GB; la `6bit` no cabe en 24 GB.
- Almacenamiento: descarga de 61,5 GiB (`main`) o 65,3 GiB (`6bit`); el fichero `ngram_embedding.safetensors` de 38,1 GiB debe residir en SSD o cargarse en RAM con `-ngr`.
- Opciones de despliegue: ExLlamaV3 (librería nativa del formato), con ejemplo `examples/chat.py` y API de Python (`Config`, `Model`, `Cache`, `Generator`, `Tokenizer`). Otros motores como vLLM, llama.cpp, Ollama o TGI no están soportados por el formato EXL3 según la información disponible.
- Latencia y throughput: no disponibles en la información.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3 (`main`) | 12,5B según safetensors | 16k / 32k | EXL3 5 bits | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen4-35B-A3B (base) | 35B-A3B según nombre | no disponible | sin cuantizar | Apache 2.0 | Hugging Face (repo oficial Qwen) |
| Qwen4-35B-A3B-EXL3 (`6bit`) | 12,5B según safetensors | 16k / 32k | EXL3 6 bits | Apache 2.0 | Hugging Face, 0 descargas |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada para establecer una comparativa de rendimiento.

## Limitaciones y advertencias

- Discrepancia en el número de parámetros: los safetensors declaran 12.543.334.656 parámetros, mientras que el nombre del modelo indica 35B-A3B; conviene verificar la cifra real antes de dimensionar hardware.
- La cuantización introduce degradación: -1,0 pp en evaluación de texto para `main`; la revisión `6bit` reporta +0,2 pp, un valor que puede deberse a ruido de evaluación y no a una mejora real.
- El uso de MTP (`-mtp`) puede producir salidas distintas a las de la generación estándar.
- Dependencia exclusiva de ExLlamaV3: no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI, lo que limita las opciones de despliegue.
- El fichero de embeddings n-gram (38,1 GiB) exige SSD o RAM adicional; sin él, algunas funciones de decodificación especulativa pueden no estar disponibles.
- Sin datos publicados sobre sesgos, riesgo de alucinación, rendimiento multilingüe ni comportamiento en producción.
- Repositorio sin descargas ni likes: no hay evidencia de validación por parte de la comunidad.
- Licencia Apache 2.0 permite uso comercial, pero debe respetarse la atribución y las condiciones del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mutuol/Qwen4-35B-A3B-EXL3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- ExLlamaV3 (librería de inferencia): no disponible en la información proporcionada
- Paper, blog o demo: no disponible en la información proporcionada
