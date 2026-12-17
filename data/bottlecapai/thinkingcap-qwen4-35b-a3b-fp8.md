# bottlecapai/ThinkingCap-Qwen4-35B-A3B-FP8

## Resumen

ThinkingCap-Qwen4-35B-A3B-FP8 es la versión cuantizada en FP8 del modelo ThinkingCap-Qwen4-35B-A3B de BottleCap AI, un ajuste fino del modelo Qwen4-35B-A3B del equipo Qwen (2026). El objetivo declarado del ajuste es reducir los tokens de salida en un 29% de media respecto al modelo base manteniendo una precisión media de 76,7% frente al 77,9% del base (ambas medidas sobre el modelo en bf16). Es, por tanto, un modelo orientado a la eficiencia en el razonamiento: menos tokens generados con una pérdida de calidad acotada.

La arquitectura es de tipo Qwen4 MoE con atención lineal y atención clásica combinadas, torre de visión (pipeline image-text-to-text) y una tabla de embeddings N-gram de gran tamaño. Los expertos enrutados y la tabla N-gram se cuantizan a FP8 (E4M3) con escalas de bloque de 128×128; el resto de componentes (atención, expertos compartidos, router, torre de visión, embeddings y `lm_head`) permanecen en bf16.

Es relevante porque permite desplegar un modelo multimodal de gran tamaño en hardware con menos VRAM: el repositorio pasa de 113,7 GB en bf16 a 60,2 GB en FP8, y el modelo de lenguaje solo (sin tabla N-gram, torre de visión ni cabeza MTP) ocupa 37,9 GB. La licencia Apache 2.0 facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (mezcla de expertos) con atención lineal y atención clásica, torre de visión y cabeza MTP |
| Parametros totales | 56.823.261.843 (metadatos del Hub) |
| Parametros activos | 3B (según el nombre del modelo: 35B-A3B); no se detalla en la información disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (E4M3) con escalas de bloque 128×128 en expertos enrutados y tabla N-gram; bf16 en el resto. Existen builds bf16, NVFP4, GGUF y Basalt |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 70,4 GB) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) con 35B parámetros totales y 3B activos, que combina capas de atención clásica con capas de atención lineal. Incluye además una torre de visión (0,9 GB en bf16 y en FP8), una tabla de embeddings N-gram de 41,0 GB en bf16 (20,5 GB en FP8) y una cabeza MTP (multi-token prediction). Sobre este base, BottleCap AI aplica un ajuste fino orientado a la eficiencia de tokens ("token-efficient", "efficient-thinking"), que según la model card reduce la salida en un 29% de media con una precisión media de 76,7% frente al 77,9% del base.

La cuantización FP8 sigue el diseño del build oficial Qwen/Qwen4-35B-A3B-FP8: los expertos enrutados de todas las capas y de la cabeza MTP usan FP8 E4M3 con escalas de bloque 128×128 (`weight_scale_inv`, `weight_block_size: [128, 128]`) y escalado dinámico de activaciones; la tabla N-gram también se cuantiza a FP8. Los 1.256 tensores no cuantizados son idénticos al checkpoint bf16. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento eficiente en tokens (etiquetas think), orientado a reducir la longitud de la cadena de razonamiento.
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text) mediante la torre de visión.
- Generación de código y matemáticas (capacidad heredada del modelo base Qwen4; sin datos específicos de benchmarks en la información disponible).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque el modo de pensamiento eficiente está orientado a este tipo de cargas.
- Decodificación con cabeza MTP (multi-token prediction), que puede aprovecharse para decodificación especulativa.
- Compatible con endpoints y con vLLM (etiquetas `vllm` y `endpoints_compatible`).

## Casos de uso

- Razonamiento en producción con coste de tokens reducido: el ajuste recorta la salida un 29% de media, lo que abarata tareas de razonamiento de varios pasos en las que el coste por token de salida domina la factura.
- Asistentes multimodales: el pipeline image-text-to-text permite responder preguntas sobre imágenes, extraer información de capturas o documentos escaneados y describir contenido visual.
- Atención al cliente automatizada: conversaciones multi-turno con entrada de imagen (capturas de error, facturas) usando el modo de pensamiento eficiente para respuestas más cortas y baratas.
- Generación de código asistida: el modelo base Qwen4 es fuerte en código; la versión FP8 permite servir el modelo en menos GPU manteniendo la precisión del base.
- Agentes con tool calling: si se confirma el soporte de herramientas del base, el modelo puede integrarse en bucles de agente donde la reducción de tokens de pensamiento acelera cada iteración.
- Despliegue en hardware limitado: el modelo de lenguaje solo ocupa 37,9 GB en FP8, lo que permite servirlo en una sola GPU de 48 GB o en dos de 24 GB, algo inviable en bf16 (70,1 GB).
- Evaluación comparativa de eficiencia: útil como referencia para medir el impacto de la cuantización FP8 frente al bf16 en tareas de razonamiento y visión.

## Benchmarks y rendimiento

La model card incluye una tabla de precisión por benchmark, pero el contenido citado está truncado y no se han podido extraer los valores concretos. Los únicos datos disponibles son los agregados mencionados en el texto:

| Metrica | ThinkingCap (bf16) | Qwen4-35B-A3B base |
|---|---|---|
| Precisión media | 76,7% | 77,9% |
| Tokens de salida | -29% de media | referencia |

No se han publicado en la información disponible resultados desglosados por benchmark (MMLU, HumanEval, GSM8K, etc.) ni mediciones de la versión FP8 frente a la bf16.

## Requisitos de hardware

- VRAM estimada para inferencia: 60,2 GB de pesos en FP8 (todo el modelo, incluida tabla N-gram y torre de visión); 37,9 GB si se sirve solo el modelo de lenguaje sin tabla N-gram, torre de visión ni cabeza MTP. Hay que sumar el espacio de caché KV, no cuantificado en la información disponible.
- GPU recomendadas: H100 (80 GB) o A100 (80 GB) para el modelo completo; una GPU de 48 GB (L40S, A6000 Ada) o dos de 24 GB para el modelo de lenguaje solo.
- GPU de consumo: no cabe en una RTX 4090 (24 GB) en FP8 completo; para consumer sería necesario usar el build GGUF con cuantización adicional.
- Opciones de despliegue: vLLM (soportado explícitamente por las etiquetas), transformers; el build GGUF del mismo autor permite llama.cpp y Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B-FP8 | 56,8B totales (3B activos) | no disponible | 76,7% precisión media (bf16), -29% tokens | Apache 2.0 | Hugging Face |
| ThinkingCap-Qwen4-35B-A3B (bf16) | 56,8B totales (3B activos) | no disponible | 76,7% precisión media | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B (base) | 35B totales (3B activos) | no disponible | 77,9% precisión media | no disponible | Hugging Face |
| Qwen4-35B-A3B-FP8 (oficial) | 35B totales (3B activos) | no disponible | no disponible | no disponible | Hugging Face |

El diferencial de ThinkingCap frente al base es la reducción de tokens de salida a cambio de 1,2 puntos de precisión media. Frente al build FP8 oficial de Qwen, este repositorio añade el ajuste fino de eficiencia de tokens y mantiene el mismo esquema de cuantización.

## Limitaciones y advertencias

- Pérdida de precisión de 1,2 puntos respecto al base (76,7% frente a 77,9%), medida en bf16; el impacto de la cuantización FP8 sobre esa cifra no se detalla.
- La cuantización FP8 solo cubre expertos enrutados y tabla N-gram; el resto en bf16 implica que el ahorro de VRAM es parcial (60,2 GB frente a 113,7 GB).
- La tabla N-gram de 20,5 GB en FP8 es un componente poco habitual que puede complicar el soporte en frameworks distintos de vLLM.
- Riesgo de alucinación y sesgos: no hay información específica en la model card; aplican los riesgos habituales de los modelos de lenguaje de gran tamaño.
- Idiomas soportados no documentados, lo que impide garantizar calidad multilingüe.
- Longitud de contexto no documentada; no se puede planificar el uso en conversaciones largas sin verificarla.
- Aunque la licencia es Apache 2.0, el modelo base Qwen4 y sus condiciones deben verificarse por separado antes de uso comercial.
- El modo de pensamiento eficiente puede degradar tareas que requieran cadenas de razonamiento muy largas; conviene validar en el dominio concreto.
- Fecha de creación en el Hub (2026-12-09) y número reducido de descargas (374) y likes (3): ecosistema y validación comunitaria todavía limitados.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B-FP8
- Modelo base ThinkingCap (bf16): https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Build NVFP4: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B-NVFP4
- Build GGUF: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B-GGUF
- Build Basalt: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B-Basalt
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build FP8 oficial de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Web del autor: https://www.bottlecapai.com/
