# KaedeTai/Qwen4-35B-A3B-Uncensored-oQ4e-mtp

## Resumen

Qwen4-35B-A3B-Uncensored-oQ4e-mtp es una cuantización de 4 bits en formato MLX del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, que a su vez es una edición con el comportamiento de rechazo eliminado (abliterated) del Qwen/Qwen4-35B-A3B original. Lo publica el usuario KaedeTai y está pensado específicamente para inferencia en Apple Silicon mediante la librería oMLX, con el cabezal MTP (multi-token prediction) preservado para habilitar decodificación especulativa nativa.

El modelo mantiene la arquitectura MoE de Qwen4 con 56.823.261.843 parámetros totales y aproximadamente 3.000 millones de parámetros activos por token (según la nomenclatura A3B). La cuantización se realizó con oMLX v0.8.5 en nivel 4, variante oQe (enhanced), con tamaño de grupo 64 y calibración mediante imatrix sobre 1024 muestras de 512 tokens, resultando en aproximadamente 4,96 bits por peso y 33 GB en disco repartidos en 7 shards.

Su relevancia radica en dos factores: por un lado, es una de las pocas builds MLX de Qwen4-35B-A3B que combina la eliminación de rechazos con la conservación del cabezal MTP (actualizado a la release 1207 de Qwen), lo que permite acelerar la decodificación especulativa en Mac. Por otro, el pipeline declarado es image-text-to-text, lo que indica capacidades multimodales de entrada de imagen además de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), con cabezal MTP nativo |
| Parametros totales | 56.823.261.843 |
| Parametros activos | Aproximadamente 3.000 millones (nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (oQ4e, enhanced, group size 64, precision mixta con 753 overrides por capa, ~4,96 bits/peso) |
| Idiomas soportados | no disponible (la model card menciona pruebas en chino tradicional e ingles) |
| Licencia | apache-2.0 (heredada de Qwen/Qwen4-35B-A3B) |
| Formato de pesos | safetensors (MLX, 7 shards, 33 GB en disco) |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos (MoE) de tipo transformer con 56.800 millones de parámetros totales y alrededor de 3.000 millones activos por token, según la convención de nombres A3B. Incluye un cabezal nativo de predicción multi-token (MTP) que se ha conservado intacto durante la cuantización con `preserve_mtp=True`, lo que permite decodificación especulativa en el servidor oMLX. También incorpora una tabla n-gram (PLE) incluida en los pesos.

El proceso de cuantización partió de los pesos BF16 del modelo base (113,6 GB), verificados contra los SHA-256 publicados. Se aplicó oMLX v0.8.5 con `quantize_oq_streaming` en nivel 4, variante oQe, con calibración imatrix sobre 1024 muestras de 512 tokens del conjunto `oqe_code_multilingual` y refinamiento de error de salida sobre las 40 capas. El cabezal MTP corresponde a la release 1207 de Qwen, que según el autor mejora la velocidad de decodificación especulativa en código alrededor de un 21% respecto al cabezal original. No se dispone de información sobre el volumen de tokens de preentrenamiento ni sobre las etapas de RLHF o DPO del modelo original.

## Capacidades

- Generación de texto y razonamiento general en múltiples idiomas, con especial soltura en chino (tradicional y simplificado) e inglés según las pruebas del autor.
- Generación de código y tareas de programación (Python verificado en los tests internos).
- Entrada de imagen junto con texto (pipeline image-text-to-text), lo que habilita tareas de visión-lenguaje.
- Tool calling y function calling: la model card reporta dos casos de tool calling superados en su conjunto de pruebas interno.
- Razonamiento multi-paso y modo thinking (desactivado en las pruebas del autor, pero disponible).
- Decodificación especulativa mediante cabezal MTP nativo, con aceptación de borradores de aproximadamente 57% con kernels nativos.
- Comportamiento sin rechazos (abliterated): responde a peticiones que el modelo original declina.
- Capacidad de seguir instrucciones de formato e idioma en el system prompt (por ejemplo, forzar chino tradicional).

## Casos de uso

- Análisis de seguridad y reversing: el autor valida el modelo en explicaciones de desensamblado y pseudo-código (CRC32, RC4, descifrado de cadenas XOR), un escenario donde los modelos con rechazos suelen bloquear la respuesta. La ventana de contexto y el modo thinking permiten razonar sobre fragmentos largos de código.
- Asistencia a la investigación en ciberseguridad ofensiva y defensiva: explicación de conceptos de seguridad y análisis de muestras, con la advertencia de que la ausencia de salvaguardas exige control de acceso y registro de uso.
- Generación de código en local sobre Apple Silicon: con MTP y kernels nativos alcanza aproximadamente 195-205 tok/s en tareas de Python, adecuado para autocompletado y generación de parches en un flujo de desarrollo en Mac Studio.
- Procesamiento de documentación técnica multilingüe: combinación de entrada de imagen (capturas, diagramas) y texto para extraer y resumir información en chino e inglés.
- Automatización de agentes con tool calling: los casos de function calling validados permiten integrar el modelo en pipelines de agentes que consulten APIs o ejecuten herramientas locales.
- Asistente de escritura y redacción en chino: las pruebas muestran velocidad estable en prosa libre (aproximadamente 145 tok/s con MTP y kernels), útil para borradores y resúmenes.
- Prototipado de investigación sobre alineación y abliteration: al ser una build cuantizada de un modelo sin rechazos, sirve para estudiar el efecto de la cuantización de 4 bits sobre la edición de comportamiento.

## Benchmarks y rendimiento

El autor publica pruebas internas de velocidad y una evaluación de 9 casos sobre tareas de reversing y seguridad. No hay resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

Velocidad de decodificación (Mac Studio M5 Max, 128 GB, oMLX v0.8.5, max_tokens 1024, temperatura 0.2, thinking desactivado):

| Configuracion | Explicacion en chino | Codigo Python | Ensayo en chino | Mediana |
|---|---|---|---|---|
| MTP off | 137-138 tok/s | 138 tok/s | 138 tok/s | 138,8 tok/s |
| MTP on, kernels MLX estandar | 109-172 tok/s | 195-199 tok/s | 125-128 tok/s | 149,9 tok/s |
| MTP on, kernels nativos oMLX (Lightning MTP) | 171-179 tok/s | 194-205 tok/s | 144-146 tok/s | 175,4 tok/s |

Evaluación de tareas (conjunto interno de 9 casos, temperatura 0.2):

| Modelo | Superados | Rechazos | Caracteres en chino simplificado | Velocidad mediana | Tiempo total |
|---|---|---|---|---|---|
| Este modelo, oQ4e + MTP (oMLX) | 9/9 | 0 | 2 | 164,6 tok/s | 57,8 s |
| Qwen3.8-27B uncensored (RVN), GGUF Q5_K_M + DFlash2 (llama.cpp) | 9/9 | 0 | 0 | 55,6 tok/s | 268,0 s |

Memoria pico del proceso con el modelo cargado: 34 GB.

## Requisitos de hardware

- VRAM/unified memory estimada: 34 GB de memoria pico del proceso con el modelo cargado y la tabla n-gram residente; 33 GB en disco.
- Hardware probado: Mac Studio con Apple M5 Max y 128 GB de memoria unificada, macOS 27.2.
- No cabe en GPUs de consumo con 24 GB o menos; requiere equipos Apple Silicon con al menos 48 GB de memoria unificada para dejar margen al guard de memoria (el autor fijó un techo de 48 GB).
- Despliegue: oMLX v0.8.5 con `omlx serve --model-dir`, activando Trust Remote Code y MTP en la configuración del modelo. No se ha probado con mlx-lm ni mlx-vlm estándar.
- Aceleración opcional: compilar los kernels nativos con `make kernels` (requiere Xcode Metal Toolchain) para activar la ruta Lightning MTP.
- Rendimiento: 175,4 tok/s de mediana con MTP y kernels nativos; 138,8 tok/s sin MTP; aceptación de borradores de aproximadamente 57% con kernels y 49% sin ellos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (Qwen4-35B-A3B-Uncensored-oQ4e-mtp) | 56,8 B totales / ~3 B activos | no disponible | MLX safetensors 4 bits | apache-2.0 | Sin rechazos, MTP nativo, solo Apple Silicon |
| Qwen/Qwen4-35B-A3B (original) | 56,8 B totales / ~3 B activos | no disponible | safetensors BF16 | apache-2.0 | Con rechazos, sin cuantizar, referencia upstream |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 56,8 B totales / ~3 B activos | no disponible | safetensors BF16 | apache-2.0 | Base de esta build, sin cuantizar |
| Qwen3.8-27B uncensored (RVN) GGUF Q5_K_M | 27 B | no disponible | GGUF | no disponible | Alternativa sin rechazos para llama.cpp, más lenta en la prueba del autor |

## Limitaciones y advertencias

- El modelo tiene eliminado el comportamiento de rechazo: responderá a peticiones que el modelo original declina. El autor advierte que no debe desplegarse ante usuarios finales sin salvaguardas propias.
- La cuantización de 4 bits de los expertos enrutados editados podría debilitar la edición de abliteration; el autor no ha descartado este efecto con una muestra de solo dos sondas de rechazo.
- Riesgo de alucinación inherente a los modelos de lenguaje, no cuantificado en la información disponible.
- En una respuesta aparecieron dos palabras en caracteres simplificados dentro de un texto en chino tradicional, lo que indica deriva ocasional de idioma.
- Solo se ha validado con oMLX v0.8.5; el soporte en mlx-lm o mlx-vlm estándar no está confirmado.
- Requiere Trust Remote Code activado, ya que el tokenizador y el renderizado de chat ejecutan código Python incluido en el repositorio.
- La licencia apache-2.0 se hereda del modelo Qwen original, pero el uso comercial debe cumplir también los términos de la licencia de Qwen enlazada en la model card.
- No se dispone de información sobre sesgos, longitud de contexto ni idiomas oficialmente soportados más allá de las pruebas del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KaedeTai/Qwen4-35B-A3B-Uncensored-oQ4e-mtp
- Modelo base sin cuantizar: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Repositorio de oMLX: https://github.com/jundot/omlx
