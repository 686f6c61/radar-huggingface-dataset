# Gabt123/Huihui-Qwen4-35B-A3B-abliterated-Ninfer-V3

## Resumen
Este repositorio no contiene un modelo entrenado desde cero, sino un artefacto de cuantización mixta empaquetado para el motor de inferencia NInfer, orientado a GPUs Blackwell (objetivo `rtx5090`, `sm_120a`). Parte del checkpoint BF16 completo de `huihui-ai/Huihui-Qwen4-35B-A3B-abliterated`, una variante del modelo Qwen4-35B-A3B con arquitectura MoE y capacidades multimodales, a la que se le han eliminado los rechazos mediante abliteración en las capas 3 a 31. El autor del artefacto es Gabt123 y la licencia es Apache-2.0, heredada del modelo original.

El interés del paquete reside en su formato: un contenedor de precisión mixta que aplica NVFP4 a los expertos enrutados (aproximadamente el 90 % de los parámetros de texto declarados, pero solo la mitad de los bytes), FP8 E4M3 a las proyecciones de atención y al experto compartido, BF16 a los routers y proyecciones pequeñas, y NF4 a la tabla PLE de n-gramas. Incluye además la torre de visión, el bloque MTP/NextN y un borrador DFlash2 para decodificación especulativa.

El resultado es un artefacto de 34,2 GB que, según la model card, se sirve en una GPU de 32 GB con los pesos en 20,5 GiB y la tabla PLE en disco o RAM de host. La ventana de contexto nativa alcanza 1.048.576 tokens, aunque el máximo real depende del tipo de KV utilizado (`fp8` o `k8v4`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (`Qwen4MoeForCausalLM`) con atención híbrida (GDN y QSA), torre de visión y bloque MTP/NextN |
| Parametros totales | 35B (denominación del modelo base); parámetros activos no disponibles en la información proporcionada |
| Parametros activos | A3B (aproximadamente 3B activos, según la denominación del modelo base) |
| Longitud de contexto | 1.048.576 tokens nativos; verificado hasta 786.432 con KV `fp8` y hasta 1.048.576 con KV `k8v4` |
| Tipos de cuantizacion | NVFP4 (E4M3, bloques de 16), FP8 E4M3 con escalas BF16 por fila, BF16, FP32, NF4 (E4M3, grupos de 16), q4/q5/q6 g64 y q8 g32 |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | Contenedor `.ninfer` propietario del motor NInfer, versión 3, dividido en dos ficheros (32 GB + 2,2 GB) |

## Arquitectura y entrenamiento
El modelo base es un transformer de mezcla de expertos (MoE) con 35B parámetros totales y aproximadamente 3B activos. La arquitectura combina capas de atención lineal GDN (`q/k/v/z/out`) con capas de atención QSA (`q/k/v/o`), un experto compartido por capa y 40 capas de texto con expertos enrutados. Incorpora además una torre de visión (333 tensores `model.visual.*`), un bloque MTP/NextN de predicción multi-token (31 tensores `mtp.*`) y una tabla PLE de n-gramas de 10,9 GiB.

El checkpoint de origen es una versión abliterada publicada por huihui-ai mediante la herramienta `remove-refusals-with-transformers`, que según su model card solo modifica las capas 3 a 31. El autor del artefacto verificó esta afirmación comparando los tensores contra el BF16 original: la capa 0 y la capa 39 muestran una diferencia del 0,000 % (coseno 1,000000), mientras que las capas 3, 15 y 31 presentan diferencias de entre el 3,4 % y el 3,8 % con cosenos superiores a 0,9992. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni las etapas de RLHF o DPO del modelo original.

La innovación técnica del artefacto es la cuantización mixta por tensor: NVFP4 para los expertos enrutados (82 objetos), FP8 para el experto compartido y las proyecciones de atención (336 objetos), BF16 para routers y proyecciones pequeñas (613 objetos), FP32 para `a_log`, `dt_bias` y vectores de normalización (60 objetos), NF4 para la tabla PLE (128 objetos) y cuantizaciones q4/q5/q6/q8 para la torre de visión y el borrador DFlash2 (135 objetos).

## Capacidades
- Generación de texto y razonamiento en inglés y chino.
- Procesamiento multimodal de imagen y texto (`image-text-to-text`): la torre de visión está incluida en el artefacto y se activa con `--vision`.
- Decodificación especulativa mediante el borrador DFlash2 con `--draft-tokens 7` y cabeza de propuesta de vocabulario completo en Q4.
- Predicción multi-token (MTP/NextN) integrada en el contenedor.
- Modo sin rechazos (abliterated): el modelo base declara la eliminación de comportamientos de negativa, aunque la calidad de esta modificación es una afirmación del autor original y no se ha medido en este artefacto.
- Soporte de contexto extremadamente largo (hasta 1.048.576 tokens) con gestión de KV en `fp8` o `k8v4`.
- No se dispone de información sobre soporte de tool calling, function calling ni razonamiento agéntico multi-paso en la documentación proporcionada.

## Casos de uso
- Procesamiento de documentos extensos: con hasta 1.048.576 tokens de contexto y KV `k8v4`, el modelo puede ingerir libros completos, expedientes o bases de código en una sola pasada sin fragmentación.
- Análisis de imágenes con texto asociado: la torre de visión incluida permite tareas de lectura de documentos escaneados, descripción de figuras o extracción de información de capturas, como demuestra la prueba de humo con una imagen que contenía «4 2 7 1».
- Inferencia en GPU de consumo: al caber en una tarjeta de 32 GB con los pesos en 20,5 GiB y la tabla PLE en disco, permite desplegar un MoE de 35B en hardware de gama alta de consumo (RTX 5090) en lugar de exigir clústeres multi-GPU.
- Generación de texto en inglés y chino: adecuado para aplicaciones bilingües de redacción, resumen o traducción entre ambos idiomas.
- Investigación sobre alineación y rechazos: la variante abliterada permite estudiar el comportamiento del modelo sin las capas de negativa en las capas 3 a 31, útil para analizar mecanismos de seguridad en LLM.
- Servicio de inferencia de baja latencia: con decodificación especulativa DFlash2 K=7 se midieron 134,7 tok/s de decodificación y 0,82 s de TTFT sobre un prompt de 8.149 tokens, adecuado para asistentes interactivos.
- Despliegue con contexto largo en producción: la combinación de KV `fp8` (867K tokens) o `k8v4` (1,10M tokens) permite elegir el equilibrio entre precisión y capacidad según la carga.

## Benchmarks y rendimiento
La model card no incluye resultados de benchmarks estándar (MMLU, HumanEval, GSM8K). Sí aporta mediciones de inferencia del artefacto:

| Metrica | Valor | Condiciones |
|---|---|---|
| TTFT | 0,82 s | Prompt de 8.149 tokens, 256 de salida |
| Throughput de prefill | 10,0k tok/s | Misma prueba |
| Throughput de decodificación | 134,7 tok/s | DFlash2 K=7, petición única, PLE en disco |
| Tiempo de conversión | 251,2 s | RTX PRO 4500 Blackwell, 32 GiB |
| Arranque del motor | 24,8 s | `--max-context 786432 --kv-dtype fp8` |
| Arranque del motor | 26,1 s | `--max-context 1048576 --kv-dtype k8v4` |
| Prueba aritmética | 17×23 → 391 | Correcto |
| Prueba de visión | Imagen «4 2 7 1» → 4271 | Correcto |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible. La puntuación de tool-eval y la tasa de rechazos no se midieron en este artefacto.

## Requisitos de hardware
- VRAM: 20,5 GiB de pesos en GPU; la tabla PLE de 10,9 GiB puede residir en disco o en RAM de host. Contexto de dispositivo de 9,01 GiB y 8,56 GiB de host con `k8v4` a 1.048.576 tokens.
- GPU recomendada: RTX 5090 (Blackwell, `sm_120a`) o RTX PRO 4500 Blackwell con 32 GiB. El artefacto está compilado específicamente para `sm_120a`.
- Cabe en GPU de consumo de 32 GB; no se ha verificado en tarjetas de 24 GB.
- Motor de despliegue: NInfer (`Neroued/ninfer`) en el commit `dc60e8e9` o posterior, compilado para `rtx5090`. No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.ninfer` es propietario.
- En contenedores, la ruta de disco requiere `io_uring`: `--security-opt seccomp=unconfined`.
- Latencia y throughput: TTFT de 0,82 s y 134,7 tok/s de decodificación en la prueba citada; el prefill alcanza 10,0k tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / motor | Notas |
|---|---|---|---|---|---|
| Huihui-Qwen4-35B-A3B-abliterated-Ninfer-V3 (este) | 35B totales, ~3B activos | 1.048.576 | Apache-2.0 | `.ninfer` / NInfer | Cuantización mixta NVFP4/FP8/NF4, visión y DFlash2 |
| huihui-ai/Huihui-Qwen4-35B-A3B-abliterated | 35B totales, ~3B activos | No disponible | Apache-2.0 | Safetensors BF16 | Checkpoint de origen, 33 shards, sin cuantizar |
| Qwen4-35B-A3B (modelo original) | 35B totales, ~3B activos | No disponible | Apache-2.0 | Safetensors | Sin abliteración, referencia de comportamiento alineado |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias
- El artefacto solo funciona con el motor NInfer y en GPUs Blackwell `sm_120a`; no es portable a otros runtimes ni a arquitecturas anteriores.
- La abliteración afecta únicamente a las capas 3 a 31; el resto del modelo conserva el comportamiento original, lo que puede producir respuestas inconsistentes en materia de seguridad.
- La calidad de la eliminación de rechazos es una afirmación del autor original y no se ha medido de forma independiente; la tasa de rechazos no está cuantificada.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad factual.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado.
- La cuantización NVFP4 y NF4 introduce pérdida de precisión en los expertos enrutados y en la tabla PLE; no se han publicado métricas de degradación frente al BF16.
- El contexto máximo real depende del tipo de KV: `fp8` limita a unos 867K tokens y `k8v4` trunca los valores KV a 4 bits, con la consiguiente pérdida de precisión.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base incorpora una modificación de alineación que puede no ser adecuada para aplicaciones sujetas a requisitos de seguridad.
- El repositorio tiene cero descargas y cero «likes» en el momento de la consulta, sin validación comunitaria.

## Enlaces
- Repositorio del artefacto: https://huggingface.co/Gabt123/Huihui-Qwen4-35B-A3B-abliterated-Ninfer-V3
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated
- Motor NInfer: https://github.com/Neroued/ninfer
- Herramienta de abliteración: https://github.com/Sumandora/remove-refusals-with-transformers
