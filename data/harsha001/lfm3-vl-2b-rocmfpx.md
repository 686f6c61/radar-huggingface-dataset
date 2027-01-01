# Harsha001/LFM3-VL-2B-ROCmFPX

## Resumen
LFM3-VL-2B-ROCmFPX es una cuantizacion GGUF del modelo vision-lenguaje LiquidAI/LFM3-VL-2B, realizada por el usuario Harsha001 para el fork de llama.cpp denominado ROCmFPX. El modelo base, de Liquid AI, esta orientado a la comprension de imagenes, documentos, graficos y pantallas en dispositivos locales. Esta version aporta tipos de peso de baja precision (8, 6 y 4 bits) disenados para GPUs AMD, Vulkan y HIP/ROCm, con soporte especifico para el hardware Strix Halo.

La relevancia de esta ficha es limitada: el autor archivo el repositorio el 31 de diciembre de 2026 y elimino los archivos de pesos, por lo que el modelo ya no se puede descargar. Los enlaces y tablas de la model card se conservan como documentacion. Cabe destacar que los archivos solo se validaron en CPU y nunca se probaron en hardware AMD real, y que el fork ROCmFPX es necesario para cargarlos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (modelo base LFM3-VL-2B); arquitectura interna no detallada en la informacion disponible |
| Parametros totales | no disponible (el nombre indica 2B, pero el recuento no esta verificado) |
| Parametros activos | no aplica / no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ROCmFPX 8-bit (Q8_0_ROCMFPX con escalas por tensor), ROCmFPX 6-bit (Q6_0_ROCMFPX), ROCmFP4-FAST 4-bit para Strix Halo con atencion y capa de salida en 8-bit |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (licencia "other", licencia lfm1.0) |
| Formato de pesos | GGUF (libreria gguf), mas proyectores multimodales GGUF |

## Arquitectura y entrenamiento
Se trata de una cuantizacion del modelo base LiquidAI/LFM3-VL-2B mediante el flujo de trabajo de llama.cpp. El proceso seguido fue: conversion del GGUF en BF16 con el `convert_hf_to_gguf.py` del fork (incluyendo el proyector de vision en F16 y Q8_0); generacion de una matriz de importancia sobre `calibration_datav3` en fragmentos de 512 tokens; y cuantizacion con `llama-quantize --imatrix`. El archivo de 6 bits se genero con `LLAMA_ROCMFPX_TENSOR_SCALE=1`, que almacena una escala potencia de dos por tensor de pesos, y con `--token-embedding-type q6_K`.

Los detalles de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO y demas) no estan incluidos en la informacion proporcionada. La model card indica que el soporte de LFM3 en el fork procede de la pull request #31252 de llama.cpp, y que LFM3-Omni y LFM3-Audio requeriran trabajo adicional en upstream.

## Capacidades
- Comprension de imagen y texto (pipeline `image-text-to-text`): descripcion de fotografias, documentos, graficos y pantallas.
- Procesamiento de documentos: la model card indica que los proyectores fueron probados con la foto de una portada de periodico.
- Generacion de texto a partir de entrada multimodal.
- Ajuste de muestreo recomendado por Liquid AI: temperatura 0.1, top-k 50 y penalizacion de repeticion 1.1.
- Ejecucion en el fork ROCmFPX con kernels ROCmFP4-FAST para GPU AMD Strix Halo.
- Soporte de tool calling, agentes, razonamiento multi-paso, matematicas, codigo o audio: no disponible en la informacion proporcionada.

## Casos de uso
- Descripcion de documentos escaneados en local: el modelo puede recibir una imagen de documento o portada junto con una pregunta y generar texto; la model card confirma que un proyector de vision probado describio correctamente una portada de periodico con el archivo de 8 bits.
- Inferencia en hardware AMD de gama Strix Halo: el archivo de 4 bits ROCmFP4-FAST esta disenado para los kernels FP4 del fork y permite ejecutar el modelo en iGPU AMD con un consumo de memoria reducido.
- Despliegue en entornos con Vulkan sin CUDA: el fork se compila con `-DGGML_VULKAN=ON`, por lo que puede servir imagenes y texto en maquinas sin GPU NVIDIA.
- Servidor multimodal local con llama-server: la model card muestra el comando `llama-server -m ... --mmproj ... -ngl 99 --jinja`, adecuado para exponer una API de imagen-a-texto en una red interna.
- Evaluacion de cuantizaciones: los datos de divergencia KL frente a BF16 permiten comparar las variantes de 8, 6 y 4 bits y elegir segun el equilibrio entre calidad y tamano.
- Prototipado academico o de investigacion sin requisitos de hardware propietario, siempre que se use el fork ROCmFPX y se acepte la licencia LFM Open License v1.0 (uso comercial permitido solo por debajo de 10 millones de dolares de ingresos anuales).

## Benchmarks y rendimiento

Mediciones de cuantizacion sobre 40 fragmentos de 512 tokens de WikiText-2 (split de test), frente a un GGUF BF16 en CPU:

| Archivo | Tamano | Pesos | Divergencia KL vs BF16 | Mismo token top que BF16 |
|---|---:|---|---:|---:|
| LFM3-VL-2B-Q8_0_ROCMFPX.gguf | 1,80 GB | ROCmFPX 8-bit | 0,0032* | 96,4 %* |
| LFM3-VL-2B-Q6_K_ROCMFPX.gguf (recomendado) | 1,43 GB | ROCmFPX 6-bit | 0,0162 | 93,3 % |
| LFM3-VL-2B-Q4_0_ROCMFP4_STRIX_O8.gguf | 1,06 GB | ROCmFP4-FAST 4-bit | 0,209* | 76,5 %* |
| stock Q8_0 (referencia) | 1,85 GB | llama.cpp Q8_0 | 0,0032 | 96,9 % |
| stock Q4_K_M (referencia) | 1,10 GB | llama.cpp Q4_K_M | 0,1248 | 80,7 % |
| stock Q6_K (referencia) | 1,43 GB | llama.cpp Q6_K | 0,0167 | 92,5 % |

Proyectores de vision:

| Archivo | Tamano |
|---|---:|
| mmproj-LFM3-VL-2B-Q8_0.gguf (recomendado) | 0,20 GB |
| mmproj-LFM3-VL-2B-F16.gguf | 0,38 GB |

El archivo de 6 bits ROCmFPX mejora a stock Q6_K en divergencia KL y en coincidencia del token top al mismo tamano (1,43 GB). El de 4 bits para Strix diverge mas que stock Q4_K_M (0,209 frente a 0,1248). Los asteriscos indican que los valores de los archivos de 8 y 4 bits proceden de una ejecucion de octubre de 2026 con recetas casi identicas.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware
- Tamano de archivo de pesos: 1,80 GB (8 bits), 1,43 GB (6 bits) y 1,06 GB (4 bits), mas 0,20 GB del proyector Q8_0. La VRAM necesaria sera superior al tamano del archivo por el contexto y las estructuras de ejecucion; no hay cifras medidas en la informacion disponible.
- GPU AMD objetivo: Strix Halo (gfx1151, segun el comando de compilacion del fork) con kernels FP4; tambien se menciona RX 7900 (gfx1100) para la compilacion HIP.
- Rutas de compilacion del fork: `cmake -B build -DGGML_VULKAN=ON` o `-DGGML_HIP=ON -DAMDGPU_TARGETS=gfx1151`.
- GPU NVIDIA (A100, H100, RTX 4090): no disponible en la informacion proporcionada.
- Cabida en GPU de consumo: no confirmado; solo hay validacion en CPU y no se han probado en hardware AMD real.
- Despliegue: SOLO el fork HV3002/ROCmFPX (llama-server, llama-mtmd-cli). llama.cpp estandar, LM Studio, Ollama y otras builds ROCmFPX pueden no cargar los archivos.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad de cuantizacion (KL vs BF16) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-VL-2B-ROCmFPX 6-bit | ~2B (nombre, no verificado) | no disponible | 0,0162 | LFM Open License v1.0 | Archivado; pesos eliminados el 31-12-2026 |
| LFM3-VL-2B-ROCmFPX 8-bit | ~2B (nombre, no verificado) | no disponible | 0,0032* | LFM Open License v1.0 | Archivado; pesos eliminados el 31-12-2026 |
| LFM3-VL-2B-ROCmFPX 4-bit Strix | ~2B (nombre, no verificado) | no disponible | 0,209* | LFM Open License v1.0 | Archivado; pesos eliminados el 31-12-2026 |
| stock llama.cpp Q6_K / Q4_K_M | ~2B (base LFM3-VL-2B) | no disponible | 0,0167 / 0,1248 | LFM Open License v1.0 | Referencias no subidas; disponibles desde el modelo base |

Otras alternativas del mismo tamano o tarea no figuran en la informacion proporcionada.

## Limitaciones y advertencias
- Repositorio archivado: los archivos de pesos se eliminaron el 31 de diciembre de 2026 y no se pueden descargar (5.146 descargas totales al retirarse).
- Compatibilidad restringida: los archivos ROCmFPX requieren el fork HV3002/ROCmFPX; llama.cpp estandar, LM Studio, Ollama y otras builds pueden fallar.
- Sin validacion en GPU: los archivos solo se comprobaron en CPU y nunca se probaron en hardware AMD; el rendimiento en Strix Halo no esta medido por el autor.
- Imagenes con 6 y 4 bits no probadas por separado: solo se valido la descripcion de una portada de periodico con el archivo de 8 bits.
- El archivo de 4 bits divirge mas que stock Q4_K_M (0,209 frente a 0,1248), por lo que su uso debe limitarse a escenarios donde prime la velocidad y el tamano.
- Licencia LFM Open License v1.0: uso comercial permitido solo para empresas con ingresos anuales inferiores a 10 millones de dolares; por encima no queda cubierto. Leer LICENSE antes de usar.
- No es una release oficial de Liquid AI; todo el credito del modelo corresponde a sus autores.
- Riesgos de sesgo, alucinacion y limitaciones de idioma o contexto: no disponibles en la informacion proporcionada.
- No se han publicado resultados de benchmarks estandar, por lo que no hay datos de calidad fuera de las mediciones de divergencia KL.

## Enlaces
- Hugging Face (repositorio archivado): https://huggingface.co/Harsha001/LFM3-VL-2B-ROCmFPX
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Fork ROCmFPX: https://github.com/HV3002/ROCmFPX
- Pull request de soporte LFM3 en llama.cpp: PR #31252 (no se proporciona URL directa)
- Otro modelo del autor (Strix Halo): https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
