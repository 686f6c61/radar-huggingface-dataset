# Jlfn/Qwen4-35B-A3B-Astra-Max-GGUF

## Resumen

Qwen4-35B-A3B-Astra-Max-GGUF es una cuantización IQ3_S en formato GGUF para llama.cpp de un modelo MoE derivado de Qwen4-35B-A3B, publicada por el usuario Jlfn. Sobre el checkpoint base `ukisai/Swift-Qwen4-35B-A3B` (ya cuantizado en IQ3_S con el método GSQ-RCO) se han fusionado estáticamente cuatro adaptadores LoRA —Fable-5 Coding Distill a escala 1.0, Pi-Agent v4 a 0.5, MemoryCitation M6 a 0.45 y un adaptador de ajuste de comportamiento a 1.0— mediante la técnica TSV-M de fusión ortogonal, parcheando 250 tensores objetivo y recuantizando 74 tensores K/IQ con DAQ-Q8_0.

El modelo tiene 35.896.231.808 parámetros totales en arquitectura MoE (`qwen4exp`) y se distribuye como un conjunto de ficheros: un backbone IQ3_S de 16,6 GB, una tabla PLE (engram) Q8_0 de 21,8 GB, un proyector de visión BF16 de 903 MB y un drafter DFlash2 Q8 de 431 MB para decodificación especulativa. La relevancia práctica está en que, con el fork adecuado de llama.cpp y caché K/V NVFP4, el conjunto cabe en una GPU de consumo de 12 GB con contexto de 128K, alcanzando 2.768 tok/s de prefill en caliente y 211 tok/s en decodificación de código corto.

La licencia es Apache 2.0 y los idiomas declarados son inglés y chino, aunque las pruebas cualitativas del autor incluyen prompts en chino tradicional y japonés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE transformer (`qwen4exp` en llama.cpp), con tabla PLE/engram separada y proyector de visión |
| Parámetros totales | 35.896.231.808 |
| Parámetros activos | 3B (según la denominación A3B; no se detalla el desglose en la información disponible) |
| Longitud de contexto | Hasta 128K medidos en el perfil de 12 GB (perfil alternativo de 32K) |
| Tipos de cuantización | IQ3_S (backbone), Q8_0 (tabla PLE y drafter DFlash2), BF16 (proyector de visión), NVFP4 o Q8_0 para caché K/V |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); ficheros auxiliares: tabla ngram Q8_0, mmproj BF16, drafter Q8 |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos (MoE) con arquitectura `qwen4exp`, que en el fork de llama.cpp de JLFN incluye soporte para una tabla PLE (engram) alojada en host, caché K/V en NVFP4 y decodificación especulativa DFlash2. El backbone publicado es un IQ3_S (`general.file_type` 26) derivado del shard 1 de `Swift-Qwen4-35B-A3B-GSQ-RCO-IQ3_S`, con 911 tensores y 16.613.949.664 bytes.

El entrenamiento posterior consiste en la fusión estática de cuatro LoRA sobre 250 tensores objetivo mediante TSV-M (fusión ortogonal con damping que preserva la arquitectura: 0.20 en salida de expertos compartidos, 0.65 en QSA y 0.25 en la puerta GDN). Los deltas se aplican directamente en los pesos, con un cambio relativo medio de 2,4045 % (`mean ||dW||/||W||` = 0,024045) y un coseno medio de delta de 0,8651. Los tensores de expertos enrutados en IQ3_S no se modifican y no se requiere pasar `--lora` en tiempo de ejecución. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en el material proporcionado.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento y código: las pruebas del autor validan ejecución de un prompt de código (`merge_intervals` con tres comprobaciones unitarias) y generación de JSON estructurado con claves `action`, `path` y `reason`.
- Soporte de agentes: el adaptador Pi-Agent v4 está fusionado en los pesos.
- Citación honesta: dos pruebas verifican que el modelo no fabrica URLs/DOI de arXiv para un artículo inexistente ni adivina valores de ficheros no adjuntos.
- Capacidades de memoria y citación: adaptador MemoryCitation M6 fusionado.
- Visión: el paquete incluye un proyector BF16 (`mmproj-Qwen4-35B-A3B-BF16.gguf`), lo que habilita entrada multimodal de imagen.
- Decodificación especulativa: drafter DFlash2 Q8 con `n_max` 7, `p_min` 0.5 y corte acumulado 0.30, con aceptación del 77,86 % en código y 64,71 % en prosa.
- Multilingüe limitado: prueba en chino tradicional con 0 caracteres exclusivamente simplificados en 690 caracteres, y prueba en japonés con 2 de 3 kanji solicitados (国 y 駅).
- No se declara soporte explícito de tool calling/function calling en la información disponible, aunque el comportamiento agéntico y la salida JSON estructurada están validados.

## Casos de uso

- Asistente de código en local: con 35,9B parámetros totales y 3B activos, el modelo puede ejecutarse en una RTX 4070 SUPER de 12 GB y generar código a 211 tok/s con decodificación especulativa, lo que lo hace adecuado para autocompletado y generación de funciones en entornos sin conexión.
- Agentes con salida JSON estructurada: la prueba de agente devuelve JSON válido con claves `action`, `path` y `reason`, por lo que puede integrarse en bucles de agente que requieran acciones parseables y deterministas (temperatura 0).
- Sistemas de atención al cliente multilingües (inglés y chino): el contexto de 128K permite conversaciones multi-turno largas con historial extenso; el rendimiento en chino tradicional medido es de 96,69 tok/s.
- Análisis de documentos con visión: el proyector BF16 permite procesar imágenes junto con texto, útil para extracción de información de capturas o documentos escaneados.
- Asistentes con citación verificable: los adaptadores de MemoryCitation y las pruebas de honestidad de citación lo hacen apropiado para tareas donde el modelo debe abstenerse de inventar referencias o valores ausentes.
- Despliegue en estaciones de trabajo con GPU de consumo: con el fork de llama.cpp y caché K/V NVFP4, el perfil de 128K cabe en 12 GB con caché MoE de 6000 MiB, lo que permite prototipado local sin infraestructura de servidor.
- Investigación sobre cuantización y fusión de LoRA: el paquete documenta hashes SHA-256, número de tensores parcheados y métricas de delta, lo que facilita la reproducibilidad de experimentos de fusión ortogonal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor indica explícitamente que no reclama ninguna ejecución de HumanEval para este fichero IQ3_S fusionado.

Se dispone de mediciones de velocidad en una RTX 4070 SUPER de 12 GB (decodificación greedy, 128 tokens, temperatura 0, thinking desactivado):

| Perfil | Prefill 12K frío / caliente | Decodificación código corto | Aceptación código | Decodificación prosa corta | Aceptación prosa |
|---|---:|---:|---:|---:|---:|
| Contexto 128K, ubatch 2048, batch 4096 | 2.671,88 / 2.768,11 tok/s | 211,22 tok/s | 77,86 % | 107,17 tok/s | 64,71 % |
| Contexto 32K, ubatch 4096, batch 4096 | 2.354,88 / 2.978,52 tok/s | 209,01 tok/s | 77,86 % | 108,82 tok/s | 64,71 % |

En ambos perfiles se aceptan 5,43 tokens por paso en código corto y 2,38 en prosa corta. Una sonda posterior a 128K midió prefill de 4K a 2.300,60 tok/s en caliente (1.634,03 en frío), código corto a 208,47 tok/s, prosa corta a 106,62 tok/s y chino tradicional a 96,69 tok/s con 38,06 % de aceptación.

## Requisitos de hardware

- VRAM estimada: el perfil de 128K cabe en 12 GB con caché MoE de 6000 MiB, caché K/V NVFP4 y `ubatch` 2048. Con `ubatch` 4096 se requiere un buffer de cómputo de prompt de 2.347 MiB y se supera la VRAM libre.
- GPU recomendadas: RTX 4070 SUPER 12 GB es la configuración medida. No se proporcionan mediciones para A100, H100 u otras GPU.
- Cabe en GPU de consumo: sí, en una RTX 4070 SUPER de 12 GB con los parámetros indicados.
- Opciones de despliegue: llama.cpp mediante el fork `qwen4-clean` de JLFN (commit `509c22e1387a5d7a7cce968eccd61c749a0f1ec8`), que añade soporte para arquitectura `qwen4exp`, decodificación especulativa DFlash2, ruta host para PLE y caché K/V NVFP4. llama.cpp upstream no carga la arquitectura `qwen4exp`. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: ver tabla de benchmarks. El mayor ahorro individual en la tarjeta de 12 GB proviene de fijar los expertos host mapeados con `GGML_CUDA_REGISTER_HOST=1` (unos 11,9 GiB de 12,2 GiB de mapeo registrados para DMA fijado).

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos en la información proporcionada. El modelo base `ukisai/Swift-Qwen4-35B-A3B` es la referencia directa, pero no se incluyen sus métricas de rendimiento en el material disponible.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Astra-Max-GGUF | 35,9B totales / 3B activos | 128K medidos | Apache 2.0 | Hugging Face (GGUF) |
| ukisai/Swift-Qwen4-35B-A3B | No disponible | No disponible | No disponible | Hugging Face (modelo base) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo requiere un fork específico de llama.cpp (`qwen4-clean`); llama.cpp upstream no carga la arquitectura `qwen4exp`, lo que limita la portabilidad a otros motores de inferencia.
- La cuantización IQ3_S introduce pérdida de precisión frente al modelo original; el autor no publica comparativas de calidad frente al checkpoint sin cuantizar.
- El rendimiento en japonés es parcial: solo 2 de 3 kanji solicitados aparecen en la prueba.
- Los idiomas oficialmente declarados son inglés y chino; el uso en otros idiomas no está validado.
- Riesgo de alucinación: aunque las pruebas de honestidad de citación pasan, no hay evaluación sistemática de alucinaciones a gran escala.
- El perfil de 128K en 12 GB exige configuración concreta (`ubatch` 2048, caché MoE 6000 MiB, NVFP4 K/V); desviarse de estos parámetros puede provocar errores de memoria.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria independiente.
- La licencia Apache 2.0 permite uso comercial, pero los adaptadores LoRA fusionados (Fable-5 Coding Distill, Pi-Agent v4, MemoryCitation M6) podrían tener condiciones propias no detalladas en la información disponible.
- No se han publicado resultados de benchmarks estándar para este fichero fusionado.

## Enlaces

- Hugging Face: https://huggingface.co/Jlfn/Qwen4-35B-A3B-Astra-Max-GGUF
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Fork de llama.cpp: https://github.com/JLFN/llama.cpp/tree/qwen4-clean (commit `509c22e1387a5d7a7cce968eccd61c749a0f1ec8`)
- Ficheros del repositorio: `Qwen4-35B-A3B-Astra-Max-IQ3_S.gguf`, `ngram/Qwen4-35B-A3B-ngram-Q8_0.gguf_file`, `mmproj-Qwen4-35B-A3B-BF16.gguf`, `DFLASH/qwen4-35b-a3b-dflash2-q8.gguf`, `LICENSE`, `NOTICE`, `SHA256SUMS`
