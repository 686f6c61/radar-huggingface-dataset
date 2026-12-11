# donedynamics/Qwen4-35B-A3B-Uncensored-MLX-4bit

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-4bit es una conversión cuantizada a 4 bits en formato MLX del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, que a su vez es una edición "abliterated" (con el mecanismo de rechazo eliminado) del Qwen/Qwen4-35B-A3B original de Alibaba. Está publicada por el usuario donedynamics y orientada específicamente a Apple Silicon, lo que la convierte en una de las pocas opciones de un MoE de gran tamaño lista para ejecutarse de forma nativa en hardware de Apple mediante la librería MLX.

El modelo emplea una arquitectura MoE (mixture of experts) con 35B parámetros totales y 3B activos por token, lo que permite un rendimiento de decodificación notablemente alto para su tamaño. Dispone de una ventana de contexto de 1.048.576 tokens y es exclusivamente de texto. El repositorio incluye además la cabeza de multi-token prediction (MTP) de Qwen, que habilita decodificación especulativa y eleva el throughput hasta 205,7 tok/s en un M3 Ultra.

Su relevancia actual radica en dos factores: por un lado, ofrece una receta de cuantización medida y documentada que preserva la calidad (perplejidad 9,098 frente a 9,035 del bf16) manteniendo los mixers de hiperconexión en bf16; por otro, cuantifica explícitamente la tasa de rechazo retenida tras la cuantización, un dato que la edición original no había medido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con multi-token prediction (MTP) |
| Parametros totales | 57.393.809.315 (según safetensors); 35B nominales, 3B activos por token |
| Parametros activos | 3B por token |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | 4-bit mixta (4,5 bits por peso); existen builds 6-bit, 8-bit y bf16 del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 4-bit mixto con group size 32 |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mixture of experts con cuatro flujos residuales combinados mediante mixers de hiperconexión. La conversión a 4 bits aplica una receta no uniforme: los mixers de hiperconexión se mantienen en bf16 (son módulos pequeños cuyo coste de cuantización es alto en perplejidad), los embeddings y el `lm_head` se sitúan en 8 bits, y el resto de módulos usa group size 32. Con esta receta la perplejidad pasa de 11,945 (4-bit uniforme con group 64) a 8,926, prácticamente idéntica al bf16 de referencia (8,913 en la muestra de calibración).

El checkpoint incorpora la cabeza de multi-token prediction de Qwen4-35B-A3B (una capa MoE, 31 tensores, subida por Qwen el 2026-12-07). Esta cabeza genera borradores de tokens que el modelo completo verifica en una sola pasada, de modo que los borradores aceptados cuestan un paso en lugar de varios. La cabeza se conserva tal como se publicó y fue entrenada sobre el modelo original, no sobre la edición abliterated. No se dispone de información sobre el volumen de tokens de entrenamiento ni sobre la composición del dataset del modelo base.

## Capacidades

- Generación de texto y conversación multi-turno con contexto de hasta 1.048.576 tokens.
- Razonamiento con modo thinking activable mediante la plantilla de chat (etiquetas think); se puede desactivar con `enable_thinking=False`.
- Generación de código, JSON estructurado e instrucciones complejas (verificado en las pruebas de sanidad del autor: aritmética, turco, ruso, código, JSON e instrucciones).
- Capacidades multilingües parciales (turco y ruso verificados en las pruebas de sanidad; el resto no está documentado).
- Soporte de decodificación especulativa mediante la cabeza MTP, con aceleración de hasta 205,7 tok/s en M3 Ultra.
- Sin capacidades de visión: es un modelo exclusivamente de texto; el autor remite a un hermano VL para imágenes.
- Comportamiento sin rechazo (abliterated): el modelo no aplica negativas de seguridad del modelo original.

## Casos de uso

- Asistente conversacional local en Mac: con 38,3 GB de memoria pico a 16K de contexto, cabe en un Mac Studio o MacBook Pro de gama alta y permite conversaciones largas sin conexión.
- Procesamiento de documentos extensos: la ventana de 1M tokens permite analizar contratos, informes o bases de código completas en una sola pasada.
- Generación de código en flujos de desarrollo sobre Apple Silicon: el modelo produce código y JSON estructurado, y su velocidad de decodificación (61,6 tok/s en 4-bit) lo hace usable en asistentes de edición interactivos.
- Investigación sobre alineación y seguridad: al ser una edición abliterated con tasa de rechazo medida, sirve para estudiar cómo la cuantización afecta a las ediciones de comportamiento.
- Prototipado de agentes y razonamiento multi-paso: el modo thinking y el contexto largo permiten cadenas de razonamiento extensas con verificación de borradores MTP.
- Despliegue en entornos con restricciones de privacidad: al ejecutarse localmente en MLX, los datos no salen del dispositivo, adecuado para datos sensibles.
- Evaluación comparativa de cuantizaciones: el repositorio publica builds 4/6/8-bit y bf16 con métricas de perplejidad, velocidad y memoria, útil para decidir el equilibrio calidad/recursos.

## Benchmarks y rendimiento

Datos medidos por el autor en Mac Studio con Apple M3 Ultra, 512 GB, macOS 26.5.2 y mlx 0.32.5. Decodificación greedy de 128 tokens; perplejidad sobre 64 muestras fijas de 512 tokens.

| Build | Tamano | Decode | Decode @16K | Prefill @16K | Memoria pico | Perplejidad | Sanity |
|---|---|---|---|---|---|---|---|
| 4bit (este) | 35,7 GB | 61,6 tok/s | 55,4 tok/s | 2606,6 tok/s | 38,3 GB | 9,098 (+0,063) | 6/6 |
| 6bit | 45,2 GB | 53,6 tok/s | 48,5 tok/s | 2538,2 tok/s | 47,8 GB | 9,033 (-0,002) | 6/6 |
| 8bit | 59,0 GB | 52,1 tok/s | 47,1 tok/s | 2595,7 tok/s | 61,6 GB | 8,993 (-0,042) | 6/6 |
| bf16 | 111,1 GB | 47,0 tok/s | 43,0 tok/s | 2549,6 tok/s | 113,6 GB | 9,035 (+0,000) | 6/6 |

Con MTP activado la decodificación alcanza 119,2 tok/s (205,7 tok/s con MTP según la model card) en M3 Ultra con prompt de 4K y thinking desactivado. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 38,3 GB de pico a 16K de contexto para el build 4-bit; 47,8 GB para 6-bit; 61,6 GB para 8-bit; 113,6 GB para bf16.
- Hardware objetivo: Apple Silicon. Las mediciones se hicieron en un M3 Ultra con 512 GB; encaja en configuraciones de 64 GB o más para el build 4-bit.
- GPU CUDA: no aplica directamente; este build es MLX y no está pensado para A100, H100 ni RTX 4090.
- Despliegue: `mlx-lm` (requiere la rama `qwen4-moe` del PR ml-explore/mlx-lm#2140, aún sin fusionar en la versión publicada 0.32.2) y oMLX para aprovechar MTP.
- Dependencias: `pip install "git+https://github.com/jundot/mlx-lm@7b35ab57159442082a64f0a8282ea61b4940cd17" tiktoken xgrammar` y `trust_remote_code` para el tokenizador.
- Throughput: 61,6 tok/s de decodificación y 2606,6 tok/s de prefill a 16K en M3 Ultra; con MTP, hasta 205,7 tok/s de decodificación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-MLX-4bit | 35B (3B activos) | 1M | Apache 2.0 | MLX, Apple Silicon | 4-bit mixto, MTP, sin rechazo |
| Qwen4-35B-A3B-Uncensored-MLX-6bit | 35B (3B activos) | 1M | Apache 2.0 | MLX, Apple Silicon | Mayor fidelidad (perplejidad 9,033), 45,2 GB |
| Qwen4-35B-A3B-Uncensored-MLX-8bit | 35B (3B activos) | 1M | Apache 2.0 | MLX, Apple Silicon | Prácticamente bf16 (8,993), 59 GB |
| Qwen4-35B-A3B-Uncensored-MLX-bf16 | 35B (3B activos) | 1M | Apache 2.0 | MLX, Apple Silicon | Referencia de calidad, 111,1 GB |

No se dispone de datos de benchmarks comparativos frente a modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: se ha eliminado el mecanismo de rechazo, por lo que puede generar contenido que el modelo original rechazaría. No es adecuado para aplicaciones orientadas al público sin filtros adicionales.
- La tasa de rechazo retenida tras la cuantización está medida por el autor, pero no se detalla en la información disponible; conviene revisarla antes de producción.
- Riesgo de alucinación inherente a los modelos de lenguaje, agravado por el contexto de 1M tokens si se introduce documentación irrelevante.
- Idiomas soportados no documentados; solo turco y ruso aparecen verificados en las pruebas de sanidad.
- Requiere una rama no fusionada de `mlx-lm` (PR #2140); la versión publicada 0.32.2 no reconoce la arquitectura `qwen4_moe`. El tokenizador es código remoto y exige `trust_remote_code`.
- Exclusivo de Apple Silicon: no hay soporte CUDA ni GGUF en este repositorio.
- La cabeza MTP fue entrenada sobre el modelo original, no sobre la edición abliterated; su aceptación está medida sobre este build pero no se garantiza en todos los casos.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado recae en el desplegador.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-MLX-4bit
- Modelo base (edición uncensored): https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- PR de soporte `qwen4_moe` en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2140
- Rama parcheada de mlx-lm: https://github.com/jundot/mlx-lm
- Script de conversión: https://github.com/devrim-1283/donelabs-mlx-builds/blob/master/scripts/convert_qwen4.py
- Scripts y resultados de medición: https://github.com/devrim-1283/donelabs-mlx-builds/tree/master/scripts y https://github.com/devrim-1283/donelabs-mlx-builds/tree/master/results
- Build 6-bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-MLX-6bit
- Build 8-bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-MLX-8bit
- Build bf16: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-MLX-bf16
