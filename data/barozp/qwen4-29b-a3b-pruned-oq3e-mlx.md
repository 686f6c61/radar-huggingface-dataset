# barozp/Qwen4-29B-A3B-Pruned-oQ3e-MLX

## Resumen

Qwen4-29B-A3B-Pruned-oQ3e-MLX es una variante podada y cuantizada del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario barozp. El autor ha recortado los expertos enrutados (routed experts) de cada capa de 256 a 205 mediante una lista de retención por saliencia, y ha empaquetado el resultado en formato MLX de 3 bits (oQ3e) para su ejecución en Apple Silicon. No se recuantiza nada: los 3.184 tensores del repositorio son idénticos byte a byte a los del build de origen mlx-community, salvo los 400 tensores de experto y router que se han rebanado a lo largo del eje de expertos.

El modelo está pensado para un Mac de Apple Silicon con 24 GB de memoria unificada. Incorpora una tabla n-gram de 12,8 GB que se mapea desde el SSD mediante la función SSD N-gram Offload de oMLX, de modo que solo el backbone permanece residente en memoria. También incluye una cabeza MTP (multi-token prediction) para decodificación especulativa, que se activa opcionalmente en oMLX.

Es relevante porque demuestra una ruta práctica para ejecutar un MoE de gran tamaño con capacidades multimodales y de razonamiento en hardware de consumo Apple, a costa de una poda de expertos que reduce el número de parámetros y de una dependencia estricta de una versión concreta del runtime oMLX (0.8.5 o superior).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con torre de visión, hyper-connections y cabeza MTP |
| Parametros totales | 50.241.262.227 (según safetensors) |
| Parametros activos | 3B nominales (A3B); no disponible el recuento exacto tras la poda |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits (oQ3e) en el backbone; cabeza MTP en 4 bits (grupo 64, experto compartido 8 bits, router y norms BF16); tabla n-gram en 4 bits (grupo 32) |
| Idiomas soportados | no disponible (probado en inglés, turco y código) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 13 archivos |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) de 40 capas, con 256 expertos enrutados por capa en su versión original. Esta variante conserva la atención, los expertos compartidos, las hyper-connections, las embeddings, las norms, la torre de visión y el tokenizer sin cambios. La modificación se limita a los tensores `switch_mlp.{gate,up,down}_proj.*` y al router `mlp.gate.weight`, rebanados a los 205 expertos retenidos por capa según una lista de saliencia, con `num_experts: 205` en `config.json`. La cabeza MTP, procedente del commit `e45bb9529f` de Qwen/Qwen4-35B-A3B, también se ha rebanado a la misma lista de 205 expertos y se distribuye en un archivo aparte (`model-mtp.safetensors`, 76 tensores, 22 overrides de cuantización).

No se dispone de información sobre el dataset de entrenamiento, el número de tokens, ni sobre si hubo RLHF o DPO; esos datos corresponden al modelo base y no se detallan en la model card. La innovación técnica destacable es el empaquetado para MLX con soporte de SSD N-gram Offload (la tabla n-gram de 12,8 GB se mapea desde disco) y la decodificación especulativa mediante la cabeza MTP, que en modo predeterminado de oMLX usa drafting adaptativo con hasta 3 tokens por ciclo.

## Capacidades

- Generación de texto coherente en inglés y turco, además de código, según las pruebas del autor en un Mac.
- Razonamiento con modo thinking activable o desactivable por petición mediante `chat_template_kwargs` (`enable_thinking: true` o `false`).
- Capacidades multimodales: incluye torre de visión (13,86 GB del backbone sin visión frente a 14,75 GB con visión), aunque la model card no detalla tareas de visión concretas.
- Decodificación especulativa opcional mediante cabeza MTP (Lightning MTP de oMLX), con aceleración medida de hasta 1,42x en código.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: probado en inglés y turco; el resto de idiomas no está documentado.

## Casos de uso

- Inferencia local en Mac de 24 GB: el modelo está diseñado para ejecutarse en Apple Silicon con memoria unificada de 24 GB, usando SSD N-gram Offload para mantener residente solo el backbone (unos 15,49 GB) y dejar la tabla n-gram en disco. Adecuado para desarrolladores que quieren un MoE grande sin GPU dedicada.
- Generación de código en local: las pruebas del autor muestran generación coherente de código y una velocidad de 73,6 tok/s sin MTP y hasta 107,8 tok/s con profundidad fija 2 en código. Útil para asistentes de programación offline.
- Asistente conversacional multilingüe: el modelo genera prosa coherente en inglés y turco, lo que permite desplegar chatbots locales en esos idiomas sin depender de la nube.
- Prototipado de agentes con razonamiento: el modo thinking activable por petición permite alternar entre respuestas rápidas y cadenas de razonamiento más largas según la tarea.
- Evaluación de técnicas de poda de expertos: al conservar los pesos idénticos byte a byte salvo el rebanado, sirve como banco de pruebas para estudiar el impacto de reducir expertos de 256 a 205 en calidad y velocidad.
- Experimentación con decodificación especulativa: la cabeza MTP incluida permite medir el rendimiento de Lightning MTP en distintas cargas (código, prosa, turco) con profundidades de drafting configurables.
- Procesamiento multimodal local: la torre de visión incluida abre la puerta a tareas de imagen-texto en hardware Apple, aunque la model card no documenta resultados específicos.

## Benchmarks y rendimiento

| Benchmark | Resultado | Contexto |
|---|---|---|
| MMLU-Pro (100 ítems) | 76/100 en Mac; 77/100 en harness GGUF sobre Colab CUDA | Misma prompt de harness; respuesta extraída idéntica en 86/100 |
| Velocidad de generación (sin MTP) | 73,6 tok/s | M5 Pro 24 GB, 512 tokens de prompt, 128 generados, 4 ejecuciones |
| Tiempo hasta el primer token | 0,38 s | Misma configuración |
| Procesamiento de prompt | ~1.345 tok/s | Misma configuración |
| Generación con MTP profundidad 1 (código) | 97,5 ± 2,3 tok/s (1,28x) | 256 tokens generados, temperatura 0, thinking off |
| Generación con MTP profundidad 2 (código) | 107,8 ± 5,3 tok/s (1,42x) | Misma configuración |
| Generación con MTP predeterminado oMLX (código) | 103,1 ± 5,5 tok/s (1,35x) | Drafting adaptativo hasta 3 tokens |
| Generación con MTP profundidad 1 (prosa) | 84,6 ± 4,3 tok/s (1,12x) | Misma configuración |
| Generación con MTP profundidad 1 (turco) | 87,5 ± 1,9 tok/s (1,15x) | Misma configuración |

No se han publicado resultados de benchmarks estándar (MMLU completo, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: 28,93 GB para el modelo completo según oMLX; 15,49 GB residentes con la tabla n-gram en SSD; huella del proceso del servidor de 14 a 15 GB.
- Hardware objetivo: Apple Silicon con 24 GB de memoria unificada (probado en Apple M5 Pro).
- Ajuste del límite de memoria de oMLX: es necesario subir el techo por encima de ~15,5 GB o desactivar el guardián de memoria; con el valor por defecto (10,54 GB medidos en el Mac de prueba) la carga se rechaza con HTTP 507.
- Cabe en GPU de consumo: no está diseñado para GPU NVIDIA; el formato es MLX y requiere Apple Silicon.
- Opciones de despliegue: exclusivamente oMLX 0.8.5 o superior (la 0.8.3 no reconoce el tipo `qwen4_moe` ni tiene SSD offload para la tabla n-gram). Requiere `trust_remote_code` por el código personalizado del repositorio.
- Latencia y throughput: 0,38 s hasta el primer token, ~1.345 tok/s de procesamiento de prompt y 73,6 tok/s de generación sin MTP en M5 Pro de 24 GB; con MTP activado, entre 80 y 108 tok/s según carga y profundidad.
- Advertencia de memoria: en el Mac de prueba con otras aplicaciones abiertas, la memoria libre cayó al 7% y el swap subió de 1,7 GB a 5,5 GB; se recomienda cerrar otras aplicaciones antes de cargar.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-29B-A3B-Pruned-oQ3e-MLX (este) | 50,24 B totales, 3B activos nominales, 205 expertos/capa | no disponible | Apache 2.0 | safetensors MLX 3 bits | Hugging Face, 161 descargas |
| Qwen/Qwen4-35B-A3B (base) | 35B nominales, 3B activos, 256 expertos/capa | no disponible | Apache 2.0 | safetensors | Hugging Face (modelo oficial) |
| mlx-community/Qwen4-35B-A3B-oQ3e-mtp | 35B nominales, 3B activos, 256 expertos/capa | no disponible | Apache 2.0 | safetensors MLX 3 bits | Hugging Face (build de referencia) |

La comparativa se limita a las variantes del mismo modelo base, ya que no se dispone de datos de benchmarks frente a modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- La poda de expertos de 256 a 205 por capa puede degradar la calidad respecto al modelo base; el autor solo reporta una comparación de 100 ítems de MMLU-Pro (76/100 en Mac frente a 77/100 en harness), sin evaluación exhaustiva.
- Dependencia estricta de oMLX 0.8.5 o superior; versiones anteriores no reconocen el tipo de modelo ni soportan el offload de la tabla n-gram.
- Requiere subir el límite de memoria de oMLX o desactivar el guardián; con la configuración por defecto la carga falla.
- Requiere `trust_remote_code` por el código personalizado incluido en el repositorio.
- Consumo de memoria elevado en Mac de 24 GB: con otras aplicaciones abiertas, la memoria libre cae al 7% y el swap aumenta notablemente.
- Los números de calidad se midieron en Colab CUDA con los pesos MLX en un harness GGUF de llama.cpp, no en un Mac; el autor advierte de que la divergencia es esperada.
- Idiomas documentados limitados a inglés y turco (más código); no hay información sobre otros idiomas.
- No se dispone de información sobre sesgos conocidos, riesgo de alucinación ni evaluación de seguridad.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el build de origen deben respetar sus propias condiciones; no se detallan restricciones adicionales.
- Solo 161 descargas y 0 likes en el momento de la consulta; comunidad pequeña y poca validación externa.
- El repositorio ocupa 28 GB, con 12,8 GB correspondientes a la tabla n-gram que debe residir en SSD.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/barozp/Qwen4-29B-A3B-Pruned-oQ3e-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build de origen MLX: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ3e-mtp
- Runtime oMLX: https://github.com/jundot/omlx
