# Jundot/Qwen4-35B-A3B-oQ2.5h-ngram-mtp

## Resumen

Qwen4-35B-A3B-oQ2.5h-ngram-mtp es una cuantización mixta en formato oQh trellis de Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) con visión y lenguaje desarrollado por Alibaba Qwen con 35B parámetros totales y 3B activados por token. La versión que nos ocupa la publica el usuario Jundot y añade dos componentes propios del autor original: una tabla de embeddings n-grama de 20B parámetros y un módulo de predicción multi-token (MTP) de 2B parámetros, además del encoder de visión.

El modelo resuelve la inferencia de un modelo MoE de 35B con requisitos de memoria muy reducidos gracias a una cuantización mixta con códigos trellis (oQh) que asigna entre 2,5 y 8 bits por tensor, alcanzando un promedio efectivo de 3,320 bits/peso sin contar la tabla n-grama. Esto permite cargar el modelo en hardware de consumo: con SSD N-gram Offload activado, los pesos residentes ocupan 15,1 GB (14,0 GiB), mientras que la tabla n-grama de 41,0 GB permanece en SSD.

Es relevante ahora porque demuestra que es posible ejecutar localmente un modelo multimodal MoE de clase 35B en macOS con MLX y oMLX, con una calidad medida mediante KL divergence frente al modelo BF16 que supera a la cuantización oQe estándar (reducción del 60-64% en divergencia KL para el nivel oQ2.5).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida (Gated DeltaNet + Qwen Sparse Attention, Gated Residual streams) con encoder de visión y MTP |
| Parametros totales | 56,823B en total: 35,038B LM + 20,480B n-grama + 0,447B visión + 0,859B MTP head |
| Parametros activos | 3B activados por token (modelo base 35B/A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Trellis 2,5-bit, 3-bit y 6-bit; affine 4-bit (group 64), affine 8-bit (group 64 y 128); BF16; media efectiva 3,320 bits/peso (sin n-grama) y 7,890 bits/peso total |
| Idiomas soportados | no disponible (la evaluación Aya cubre 7 idiomas más código, sin detallar cuáles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato oQh trellis (v2), librería MLX |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es una arquitectura MoE con 35B parámetros totales y 3B activados por token, que combina bloques Gated DeltaNet con Qwen Sparse Attention (QSA) y flujos residuales con compuerta (Gated Residual streams). Incluye además un encoder de visión (0,447B parámetros) que le permite procesar image-text-to-text, un módulo de predicción multi-token (MTP head, 0,859B) para decodificación especulativa y una tabla n-grama de embedding de 20,480B parámetros.

La cuantización oQ mixed-precision aplica un planificador que elige los bits por tensor y, en formato oQh, codifica los pesos con códigos trellis en lugar de niveles equidistantes, lo que preserva más calidad por bit. La tabla n-grama se mantiene en BF16 original (no cuantizada a 4-bit affine), lo que aumenta el tamaño en disco pero permite residir en SSD con N-gram Offload sin consumir memoria residente. No hay datos sobre el proceso de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento, con soporte de modo thinking (las etiquetas think aparecen desactivadas en las evaluaciones de AVISO).
- Comprensión de imágenes y texto (pipeline image-text-to-text, con encoder de visión dedicado de 0,447B).
- Decodificación especulativa mediante el módulo MTP (multi-token prediction).
- Comprensión de código: evaluado con 64 documentos Python en la medición KL.
- Capacidad multilingüe: la evaluación Aya cubre 7 idiomas, aunque la model card no detalla cuáles.
- No se documenta soporte explícito de tool calling, function calling ni agentes multi-paso en la información disponible.

## Casos de uso

- Ejecución local en macOS con Apple Silicon: el modelo es compatible con MLX y oMLX, y con SSD N-gram Offload los pesos residentes son 15,1 GB, lo que permite correrlo en un Mac con 16 GB o más de memoria unificada.
- Inferencia multimodal en dispositivo: al incluir encoder de visión, se puede usar para describir imágenes, responder preguntas sobre capturas o documentos escaneados sin enviar datos a la nube.
- Prototipado de decodificación especulativa: el módulo MTP permite investigar y medir aceleraciones de generación en un MoE de 35B activando solo 3B parámetros por token.
- Evaluación de cuantización: al ser una cuantización mixta documentada con KL divergence frente a BF16, sirve como referencia para estudiar el impacto de trellis frente a affine en modelos MoE.
- Generación de código local: el modelo se evalúa en 64 documentos Python, lo que indica un uso esperado en asistencia de programación offline con licencia Apache 2.0.
- Aplicaciones multilingües (7 idiomas en la evaluación Aya): generación de texto y análisis de imágenes en esos idiomas, sin coste de API mientras el modelo quepa en memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos de calidad publicados son divergencias KL frente al modelo BF16 en oMLX (menor es mejor), con thinking desactivado:

| Nivel | Tamaño oQe / oQh | Aya KL oQe -> oQh | Code KL oQe -> oQh |
|---|---|---|---|
| oQ2 | 13,09 / 13,18 GB | 0,525 -> 0,206 (-61%) | 0,0455 -> 0,0205 (-55%) |
| oQ2.5 | 13,62 / 13,68 GB | 0,469 -> 0,186 (-60%) | 0,0438 -> 0,0159 (-64%) |
| oQ3 | 16,68 / 16,77 GB | 0,182 -> 0,106 (-42%) | 0,0179 -> 0,00912 (-49%) |
| oQ4 | 21,01 / 21,00 GB | 0,0869 -> 0,0672 (-23%) | 0,00963 -> 0,00673 (-30%) |
| oQ6 | 29,19 / 29,02 GB | 0,0448 -> 0,0435 (-3%) | 0,0049 -> 0,0044 (-10%) |

La evaluación Aya son 304 documentos en 7 idiomas y la de código 64 documentos Python. Este build con la tabla n-grama en BF16 obtiene Aya KL 0,184 y code KL 0,0164, frente a 0,186 y 0,0159 del build oQ2.5h-mtp con tabla n-grama en 4 bits.

## Requisitos de hardware

- Memoria residente: 15,1 GB (14,0 GiB) con SSD N-gram Offload activado, más KV cache y buffers de ejecución.
- Sin offload: la tabla n-grama suma 41,0 GB adicionales, inviables en memoria en la mayoría de equipos.
- Hardware esperado: Apple Silicon con MLX; no se documenta compatibilidad con CUDA.
- Cabe en Mac con memoria unificada de 16 GB o superior gracias al offload a SSD.
- Opciones de despliegue: oMLX 0.8.6rc2 o posterior (requerida por el formato oQh v2); no es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que es un checkpoint MLX específico de oMLX.
- Latencia y throughput: no disponibles; el decode es "unos pocos por ciento más lento" que oQe según el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Cuantización | Memoria residente | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ2.5h-ngram-mtp | 35B LM (3B activos) + 20B n-grama + 2B MTP | oQh trellis mixta, 2,5-bit media | 15,1 GB con SSD offload | Apache 2.0 | MLX / oMLX |
| Qwen/Qwen4-35B-A3B (base) | 35B (3B activos) | BF16 | no disponible | Apache 2.0 | HF, multimodal |
| Qwen4-35B-A3B oQ2.5h-mtp (mismo autor) | 35B LM + 2B MTP, n-grama 4-bit | oQh trellis | no disponible | Apache 2.0 | MLX / oMLX |
| Qwen4-35B-A3B oQ2.5e (MLX estándar) | 35B LM | oQe (MLX estándar) | no disponible | Apache 2.0 | cualquier motor MLX compatible |

## Limitaciones y advertencias

- Requiere oMLX 0.8.6rc2 o superior; versiones anteriores no pueden cargar el checkpoint.
- En oMLX 0.8.6rc2 hay que activar "Trust Remote Code" porque el tokenizer y el chat rendering ejecutan código Python incluido en el repositorio; se corrige en oMLX 0.8.6 y posteriores.
- La calidad en niveles bajos (oQ2, oQ2.5) muestra KL divergence de 0,186 y 0,0159 frente a BF16, lo que implica degradación medible respecto al modelo original.
- El formato oQh es específico de oMLX y no es portable a vLLM, llama.cpp ni otros motores.
- La tabla n-grama de 41,0 GB obliga a usar SSD Offload salvo que el equipo tenga memoria suficiente; sin offload el modelo completo consume más de 50 GB.
- Riesgo de alucinación y sesgos: no se documentan evaluaciones; el modelo base es el único indicador.
- Longitud de contexto no publicada, por lo que no se puede garantizar el uso en conversaciones de ventana larga.
- Idiomas exactos no documentados; la evaluación Aya cubre 7 idiomas sin especificar.
- Restricción de licencia: Apache 2.0, sin restricción de uso comercial, pero el modelo base y los códigos remotos pueden añadir condiciones no documentadas aquí.

## Enlaces

- Hugging Face: https://huggingface.co/Jundot/Qwen4-35B-A3B-oQ2.5h-ngram-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio oMLX: https://github.com/jundot/omlx
- Última release de oMLX: https://github.com/jundot/omlx/releases/latest
- Pull request oQh trellis: https://github.com/jundot/omlx/pull/6211
