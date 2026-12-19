# Harsha001/Qwen3.8-27B-Uncensored-ROCmFPX

## Resumen

Qwen3.8-27B-Uncensored-ROCmFPX es una cuantizacion GGUF del modelo denso de razonamiento Qwen3.8-27B, en su variante abliterated (sin alineacion de rechazo) publicada por orcarouter, redistribuida por Harsha001 en formatos ROCmFPX. ROCmFPX es un fork de llama.cpp orientado a GPUs AMD (Vulkan y HIP/ROCm) que introduce tipos de peso de baja precision especificos para hardware AMD, en particular para el APU Strix Halo.

El modelo base tiene 27.320.697.856 parametros y procesa texto e imagen (pipeline image-text-to-text), con soporte para ingles y chino. La model card documenta mediciones de calidad frente al BF16 de referencia (perplejidad 5.9336 en WikiText-2) para cuatro cuantizaciones, lo que permite elegir el compromiso entre tamano y fidelidad. La licencia es Apache-2.0.

Su relevancia actual es doble: por un lado, ofrece una via de ejecucion de un modelo de 27B en GPUs AMD de consumo y APUs Strix Halo mediante tipos de cuantizacion de 4 y 6 bits; por otro, la model card advierte explicitamente de que estos ficheros no se han probado aun en hardware AMD y requieren un fork concreto, por lo que debe tratarse como material experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3.8-27B, con cabeza de razonamiento y proyector de vision) |
| Parametros totales | 27.320.697.856 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de ejecucion usa `-c 32768`) |
| Tipos de cuantizacion | Q8_0_ROCMFPX, Q6_0_ROCMFPX (etiquetado como Q6_K), Q4_0_ROCMFP4_STRIX_O8, Q4_0_ROCMFP4_FAST; tambien se midieron Q4_0_ROCMFP4_STRIX y Q3_0_ROCMFPX |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (ROCmFPX); proyector de vision en GGUF F16 (`mmproj-Qwen3.8-27B-Uncensored-F16.gguf`) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 27B de la familia Qwen3.8, con modo de razonamiento activado por defecto (bloque think antes de la respuesta) y capacidad de entrada de imagen mediante un proyector de vision separado. La variante Uncensored es una version abliterated: se ha eliminado la alineacion de rechazo del modelo original, de modo que responde a peticiones que el modelo base rechazaria. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en el modelo base.

La aportacion tecnica de esta publicacion es la cuantizacion. El proceso documentado es: conversion a GGUF BF16 con el script `convert_hf_to_gguf.py` del fork, calculo de una importance matrix (imatrix) sobre el texto de calibracion `calibration_datav3` en fragmentos de 512 tokens, y cuantizacion con `llama-quantize --imatrix` para cada tipo. El fichero `_O8` anade `--output-tensor-type q8_0_rocmfpx` para mantener la capa de salida en 8 bits. La cabeza de decodificacion especulativa (MTP) del modelo original no se incluye.

Las mediciones de calidad (WikiText-2 test, 40 fragmentos de 512 tokens, referencia BF16 con PPL 5.9336) son:

| Fichero | Tamano | PPL | KLD | Same top |
|---|---:|---:|---:|---:|
| Q8_0_ROCMFPX | 28.2 GB | 5.9587 | 0.0033 | 97.49% |
| Q6_0_ROCMFPX (Q6_K) | 22.5 GB | 5.9435 | 0.0043 | 96.90% |
| Q4_0_ROCMFP4_STRIX_O8 | 15.6 GB | 5.9958 | 0.0334 | 91.80% |
| Q4_0_ROCMFP4_FAST | 14.6 GB | 6.0810 | 0.0440 | 89.43% |
| Q4_K_M de llama.cpp estandar (referencia comparativa) | 16.8 GB | 5.9486 | 0.0138 | 94.89% |

## Capacidades

- Generacion de texto conversacional multi-turno, con plantilla de chat compatible con `--jinja`.
- Razonamiento explicito en modo think antes de responder, configurado por defecto en el modelo base.
- Entrada de imagen (image-text-to-text) mediante el proyector de vision F16 y la bandera `--mmproj`; la model card indica que no se ha probado con estos ficheros.
- Capacidades de codigo y matematicas propias de la familia Qwen3.8, aunque no se aportan benchmarks en la informacion disponible.
- Multilingue limitado a ingles y chino.
- Respuestas sin rechazo por contenido (modelo abliterated): acepta peticiones que el modelo original declinaria.
- No se documenta soporte de tool calling, function calling ni uso como agente en la informacion proporcionada.

## Casos de uso

- Inferencia local en APU Strix Halo: el fichero Q4_0_ROCMFP4_STRIX_O8 (15.6 GB) esta disenado para GPUs de 32 GB o APUs Strix Halo, permitiendo ejecutar un modelo de 27B en memoria unificada con un KLD de 0.0334 frente a BF16.
- Despliegue en GPUs AMD de consumo: con el fork HV3002/ROCmFPX compilado con Vulkan o HIP (`-DAMDGPU_TARGETS=gfx1151` para Strix Halo, `gfx1100` para RX 7900) se puede servir el modelo con `llama-server` y contexto de 32768 tokens.
- Evaluacion de cuantizaciones de baja precision: la tabla de PPL, KLD y coincidencia de top-1 permite comparar el impacto de cada tipo de peso antes de adoptar ROCmFP4 en produccion.
- Procesamiento de documentos con imagen: usando el proyector F16 y `--mmproj`, el modelo puede recibir imagenes junto con texto, aunque esta ruta no esta verificada por el autor.
- Investigacion sobre alineacion y seguridad: al ser una version abliterated, sirve para estudiar el comportamiento de modelos sin capa de rechazo y comparar con el modelo base original.
- Generacion de texto en ingles y chino en entornos sin GPU NVIDIA: es una alternativa para equipos AMD donde las cuantizaciones GGUF estandar no aprovechan kernels especificos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las unicas metricas publicadas son las de fidelidad de cuantizacion frente al BF16 de referencia, recogidas en la tabla de la seccion de arquitectura.

## Requisitos de hardware

- VRAM estimada para inferencia: 14.6 GB (Q4_0_ROCMFP4_FAST), 15.6 GB (Q4_0_ROCMFP4_STRIX_O8), 22.5 GB (Q6_0_ROCMFPX) y 28.2 GB (Q8_0_ROCMFPX), sin contar el proyector de vision ni la cache KV.
- GPU recomendadas: APU Strix Halo (objetivo declarado, `gfx1151`) y GPUs AMD RDNA3 como la RX 7900 (`gfx1100`). No se mencionan A100, H100 ni RTX 4090 en la informacion disponible.
- Cabe en GPU de consumo: si, en GPUs AMD con 16 GB o mas para los ficheros de 4 bits; el fichero de 6 bits requiere al menos 24 GB.
- Opciones de despliegue: exclusivamente `llama-server` del fork HV3002/ROCmFPX, compilado con `-DGGML_VULKAN=ON` o `-DGGML_HIP=ON`. La model card advierte de que llama.cpp estandar, LM Studio, Ollama y otras builds de ROCmFPX pueden no cargar estos ficheros.
- Latencia y throughput: no disponibles. La model card indica que los ficheros no se han probado aun en hardware AMD.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad de cuantizacion 4-bit | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Uncensored-ROCmFPX (Q4_0_ROCMFP4_STRIX_O8) | 27.3B | No disponible | KLD 0.0334, same top 91.80% | Apache-2.0 | GGUF ROCmFPX, requiere fork |
| Qwen3.8-27B-Uncensored con Q4_K_M de llama.cpp estandar | 27.3B | No disponible | KLD 0.0138, same top 94.89% | Apache-2.0 | GGUF estandar, ampliamente soportado |
| Qwen3.8-27B-Uncensored-ROCmFPX (Q6_0_ROCMFPX) | 27.3B | No disponible | KLD 0.0043, same top 96.90% | Apache-2.0 | GGUF ROCmFPX, requiere fork |

La comparativa se limita a variantes del mismo modelo base porque la informacion disponible no incluye otros modelos de referencia. El dato relevante es que el Q4_K_M estandar de llama.cpp queda mas cerca del BF16 que ambos ficheros ROCmFP4, por lo que ROCmFPX solo compensa si se necesita velocidad en AMD.

## Limitaciones y advertencias

- Alineacion de seguridad eliminada: el modelo responde a peticiones que el original rechaza; el usuario es responsable del uso y del contenido generado.
- Ficheros no probados en hardware AMD: la model card lo declara explicitamente; las mediciones de calidad se obtuvieron decodificando en CPU a F16 y puntuando en una GPU NVIDIA, por lo que los kernels AMD pueden dar resultados ligeramente distintos.
- Dependencia de un fork concreto: requiere HV3002/ROCmFPX; llama.cpp estandar, LM Studio y Ollama pueden no cargar los ficheros.
- Menor fidelidad que el Q4_K_M estandar: los ficheros ROCmFP4 tienen mayor KLD y menor coincidencia de top-1 que el Q4_K_M de llama.cpp (0.0334 frente a 0.0138).
- Vision no verificada: el proyector F16 se incluye pero no se ha probado con estos ficheros.
- Sin cabeza de decodificacion especulativa MTP, lo que elimina la aceleracion por especulacion del modelo original.
- Idiomas limitados a ingles y chino; no se garantiza un buen rendimiento en castellano.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones de sesgo ni de tasas de alucinacion en la informacion disponible.
- Licencia Apache-2.0: permite uso comercial, pero no exime de la responsabilidad sobre el contenido generado por un modelo sin filtros.
- Repositorio de 81.9 GB: incluye todas las cuantizaciones, por lo que conviene descargar solo el fichero necesario.

## Enlaces

- Hugging Face: https://huggingface.co/Harsha001/Qwen3.8-27B-Uncensored-ROCmFPX
- Modelo base: https://huggingface.co/orcarouter/Qwen3.8-27B-Uncensored
- Fork ROCmFPX (HV3002): https://github.com/HV3002/ROCmFPX
- ROCmFPX (charlie12345): https://github.com/charlie12345/ROCmFPX
- DeepSeek-V4.1-Flash-1214 para Strix Halo (mencionado en la model card): https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
