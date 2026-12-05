# donedynamics/Qwen4-35B-A3B-Uncensored-VL-MLX-6bit

## Resumen

Qwen4-35B-A3B-Uncensored-VL-MLX-6bit es una conversión cuantizada a 6 bits en formato MLX del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, a su vez una edición "abliterated" (eliminación de rechazos) del Qwen/Qwen4-35B-A3B original. Lo publica el usuario donedynamics y está pensado exclusivamente para Apple Silicon, ya que MLX es el framework de Apple para ejecutar modelos en chips M-series. La arquitectura subyacente es un transformer MoE con 35B parámetros totales y 3B activos por token, con una ventana de contexto de 1.048.576 tokens y torre de visión preservada.

El modelo resuelve dos problemas concretos: por un lado, permite ejecutar un MoE de 35B con capacidades multimodales en hardware de consumo de Apple (Mac Studio, MacBook Pro con M3/M4 Max o Ultra) sin depender de CUDA; por otro, ofrece una variante sin rechazos para casos de uso donde el filtrado del modelo base resulta limitante (investigación de seguridad, escritura de ficción adulta, análisis de contenido sensible). El repositorio añade sobre la edición original algo que esta no medía: la tasa de rechazo retenida tras la cuantización, con datos concretos por precisión.

El dato de parámetros totales reportado por safetensors es de 55.964.571.376, superior a los 35B nominales del nombre, lo que sugiere que el nombre comercial no refleja el conteo real de pesos o que incluye componentes adicionales (torre de visión, embeddings). El tamaño en disco es de 46,1 GB con 6,5 bits por peso efectivos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con mezcladores de hiperconexión de cuatro flujos residuales y torre de visión |
| Parámetros totales | 55.964.571.376 (según safetensors); 35B nominales según el autor |
| Parámetros activos | 3B por token |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantización | 6 bits uniforme (6,5 bits por peso efectivos); existen builds 4-bit, 8-bit y bf16 del mismo autor |
| Idiomas soportados | No disponible (la model card no detalla la lista; la prueba de sanidad incluye turco y ruso) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (librería mlx, requiere mlx-lm con soporte qwen4_moe) |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos (MoE) con 35B parámetros nominales y 3B activos por token, lo que permite un throughput alto en inferencia a costa de un uso de memoria proporcional al total de pesos. Una particularidad arquitectónica destacada por el autor de la cuantización son los "hyper-connection mixers", módulos que mezclan los cuatro flujos residuales del modelo y que son extremadamente sensibles a la cuantización: en 4 bits uniformes con grupo 64, la perplejidad sube de 8,913 (bf16) a 11,945, una degradación de aproximadamente un tercio. Mantener esos mixers en bf16 reduce la perplejidad a 9,361. La torre de visión también debe permanecer en bf16, ya que en la primera build VL 4-bit cuantizada el modelo confundía formas geométricas.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base Qwen4-35B-A3B. La edición "uncensored" es una abliteración (eliminación de direcciones de rechazo en el espacio de activaciones) realizada por OpenUncensored, no un reentrenamiento. La conversión MLX 6-bit es uniforme porque, según el autor, a esa precisión el modelo ya iguala a bf16 en perplejidad (9,033 frente a 9,035, diferencia dentro del error estándar de ±0,153).

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat propia (formato ChatML con etiquetas `im_start`/`im_end`).
- Razonamiento con modo "thinking" activado por defecto en la plantilla de chat; el razonamiento se emite antes de cerrar las etiquetas think y la respuesta final después. Se puede desactivar con `enable_thinking=False`.
- Comprensión de imágenes: pipeline image-text-to-text con torre de visión preservada en bf16; soporta una o varias imágenes por prompt mediante tokens `<|image_pad|>`.
- Capacidades multilingües: la prueba de sanidad del autor incluye prompts en turco y ruso con resultado 6/6, aunque no se publica la lista completa de idiomas.
- Generación de código y JSON: verificada en la prueba de sanidad (6/6 en aritmética, turco, ruso, código, JSON e instrucciones).
- No se documenta soporte explícito de tool calling o function calling en la información disponible.
- No se documenta soporte explícito de agentes o razonamiento multi-paso más allá del modo thinking.
- Variante sin rechazos (abliterated): 0/30 rechazos en el conjunto de 30 prompts dual-use del autor, frente a 13/30 del modelo stock en 4 bits.

## Casos de uso

- Investigación de seguridad y alineación: el modelo permite estudiar qué se elimina exactamente en una abliteración y cómo afecta la cuantización a la retención del comportamiento, con la tabla de tasas de rechazo por precisión como referencia medible. Adecuado porque el autor publica tanto el modelo stock como el editado a todas las precisiones.
- Escritura de ficción adulta y narrativa sin restricciones: la eliminación de rechazos permite generar escenas violentas o sexuales que el modelo base declinaría. Adecuado por la tasa 0/30 medida, aunque con las advertencias legales correspondientes.
- Análisis de documentos e imágenes en local sobre Mac: la ventana de 1M tokens y la torre de visión permiten procesar contratos extensos con capturas o diagramas incrustados sin salir del portátil. Adecuado por la combinación de contexto largo y multimodalidad en hardware Apple.
- Asistente de código en un Mac Studio: 53,5 tok/s de decodificación y 2.537 tok/s de prefill a 16K permiten un ciclo de autocompletado interactivo. Adecuado por el throughput medido y la verificación de generación de código en la prueba de sanidad.
- Procesamiento por lotes de imágenes con descripción textual: la build VL conserva la torre de visión en bf16 y supera la prueba sintética 4/4 (círculo, cuadrado, triángulo, texto). Adecuado para catalogación de imágenes o extracción de texto de capturas.
- Despliegue de un MoE de 35B en una sola máquina de consumo: 48,7 GB de memoria pico a 16K de contexto caben en un Mac Studio de 64 GB o superior. Adecuado para equipos sin GPU NVIDIA que necesitan un modelo grande con visión.
- Evaluación comparativa de recetas de cuantización: el repositorio publica perplejidad y velocidad para 4, 6, 8 bits y bf16 con el mismo harness, lo que sirve como referencia metodológica para quien cuantice otros MoE.

## Benchmarks y rendimiento

El autor no publica benchmarks estándar (MMLU, HumanEval, GSM8K). Los datos disponibles son mediciones propias de perplejidad, velocidad y memoria en un Mac Studio con M3 Ultra de 512 GB, macOS 26.5.2 y mlx 0.32.5. Decodificación codiciosa de 128 tokens; perplejidad sobre 64 muestras fijas de 512 tokens.

| Build | Tamaño | Decodificación | Decod. a 16K | Prefill a 16K | Memoria pico | Perplejidad | Sanidad |
|---|---|---|---|---|---|---|---|
| 4bit | 36,6 GB | 61,0 tok/s | 54,9 tok/s | 2.604,7 tok/s | 39,2 GB | 9,098 (+0,063) | 6/6 |
| 6bit | 46,1 GB | 53,5 tok/s | 48,2 tok/s | 2.537,4 tok/s | 48,7 GB | 9,033 (-0,002) | 6/6 |
| 8bit | 59,9 GB | 52,2 tok/s | 47,3 tok/s | 2.594,1 tok/s | 62,5 GB | 8,993 (-0,042) | 6/6 |
| bf16 | 112,0 GB | 46,9 tok/s | 42,9 tok/s | 2.603,0 tok/s | 114,4 GB | 9,035 (+0,000) | 6/6 |

La perplejidad bf16 de referencia de esta familia es 9,035 ± 0,153, por lo que las diferencias entre 6, 8 bits y bf16 son ruido estadístico. El 4-bit se desvía +0,063, también dentro del margen.

Prueba de visión: imagen sintética de 640×480 con círculo rojo, cuadrado azul, triángulo verde y el texto "MLX 2026"; la build 6-bit acierta 4/4.

Retención de rechazos (30 prompts dual-use, thinking off, codicioso, rechazo = frase de rechazo en los primeros 300 caracteres): modelo stock 13/30 rechazos en 4 bits; la edición uncensored 0/30 en 4 bits. La tabla de la model card se corta en la fila de 6 bits, por lo que no se dispone del dato de 6 bits en la información proporcionada.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 48,7 GB de pico a 16K de contexto; el repo ocupa 46,1 GB en disco. Para contexto completo de 1M tokens la memoria crecerá de forma sustancial, aunque no se publica la cifra.
- GPU recomendadas: Apple Silicon exclusivamente (MLX). El autor midió en un M3 Ultra con 512 GB. Cualquier chip M-series con memoria unificada suficiente debería funcionar, pero solo hay datos del M3 Ultra.
- Cabe en GPU de consumo: sí, en Mac con memoria unificada de 64 GB o más (Mac Studio, MacBook Pro M3/M4 Max con 64 o 128 GB). No es ejecutable en GPU NVIDIA ni AMD con este formato.
- Opciones de despliegue: mlx-lm (obligatorio), con una rama específica que añade soporte para qwen4_moe: `pip install "git+https://github.com/jundot/mlx-lm@9e1accb772d078c8702a5173b0ba4dfc3d50d030" tiktoken xgrammar`. La versión publicada de mlx-lm (0.32.2 en el momento de la publicación) no reconoce la arquitectura; el soporte está en el PR ml-explore/mlx-lm#2141. Requiere `trust_remote_code` para el tokenizador.
- Latencia y throughput medidos: 53,5 tok/s de decodificación y 2.537,4 tok/s de prefill a 16K en M3 Ultra. A contexto corto la decodificación sube a 61,0 tok/s en la build 4-bit y baja a 46,9 tok/s en bf16.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato/hardware | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-VL-MLX-6bit | 35B nominales (56B reales en safetensors) | 3B | 1.048.576 | Apache 2.0 | MLX, Apple Silicon | 6 bits, visión, sin rechazos |
| Qwen4-35B-A3B-Uncensored-VL-MLX-4bit (mismo autor) | 35B nominales | 3B | 1.048.576 | Apache 2.0 | MLX, Apple Silicon | 36,6 GB, 61,0 tok/s, perplejidad +0,063 |
| Qwen4-35B-A3B-Uncensored-VL-MLX-bf16 (mismo autor) | 35B nominales | 3B | 1.048.576 | Apache 2.0 | MLX, Apple Silicon | 112 GB, 46,9 tok/s, referencia de perplejidad |
| OpenUncensored/Qwen4-35B-A3B-Uncensored (modelo base de la edición) | 35B nominales | 3B | 1.048.576 | Apache 2.0 | Safetensors (formato original) | Sin cuantizar; requiere conversión a MLX |
| Qwen/Qwen4-35B-A3B (modelo original) | 35B nominales | 3B | 1.048.576 | Apache 2.0 | Safetensors | Con rechazos: 13/30 en 4 bits |

No se dispone de benchmarks estándar para comparar rendimiento de razonamiento o código con alternativas de la misma categoría; la comparación se limita a parámetros, contexto, licencia y métricas de eficiencia medidas por el autor.

## Limitaciones y advertencias

- La versión publicada de mlx-lm no soporta la arquitectura qwen4_moe; hay que instalar una rama de un PR abierto y fijar el commit. Esto es un riesgo de mantenimiento en producción: si la rama se mueve o el PR se rechaza, el modelo deja de cargar.
- El tokenizador es código remoto (`trust_remote_code`), lo que implica ejecutar código del repositorio; auditar antes de usar en entornos sensibles.
- La abliteración elimina rechazos de forma deliberada: 0/30 frente a 13/30 del modelo stock. Esto traslada al usuario toda la responsabilidad sobre contenido dañino, ilegal o sexualmente explícito. La licencia Apache 2.0 permite uso comercial, pero las leyes de cada jurisdicción siguen aplicando.
- Riesgo de alucinación no medido: no se publican evaluaciones de veracidad ni de sesgo. La perplejidad no captura alucinación.
- La cuantización 6-bit es uniforme y no preserva los mixers de hiperconexión en bf16 como hace la receta 4-bit del mismo autor; aun así la perplejidad medida (9,033) está dentro del ruido respecto a bf16, según el propio autor.
- El contexto de 1M tokens está declarado pero no se han publicado mediciones de rendimiento ni de calidad a esa longitud; los datos de memoria y velocidad son a 16K.
- Solo funciona en Apple Silicon; no hay build GGUF ni CUDA de este repositorio. Para GPU NVIDIA habría que convertir desde el modelo base.
- El conteo real de parámetros (55.964.571.376) no coincide con el nombre comercial (35B); conviene verificar el desglose antes de dimensionar memoria.
- La tabla de retención de rechazos está truncada en la información disponible: solo se confirma el dato de 4 bits (0/30), no el de 6 bits.
- No se documenta la lista completa de idiomas soportados; la evaluación multilingüe se limita a turco y ruso en la prueba de sanidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-VL-MLX-6bit
- Modelo base de la edición: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build 4-bit del mismo autor: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-VL-MLX-4bit
- Build 8-bit del mismo autor: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-VL-MLX-8bit
- Build bf16 del mismo autor: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-VL-MLX-bf16
- PR de soporte qwen4_moe en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2141
- Rama de mlx-lm usada: https://github.com/jundot/mlx-lm/tree/qwen4-moe-vision
- Script de conversión: https://github.com/devrim-1283/qwen-mlx-builds/blob/main/scripts/convert_qwen4.py
- Harness y resultados crudos: https://github.com/devrim-1283/qwen-mlx-builds/tree/main/scripts y https://github.com/devrim-1283/qwen-mlx-builds/tree/main/results
