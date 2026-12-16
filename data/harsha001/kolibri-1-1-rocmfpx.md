# Harsha001/Kolibri-1.1-ROCmFPX

## Resumen

Kolibri-1.1-ROCmFPX es una coleccion de cuantizaciones GGUF en formatos ROCmFPX (tipos de pesos de baja precision para GPU AMD via Vulkan y HIP/ROCm) del modelo Kolibri-1.1 de Aleph Alpha, un modelo de razonamiento de tipo mixture-of-experts (MoE) de 75.112.720.979 parametros totales, con aproximadamente 3.4B de parametros activos por token y atencion dispersa para contextos largos, orientado a aleman e ingles.

El modelo base incluye modo de razonamiento y soporte de tool calling, y esta publicado bajo licencia Apache-2.0. Esta cuantizacion concreta la mantiene el usuario Harsha001, no es una publicacion oficial de Aleph Alpha, y requiere un fork especifico de llama.cpp (rama `kolibri-1.1` de ROCmFPX) porque los ficheros usan escalado por tensor (`LLAMA_ROCMFPX_TENSOR_SCALE=1`) y operaciones nuevas (`ROUND_NVFP4`, `LIGHTNING_INDEXER`, `TOP_K_MASK`) que las builds estandar de llama.cpp, LM Studio u Ollama no cargan.

Su relevancia practica es que permite ejecutar un MoE de 75B en un equipo AMD Strix Halo con 128 GB de memoria unificada usando el fichero de 4 bits de 40.2 GB, con una degradacion medida de calidad (KLD 0.1433 frente a la referencia Q8_0). El autor advierte explicitamente de que estos ficheros aun no se han probado en hardware AMD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) con atencion dispersa; modelo base Kolibri-1.1 de Aleph Alpha |
| Parametros totales | 75.112.720.979 (metadatos del Hub) |
| Parametros activos | Aproximadamente 3.4B por token (segun la model card) |
| Longitud de contexto | No disponible de forma explicita; la model card menciona atencion dispersa para contextos largos y el ejemplo de ejecucion usa `-c 32768` |
| Tipos de cuantizacion | ROCmFPX `Q8_0` (8 bits) y ROCmFP4 `Q4_0` (4 bits, receta ajustada a Strix Halo `gfx1151`); escalado por tensor con `LLAMA_ROCMFPX_TENSOR_SCALE=1` e importance matrix |
| Idiomas soportados | Aleman (de) e ingles (en) |
| Licencia | Apache-2.0 (misma que el modelo base) |
| Formato de pesos | GGUF (libreria `gguf`); pesos del modelo base en BF16/FP8 segun la model card |

## Arquitectura y entrenamiento

Kolibri-1.1 es un transformer de tipo mixture-of-experts con unos 75B de parametros totales y aproximadamente 3.4B activos por token. Incorpora atencion dispersa para manejar contextos largos, y en inferencia redondea las claves y valores de atencion a NVFP4 tal como se hacia en entrenamiento (operacion ggml `ROUND_NVFP4`), junto con las operaciones `LIGHTNING_INDEXER` y `TOP_K_MASK` para la atencion dispersa. El modelo base incluye modo de razonamiento y tool calling.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO: esa informacion no aparece en la documentacion proporcionada. Lo que si se detalla es el proceso de cuantizacion: conversion de FP8 a BF16 con `convert_hf_to_gguf.py --outtype bf16`, generacion de una importance matrix desde una copia `Q8_0` sobre el texto de calibracion `calibration_datav3` en fragmentos de 4096 tokens, y cuantizacion con `llama-quantize --imatrix`. Como los pesos de Kolibri son muy pequenos y ROCmFPX almacena una escala por bloque de 32 pesos con un paso minimo fijo, cada tensor (cada experto en las capas MoE) se multiplica por una potencia de dos antes de cuantizar y se guarda el inverso en un tensor `.scale` adicional que el fork aplica a la salida de la matmul.

## Capacidades

- Generacion de texto conversacional en aleman e ingles.
- Modo de razonamiento (reasoning mode) segun la model card del modelo base.
- Soporte de tool calling / function calling.
- Atencion dispersa para contextos largos (el ejemplo de ejecucion usa 32768 tokens).
- Arquitectura MoE con aproximadamente 3.4B de parametros activos por token, lo que reduce el coste de inferencia frente a un denso de 75B.
- Capacidades multilingues limitadas a aleman e ingles.
- No se documentan capacidades de vision, audio ni otras modalidades.

## Casos de uso

- Asistente conversacional en aleman para atencion al cliente: el modelo esta entrenado especificamente para aleman e ingles y soporta conversaciones multi-turno; con `-c 32768` puede mantener historiales largos en un servidor llama.cpp local.
- Razonamiento asistido en estaciones de trabajo con GPU AMD: el formato `Q4_0_ROCMFP4_STRIX` (40.2 GB) cabe en un Strix Halo de 128 GB de memoria unificada, lo que permite ejecutar un MoE de 75B en local sin GPU de datacenter.
- Automatizacion de agentes con tool calling: el soporte de function calling del modelo base permite integrarlo en flujos donde el modelo decide que herramienta invocar, por ejemplo consultas a APIs internas o ejecucion de comandos en pipelines.
- Procesamiento de documentos largos en aleman: la atencion dispersa y la ventana de 32768 tokens del ejemplo permiten resumir o extraer informacion de contratos, informes o documentacion tecnica en aleman.
- Prototipado e investigacion de cuantizacion de baja precision: el repositorio publica metricas de KLD y coincidencia de top token frente a una referencia `Q8_0`, lo que lo convierte en un banco de pruebas para estudiar el impacto de ROCmFP4 en un MoE.
- Generacion de codigo y tareas tecnicas en ingles: al soportar tool calling y razonamiento, puede usarse como asistente de programacion en un servidor llama.cpp con la API compatible con OpenAI (`--jinja`).
- Despliegue en entornos con requisitos de soberania de datos: al ser Apache-2.0 y ejecutable en local, encaja en escenarios donde los datos en aleman no pueden salir de la infraestructura propia.

## Benchmarks y rendimiento

El autor publica metricas de calidad de cuantizacion sobre WikiText-2 (8 fragmentos de 4096 tokens, backend CPU del fork), usando como referencia un `Q8_0` estandar de llama.cpp del modelo BF16 (75 GB):

| Fichero | Tamano | PPL | KLD | Same top | Tipo |
|---|---:|---:|---:|---:|---|
| `Kolibri-1.1-Q8_0_ROCMFPX.gguf` | 77.6 GB | 8.577 | 0.0712 | 91.52% | 8 bits |
| `Kolibri-1.1-Q4_0_ROCMFP4_STRIX.gguf` | 40.2 GB | 8.641 | 0.1433 | 86.40% | 4 bits (recomendado) |
| Referencia `Q8_0` estandar | 75 GB | 8.540 | — | — | 8 bits |

Solo se midio texto en ingles. El autor indica que el port se verifico contra la build del PR de llama.cpp: mismo fichero `Q8_0`, 2 fragmentos de 4096 tokens, KLD 0.000000 y mismo top token el 100% de las veces. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 77.6 GB para `Q8_0_ROCMFPX` y 40.2 GB para `Q4_0_ROCMFP4_STRIX`.
- GPU objetivo: AMD Strix Halo con 128 GB de memoria unificada (el ejemplo de compilacion usa `AMDGPU_TARGETS=gfx1151`). No se documenta soporte probado en otras GPU AMD ni en NVIDIA.
- El autor advierte de que los ficheros no se han probado todavia en hardware AMD.
- Despliegue: exclusivamente mediante el fork ROCmFPX, rama `kolibri-1.1`, compilando con `-DGGML_VULKAN=ON` o `-DGGML_HIP=ON -DAMDGPU_TARGETS=gfx1151` y ejecutando `llama-server -m ... -ngl 999 -fa on --jinja -c 32768`.
- No son compatibles con llama.cpp estandar, LM Studio, Ollama ni builds antiguas de ROCmFPX.
- Con Vulkan no hay kernels para `ROUND_NVFP4`, `LIGHTNING_INDEXER` ni `TOP_K_MASK`, por lo que esas operaciones se ejecutan en CPU y la velocidad sera menor.
- Con mas de una secuencia paralela, la atencion dispersa requiere `--kv-unified`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kolibri-1.1-ROCmFPX (esta ficha) | 75B totales, ~3.4B activos | No disponible (ejemplo con 32768) | Apache-2.0 | GGUF ROCmFPX, requiere fork |
| Aleph-Alpha/Kolibri-1.1-GGUF (oficial) | 75B totales, ~3.4B activos | No disponible | Apache-2.0 | GGUF en tipos estandar de llama.cpp |
| Aleph-Alpha/Kolibri-1-BF16 (version anterior) | 75B totales, ~3.4B activos | No disponible | Apache-2.0 | BF16 en Hugging Face |
| Aleph-Alpha/Kolibri-1.1 (original) | 75B totales, ~3.4B activos | No disponible | Apache-2.0 | Pesos originales en Hugging Face |

La ventaja de esta cuantizacion frente a la oficial es el menor tamano en 4 bits (40.2 GB) y la receta ajustada a Strix Halo, a cambio de depender de un fork no oficial y de no estar probada en hardware AMD. No se dispone de datos para comparar con modelos de otros autores de tamano o tarea equivalentes.

## Limitaciones y advertencias

- Cuantizacion no oficial: Aleph Alpha no la respalda y recomienda su propia version `Kolibri-1.1-GGUF` en tipos estandar.
- No probada en hardware AMD: el propio autor lo indica de forma explicita.
- Dependencia de un fork: sin la rama `kolibri-1.1` de ROCmFPX los ficheros no cargan en llama.cpp estandar, LM Studio ni Ollama.
- Rendimiento reducido con Vulkan por la ausencia de kernels para las operaciones NVFP4 y de atencion dispersa.
- Perdida de calidad medible en 4 bits: KLD 0.1433 y 86.40% de coincidencia de top token frente a la referencia, con PPL 8.641 frente a 8.540.
- Las metricas de calidad solo se midieron en ingles; no hay evaluacion en aleman.
- Idiomas limitados a aleman e ingles.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan evaluaciones de seguridad o sesgo en la informacion disponible.
- Licencia Apache-2.0 permite uso comercial, pero se pide seguir la guia de uso responsable de Aleph Alpha (`RESPONSIBLE_USE.md`).
- El repo ocupa 346.7 GB en total, aunque solo se necesite descargar uno de los ficheros GGUF.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Harsha001/Kolibri-1.1-ROCmFPX
- Modelo base: https://huggingface.co/Aleph-Alpha/Kolibri-1.1
- GGUF oficial de Aleph Alpha: https://huggingface.co/Aleph-Alpha/Kolibri-1.1-GGUF
- Kolibri-1-BF16 (version anterior): https://huggingface.co/Aleph-Alpha/Kolibri-1-BF16
- Guia de uso responsable: https://huggingface.co/Aleph-Alpha/Kolibri-1.1/blob/main/RESPONSIBLE_USE.md
- Fork ROCmFPX (rama kolibri-1.1): https://github.com/HarshaVardhan3002/ROCmFPX/tree/kolibri-1.1
- Repositorio ROCmFPX: https://github.com/HarshaVardhan3002/ROCmFPX
- Otro modelo del mismo autor mencionado en la model card: https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
