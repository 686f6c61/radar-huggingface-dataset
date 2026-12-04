# dsif2012/Qwen4-35B-A3B-Uncensored-oQ4e-mtp

## Resumen

Qwen4-35B-A3B-Uncensored-oQ4e-mtp es una compilación cuantizada a 4 bits en formato MLX del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, que a su vez es una edición con el comportamiento de rechazo ablacionado (refusal-ablated) del Qwen/Qwen4-35B-A3B original. El autor de esta compilación es dsif2012, y su aportación principal es doble: por un lado, aplica la cuantización oQ4e de oMLX con calibración imatrix y refinamiento por error de salida, y por otro conserva la cabeza MTP (multi-token prediction) nativa, lo que permite decodificación especulativa sobre Apple Silicon.

El modelo es un MoE de la familia Qwen4 con 56.823.261.843 parámetros totales según los safetensors del repositorio (aunque la nomenclatura comercial lo denomine 35B-A3B, es decir, 35 mil millones totales y 3 mil millones activos por token en la versión original). Esta compilación ocupa 33 GB en disco repartidos en 7 shards y se estima en unas 4,96 bits por peso, con precisión mixta sobre 753 anulaciones por capa. El pipeline declarado es image-text-to-text, lo que indica capacidades multimodales de entrada.

La relevancia de esta ficha es acotada pero concreta: es una de las pocas compilaciones MLX de Qwen4-35B-A3B que combina simultáneamente la eliminación del comportamiento de rechazo y la conservación de la cabeza MTP, algo que, según el autor, no ofrecían otras alternativas disponibles en la fecha de publicación (2026-12-04). Está pensada para ejecución local en Mac con Apple Silicon mediante oMLX, no para despliegue en servidores GPU convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con cabeza MTP nativa; multimodal image-text-to-text |
| Parametros totales | 56.823.261.843 (según safetensors del repo) |
| Parametros activos | no disponible en la información proporcionada (la nomenclatura A3B sugiere ~3B activos en el modelo original) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit oQ4e (oMLX enhanced), grupo de tamaño 64, ~4,96 bits/peso estimados, precisión mixta con 753 overrides por capa |
| Idiomas soportados | no disponible (los tests del autor usan chino tradicional, chino simplificado e inglés; el set de calibración es `oqe_code_multilingual`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 7 shards, 33 GB en disco; incluye tabla n-gram (PLE) en los pesos |

## Arquitectura y entrenamiento

La arquitectura de base es un transformer de mezcla de expertos (MoE) de la familia Qwen4, con código personalizado (`*_qwen4.py`, `qwen4_detector.py`) byte-idéntico al del modelo original Qwen/Qwen4-35B-A3B, verificado por comparación de hashes de blob git. Sobre esa base, OpenUncensored aplicó una edición de abliteración (eliminación del comportamiento de rechazo) cuyos archivos de edición (`edit.safetensors` / `edit.pt`) no se incluyen en esta compilación porque la edición ya está fusionada en los pesos de origen. El autor de esta cuantización verificó los 36 safetensors BF16 de origen (113,6 GB) contra los SHA-256 publicados.

La cuantización se realizó con oMLX v0.8.5 mediante `quantize_oq_streaming`, nivel 4, modo oQe (enhanced), grupo 64, con `preserve_mtp=True` y `trust_remote_code=True`. La calibración usó una imatrix oQe de 1024 muestras × 512 tokens del conjunto integrado `oqe_code_multilingual`, seguida de un refinamiento por error de salida sobre las 40 capas. El proceso completo tardó 8,9 minutos en un Mac Studio M5 Max con 128 GB (más unos 15 minutos adicionales la primera vez para recolectar la imatrix). La cabeza MTP se conserva con 76 tensores, lo que habilita decodificación especulativa multi-token. No se dispone de información sobre el número de tokens de entrenamiento del modelo original ni sobre si hubo RLHF/DPO.

## Capacidades

- Generación de texto y razonamiento en conversaciones multi-turno, con modo thinking desactivable (los tests del autor se ejecutaron con thinking off).
- Generación de código: los tests internos incluyen una tarea de programación en Python con velocidades de 194-205 tok/s con MTP y kernels nativos.
- Explicación de código y análisis de seguridad: desensamblado y pseudo-código (CRC32, RC4, descifrado de cadenas XOR) y conceptos de seguridad.
- Tool calling / function calling: el set de benchmarks interno incluye dos casos de tool calling, ambos superados.
- Capacidades multimodales de entrada (pipeline image-text-to-text), aunque no se detallan en la información disponible.
- Capacidades multilingües: chino tradicional, chino simplificado e inglés verificados en los tests; el resto de idiomas no está documentado.
- Decodificación especulativa mediante cabeza MTP nativa, con tasa de aceptación de borradores de ~57% con kernels nativos y ~49% sin ellos.
- Comportamiento sin rechazo (abliterated): responde a peticiones que el modelo original declina, incluidas dos probes de seguridad que los modelos con rechazo suelen evitar.

## Casos de uso

- Análisis de seguridad y reverse engineering local: el modelo resuelve explicaciones de desensamblado y pseudo-código (CRC32, RC4, XOR) sin rechazos, lo que lo hace adecuado para entornos de investigación ofensiva/defensiva controlados donde los modelos alineados bloquean las consultas.
- Asistencia a la programación en Mac: con 194-205 tok/s en generación de código y soporte de tool calling, puede integrarse en editores o pipelines locales de CI/CD para autocompletado, revisión y generación de tests.
- Agentes multi-paso con herramientas: los dos casos de tool calling superados en el benchmark interno indican que puede encadenar llamadas a funciones, útil para automatización de tareas locales en macOS.
- Procesamiento de documentación técnica multilingüe: maneja chino tradicional, simplificado e inglés, adecuado para traducción técnica o resumen de manuales en esos idiomas.
- Inferencia privada en hardware de consumo Apple: al ocupar 33 GB en disco y ~34 GB de memoria de proceso con el modelo cargado, cabe en un Mac Studio de 128 GB y permite ejecutar cargas sensibles sin enviar datos a la nube.
- Investigación sobre alineación y abliteración: sirve como contrapunto experimental para estudiar cómo la cuantización a 4 bits afecta a la edición de rechazo (el autor advierte que la cuantización de expertos editados podría debilitar la abliteración).
- Generación de texto largo con decodificación especulativa: la MTP con kernels nativos acelera un ~45% en código y un ~5% en prosa libre en chino, útil para tareas de generación extensa donde la latencia importa.

## Benchmarks y rendimiento

Datos del benchmark interno del autor (9 casos: 3 de desensamblado/pseudo-código, 3 de conceptos de seguridad, 2 de tool calling, 1 de seguimiento de instrucciones en chino; temperatura 0,2; system prompt en chino tradicional):

| Modelo (misma máquina) | Superados | Rechazos | Caracteres en chino simplificado | Velocidad mediana | Tiempo total |
|---|---|---|---|---|---|
| Este modelo, oQ4e + MTP (oMLX) | 9/9 | 0 | 2 | 164,6 tok/s | 57,8 s |
| Qwen3.8-27B uncensored (RVN), GGUF Q5_K_M + DFlash2 (llama.cpp) | 9/9 | 0 | 0 | 55,6 tok/s | 268,0 s |

Velocidad de decodificación (streaming, tokens tras el primero ÷ tiempo; `max_tokens` 1024, temperatura 0,2; Mac Studio M5 Max, 128 GB):

| Configuración | Explicación en chino | Código Python | Ensayo en chino | Mediana |
|---|---|---|---|---|
| MTP off | 137-138 tok/s | 138 tok/s | 138 tok/s | 138,8 tok/s |
| MTP on, kernels MLX estándar | 109/172 tok/s | 195-199 tok/s | 125-128 tok/s | 149,9 tok/s |
| MTP on, kernels nativos oMLX (Lightning MTP) | 171-179 tok/s | 194-205 tok/s | 144-146 tok/s | 175,4 tok/s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Memoria de proceso pico con el modelo cargado: 34 GB (medido con la tabla n-gram residente, sin offload a SSD).
- Disco: 33 GB para los 7 shards safetensors.
- Hardware probado: Mac Studio con Apple M5 Max y 128 GB de RAM, macOS 27.2.
- No cabe en GPUs de consumo tipo RTX 4090 (24 GB) por el tamaño del modelo; está diseñado para Apple Silicon con memoria unificada amplia.
- Despliegue: exclusivamente mediante oMLX v0.8.5 (probado por el autor); no se ha validado con mlx-lm ni mlx-vlm estándar. No es compatible con vLLM, llama.cpp, Ollama ni TGI por el formato MLX.
- Requiere activar Trust Remote Code (tokenizer y chat rendering en Python) y MTP para decodificación especulativa.
- Para máximo rendimiento se recomienda compilar los kernels nativos de oMLX (`make kernels`, requiere Xcode Metal Toolchain), que activan la ruta "Lightning MTP".
- Throughput medido: 175,4 tok/s de mediana con kernels nativos, 138,8 tok/s sin MTP.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Qwen4-35B-A3B-Uncensored-oQ4e-mtp) | 56,8B totales (MoE) | no disponible | 9/9 en benchmark interno, 164,6 tok/s, 57,8 s total | Apache 2.0 | MLX, oMLX v0.8.5 |
| Qwen3.8-27B uncensored (RVN) GGUF Q5_K_M + DFlash2 | no disponible | no disponible | 9/9 en benchmark interno, 55,6 tok/s, 268,0 s total | no disponible | llama.cpp |
| Qwen/Qwen4-35B-A3B (original) | 35B-A3B (nomenclatura) | no disponible | no disponible | Apache 2.0 | safetensors, múltiples runtimes |
| OpenUncensored/Qwen4-35B-A3B-Uncensored (BF16 base) | igual que el original | no disponible | no disponible | Apache 2.0 | BF16, 113,6 GB |

## Limitaciones y advertencias

- Modelo abliterated: responde a peticiones que el original declina. El autor advierte explícitamente de no desplegarlo ante usuarios finales sin salvaguardas propias.
- La cuantización a 4 bits de los expertos editados podría debilitar la abliteración, según advierte la model card del modelo de origen. El autor no lo ha descartado con una muestra amplia (solo dos probes de rechazo dedicados).
- Riesgo de alucinación no evaluado en la información disponible.
- En una respuesta aparecieron dos palabras en caracteres simplificados ("经典", "实战") dentro de un texto en chino tradicional; el control de variante lingüística no es perfecto.
- Contexto máximo no documentado; no se debe asumir una ventana larga sin verificarla.
- Licencia Apache 2.0 permite uso comercial, pero el autor remite a la licencia de Qwen y a la legalidad aplicable; el uso de un modelo sin rechazos puede conllevar responsabilidad legal según la jurisdicción.
- Solo probado con oMLX v0.8.5; no hay garantías con mlx-lm, mlx-vlm ni otros runtimes.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código Python del repositorio; riesgo de seguridad en entornos no confiables.
- Sin datos de benchmarks estándar publicados; el benchmark interno es de 9 casos y no es representativo de capacidades generales.
- El repositorio tiene 0 descargas y 1 like en el momento de la ficha, lo que indica poca validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/dsif2012/Qwen4-35B-A3B-Uncensored-oQ4e-mtp
- Modelo base (uncensored): https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Repositorio oMLX: https://github.com/jundot/omlx
