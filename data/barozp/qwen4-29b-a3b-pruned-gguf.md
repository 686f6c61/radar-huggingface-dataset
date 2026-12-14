# barozp/Qwen4-29B-A3B-Pruned-GGUF

## Resumen

Qwen4-29B-A3B-Pruned-GGUF es una cuantización GGUF de 1 bit (IQ1_M) del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario barozp. Se trata de una versión podada a nivel de expertos: de los 256 expertos enrutados por capa del modelo MoE original se conservan 205, lo que elimina el 19,9% de los expertos y deja un total de 29.314.232.192 parámetros. El resultado es un backbone de 9,03 GB pensado para GPUs con 10 GB de VRAM.

La relevancia de esta ficha radica en su estrategia de compresión extrema: combina poda de expertos con cuantización de 1 bit para hacer viable un modelo de arquitectura MoE de gran tamaño en hardware de consumo. Según la model card, la divergencia KL (KLD) respecto al original sin podar es de 0,1968, un 3,3% superior a la del archivo más pequeño de Unsloth (UD-IQ1_S), que ocupa 0,72 GB más, y en MMLU-Pro ambos están dentro del ruido estadístico.

El modelo se distribuye junto a un archivo "engram" (tabla de n-gramas) que no consume VRAM, sino que se mapea desde disco bajo demanda mediante llama.cpp. La licencia es Apache 2.0 y el formato es GGUF, orientado a inferencia con llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) podado; modelo base Qwen4-35B-A3B |
| Parametros totales | 29.314.232.192 (29,31 B) |
| Parametros activos | no disponible (el modelo base es A3B, pero la cifra activa tras la poda no se explicita) |
| Longitud de contexto | 16k y 32k (probados con caché KV q8_0) |
| Tipos de cuantizacion | IQ1_M (1 bit) para el backbone; engram en IQ4_NL (11,52 GB) o Q2_0 (5,77 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer con arquitectura de mezcla de expertos (MoE) que cuenta con 256 expertos enrutados por capa. La operación realizada por barozp no es un reentrenamiento ni un ajuste fino: se trata de un "slicing" de los cuantizados dinámicos GGUF de Unsloth, en el que se eliminan 51 expertos por capa (205 de 256 conservados) y se recorta el router para que coincida. Cada tensor conservado mantiene el tipo de cuantización y los bytes originales de Unsloth; no hay fusión, re-cuantización ni fine-tuning.

La innovación técnica principal es la combinación de poda de expertos con cuantización IQ1_M (1 bit) para reducir el backbone a 9,03 GB, complementada con un archivo "engram" de n-gramas que se carga fuera de la GPU mediante memory-mapping y se invoca con el flag `--ple` en llama.cpp. Según la model card, el uso de imatrix está presente en el proceso de cuantización. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional (pipeline text-generation, tag "conversational").
- Razonamiento y respuesta multi-turno, heredado del modelo base Qwen4-35B-A3B.
- Soporte de contexto de hasta 32k tokens con caché KV q8_0 en GPUs de 10 GB.
- Carga de tabla de n-gramas (engram) para decodificación asistida por n-gramas mediante llama.cpp.
- Compatibilidad con endpoints (tag "endpoints_compatible").
- Capacidades multilingües: no disponible en la información proporcionada.
- Tool calling, function calling, agentes y modos de razonamiento especiales: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en GPUs de consumo de 10 GB: el archivo IQ1_M es el único de la colección estándar (propia o de Unsloth) que cabe en una tarjeta de 10 GB con 16k y 32k de contexto, con un pico de 9.106 MiB y 1.134 MiB libres, lo que permite ejecutar un MoE de gran tamaño en hardware asequible.
- Prototipado e investigación en entornos con VRAM limitada: investigadores que necesiten experimentar con un MoE de ~29B sin acceso a A100/H100 pueden usar este GGUF con llama.cpp y el engram mapeado desde disco.
- Asistentes conversacionales locales: el tag "conversational" y la ventana de 16k–32k permiten gestionar diálogos multi-turno en estaciones de trabajo con GPU de 10 GB.
- Evaluación de técnicas de poda de expertos: sirve como referencia práctica para estudiar el impacto de eliminar el 19,9% de los expertos en calidad (KLD 0,1968) frente a cuantizados sin poda de tamaño similar.
- Inferencia con decodificación asistida por n-gramas: el archivo engram IQ4_NL o Q2_0, cargado con `--ple`, permite acelerar la generación sin consumir VRAM adicional, útil en pipelines de generación de texto de baja latencia en hardware modesto.
- Comparación de formatos y niveles de cuantización: junto a los repos hermanos (31B con 218 expertos, 33B con 230 expertos, versión uncensored y MLX oQ3e para Apple Silicon), permite seleccionar el equilibrio tamaño/calidad adecuado para cada tarjeta (10, 12 o 16 GB).

## Benchmarks y rendimiento

| Metrica | Este modelo (29B IQ1_M) | Unsloth UD-IQ1_S | 33B IQ2_XXS | AtomicChat AD-IQ2_XS |
|---|---|---|---|---|
| Tamano backbone | 9,03 GB | 9,70 GB (pico) | 10,9 GB | 12,71 GB |
| KLD vs Q8_0 sin podar | 0,1968 | 0,1905 | 0,1380 | 0,1565 |
| MMLU-Pro (3.000 items) | 71,40 | 72,37 | 74,37 | 74,83 |
| Diferencia MMLU-Pro (IC 95%) | −0,97 [−2,50, +0,53] | referencia | — | −3,43 [−4,93, −1,90] |
| Pico VRAM (16k, KV q8_0) | 9.106 MiB | 9.706 MiB | 10.818 MiB | no disponible |
| Retencion Gate 1 | 95,50% | no disponible | 98,55% | no disponible |

El modelo completo sin podar (ggml-org Q8_0) obtiene 79,33 en MMLU-Pro sobre los mismos 3.000 items. En el conjunto ampliado de 12.032 items, el modelo completo puntúa 79,01. Los datos de KLD se midieron sobre el conjunto "sealed GovReport draw".

## Requisitos de hardware

- VRAM estimada: 9.106 MiB de pico a 16k de contexto con caché KV q8_0; 9.350 MiB a 32k con KV q8_0.
- GPU recomendadas: tarjetas de 10 GB de VRAM (el archivo está dimensionado para esa clase). Medido en Colab CUDA, no en las tarjetas reales.
- Cabe en GPU de consumo: sí, en GPUs de 10 GB; deja 1.134 MiB libres en una tarjeta de 10 GB.
- El archivo engram (IQ4_NL 11,52 GB o Q2_0 5,77 GB) no consume VRAM: se mapea desde disco y se lee bajo demanda.
- Opciones de despliegue: llama.cpp (con flag `--ple` para el engram); tag "endpoints_compatible". No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KLD | MMLU-Pro | Licencia | VRAM objetivo |
|---|---|---|---|---|---|---|
| Qwen4-29B-A3B-Pruned IQ1_M (este) | 29,31 B | 16k/32k | 0,1968 | 71,40 | Apache 2.0 | 10 GB |
| Unsloth UD-IQ1_S (sin poda) | ~35 B | no disponible | 0,1905 | 72,37 | Apache 2.0 | 12 GB (por regla tarjeta−768 MiB) |
| Qwen4-33B-A3B-Pruned IQ2_XXS | ~33 B | 16k/32k | 0,1380 | 74,37 | Apache 2.0 | 12 GB |
| AtomicChat AD-IQ2_XS (sin poda) | ~35 B | no disponible | 0,1565 | 74,83 | Apache 2.0 | no disponible |

El modelo se posiciona como la opción de menor VRAM de la familia, sacrificando algo de calidad (KLD más alto y MMLU-Pro ligeramente inferior) frente a alternativas que requieren 12 GB o más. Los repos hermanos 31B y 33B ofrecen mayor retención de expertos y mejor KLD a cambio de más VRAM.

## Limitaciones y advertencias

- La poda de expertos (19,9% eliminado) degrada la calidad respecto al original: KLD de 0,1968 frente a 0,1905 del UD-IQ1_S de Unsloth, aunque la diferencia en MMLU-Pro no es estadísticamente significativa.
- La cuantización de 1 bit (IQ1_M) implica pérdida de precisión adicional; no es adecuada para tareas que requieran alta fidelidad numérica o de razonamiento complejo.
- El modelo base es Qwen4-35B-A3B; las limitaciones, sesgos y riesgos de alucinación del original se heredan y pueden amplificarse por la poda y la cuantización extrema.
- Idiomas soportados no documentados en la información disponible; no se garantiza cobertura multilingüe.
- Las mediciones de VRAM se realizaron en Colab CUDA, no en las tarjetas de destino, por lo que pueden variar según drivers y configuración.
- El archivo engram requiere llama.cpp con soporte `--ple` y acceso a disco; sin él, el modelo funciona pero sin la asistencia de n-gramas.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción.
- No se han publicado datos de latencia, throughput ni capacidades de tool calling en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/barozp/Qwen4-29B-A3B-Pruned-GGUF
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizados de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Repo hermano 31B (218 expertos): https://huggingface.co/barozp/Qwen4-31B-A3B-Pruned-GGUF
- Repo hermano 33B (230 expertos): https://huggingface.co/barozp/Qwen4-33B-A3B-Pruned-GGUF
- Versión uncensored 29B: https://huggingface.co/barozp/Qwen4-29B-A3B-Pruned-Uncensored-GGUF
- Versión MLX para Apple Silicon: https://huggingface.co/barozp/Qwen4-29B-A3B-Pruned-oQ3e-MLX
- Archivo IQ1_M: https://huggingface.co/barozp/Qwen4-29B-A3B-Pruned-GGUF/blob/main/Qwen4-29B-A3B-Pruned-IQ1_M.gguf
