# barozp/Qwen3.8-27B-Opus-Distill-v2-MLX-4bit

## Resumen

Qwen3.8-27B-Opus-Distill-v2-MLX-4bit es una conversión cuantizada a 4 bits en formato MLX del modelo barozp/Qwen3.8-27B-Opus-Distill-v2, un destilado de razonamiento y visión construido sobre Qwen/Qwen3.8-27B. La publica el usuario barozp (no es un lanzamiento oficial de Qwen) y está pensada para ejecutarse en Apple Silicon mediante la librería mlx-vlm, con la torre de visión incluida dentro de los pesos.

El modelo resuelve un problema muy concreto: permitir que un modelo denso de 27B con capacidades multimodales (image-text-to-text) y razonamiento destilado quepa en memoria unificada de equipos Mac, sin necesidad de un fichero proyector separado para las imágenes. La cuantización es afín de 4 bits con grupo de 64, lo que da 4,695 bits por peso y un total de 16,05 GB en tres shards safetensors.

Es relevante ahora porque el ecosistema MLX carece de conversiones ligeras bien documentadas de modelos de visión-lenguaje de este tamaño, y porque el autor publica en paralelo variantes GGUF, FP8, MLX 8-bit y MTPLX con cabeza MTP para decodificación especulativa. No incluye cabeza MTP, por lo que no hay decodificación especulativa en esta variante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso vision-lenguaje (familia Qwen3.8; etiqueta qwen3_5 en mlx-vlm) |
| Parametros totales | 27B (según el nombre del modelo base; recuento no verificado) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit afín, grupo 64 (4,695 bits por peso); existen variantes GGUF (BF16 a IQ1_M), FP8 block-wise, MLX 8-bit y MTPLX 3/4-bit |
| Idiomas soportados | no disponibles (solo se han probado textos en inglés según el autor) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors MLX (3 shards, 2.180 tensores) |
| Tamano del repo | 16,1 GB (pesos: 16,05 GB) |
| Torre de vision | Incluida (333 tensores), sin fichero mmproj separado |
| Cabeza MTP | No incluida (mlx-vlm descarta los pesos mtp.*) |
| Herramientas de conversion | mlx 0.32.1, mlx-vlm 0.6.8, huggingface_hub 1.27.0 |
| Fecha de creacion | 22 de agosto de 2026 |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3.8-27B es un transformer denso de 27B parámetros con capacidad de visión (pipeline image-text-to-text), y la variante Opus-Distill-v2 es un destilado del mismo autor orientado a razonamiento. La model card no detalla la composición del dataset de destilación, el número de tokens de entrenamiento ni si se aplicaron RLHF o DPO; esos datos no están disponibles. La etiqueta qwen3_5 en los tags sugiere que mlx-vlm mapea la arquitectura a su implementación de la familia Qwen 3.5.

La innovación técnica de este repositorio es la cadena de conversión: se parte directamente de los safetensors BF16, no de un GGUF, por lo que se evita el ciclo de desquantización y requantización. La cuantización se aplica solo a las capas lineales del modelo de lenguaje (4 bits afín, grupo 64, valores por defecto de mlx-vlm para el resto), mientras que la torre de visión se conserva íntegra dentro de los pesos. La conversión se ejecutó en Google Colab G4 con una RTX PRO 6000 Blackwell de 96 GB usando el backend CUDA de MLX. No se incluye cabeza MTP, de modo que esta variante no soporta decodificación especulativa; para ello el autor remite a los repos MTPLX.

## Capacidades

- Generación de texto conversacional multi-turno (pipeline conversational).
- Razonamiento con modo de pensamiento (thinking), heredado del destilado Opus-Distill-v2; el autor advierte que la calidad con thinking activado no se ha medido en esta conversión.
- Comprensión de imágenes y respuesta image-text-to-text: la torre de visión va incluida y se invoca con `--image` en mlx-vlm.
- Capacidades de código y matemáticas: no documentadas explícitamente en la información disponible.
- Tool calling / function calling: no medido según el autor.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no disponibles; solo se ha probado en inglés.
- Servidor local compatible con la API de OpenAI mediante `python -m mlx_vlm.server`.

## Casos de uso

- Asistente local de visión en Mac: describir o analizar fotografías y capturas con `mlx_vlm.generate --image`, sin fichero proyector adicional, aprovechando los 16 GB de pesos en memoria unificada.
- Chat conversacional privado en Apple Silicon: desplegar el servidor compatible con OpenAI de mlx-vlm y conectar clientes existentes sin enviar datos a la nube.
- Análisis de documentos con imágenes: extracción de información de capturas, diagramas o interfaces, con la cautela de limitar la resolución para no disparar la memoria (ver sección de hardware).
- Prototipado de razonamiento destilado: evaluar el efecto del destilado Opus-Distill-v2 en tareas de lógica y ciencia (el salto medido en GPQA-Diamond del modelo base es de +0,237), aunque la calidad tras cuantizar no está medida.
- Investigación en cuantización MLX: servir como referencia reproducible de una conversión 4-bit afín grupo 64 desde BF16, con comando y versiones documentados.
- Evaluación comparativa de formatos: contrastar esta variante con las versiones GGUF, FP8, MLX 8-bit y MTPLX del mismo modelo para decidir el equilibrio entre memoria, velocidad y fidelidad.
- Desarrollo de aplicaciones de imagen a texto en local: integrar el modelo en scripts Python mediante mlx-vlm para clasificación o descripción de imágenes por lotes.

## Benchmarks y rendimiento

Los datos publicados corresponden al modelo fuente en BF16, no a esta conversión 4-bit. Se obtuvieron con lm-evaluation-harness, 0-shot, loglikelihood, plantilla de chat desactivada y límite de 500 muestras por tarea. El autor advierte que los valores absolutos no son comparables con otros harnesses y que la columna relevante es el delta frente a la base.

| Tarea | Metrica | Base | v2 | Delta | Delta v1 |
|---|---|---:|---:|---:|---:|
| wikitext | perplejidad de palabra (menor es mejor) | 8,4335 | 8,3788 | −0,055 | −0,09 |
| mmlu | acc | 0,8494 | 0,8476 | −0,002 | −0,001 |
| hellaswag | acc_norm | 0,7420 | 0,7500 | +0,008 | −0,002 |
| arc_challenge | acc_norm | 0,5880 | 0,6220 | +0,034 | +0,042 |
| gpqa_diamond | acc_norm | 0,2323 | 0,4697 | +0,237 | +0,263 |

GPQA-Diamond se midió por loglikelihood con thinking desactivado, por lo que la base puntúa cerca del azar (25%) y no debe compararse con la cifra publicada por Qwen, medida con thinking activado y otro harness. ARC-Challenge está cerca de saturación y, con 500 muestras, los deltas de ±0,01 en HellaSwag y ARC están dentro del ruido. No hay mediciones de velocidad, memoria en Mac ni calidad tras la cuantización.

## Requisitos de hardware

- VRAM/memoria: los pesos ocupan 16,05 GB; en el test CUDA una foto de alta resolución se expandió a unos 11,9k tokens visuales y la memoria pico alcanzó unos 32 GB. El uso en modo solo texto y el comportamiento en contexto largo no se midieron.
- GPU recomendadas: RTX PRO 6000 Blackwell (96 GB) fue el entorno de conversión y prueba; cualquier GPU con backend MLX CUDA y al menos 32 GB para imágenes de alta resolución.
- Apple Silicon: cargado y ejecutado por el autor en un Mac, sin registrar versión, memoria ni velocidad. Para limitar el consumo con imágenes se sugiere `--max-pixels 1003520` (no medido en Mac).
- GPU de consumo: no hay datos que confirmen que quepa en una RTX 4090 (24 GB), especialmente con entrada de imagen; en memoria unificada de Mac conviene disponer de 32 GB o más.
- Despliegue: mlx-vlm 0.6.8 (CLI `mlx_vlm.generate` y servidor `mlx_vlm.server` compatible con OpenAI). mlx-lm, LM Studio y oMLX no se han probado. MTPLX no es compatible por la ausencia de cabeza MTP.
- Latencia y throughput: no disponibles (no medidos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| barozp/Qwen3.8-27B-Opus-Distill-v2-MLX-4bit (este) | 27B | no disponible | MLX safetensors 4-bit, 16,05 GB | Apache 2.0 | Vision incluida, sin MTP |
| caslca/Qwen3.8-27B-Opus-Distill-v2-mlx-uniform-4bit | 27B | no disponible | MLX 4-bit uniforme | Apache 2.0 | Build de terceros del mismo modelo; no comparado con este repo |
| barozp/Qwen3.8-27B-Opus-Distill-v2-MLX-8bit | 27B | no disponible | MLX 8-bit | Apache 2.0 | Mayor fidelidad, mayor uso de memoria |
| barozp/Qwen3.8-27B-Opus-Distill-v2-MTPLX-4bit | 27B | no disponible | MTPLX 4-bit con cabeza MTP | Apache 2.0 | Decodificación especulativa en Apple Silicon |
| barozp/Qwen3.8-27B-Opus-Distill-v2-GGUF | 27B | no disponible | GGUF de BF16 a IQ1_M con mmproj | Apache 2.0 | Para llama.cpp, mayor rango de cuantizaciones |

No se dispone de comparaciones de rendimiento entre estas variantes ni con modelos de otras familias del mismo tamaño.

## Limitaciones y advertencias

- La calidad de esta conversión frente al fuente BF16 no se ha medido: no hay divergencia KL ni perplejidad comparada.
- No se han medido velocidad, memoria en Mac, calidad de imagen tras cuantizar, calidad con thinking activado en benchmarks generativos, contexto largo ni tool calling.
- Solo se ha probado en inglés; el comportamiento en castellano u otros idiomas no está documentado.
- El recuento de parámetros (27B) procede del nombre del modelo base y no está verificado; no debe inferirse el tamaño en VRAM a partir de él, sino de los 16,05 GB de pesos.
- Sin cabeza MTP no hay decodificación especulativa; para eso hay que usar los repos MTPLX.
- GPQA-Diamond en la tabla se midió sin thinking y por loglikelihood, lo que infravalora la base y no es comparable con cifras publicadas por Qwen.
- Riesgo de alucinación y sesgos: no documentados por el autor; son heredados del modelo base y del proceso de destilación, sin evaluación específica.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni evaluación de producción; conviene validar en el dominio propio antes de desplegar.
- La conversión se hizo en un entorno CUDA con backend MLX, no en Apple Silicon nativo; el soporte en Mac está confirmado solo por una prueba del propietario sin métricas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/barozp/Qwen3.8-27B-Opus-Distill-v2-MLX-4bit
- Modelo fuente BF16: https://huggingface.co/barozp/Qwen3.8-27B-Opus-Distill-v2
- Modelo base original: https://huggingface.co/Qwen/Qwen3.8-27B
- Variante GGUF: https://huggingface.co/barozp/Qwen3.8-27B-Opus-Distill-v2-GGUF
- Variante FP8: https://huggingface.co/barozp/Qwen3.8-27B-Opus-Distill-v2-FP8
- Variante MLX 8-bit: https://huggingface.co/barozp/Qwen3.8-27B-Opus-Distill-v2-MLX-8bit
- Variante MTPLX 3-bit: https://huggingface.co/barozp/Qwen3.8-27B-Opus-Distill-v2-MTPLX-3bit
- Variante MTPLX 4-bit: https://huggingface.co/barozp/Qwen3.8-27B-Opus-Distill-v2-MTPLX-4bit
- Build MLX 4-bit de terceros: https://huggingface.co/caslca/Qwen3.8-27B-Opus-Distill-v2-mlx-uniform-4bit
