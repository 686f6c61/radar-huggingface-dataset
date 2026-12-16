# Harsha001/Carbon-X-ROCmFPX

## Resumen

Carbon-X-ROCmFPX es una cuantizacion en formato GGUF del modelo Carbon-X (14.822.046.720 parametros), un modelo de lenguaje especializado en comprension y generacion de ADN desarrollado por Hugging Face Bio. La cuantizacion la ha realizado el usuario Harsha001 empleando ROCmFPX, un fork de llama.cpp con tipos de peso de baja precision orientados a GPU AMD (Vulkan y HIP/ROCm), con especial atencion a Strix Halo (gfx1151).

El modelo resuelve una tarea muy concreta: se le introduce ADN crudo en un mensaje de chat convencional y responde en ingles sobre efectos de variantes, regiones regulatorias, grupos de organismos y prediccion de bases siguientes. El repositorio publica cuatro cuantizaciones (8, 6 y dos variantes de 4 bits) con metricas de divergencia KL frente al modelo BF16, tanto en texto (WikiText-2) como en ADN humano (GRCh38).

Es relevante porque demuestra un flujo completo de cuantizacion de bajo bit para un modelo biologico con tokenizador hibrido de ADN, aunque con una advertencia importante: los archivos solo cargan en un build de llama.cpp modificado (ROCmFPX), no en llama.cpp estandar, LM Studio ni Ollama, y no han sido probados todavia en hardware AMD real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base HuggingFaceBio/Carbon-X; tokenizador hibrido de ADN) |
| Parametros totales | 14.822.046.720 |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens (valor usado en el ejemplo de ejecucion con `-c 40960`) |
| Tipos de cuantizacion | Q8_0_ROCMFPX (15,3 GB), Q6_K_ROCMFPX / tipo real Q6_0_ROCMFPX (12,2 GB), Q4_0_ROCMFP4_STRIX (8,7 GB), Q4_0_ROCMFP4_FAST (8,7 GB); Q3_0_ROCMFPX no publicado |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (tipos propietarios ROCmFPX; embeddings y tensores de salida en Q8_0 en los 4 bits) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base Carbon-X en la informacion proporcionada. Lo que si se documenta es que emplea un tokenizador hibrido de ADN: las secuencias de A/C/G/T dentro de un prompt se etiquetan como ADN y se dividen automaticamente en tokens de 6 bases (soporte incorporado en el fork via upstream llama.cpp PR #30825). El modelo fue post-entrenado y evaluado con el modo de razonamiento desactivado (etiquetas think desactivadas mediante `enable_thinking: false`).

El proceso de cuantizacion se documenta paso a paso: conversion a BF16 con `convert_hf_to_gguf.py` del fork, calculo de una importance matrix sobre texto de calibracion general (`calibration_datav3`, chunks de 512 tokens) y cuantizacion con `llama-quantize --imatrix` por tipo. En los archivos de 4 bits, los tensores de embedding de tokens y de salida (que contienen los tokens de ADN) se mantienen en Q8_0; bajarlos a 4 bits reducia 0,6 GB pero degradaba claramente la calidad (DNA KLD 0,129 y same top 63,0%), por lo que no se publicaron. Las metricas de calidad se obtuvieron comparando cada cuantizacion reexpandida a F16 contra la referencia BF16 ejecutada en GPU NVIDIA con kernels BF16 estandar.

## Capacidades

- Generacion de texto en ingles sobre contenido biologico y genomico.
- Prediccion de efectos de variantes (variant effect prediction) a partir de secuencias de ADN.
- Identificacion y descripcion de regiones regulatorias.
- Clasificacion de grupos de organismos.
- Prediccion de bases siguientes en secuencias de ADN.
- Procesamiento de ADN crudo introducido directamente en un mensaje de chat, con tokenizacion automatica en bloques de 6 bases.
- Conversacion multi-turno (tag `conversational` en el repositorio).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documenta soporte de tool calling, agentes, vision ni audio.

## Casos de uso

- Analisis de variantes geneticas en investigacion: introducir un fragmento de referencia y un fragmento con la variante para obtener una descripcion en lenguaje natural del cambio (el ejemplo de la model card identifica el cambio de posicion 21 de A a T y la transformacion de GAG a GTG). Es adecuado porque el modelo esta entrenado especificamente para prediccion de efectos de variantes.
- Anotacion de regiones regulatorias en pipelines genomicos: pasar segmentos de secuencia y obtener hipotesis sobre su funcion regulatoria, como paso de triaje previo a analisis especializados.
- Clasificacion taxonomica asistida: usar el modelo para asignar fragmentos de ADN a grupos de organismos en tareas de exploracion o metagenomica preliminar.
- Generacion y continuacion de secuencias: prediccion de bases siguientes para tareas de diseno o analisis de secuencias, aprovechando el tokenizador de 6 bases.
- Despliegue local en estaciones de trabajo AMD: con el archivo Q6_K_ROCMFPX (12,2 GB) o Q4_0_ROCMFP4_STRIX (8,7 GB) se puede servir el modelo con `llama-server` en GPUs AMD con Vulkan o HIP, incluyendo Strix Halo (gfx1151) y RX 7900 (gfx1100).
- Prototipado de asistentes conversacionales de biologia: el modelo acepta ADN dentro de un chat convencional y responde en ingles, lo que facilita integrarlo en interfaces de chat para investigadores.
- Evaluacion comparativa de tecnicas de cuantizacion: el repositorio publica KLD y same top frente a BF16 en texto y ADN, lo que lo convierte en material de referencia para estudiar el impacto de cuantizaciones de bajo bit en modelos con vocabulario de ADN.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card indica explicitamente que las metricas publicadas miden cuanto cambia cada cuantizacion las predicciones del modelo, no la precision en benchmarks, que no se midio.

Metricas de fidelidad frente a BF16 (WikiText-2: 40 chunks de 512 tokens, perplejidad BF16 9,2710; ADN humano: 42 segmentos de 3.072 bases de cromosomas 1 a 22 de GRCh38 via Ensembl, chunks de 512 tokens, perplejidad BF16 1446,4):

| Archivo | Tamano | Text KLD | Text same top | DNA KLD | DNA same top |
|---|---:|---:|---:|---:|---:|
| `Carbon-X-Q8_0_ROCMFPX.gguf` | 15,3 GB | 0,0032 | 97,24% | 0,0238 | 79,54% |
| `Carbon-X-Q6_K_ROCMFPX.gguf` | 12,2 GB | 0,0084 | 95,57% | 0,0290 | 78,72% |
| `Carbon-X-Q4_0_ROCMFP4_STRIX.gguf` | 8,7 GB | 0,0721 | 88,78% | 0,0968 | 71,85% |
| `Carbon-X-Q4_0_ROCMFP4_FAST.gguf` | 8,7 GB | 0,0734 | 88,68% | 0,0963 | 72,01% |
| `Q4_K_M` estandar (comparacion) | 9,6 GB | 0,0334 | no disponible | 0,0486 | no disponible |
| `Q3_0_ROCMFPX` (no publicado) | 8,5 GB | 0,134 | no disponible | 0,169 | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del archivo mas overhead de contexto. Q8_0: ~15,3 GB; Q6_K: ~12,2 GB; Q4_0: ~8,7 GB. Con contexto de 40.960 tokens hay que anadir la cache KV correspondiente.
- GPU recomendadas: el proyecto apunta a AMD con Vulkan o HIP/ROCm, con objetivos explicitos gfx1151 (Strix Halo) y gfx1100 (RX 7900). No se mencionan GPU NVIDIA para ejecucion (solo se uso una NVIDIA para la referencia BF16 durante la evaluacion).
- Cabe en GPU consumer: si, en GPUs AMD con suficiente VRAM; los archivos de 4 bits (8,7 GB) son los mas adecuados para equipos con 12-16 GB. No hay datos de ejecucion en GPUs NVIDIA consumer porque el fork esta orientado a AMD.
- Opciones de despliegue: exclusivamente builds de llama.cpp de ROCmFPX (`llama-server`, `llama-quantize`, `convert_hf_to_gguf.py` del fork). No funciona en llama.cpp estandar, LM Studio ni Ollama. Para esos entornos hay que usar Carbon-X-GGUF de Hugging Face Bio.
- Latencia y throughput: no disponibles. La model card advierte que los archivos no han sido probados todavia en hardware AMD.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / licencia | Notas |
|---|---|---|---|---|
| Carbon-X-ROCmFPX (este) | 14,8 B | 40.960 tokens (ejemplo) | GGUF ROCmFPX, apache-2.0 | Solo carga en fork ROCmFPX; orientado a AMD |
| HuggingFaceBio/Carbon-X (BF16) | 14,8 B | no disponible | BF16, apache-2.0 | Referencia original; requiere mas VRAM |
| HuggingFaceBio/Carbon-X-GGUF (`carbon-x-q4_k_m.gguf`) | 14,8 B | no disponible | GGUF estandar, apache-2.0 | Compatible con llama.cpp estandar; mejor 4 bits que los ROCmFPX segun la model card |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Los archivos solo cargan en un build de llama.cpp del fork ROCmFPX; llama.cpp estandar, LM Studio y Ollama no reconocen estos tipos de peso.
- Los archivos no han sido probados en hardware AMD todavia, segun la propia model card.
- Aviso del autor (13 de diciembre de 2026): los archivos del repositorio se eliminaran en una o dos semanas para dejar espacio a modelos nuevos; el repositorio y el README permaneceran como documentacion.
- No es un lanzamiento oficial de Hugging Face Bio.
- Las cuantizaciones de 4 bits pierden claramente mas calidad en ADN que las de 6 y 8 bits (DNA KLD 0,0968 frente a 0,0238 en Q8_0); si se necesita 4 bits y no se requieren los tipos ROCmFPX, la model card recomienda el Q4_K_M estandar de Hugging Face Bio.
- El archivo Q3_0_ROCMFPX no se publico por su elevada divergencia (text KLD 0,134, DNA KLD 0,169).
- El modelo esta entrenado y evaluado con el modo de razonamiento desactivado; se recomienda ejecutarlo con `enable_thinking: false`.
- La model card no documenta sesgos, tasas de alucinacion ni evaluacion en benchmarks de tareas; las metricas publicadas solo miden fidelidad de la cuantizacion.
- El modelo solo soporta ingles como idioma.
- El ADN crudo se acerca a secuencias casi aleatorias, por lo que el modelo rara vez esta seguro del siguiente token y la metrica "same top" es baja incluso en 8 bits; la model card recomienda comparar KLD en ADN.
- La licencia apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Carbon-X antes de produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/Carbon-X-ROCmFPX
- Modelo base: https://huggingface.co/HuggingFaceBio/Carbon-X
- GGUF oficial del modelo base: https://huggingface.co/HuggingFaceBio/Carbon-X-GGUF
- Fork ROCmFPX (autor del modelo): https://github.com/HarshaVardhan3002/ROCmFPX
- Fork ROCmFPX (referenciado en la model card): https://github.com/charlie12345/ROCmFPX
- PR de llama.cpp con soporte del tokenizador hibrido de ADN: https://github.com/ggml-org/llama.cpp/pull/30825
- Modelo mencionado en el aviso del repositorio: https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
