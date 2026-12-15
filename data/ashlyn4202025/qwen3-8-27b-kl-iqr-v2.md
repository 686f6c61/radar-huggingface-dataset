# Ashlyn4202025/qwen3.8-27b-kl-iqr-v2

## Resumen

`Ashlyn4202025/qwen3.8-27b-kl-iqr-v2` es un conjunto de cuantizaciones de tipo contenedor propietario (formato `.rad`) del modelo base `Qwen/Qwen3.8-27B`, publicado por el usuario Ashlyn4202025 como entrada para el reto de cuantización del motor de inferencia open source Radiance. No es un modelo entrenado desde cero ni un ajuste fino: es una familia de tres variantes cuantizadas (Nano, Tiny y Small) que comprimen los pesos del modelo base a 3, 4 y 5,5 bits por peso respectivamente, con activaciones en int8 en todas las operaciones GEMM.

La relevancia de esta publicación es específica de plataforma: está orientada a GPUs AMD RDNA4 (gfx1201) mediante ROCm, con decodificación de pesos en su forma almacenada y soporte para tensor parallelism de dos tarjetas. El repositorio incluye además una imagen Docker del motor Radiance (`radiance-1.15.1-q38-v2entry2`) compilada desde una rama concreta que sí puede leer estos contenedores; las versiones estables de Radiance no los interpretan.

El tamaño del repositorio es de 64,7 GB, coherente con los tres contenedores más la imagen. La licencia declarada es Apache 2.0, heredada del modelo base. No hay pipeline declarado ni idiomas especificados en los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (modelo base Qwen3.8-27B) |
| Parametros totales | 27B (segun el identificador del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (valor usado en el comando de ejemplo `--max-model-len 262144`) |
| Tipos de cuantizacion | int8 en activaciones (todas las GEMM); pesos a 2,9989 / 3,9991 / 5,4988 bits por peso en las variantes Nano / Tiny / Small |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | contenedores `.rad` propietarios del motor Radiance (no safetensors ni GGUF) |

Detalle de las variantes incluidas:

| Clase | Etiqueta | Archivo | Bits por peso | Tamano (bytes) | SHA-256 |
|---|---|---|---|---|---|
| Nano | KL-IQR-V2-3.00 | `qwen3.8-27b-kl-v2-nano.rad` | 2,9989 | 11.014.828.032 | `b9cf85db21346e4927c6ae01ddd43bf84b9dbe8b45edb2113e615e4f3a31fd0a` |
| Tiny | KL-IQR-V2-4.00 | `qwen3.8-27b-kl-v2-tiny.rad` | 3,9991 | 14.377.656.320 | `cc0d548d33acd4bdc1319c116402b57627733dafeb021d8e82a893540f51256c` |
| Small | KL-IQR-V2-5.50 | `qwen3.8-27b-kl-v2-small.rad` | 5,4988 | 19.420.073.984 | `661509464fff3073e29f7671644fb28267d96a09483e37f2842d27cd4811e2c0` |
| Imagen del motor | | `radiance-1.15.1-q38-v2entry2.tar.zst` | | 248.914.602 | `53685dca01bb4ccda925708e16184a9cbd00eafe741f9fc0590259114643db9c` |
| Imagen anterior (sustituida) | | `radiance-1.15.1-q38-v2entry.tar.zst` | | 248.863.919 | `637b60342617c11b8515d53838c32790e50c00ccab1d554c5604574d1df4309a` |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde al modelo base `Qwen/Qwen3.8-27B`, cuyos detalles internos (número de capas, atención, SSM, etc.) no se documentan en la información proporcionada. La model card sí menciona módulos concretos que aparecen en el esquema de cuantización: `ffn_gate_up`, `ffn_down`, `ssm_out` y las proyecciones de atención, lo que indica la presencia de capas de tipo SSM o delta net además de atención estándar en el modelo base.

El proceso de cuantización es de tipo post-entrenamiento con calibración: las variantes Nano y Tiny contienen escalas por fila y pesos de normalización entrenados contra el modelo en bf16 sobre el split de calibración del reto, con los códigos congelados. Nano entrena aproximadamente 4,6 millones de números y Tiny 1,2 millones. Small no contiene ningún valor entrenado. No se especifica el número de tokens de calibración ni la composición del dataset, ni si el modelo base recibió RLHF, DPO u otro tipo de ajuste.

La variante Small fue reemplazada el 24 de noviembre de 2026: los pesos son idénticos byte a byte, pero cambió la codificación de activaciones. Ahora aplica una pasada int8 en `ffn_gate_up`, la proyección de entrada de la delta net y las proyecciones de atención, y en `ffn_down` y `ssm_out` usa int8 más una segunda pasada de cuatro bits. El resultado es una reducción de aproximadamente un tercio del tiempo de prefill para bloques de 2.048 tokens, a cambio de cierta pérdida de precisión. La versión anterior está en la revisión `9029b420bd2d` del repositorio.

## Capacidades

Las capacidades heredadas del modelo base no se detallan en la información proporcionada. A partir de los datos disponibles solo puede afirmarse lo siguiente:

- Inferencia de modelos de lenguaje en el motor Radiance sobre GPUs AMD RDNA4 (gfx1201) con ROCm.
- Soporte de tensor parallelism de dos tarjetas (`--tp 2`) con comunicación exacta (`--tp-wire exact`).
- Caché KV en bf16 (`--kv-cache-dtype bf16`).
- Ventana de contexto configurable hasta 262.144 tokens (`--max-model-len 262144`) y hasta 16 secuencias concurrentes (`--max-num-seqs 16`) en el ejemplo de ejecución.
- Evaluación de divergencia KL frente a un modelo de referencia mediante `--kld-ref DIR --kld-out report.json`, tal como exige el reto de cuantización.
- Capacidades de generación de texto, razonamiento, código, tool calling, agentes o multilingüismo: no disponibles en la información proporcionada.

## Casos de uso

- Evaluación de cuantizaciones en GPUs AMD: el repositorio sirve para reproducir la entrada del reto Radiance y medir la divergencia KL de cada variante frente al modelo bf16 de referencia con `--kld-ref` y `--kld-out`. Es adecuado porque incluye los tres contenedores con SHA-256 verificable y la imagen exacta del motor.
- Servicio de inferencia con contexto largo en dos tarjetas RDNA4: con `--max-model-len 262144` y `--max-num-seqs 16`, las variantes Tiny y Small permiten atender hasta 16 peticiones concurrentes sobre una ventana de 256K tokens, útil para resumen y análisis de documentos extensos en hardware AMD de gama media.
- Despliegue en contenedor reproducible: la imagen `perire2019/radiance:1.15.1-q38-v2entry2` fija las versiones del motor y del formato, lo que permite integrar el modelo en un pipeline de CI con resultados deterministas siempre que se use el mismo commit del motor.
- Investigación sobre cuantización de precisión mixta: la comparación entre Nano (3 bits), Tiny (4 bits) y Small (5,5 bits) con activaciones int8 permite estudiar la relación entre bits por peso y calidad de generación en un modelo de 27B.
- Benchmarking de prefill y throughput en RDNA4: el cambio documentado en Small (una pasada int8 frente a dos en `ffn_down` y `ssm_out`) ofrece un punto de partida para medir el efecto de la codificación de activaciones en el tiempo de prefill de bloques de 2.048 tokens.
- Ajuste de escalas por fila con códigos congelados: el hecho de que Nano y Tiny entrenen solo escalas y pesos de normalización (4,6 M y 1,2 M de valores) sirve como caso práctico de calibración ligera para cuantización post-entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los únicos datos de rendimiento mencionados son cualitativos y parciales: en la variante Small, el cambio de codificación de activaciones reduce aproximadamente un tercio el tiempo de prefill para bloques de 2.048 tokens. No se indica la precisión resultante ni el throughput en tokens por segundo.

## Requisitos de hardware

- GPU: AMD RDNA4 (gfx1201) con ROCm, dos tarjetas en configuración de tensor parallelism (`--tp 2`).
- VRAM estimada: no disponible de forma explícita; el tamaño de los contenedores de pesos es de 11,0 GB (Nano), 14,4 GB (Tiny) y 19,4 GB (Small), a lo que hay que sumar la caché KV en bf16 y el reparto entre dos tarjetas.
- GPU recomendadas: no disponibles en la información proporcionada; el autor solo especifica RDNA4 (gfx1201) con dos tarjetas.
- Compatibilidad con GPU de consumo: no confirmada; el requisito de dos tarjetas RDNA4 y ROCm excluye de facto cualquier despliegue en NVIDIA o en GPUs AMD de generaciones anteriores sin adaptación.
- Opciones de despliegue: únicamente el motor Radiance, mediante la imagen Docker `perire2019/radiance:1.15.1-q38-v2entry2` cargada con `docker load` desde `radiance-1.15.1-q38-v2entry2.tar.zst`. Las versiones estables de Radiance no leen estos contenedores. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se indica la reducción de aproximadamente un tercio en el prefill de bloques de 2.048 tokens en Small respecto a la versión anterior.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Ashlyn4202025/qwen3.8-27b-kl-iqr-v2` | 27B (base) | 262.144 tokens | contenedores `.rad` a 3 / 4 / 5,5 bits, activaciones int8 | Apache 2.0 | Hugging Face, requiere imagen Radiance concreta |
| `Qwen/Qwen3.8-27B` (modelo base) | 27B | no disponible | bf16 | Apache 2.0 | Hugging Face |
| `Ashlyn4202025/qwen3.8-27b-kl-iqr-nano` (V1) | 27B (base) | no disponible | contenedores `.rad` V1 | Apache 2.0 | Hugging Face |
| `Ashlyn4202025/qwen3.8-27b-kl-iqr-tiny` (V1) | 27B (base) | no disponible | contenedores `.rad` V1 | Apache 2.0 | Hugging Face |
| `Ashlyn4202025/qwen3.8-27b-kl-iqr-small` (V1) | 27B (base) | no disponible | contenedores `.rad` V1 | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativos entre estas versiones ni con cuantizaciones estándar (GGUF, AWQ, GPTQ) del mismo modelo base.

## Limitaciones y advertencias

- Formato propietario: los pesos están en contenedores `.rad` que solo lee la rama concreta del motor Radiance incluida en la imagen; las versiones estables no los interpretan. Esto impide usar herramientas estándar como llama.cpp, vLLM o transformers.
- Dependencia de hardware: requiere AMD RDNA4 (gfx1201) con ROCm y dos tarjetas en tensor parallelism; no hay soporte declarado para NVIDIA ni para otras generaciones de AMD.
- Precisión no cuantificada: no se publican métricas de perplejidad, divergencia KL ni resultados de benchmarks para ninguna de las tres variantes, por lo que el impacto real de la cuantización a 3, 4 y 5,5 bits es desconocido.
- Cambio de comportamiento en Small: la revisión del 24 de noviembre de 2026 reduce el prefill en aproximadamente un tercio a cambio de precisión; la versión anterior está en la revisión `9029b420bd2d` y requiere la imagen antigua.
- Idiomas y sesgos: no se especifican idiomas soportados ni sesgos conocidos; al ser una cuantización del modelo base, hereda los sesgos y riesgos de alucinación de este, que no se documentan.
- Licencia: Apache 2.0, lo que permite uso comercial, pero sujeta a las condiciones del modelo base `Qwen/Qwen3.8-27B`, que no se detallan en la información proporcionada.
- Madurez: el repositorio tiene 0 descargas y 0 likes, y el autor lo describe como una entrada de pull request para un reto de cuantización, no como un artefacto con soporte de producción.
- Sin pipeline declarado ni idiomas en los metadatos de Hugging Face, lo que limita la integración automática con herramientas del ecosistema.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Ashlyn4202025/qwen3.8-27b-kl-iqr-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Motor Radiance: https://codeberg.org/StillDeadcode/radiance
- Pull request de la entrada: https://codeberg.org/StillDeadcode/radiance/pulls/364
- Variante V1 Nano: https://huggingface.co/Ashlyn4202025/qwen3.8-27b-kl-iqr-nano
- Variante V1 Tiny: https://huggingface.co/Ashlyn4202025/qwen3.8-27b-kl-iqr-tiny
- Variante V1 Small: https://huggingface.co/Ashlyn4202025/qwen3.8-27b-kl-iqr-small
