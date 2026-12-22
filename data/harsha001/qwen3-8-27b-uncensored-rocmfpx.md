# Harsha001/Qwen3.8-27B-Uncensored-ROCmFPX

## Resumen

Qwen3.8-27B-Uncensored-ROCmFPX es una cuantizacion GGUF del modelo denso de razonamiento Qwen3.8-27B en su variante abliterated (sin alineamiento de seguridad), publicada por el usuario Harsha001 a partir del modelo base orcarouter/Qwen3.8-27B-Uncensored. La cuantizacion emplea los tipos de peso de bajo bit del fork ROCmFPX de llama.cpp, orientados a GPUs AMD (Vulkan y HIP/ROCm), con especial atencion a equipos Strix Halo de 32 GB o 128 GB de memoria unificada.

El modelo conserva la arquitectura densa de Qwen3.8-27B (27.320.697.856 parametros segun los metadatos del Hub), soporte de razonamiento con etiquetas think, capacidad de entrada de imagen mediante un proyector de vision separado en F16 y ventana de contexto de 32.768 tokens segun la configuracion de ejecucion de la model card. La relevancia actual radica en que ofrece una receta de cuantizacion de 4 y 6 bits con metricas de calidad publicadas (PPL, KLD y coincidencia de token top) frente a BF16, ademas de un Q4_K_M estandar de llama.cpp como referencia.

Es importante senalar que los archivos requieren el fork HV3002/ROCmFPX, que no se han probado todavia en hardware AMD y que el modelo base tiene eliminado el alineamiento de seguridad, por lo que puede responder a peticiones que el modelo original rechaza.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con modo de razonamiento (etiquetas think); no disponible el detalle de capas y dimensiones |
| Parametros totales | 27.320.697.856 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (valor usado en el ejemplo de ejecucion de la model card) |
| Tipos de cuantizacion | Q8_0_ROCMFPX (8-bit), Q6_0_ROCMFPX (6-bit, etiquetado como Q6_K), Q4_0_ROCMFP4_STRIX_O8 (4-bit, recomendado), Q4_0_ROCMFP4_FAST (4-bit, velocidad); tambien Q3_0_ROCMFPX medido pero no publicado |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors no disponible); proyector de vision mmproj en F16 |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 27B parametros de la familia Qwen3.8, en una version abliterated que elimina los mecanismos de rechazo del modelo original. La cuantizacion se realizo en cuatro pasos documentados: conversion a BF16 GGUF y proyector de vision F16 con el script convert_hf_to_gguf.py del fork; generacion de una importance matrix sobre el texto de calibracion calibration_datav3 en bloques de 512 tokens; cuantizacion con llama-quantize --imatrix del fork HV3002/ROCmFPX, con una pasada por tipo y opcion --output-tensor-type q8_0_rocmfpx para el archivo _O8; y evaluacion de calidad decodificando cada quant a F16 en CPU y puntuando en GPU NVIDIA con kernels estandar.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base. La model card indica que el modelo piensa antes de responder por defecto mediante un bloque think, y que la cabeza de decodificacion especulativa MTP del original no esta incluida en esta publicacion. Tampoco se incluyen escalas de tensor adicionales, porque los pesos del modelo son lo bastante grandes para las escalas de bloque de ROCmFPX.

## Capacidades

- Generacion de texto y razonamiento con modo think activado por defecto.
- Capacidad de imagen a texto (pipeline image-text-to-text) mediante el proyector mmproj-Qwen3.8-27B-Uncensored-F16.gguf y el flag --mmproj, aunque la model card indica que no se ha probado con estos archivos.
- Conversacion multiturno (tag conversational) con plantilla Jinja (--jinja).
- Soporte multiidioma limitado a ingles y chino.
- Respuestas sin filtros de rechazo por la abliteration del modelo base.
- No se documenta soporte explicito de tool calling, function calling ni uso como agente en la informacion disponible.

## Casos de uso

- Inferencia local en Strix Halo: el archivo recomendado Q4_0_ROCMFP4_STRIX_O8 (15,6 GB) esta pensado para equipos con 32 GB de memoria unificada, permitiendo ejecutar un modelo de 27B en hardware AMD de escritorio.
- Servidor de chat con llama-server del fork ROCmFPX: la model card proporciona una linea de comandos completa con -ngl 999, -fa on, contexto de 32768 y muestreo temp 1.0, top-p 0.95, top-k 20, utilizable como endpoint compatible con la API de OpenAI.
- Evaluacion de cuantizaciones de bajo bit: las metricas PPL, KLD y coincidencia de token top publicadas permiten comparar la perdida de calidad de cada tipo ROCmFPX frente a BF16 y frente a un Q4_K_M estandar.
- Investigacion sobre modelos abliterated: util para estudiar el efecto de la eliminacion del alineamiento en tareas de generacion y razonamiento, con la advertencia de responsabilidad que indica el autor.
- Procesamiento de imagenes con proyector F16: entrada de imagen junto con texto mediante --mmproj, aunque sin validacion publicada con estos archivos.
- Despliegue en pipelines de investigacion con licencia permisiva: Apache-2.0 permite uso comercial y modificacion, siempre que se respeten las condiciones de la licencia y la advertencia sobre contenido generado.

## Benchmarks y rendimiento

Metricas de calidad de cuantizacion publicadas en la model card, medidas sobre WikiText-2 test con 40 fragmentos de 512 tokens. La referencia BF16 tiene perplejidad 5,9336. KLD es la divergencia KL media de la distribucion del siguiente token respecto a BF16 (menor es mejor) y "same top" es la frecuencia con la que el quant elige el mismo siguiente token que BF16.

| Archivo | Tamano | PPL | KLD | Same top | Tipo |
|---|---:|---:|---:|---:|---|
| Qwen3.8-27B-Uncensored-Q8_0_ROCMFPX.gguf | 28,2 GB | 5,9587 | 0,0033 | 97,49% | 8-bit |
| Qwen3.8-27B-Uncensored-Q6_K_ROCMFPX.gguf | 22,5 GB | 5,9435 | 0,0043 | 96,90% | 6-bit (Q6_0_ROCMFPX) |
| Qwen3.8-27B-Uncensored-Q4_0_ROCMFP4_STRIX_O8.gguf | 15,6 GB | 5,9958 | 0,0334 | 91,80% | 4-bit recomendado |
| Qwen3.8-27B-Uncensored-Q4_0_ROCMFP4_FAST.gguf | 14,6 GB | 6,0810 | 0,0440 | 89,43% | 4-bit velocidad |
| Q4_K_M estandar de llama.cpp (referencia) | 16,8 GB | 5,9486 | 0,0138 | 94,89% | 4-bit estandar |

Mediciones adicionales no publicadas en la tabla: Q4_0_ROCMFP4_STRIX sin capa de salida en 8-bit (15,0 GB, KLD 0,0432); FAST con salida en 8-bit (15,6 GB, KLD 0,0341); STRIX con atencion y salida en 8-bit (19,2 GB, KLD 0,0243); y Q3_0_ROCMFPX (15,2 GB, KLD 0,0645). No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada segun archivo: 28,2 GB para Q8_0; 22,5 GB para Q6; 15,6 GB para Q4_0_STRIX_O8; 14,6 GB para Q4_0_FAST; mas overhead de contexto KV y del proyector de vision.
- GPU objetivo: GPUs AMD con soporte Vulkan o HIP/ROCm, con gfx1151 (Strix Halo) o gfx1100 (RX 7900) como ejemplos de compilacion en la model card.
- Cabe en consumer GPU: el archivo de 15,6 GB encaja en un Strix Halo de 32 GB o en GPUs con 24 GB o mas; los archivos de 6 y 8 bits requieren 32 GB o mas.
- Opciones de despliegue: llama-server del fork HV3002/ROCmFPX compilado con -DGGML_VULKAN=ON o -DGGML_HIP=ON; la model card advierte que llama.cpp estandar, LM Studio, Ollama y otras builds ROCmFPX pueden no cargar estos archivos.
- Latencia y throughput: no disponibles para este modelo; la model card menciona unos 21 tokens por segundo para otro modelo distinto (DeepSeek-V4.1-Flash-1214) en Strix Halo de 128 GB, dato no aplicable aqui.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad de cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Uncensored-ROCmFPX (este) | 27,3B | 32.768 tokens | Q4 recomendado: KLD 0,0334, same top 91,80% | Apache-2.0 | GGUF en Hugging Face, requiere fork ROCmFPX |
| Qwen3.8-27B-Uncensored con Q4_K_M estandar | 27,3B | no disponible | KLD 0,0138, same top 94,89% | Apache-2.0 | GGUF estandar, compatible con llama.cpp |
| orcarouter/Qwen3.8-27B-Uncensored (modelo base) | 27,3B | no disponible | BF16 de referencia, PPL 5,9336 | Apache-2.0 | Pesos originales en Hugging Face |
| orcarouter OrcaSAQ2 GGUF del mismo base | 27,3B | no disponible | no disponible | Apache-2.0 | GGUF alternativo del mismo autor base |

## Limitaciones y advertencias

- El alineamiento de seguridad fue eliminado por los autores del modelo base: respondera a peticiones que el modelo original rechaza, y el usuario es responsable del uso y del contenido generado.
- Los archivos no se han probado en hardware AMD todavia, segun la propia model card.
- Requieren el fork HV3002/ROCmFPX; llama.cpp estandar, LM Studio, Ollama y otras builds ROCmFPX pueden no cargarlos.
- El archivo de 6 bits se llama Q6_K por conveniencia de listado en Hugging Face, pero sus pesos son del tipo Q6_0_ROCMFPX y necesitan el mismo fork.
- Los archivos ROCmFPX de 4 bits estan mas lejos de BF16 que un Q4_K_M estandar (KLD 0,0334-0,0440 frente a 0,0138); si no se necesita ROCmFPX, la model card recomienda Q4_K_M.
- El proyector de vision no se ha probado con estos archivos y la cabeza MTP de decodificacion especulativa no esta incluida.
- Los numeros de calidad se midieron decodificando a F16 en CPU y puntuando en GPU NVIDIA; los kernels AMD pueden dar resultados ligeramente distintos.
- Soporte de idiomas limitado a ingles y chino.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones especificas en la informacion disponible.
- No es una publicacion oficial de Qwen ni de OrcaRouter; el merito del modelo corresponde a sus autores.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/Qwen3.8-27B-Uncensored-ROCmFPX
- Modelo base: https://huggingface.co/orcarouter/Qwen3.8-27B-Uncensored
- Fork ROCmFPX (HV3002): https://github.com/HV3002/ROCmFPX
- ROCmFPX (charlie12345): https://github.com/charlie12345/ROCmFPX
- Modelo relacionado mencionado en la model card: https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
