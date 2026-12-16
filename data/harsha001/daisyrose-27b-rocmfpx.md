# Harsha001/DaisyRose-27B-ROCmFPX

## Resumen

DaisyRose-27B-ROCmFPX es una coleccion de cuantizaciones GGUF de DaisyRose-27B (RadixArk), un ajuste fino por refuerzo de Qwen3.8-27B, publicada por el usuario Harsha001. El modelo base es un transformer denso de 27.320.697.863 parametros (27,3 B), 64 capas, con gated delta net y atencion completa cada cuarta capa, y admite entrada de imagen (pipeline image-text-to-text). La capa de prediccion multi-token del modelo original se conserva en todos los ficheros.

La aportacion principal de este repositorio no es el modelo en si, sino el formato de pesos ROCmFPX, disenado para GPUs AMD (Vulkan y ROCm) y para plataformas de memoria unificada como Strix Halo. Se ofrecen cinco variantes que cubren desde 28,3 GB (8 bits) hasta 7,7 GB (2 bits, para tarjetas de 8 GB), mas un codificador de vision F16 de 0,9 GB para entrada de imagen.

Es relevante porque el ecosistema de cuantizacion de alto rendimiento en AMD esta mucho menos desarrollado que en NVIDIA, y este repositorio publica curvas de calidad (divergencia KL frente a BF16, perplejidad y coincidencia del token mas probable) que permiten elegir el compromiso tamano/calidad con datos medidos en lugar de estimaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con gated delta net y atencion completa cada cuarta capa (64 capas), capa de prediccion multi-token conservada |
| Parametros totales | 27.320.697.863 (27,3 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la model card; los ejemplos de ejecucion usan 32.768 tokens en Strix Halo y 32 GB, 8.192 en 8 GB |
| Tipos de cuantizacion | Q8_0 ROCmFPX, Q6_K ROCmFPX, Q4_0 ROCmFP4 (con atencion, salida de delta net y capa de salida en 8 bits ROCmFPX), IQ2_XXS (con capa MTP en ROCmFPX de 2 bits) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (requiere el fork ROCmFPX de llama.cpp; los ficheros IQ2_XXS y el mmproj son compatibles con llama.cpp estandar) |

## Arquitectura y entrenamiento

El modelo base, DaisyRose-27B, es un ajuste fino mediante aprendizaje por refuerzo de Qwen3.8-27B realizado por RadixArk. La arquitectura es un transformer denso de 64 capas que combina gated delta net (una capa de estado recurrente de tipo delta) con atencion completa aplicada cada cuarta capa, lo que reduce el coste de atencion sobre contextos largos manteniendo capacidad de recuperacion global. Incluye entrada de imagen mediante un codificador de vision separado y una capa de prediccion multi-token (MTP), que se mantiene en todos los ficheros cuantizados.

El proceso de cuantizacion de este repositorio es el siguiente: conversion a BF16 con `convert_hf_to_gguf.py`, generacion de una importance matrix con `calibration_datav3` sobre los pesos BF16 y cuantizacion con `llama-quantize` activando las escalas por tensor de ROCmFPX (una escala potencia de dos por tensor, almacenada como `.scale`). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni los detalles del proceso de RL del modelo base.

## Capacidades

- Generacion de texto conversacional en formato chat, con plantilla de Qwen3.8 y modo de razonamiento activado por defecto (etiquetas think).
- Entrada de imagen (image-text-to-text) si se carga el codificador de vision `mmproj-DaisyRose-27B-F16.gguf`.
- Razonamiento multi-paso y decodificacion con prediccion multi-token (capa MTP conservada en los pesos).
- Capacidades de codigo y matematicas heredadas de Qwen3.8-27B (no se publican evaluaciones especificas en este repositorio).
- Soporte de plantilla Jinja (`--jinja`), lo que habilita tool calling y function calling en llama-server.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en GPUs AMD de 24-32 GB: con el fichero Q6_K (22,5 GB) o Q4_0 ROCmFP4 (19,2 GB) se puede servir un chat de 27 B en una Radeon RX 7900 XTX o similar usando llama-server con `-ngl 99` y contexto de 32K, sin depender de CUDA.
- Inferencia en Strix Halo (memoria unificada, 128 GB): los ficheros Q8_0 (28,3 GB) y Q6_K caben completos en memoria unificada, lo que permite cargar el modelo entero en GPU y mantener contextos largos con el codificador de vision activo.
- Analisis de imagenes y documentos en local: cargando el mmproj F16 (0,9 GB) junto con un fichero Q6_K o Q4_0, el modelo puede describir capturas, extraer texto de imagenes y responder preguntas sobre ellas sin salida a la nube.
- Despliegue en tarjetas de 8 GB: el fichero IQ2_XXS (7,7 GB, unos 7,0 GB en GPU) permite ejecutar un modelo de 27 B en GPUs de gama de entrada con contexto de unos 8K tokens, util para prototipado y pruebas de concepto.
- Evaluacion de formatos de cuantizacion para AMD: el repositorio publica KL frente a BF16 y perplejidad por fichero, lo que sirve como referencia para comparar ROCmFPX con GGUF estandar (Q8_0, Q6_K, Q4_K_M) en el mismo hardware.
- Integracion en pipelines de agentes con tool calling: la plantilla Jinja de Qwen3.8 y el soporte de llama-server permiten exponer el modelo como endpoint compatible con OpenAI y encadenar llamadas a herramientas en flujos multi-paso.
- Generacion de codigo asistida en entornos con GPU AMD: al ser un ajuste de Qwen3.8 con RL, es adecuado para autocompletado y revision de codigo en IDE o CI, siempre que se acepte la perdida de calidad de las variantes de 4 y 2 bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor publica unicamente metricas de fidelidad de la cuantizacion frente a los pesos BF16, medidas sobre 40 fragmentos de 512 tokens de wikitext-2 en ingles, con cada fichero expandido a F16 y evaluado en el mismo backend GPU que la referencia:

| Build | Tamano | Perplejidad | KL frente a BF16 | Mismo token top-1 |
|---|---:|---:|---:|---:|
| BF16 (referencia, no publicada) | 54,6 GB | 5,941 | - | - |
| Q8_0_ROCMFPX | 28,3 GB | 5,946 | 0,00025 | 99,3% |
| Q6_K_ROCMFPX | 22,5 GB | 5,947 | 0,0020 | 98,0% |
| Q4_0_ROCMFP4_STRIX_O8 | 19,2 GB | 5,998 | 0,019 | 94,0% |
| IQ2_XXS-8GB | 7,7 GB | 8,409 | 0,42 | 72,6% |
| Q8_0 estandar (comparacion, no subido) | 29,0 GB | 5,946 | 0,00037 | 99,2% |
| Q6_K estandar (comparacion, no subido) | 22,4 GB | 5,940 | 0,0018 | 97,9% |
| Q4_K_M estandar (comparacion, no subido) | 16,8 GB | 5,942 | 0,014 | 94,6% |

Lectura de la tabla segun el autor: a 8 bits el fichero ROCmFPX es mas pequeno que Q8_0 estandar y queda mas cerca de BF16; a 6 bits ambos formatos estan practicamente empatados; a 4 bits, Q4_K_M estandar es mas pequeno y mas fiel que el ROCmFP4, pero el ROCmFP4 esta dispuesto para los kernels ROCmFP4 de AMD, por lo que la eleccion depende de la velocidad medida en cada tarjeta. El fichero de 8 GB (IQ2_XXS) es claramente inferior en calidad (perplejidad 8,409 frente a 5,941) y solo tiene sentido si la VRAM es la restriccion principal.

## Requisitos de hardware

- VRAM estimada por fichero (pesos): 28,3 GB (Q8_0 ROCmFPX), 22,5 GB (Q6_K ROCmFPX), 19,2 GB (Q4_0 ROCmFP4), 7,7 GB (IQ2_XXS, con unos 7,0 GB en GPU y el embedding en memoria de sistema). Hay que sumar el cache KV del contexto y, si se usa vision, 0,9 GB del mmproj.
- GPUs objetivo: Strix Halo (memoria unificada), GPUs AMD de 32 GB y de 24 GB. El autor indica que los ficheros Q8_0 y Q6_K caben en Strix Halo y en GPUs AMD de 32 GB; el Q6_K cabe en 24 GB con contexto corto; el Q4_0 ROCmFP4 esta pensado para 24 GB y Strix Halo; el IQ2_XXS para GPUs de 8 GB.
- GPU de consumo: si, en el ecosistema AMD (Radeon de 24 GB y 32 GB, y APUs Strix Halo). No se mencionan GPUs NVIDIA en la documentacion del repositorio.
- Opciones de despliegue: exclusivamente el fork ROCmFPX de llama.cpp (rama `main`), compilado con Vulkan o ROCm/HIP, mediante `llama-server`. Los ficheros con nombre ROCmFPX no se pueden cargar con llama.cpp estandar. El fichero IQ2_XXS y el mmproj F16 son GGUF convencionales.
- Ejemplos de ejecucion del autor: `llama-server -m DaisyRose-27B-Q6_K_ROCMFPX.gguf --mmproj mmproj-DaisyRose-27B-F16.gguf -ngl 99 -c 32768 --jinja`; en 8 GB, `-c 8192 -fa on` sin vision, o `--no-mmproj-offload -c 4096 -fa on` con vision en CPU.
- Latencia y throughput: no disponibles. El autor indica que la validacion se ha hecho solo en CPU y que Vulkan y ROCm aun no se han probado con este modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| DaisyRose-27B-ROCmFPX (este repo) | 27,3 B densos | No disponible (ejemplos con 32K) | GGUF ROCmFPX, fork de llama.cpp | Apache-2.0 | Cuantizaciones para AMD/Strix Halo, con metricas KL publicadas |
| RadixArk/DaisyRose-27B | 27,3 B densos | No disponible | Pesos originales (BF16) | Apache-2.0 | Modelo base sin cuantizar; requiere 54,6 GB en BF16 |
| Qwen/Qwen3.8-27B | 27,3 B densos | No disponible | Pesos originales | No disponible en esta ficha | Modelo del que deriva DaisyRose; sin el ajuste por RL |
| GGUF estandar Q4_K_M / Q6_K / Q8_0 de DaisyRose-27B | 27,3 B densos | No disponible | GGUF, llama.cpp estandar | Apache-2.0 | El autor los usa como referencia de calidad; no estan subidos a este repo |

No se dispone de datos comparativos de rendimiento en tareas frente a otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El fichero de 8 GB (IQ2_XXS) pierde mucha calidad: perplejidad 8,409 frente a 5,941 en BF16 y solo un 72,6% de coincidencia en el token mas probable. No es recomendable para uso en produccion con requisitos de precision.
- Los ficheros ROCmFPX requieren un fork especifico de llama.cpp; no funcionan con llama.cpp estandar ni con Ollama, vLLM o TGI sin adaptacion.
- El autor solo ha validado el modelo en CPU: los backends Vulkan y ROCm no se han probado con estos ficheros, por lo que el rendimiento real en GPU AMD es desconocido.
- El repositorio no es una publicacion oficial de RadixArk ni del equipo de Qwen; el credito del modelo corresponde a esos autores.
- La model card no documenta sesgos, idiomas soportados ni evaluaciones de seguridad; el ajuste por RL del modelo base no esta descrito.
- Riesgo de alucinacion estandar en modelos de lenguaje: no se han publicado evaluaciones de factualidad ni de tasas de alucinacion.
- La licencia es Apache-2.0, permisiva para uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.8-27B, cuya licencia no se detalla en esta informacion.
- El modo de razonamiento esta activado por defecto en la plantilla de chat, lo que incrementa el numero de tokens generados y el coste de inferencia si no se desactiva.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/DaisyRose-27B-ROCmFPX
- Modelo base: https://huggingface.co/RadixArk/DaisyRose-27B
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
- Fork ROCmFPX de llama.cpp: https://github.com/HarshaVardhan3002/ROCmFPX
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Otro modelo del mismo autor para Strix Halo: https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
