# kusuriya-labs/Hy4-flash-EXL3-INT8

## Resumen

Hy4-flash-EXL3-INT8 es una distribución unificada de pesos cuantizados del modelo base tencent/Hy4-flash, publicada por kusuriya-labs para su motor de inferencia propio, shelf. No se trata de un modelo nuevo, sino de un conjunto de artefactos de cuantización EXL3-INT8 (variantes de 4 bpw y 3.5 bpw), una tabla Engram Ngram4 comprimida y un drafter DFly2 para decodificación especulativa, todo empaquetado en un único repositorio de Hugging Face con ramas Git separadas (`--revision`).

El modelo base es Hy4-flash de Tencent, un transformer de gran tamaño orientado a generación de texto con soporte para inglés, chino y japonés. La contribución de kusuriya-labs es la compresión del cuerpo del modelo a una media de 4.0358 bpw (recomendada) o 3.5358 bpw (experimental), protegiendo las capas `self_attn` y `shared_experts` a 5 bits y el LM head a 6 bits, con el objetivo de reducir el espacio en disco y la VRAM necesarios para desplegar el modelo en hardware AMD ROCm (se cita 4× R9700 con TP=4).

Es relevante ahora porque demuestra un flujo de cuantización agresiva combinado con decodificación especulativa (DFly2) sobre hardware AMD, reportando velocidades de 42.9 a 129.0 tok/s en autoregresivo y hasta 108.7 tok/s con DFly2 en la variante de 4 bpw. La contrapartida es que los pesos no son cargables por Transformers, vLLM ni ExLlamaV3 estándar: requieren el motor shelf.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base tencent/Hy4-flash); pesos cuantizados EXL3-INT8 para el motor shelf |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3-INT8; cuerpo a 4 bpw (recomendado, media decoder 4.0358 bpw) o 3.5 bpw (experimental, media 3.5358 bpw); `self_attn` y `shared_experts` a 5 bits; LM head a 6 bits; Engram en FP8 E4M3 y tabla Ngram4 con codec `lloyd-row-f16` |
| Idiomas soportados | en, zh, ja |
| Licencia | Tencent Hy License 1.0 (no Apache 2.0); incluye cláusula MaaS en el artículo 10 |
| Formato de pesos | EXL3-INT8 (ramas `4bpw` y `3.5bpw`); tabla Engram `ngram-q` v1 (rama `engram-ngram4`); drafter EXL3-INT8 4 bpw (rama `dfly-4bpw`); no compatible con safetensors estándar ni GGUF |

## Arquitectura y entrenamiento

El repositorio no documenta el entrenamiento del modelo base, sino el proceso de cuantización y los artefactos derivados. El cuerpo del modelo se cuantiza con EXL3-INT8 usando el multiplicador `mul1 = 0x00DCD12D`, con protección selectiva a 5 bits de las 252 capas `self_attn` y las 123 capas `shared_experts`, y el LM head a 6 bits. La variante experimental de 3.5 bpw mezcla expertos de 3 y 4 bits manteniendo la misma protección. El tamaño del cuerpo es de 134.25 GiB (4 bpw) y 125.24 GiB (3.5 bpw).

La tabla Engram Ngram4 se comprime con el perfil `ngram4` y el codec `lloyd-row-f16`, abarcando 4 capas × 16 cabezas = 64 tablas, con un tamaño de 30.73 GiB y un error L2 relativo medio de 0.0891 (máximo 0.0902). El drafter DFly2 (`dfly-4bpw`) ocupa 0.40 GiB, usa 5 tokens especulativos y toma como capas objetivo `[25, 29, 33, 37, 41]`; en las pruebas reporta una tasa de aceptación media de 0.521 sobre prompts reales. La innovación destacable es la combinación de cuantización de bajo bit con decodificación especulativa y tablas Engram en un mismo pipeline, todo orquestado por shelf.

## Capacidades

- Generación de texto en inglés, chino y japonés.
- Razonamiento y matemáticas: la model card reporta GSM8K 6/8 en la variante 4 bpw y 5/8 en la 3.5 bpw.
- Generación y compleción de código: se menciona la resolución de fallos en compleción de C++ de contexto largo con la variante 4 bpw.
- Decodificación especulativa mediante el drafter DFly2 integrado.
- Uso de tablas Engram Ngram4 para recuperación de n-gramas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Despliegue de inferencia en clúster AMD ROCm: el repositorio está pensado para ejecutarse con shelf sobre 4× Radeon R9700 con TP=4, lo que permite servir el modelo en hardware no NVIDIA con las velocidades reportadas (42.9-129.0 tok/s en AR).
- Generación de código asistida en local: la variante 4 bpw corrige los fallos de compleción de C++ de contexto largo, lo que la hace adecuada para autocompletado en entornos de desarrollo con privacidad de datos.
- Razonamiento matemático de nivel básico: con GSM8K 6/8, puede emplearse en tareas de aritmética y problemas de varios pasos donde no se requiera precisión máxima.
- Atención multilingüe en inglés, chino y japonés: útil para soporte o documentación en esos tres idiomas sin necesidad de modelos separados.
- Aceleración de servicios de chat con decodificación especulativa: el drafter DFly2 eleva el throughput hasta 108.7 tok/s (4 bpw), lo que reduce la latencia percibida en conversaciones interactivas.
- Investigación en cuantización extrema: las dos variantes (4 bpw y 3.5 bpw) permiten comparar el impacto de la compresión en calidad (GSM8K 6/8 frente a 5/8) y en velocidad.
- Recuperación de n-gramas con Engram: la tabla Ngram4 puede usarse en pipelines que requieran memorización de secuencias frecuentes con un error L2 controlado.

## Benchmarks y rendimiento

| Metrica | 4bpw (recomendado) | 3.5bpw (experimental) |
|---|---|---|
| GSM8K | 6/8 | 5/8 |
| Autoregresivo (tok/s) | 42.9 - 129.0 | 43.1 - 129.4 |
| DFly2 (tok/s) | 108.7 | 109.0 - 146.4 |
| Aceptación media DFly2 | 0.521 | no disponible |
| Error L2 Engram (medio / max) | 0.0891 / 0.0902 | no disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el cuerpo de 4 bpw ocupa 134.25 GiB y el de 3.5 bpw 125.24 GiB; sumando Engram (30.73 GiB) y drafter (0.40 GiB), el despliegue completo supera los 165 GiB de almacenamiento de pesos.
- GPU recomendadas: la model card cita 4× AMD Radeon R9700 con EP=1 y TP=4 sobre ROCm como configuración de referencia.
- GPU de consumo: no cabe en una sola GPU de consumo; requiere un clúster multi-GPU.
- Opciones de despliegue: exclusivamente el motor shelf (`shelf-server`) con `--model-dir`, `--engram-dir`, `--dfly-dir` y `--placement`; no es cargable por Transformers, vLLM ni ExLlamaV3 estándar.
- Latencia y throughput: 42.9-129.0 tok/s en autoregresivo y 108.7 tok/s con DFly2 en la variante 4 bpw sobre 4× R9700.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Motor |
|---|---|---|---|---|---|
| Hy4-flash-EXL3-INT8 (este) | no disponible | no disponible | EXL3-INT8 4/3.5 bpw | Tencent Hy License 1.0 | shelf |
| tencent/Hy4-flash (base) | no disponible | no disponible | pesos originales | Tencent Hy License 1.0 | Transformers / vLLM |
| Otras cuantizaciones EXL3 del mismo base | no disponible | no disponible | EXL3 | Tencent Hy License 1.0 | ExLlamaV3 / shelf |

No se dispone de datos de rendimiento de las alternativas en la información proporcionada; la comparación se limita a formato, licencia y motor de ejecución.

## Limitaciones y advertencias

- No es cargable por Transformers, vLLM ni ExLlamaV3 estándar; requiere el motor shelf y sus opciones específicas.
- La licencia Tencent Hy License 1.0 no es Apache 2.0; impone condiciones de redistribución y una cláusula MaaS en el artículo 10 que afecta al uso comercial como servicio.
- La cuantización a 3.5 bpw degrada la calidad (GSM8K 5/8 frente a 6/8) y se etiqueta como experimental.
- La tabla Engram introduce un error L2 relativo medio de 0.0891, lo que puede afectar a la fidelidad en tareas de recuperación de n-gramas.
- Solo se declaran los idiomas inglés, chino y japonés; el rendimiento en castellano no está documentado.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- El despliegue requiere separar los artefactos en directorios distintos y verificar los checksums (`SHA256SUMS.ngram4.txt`); una mala configuración impide la carga.
- El repositorio tiene un tamaño de 249.2 GB y muy pocas descargas (9), lo que limita la validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kusuriya-labs/Hy4-flash-EXL3-INT8
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Motor shelf: https://github.com/kusuriya-labs/shelf
- Documentación de shelf para Hy4-flash: https://github.com/kusuriya-labs/shelf/blob/main/docs/user/hy4_flash.md
- Licencia: LICENSE dentro del repositorio (Tencent Hy License 1.0)
