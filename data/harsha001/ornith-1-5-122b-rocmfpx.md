# Harsha001/Ornith-1.5-122B-ROCmFPX

## Resumen

Ornith-1.5-122B-ROCmFPX es una cuantizacion en 4 bits del modelo base ornith-ai/Ornith-1.5-122B, publicada por el usuario Harsha001 en Hugging Face. Se trata de una conversion a formatos GGUF propietarios de ROCmFPX (un fork de llama.cpp orientado a tipos de peso de bajo bit para Vulkan y HIP/ROCm en hardware AMD), concretamente los tipos Q4_0_ROCMFP4 y Q4_0_ROCMFP4_STRIX.

El objetivo del proyecto es hacer viable un modelo MoE de 122.000 millones de parametros en equipos con memoria unificada, en particular el AMD Strix Halo (Ryzen AI Max, gfx1151) con 128 GB de RAM compartida. El repositorio ofrece dos variantes: una equilibrada de 80 GB y otra optimizada para velocidad en Strix Halo de 65 GB, ambas con un proyector de vision F16 de 0,9 GB para entrada de imagenes.

Es relevante como ejemplo de cuantizacion agresiva a 4 bits de un modelo grande con mediciones publicadas de calidad (perplejidad, divergencia KL y coincidencia top-1 frente al BF16 original). No obstante, la model card indica que el modelo esta archivado: los archivos se eliminaron el 20 de diciembre de 2026 y ya no se pueden descargar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) segun etiquetas del repositorio; detalles internos no disponibles |
| Parametros totales | 122B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0_ROCMFP4 (variante balanced, 80 GB) y Q4_0_ROCMFP4_STRIX (variante Strix, 65 GB); referencia Q4_K_M (70 GB, no publicado) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (dividido en partes de menos de 50 GB; proyector de vision mmproj F16 de 0,9 GB) |

## Arquitectura y entrenamiento

El modelo base es ornith-ai/Ornith-1.5-122B, descrito en las etiquetas como MoE. La model card de esta cuantizacion no detalla la arquitectura interna (numero de expertos, dimensiones, mecanismo de atencion) ni los datos de entrenamiento del modelo original, por lo que esa informacion no esta disponible en el material proporcionado. La cuantizacion omite la cabeza de prediccion multi-token (multi-token prediction) porque el fork ROCmFPX no la usa para decodificacion.

El proceso de cuantizacion se documento paso a paso: conversion con `convert_hf_to_gguf.py --no-mtp --outtype bf16` desde el fork ROCmFPX (commit fb08d7c), uso de la matriz de importancia publicada por bartowski (573 chunks de 512 tokens de su set de calibracion v6), y cuantizacion con `llama-quantize --imatrix` desde los pesos BF16, una ejecucion por tipo. Las mediciones de perplejidad y divergencia KL se hicieron en backend CPU, porque los kernels CUDA del fork para estos tipos no funcionaban correctamente en NVIDIA.

## Capacidades

- Generacion de texto, segun la etiqueta de pipeline text-generation.
- Entrada de imagenes: la model card indica que funciona con el proyector de vision F16 incluido (`--mmproj`).
- Razonamiento, codigo, matematicas o tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo de pensamiento o etiquetas think: no disponible.

## Casos de uso

- Inferencia local en AMD Strix Halo: el modelo esta pensado para equipos con 128 GB de memoria unificada, configurando 96 GB para la GPU (BIOS en Windows o limites GTT/TTM en Linux). La variante Strix (65 GB) deja margen para contexto; con un reparto 64/64 ninguna variante cabe con contexto util.
- Experimentacion con cuantizacion de bajo bit en ROCm: util para investigar el impacto de tipos de 4 bits especificos de ROCmFPX frente a Q4_K_M, con metricas publicadas de KLD y coincidencia top-1.
- Despliegue con llama-server: el flujo documentado usa `llama-server` con `-ngl 999 -fa on --jinja`, adecuado para servir el modelo como endpoint de chat local.
- Pruebas de vision local: el proyector mmproj F16 permite prompts con imagenes en el mismo entorno de llama.cpp, util para prototipos multimodales sin GPU NVIDIA.
- Evaluacion de calidad de cuantizaciones: los datos de WikiText-2 (PPL, KLD, same top) sirven como referencia para comparar recetas de cuantizacion en modelos MoE grandes.
- Documentacion y reproducibilidad: aunque los archivos ya no estan disponibles, la model card conserva el procedimiento completo (conversion, imatrix, cuantizacion, evaluacion) como guia para cuantizar modelos similares.

## Benchmarks y rendimiento

Mediciones publicadas en la model card frente al modelo BF16 (228 GB) en WikiText-2 test, 12 chunks de 512 tokens, backend CPU. KLD es la divergencia KL media de la distribucion de tokens respecto a BF16 (menor es mejor); "same top" es la frecuencia con la que la cuantizacion elige el mismo siguiente token que BF16.

| Modelo | PPL | KLD | Same top |
|---|---:|---:|---:|
| BF16 (original) | 4.8585 | 0 | 100% |
| Q4_0_ROCMFP4 (balanced, 80 GB) | 5.2165 | 0.1769 | 84.41% |
| Q4_0_ROCMFP4_STRIX (Strix, 65 GB) | 5.3642 | 0.2406 | 81.57% |
| Q4_K_M (referencia, no publicado, 70 GB) | 5.1149 | 0.1564 | 84.58% |

La model card advierte que el modelo es mas sensible a la cuantizacion de 4 bits de lo habitual y que 12 chunks es una muestra pequena (margen de aproximadamente ±0,01 en KLD). No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: la variante balanced pesa 80 GB y la Strix 65 GB, mas 0,9 GB del proyector de vision. En Strix Halo de 128 GB hay que asignar 96 GB a la GPU; con reparto 64/64 la variante Strix dejaria unos 3 GB, insuficientes para contexto util.
- GPU recomendadas: AMD Strix Halo (Ryzen AI Max, gfx1151) es el objetivo declarado. No hay datos para NVIDIA; los kernels CUDA del fork para estos tipos no eran correctos.
- Cabe en GPU de consumo: no en GPUs consumer convencionales por el tamano; si en equipos de memoria unificada de 128 GB como Strix Halo.
- Opciones de despliegue: exclusivamente el fork ROCmFPX de llama.cpp (compilado con `-DGGML_VULKAN=ON` o `-DGGML_HIP=ON -DAMDGPU_TARGETS=gfx1151`). llama.cpp estandar, LM Studio y Ollama no reconocen estos tipos.
- Latencia y throughput: no disponibles para este modelo. La model card sugiere como alternativa DeepSeek-V4.1-Flash-1214 con unos 21 tokens por segundo medidos por la comunidad en Strix Halo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KLD vs BF16) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-122B-ROCmFPX balanced | 122B (MoE) | no disponible | 0.1769 (PPL 5.2165) | MIT | Archivado, archivos eliminados |
| Ornith-1.5-122B-ROCmFPX Strix | 122B (MoE) | no disponible | 0.2406 (PPL 5.3642) | MIT | Archivado, archivos eliminados |
| Ornith-1.5-122B GGUF (bartowski) | 122B (MoE) | no disponible | Q4_K_M: 0.1564 (PPL 5.1149) | MIT | Disponible |
| DeepSeek-V4.1-Flash-1214 (StrixHalo GGUF) | no disponible | no disponible | no disponible | no disponible | Disponible (alternativa sugerida) |

## Limitaciones y advertencias

- Los archivos se eliminaron el 20 de diciembre de 2026 (2.911 descargas totales al retirarse); la pagina solo sirve como documentacion.
- Solo carga en el fork ROCmFPX; llama.cpp estandar, LM Studio y Ollama no soportan los tipos Q4_0_ROCMFP4.
- Sensibilidad alta a la cuantizacion de 4 bits: incluso Q4_K_M se aleja claramente del BF16; la variante Strix reduce precision (81,57% de coincidencia top-1 frente al 84,41% de la balanced).
- Las metricas provienen de 12 chunks de 512 tokens en CPU, muestra pequena con margen de ±0,01 en KLD.
- Los kernels CUDA del fork no son correctos en NVIDIA; no hay numeros de GPU.
- La cabeza de prediccion multi-token se elimino en la conversion.
- Sesgos conocidos, riesgo de alucinacion, cobertura de idiomas y restricciones de uso comercial: no disponibles en la informacion proporcionada (la licencia es MIT).
- En Strix Halo es imprescindible configurar 96 GB de memoria para GPU; con 64/64 el modelo no cabe con contexto util.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Harsha001/Ornith-1.5-122B-ROCmFPX
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-122B
- Fork ROCmFPX: https://github.com/charlie12345/ROCmFPX
- Cuantizacion GGUF de bartowski (imatrix): https://huggingface.co/bartowski/Ornith-1.5-122B-GGUF
- Alternativa sugerida para Strix Halo: https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
