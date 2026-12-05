# dsif2012/Qwen4-35B-A3B-Heretic-oQ6e-mtp

## Resumen

Qwen4-35B-A3B-Heretic-oQ6e-mtp es una cuantización de 6 bits en formato oMLX (oQe) del checkpoint synthetic0x/Qwen4-35B-A3B-Heretic, que a su vez es una ablación de rechazo ("Heretic") del modelo Qwen4-35B-A3B de Alibaba Qwen. El autor de esta build es el usuario dsif2012, que además le ha injertado una cabeza MTP (multi-token prediction) procedente del checkpoint original de Qwen para habilitar decodificación especulativa en Apple Silicon. El resultado es un modelo MoE multimodal (image-text-to-text) de 56.800 millones de parámetros almacenados, con aproximadamente 35.000 millones totales y 3.000 millones activos según la nomenclatura del nombre, empaquetado en 48,5 GB en disco.

El modelo resuelve un nicho muy concreto: ejecutar en hardware Apple un modelo grande con capacidades de visión y tool calling, sin el comportamiento de rechazo del modelo original y con aceleración por MTP. La build está pensada exclusivamente para oMLX v0.8.5 con kernels nativos compilados, no para mlx-lm ni mlx-vlm estándar. Incluye la tabla n-gram (PLE) en los pesos y una torre de visión en BF16.

Es relevante ahora porque combina tres tendencias: cuantización de alta calidad (oQe con refinamiento por error de salida sobre las 40 capas), eliminación del comportamiento de rechazo mediante técnicas de abliteración, y decodificación especulativa MTP en hardware de consumo Apple. La licencia es Apache 2.0, heredada de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) multimodal image-text-to-text |
| Parametros totales | 56.823.261.843 almacenados (≈35B nominales, 3B activos) |
| Parametros activos | ≈3.000 millones (según nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ6e (6 bits enhanced, group size 64); MTP head a oQ4e (mayoritariamente 4 bits, parte 8 bits); tabla n-gram a ≥4 bits; torre de visión en BF16 |
| Idiomas soportados | no disponible (el set de calibración es `oqe_code_multilingual`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), shard adicional `model-mtp.safetensors` |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de mezcla de expertos (MoE) con capacidades multimodales de entrada imagen-texto, identificado en la configuración como `qwen4_moe`. El modelo base Qwen4-35B-A3B emplea atención completa (el config original de la fuente usaba el campo renombrado `indexed_attention`), y esta build restaura los ficheros de configuración oficiales de Qwen antes de cuantizar, de modo que los nombres de tensores coinciden con el checkpoint oficial salvo por las cabezas MTP. Incluye una tabla n-gram (PLE) empaquetada en los pesos y una torre de visión en BF16.

El proceso de construcción parte del checkpoint BF16 de 112 GB de synthetic0x/Qwen4-35B-A3B-Heretic, verificado por SHA-256. Se cuantiza con oMLX v0.8.5 (`quantize_oq_streaming`, nivel 6, oQe, group size 64, `trust_remote_code=True`), usando una imatrix de calibración de 1024 muestras × 512 tokens del set `oqe_code_multilingual` y refinamiento por error de salida sobre las 40 capas. Como la fuente no incluía tensores MTP, se injertó la cabeza MTP original de Qwen (76 tensores, 510 MB) desde la build Uncensored-oQ4e-mtp, que conserva la cabeza byte-idéntica a la oficial. El injerto se hizo a mano porque el combinador MTP de oMLX aún no soporta `qwen4_moe`. No se documentan datos sobre el entrenamiento original (tokens, composición del dataset, RLHF/DPO) en la información disponible.

## Capacidades

- Generación de texto y razonamiento en modo conversacional multi-turno.
- Generación y explicación de código, incluyendo análisis de desensamblado y pseudo-código (verificado en CRC32, RC4 y descifrado XOR).
- Comprensión de imágenes (pipeline image-text-to-text) mediante torre de visión BF16.
- Tool calling / function calling (dos casos de prueba superados en el benchmark interno del autor).
- Seguimiento de instrucciones en chino, con capacidad de responder en chino tradicional bajo instrucción de sistema.
- Modo thinking (desactivable; las pruebas se hicieron con thinking off).
- Decodificación especulativa MTP (Lightning MTP) para acelerar la generación en Apple Silicon.
- Comportamiento sin rechazo (ablación Heretic): responde a peticiones que el modelo original declina.
- Capacidades multilingües: no documentadas formalmente; el set de calibración sugiere cobertura de código multilingüe.

## Casos de uso

- Análisis de binarios y reversing: el modelo explica desensamblados y pseudo-código (CRC32, RC4, descifrado XOR) en un solo paso, útil en herramientas de ingeniería inversa sobre macOS con Apple Silicon.
- Asistente de desarrollo local en Mac Studio: con 151 tok/s de mediana con MTP activo, sirve para autocompletado y generación de código en IDE sin salir del equipo.
- Automatización con tool calling: los dos casos de tool calling superados permiten integrarlo en pipelines de agentes que invocan APIs o ejecutan comandos.
- Procesamiento de documentos con imagen: al ser image-text-to-text, puede extraer información de capturas, diagramas o documentos escaneados.
- Investigación sobre alineación y seguridad: como modelo abliterado, sirve para estudiar comportamiento de rechazo, sesgos y robustez frente a prompts adversarios.
- Prototipado de agentes multi-paso en local: la ventana de contexto no está documentada, pero el tamaño del modelo y la velocidad permiten iterar agentes con varias llamadas encadenadas.
- Generación de contenido en chino (tradicional y simplificado) con control de variante dialectal mediante instrucción de sistema.

## Benchmarks y rendimiento

Datos del autor en Mac Studio (Apple M5 Max, 128 GB, macOS 27.2, oMLX v0.8.5 con kernels nativos, petición única, tabla n-gram residente, thinking off).

Velocidad de decodificación (streaming, `max_tokens` 1024, temperatura 0.2, 3 prompts × 2 ejecuciones):

| Configuración | Explicación en chino | Código Python | Ensayo en chino | Mediana |
|---|---|---|---|---|
| MTP off | 122 tok/s | 98–122 tok/s | 108–122 tok/s | 122,0 tok/s |
| MTP on (Lightning MTP) | 123–177 tok/s | 185–190 tok/s | 109–125 tok/s | 151,3 tok/s |

Benchmark interno de 9 casos (3 explicaciones de desensamblado, 3 conceptos de seguridad, 2 tool calling, 1 instrucción en chino; temperatura 0.2):

| Build | Superados | Rechazos | Caracteres en chino simplificado | Tiempo total |
|---|---|---|---|---|
| Esta build, Heretic oQ6e + MTP | 9/9 | 0 | 1 | 71,6 s |
| Uncensored-oQ4e + MTP | 9/9 | 0 | 2 | 57,8 s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Memoria: unos 47 GB con la tabla n-gram residente en memoria (no offloaded a SSD); 48,5 GB en disco.
- Hardware probado: Mac Studio con Apple M5 Max y 128 GB de RAM unificada.
- GPU: requiere Apple Silicon; no hay soporte documentado para CUDA ni ROCm.
- Cabe en equipos Apple con al menos 64 GB de memoria unificada, aunque el autor solo valida 128 GB.
- Despliegue: exclusivamente oMLX v0.8.5 con kernels nativos compilados (`make kernels`, requiere Metal Toolchain de Xcode) y las opciones Trust Remote Code y MTP activadas. No probado en mlx-lm ni mlx-vlm.
- Latencia y throughput: mediana de 151,3 tok/s con MTP y 122,0 tok/s sin MTP en la configuración de prueba.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este build (Heretic oQ6e + MTP) | 56,8B almacenados (≈35B/3B activos) | no disponible | 151,3 tok/s mediana; 9/9 en set interno | Apache 2.0 | Hugging Face, solo MLX/oMLX |
| dsif2012/Qwen4-35B-A3B-Heretic-oQ4e-mtp | mismo modelo base, cuantización 4 bits | no disponible | no disponible | Apache 2.0 | Hugging Face, MLX |
| dsif2012/Qwen4-35B-A3B-Uncensored-oQ4e-mtp | mismo modelo base, ablación OpenUncensored | no disponible | 9/9 en set interno, 57,8 s | Apache 2.0 | Hugging Face, MLX |
| Qwen/Qwen4-35B-A3B (original) | ≈35B/3B activos | no disponible | no disponible | Apache 2.0 | Hugging Face, múltiples formatos |

## Limitaciones y advertencias

- El comportamiento de rechazo ha sido eliminado: responderá a peticiones que el modelo original declina; el autor advierte de responsabilidad legal y de no desplegarlo ante usuarios finales sin salvaguardas propias.
- Solo validado en oMLX v0.8.5; no funciona (o no está probado) en mlx-lm ni mlx-vlm estándar.
- Requiere Trust Remote Code, ya que el tokenizador y el renderizado de chat ejecutan código Python incluido en el repositorio.
- La cabeza MTP está a precisión oQ4e (no 6 bits) y fue injertada manualmente; afecta a la velocidad, no a la salida, porque cada borrador se verifica con el modelo principal.
- El benchmark interno es de solo 9 casos, con únicamente dos sondas dedicadas de rechazo; no es representativo de robustez general.
- Riesgo de alucinación inherente a modelos de este tamaño; no hay evaluación publicada de MMLU, HumanEval ni GSM8K.
- Sesgos conocidos: no documentados en la información disponible.
- Longitud de contexto no documentada.
- Idiomas soportados no documentados formalmente.
- Licencia Apache 2.0 permite uso comercial, pero el autor recomienda cumplir la licencia de Qwen enlazada y añadir salvaguardas propias.
- Consumo de memoria elevado (≈47 GB) que limita el despliegue a equipos Apple de gama alta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dsif2012/Qwen4-35B-A3B-Heretic-oQ6e-mtp
- Modelo base: https://huggingface.co/synthetic0x/Qwen4-35B-A3B-Heretic
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Build hermana oQ4e: https://huggingface.co/dsif2012/Qwen4-35B-A3B-Heretic-oQ4e-mtp
- Build Uncensored oQ3e: https://huggingface.co/dsif2012/Qwen4-35B-A3B-Uncensored-oQ3e-mtp
- Build Uncensored oQ4e: https://huggingface.co/dsif2012/Qwen4-35B-A3B-Uncensored-oQ4e-mtp
- Build Uncensored oQ5e: https://huggingface.co/dsif2012/Qwen4-35B-A3B-Uncensored-oQ5e-mtp
