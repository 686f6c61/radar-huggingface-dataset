# Harsha001/Kolibri-1.1-ROCmFPX

## Resumen

Kolibri-1.1-ROCmFPX es una coleccion de cuantizaciones GGUF de baja precision del modelo Kolibri 1.1 de Aleph Alpha, un modelo de razonamiento de tipo mixture-of-experts (MoE) de 75.112.720.979 parametros totales, con aproximadamente 3.400 millones de parametros activos por token y disenado para aleman e ingles. Lo publica el usuario Harsha001, no Aleph Alpha, y su proposito es ofrecer pesos optimizados para GPUs AMD mediante los formatos ROCmFPX (tipos de peso de baja precision para Vulkan y HIP/ROCm), en particular para equipos con 128 GB de memoria como el Strix Halo (gfx1151).

El modelo base incorpora atencion dispersa (sparse attention) para contextos largos, modo de razonamiento y soporte de tool calling, y redondea sus claves y valores de atencion a NVFP4 tal como se entreno. Esta ficha es relevante ahora porque permite ejecutar un MoE de 75B en hardware AMD de consumo o semi-profesional con cuantizaciones de 4 y 8 bits, aunque requiere un fork especifico de llama.cpp (HV3002/ROCmFPX) y, segun el propio autor, los archivos aun no se han probado en hardware AMD real.

El repositorio ocupa 346,7 GB e incluye dos archivos: `Kolibri-1.1-Q8_0_ROCMFPX.gguf` (77,6 GB) y `Kolibri-1.1-Q4_0_ROCMFP4_STRIX.gguf` (40,2 GB, la opcion 4 bits recomendada). La licencia es Apache-2.0, la misma del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion dispersa (sparse attention) y redondeo NVFP4 de claves y valores |
| Parametros totales | 75.112.720.979 |
| Parametros activos | Aproximadamente 3.400 millones por token |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de ejecucion usa `-c 32768`) |
| Tipos de cuantizacion | Q8_0_ROCMFPX (8 bits), Q4_0_ROCMFP4_STRIX (4 bits, receta ajustada para Strix Halo gfx1151) |
| Idiomas soportados | Aleman (de) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (variantes ROCmFPX) |

## Arquitectura y entrenamiento

El modelo base es un mixture-of-experts de 75B parametros totales con unos 3,4B activos por token, lo que reduce el coste computacional por token frente a un denso de tamano equivalente. Incorpora atencion dispersa para manejar contextos largos con menos computo, y en el runtime se implementa mediante operaciones especificas (`LIGHTNING_INDEXER`, `TOP_K_MASK`). Ademas, Kolibri 1.1 redondea sus claves y valores de atencion a NVFP4 tal como se hizo durante el entrenamiento, lo que requiere una operacion ggml nueva (`ROUND_NVFP4`) presente en el fork.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, ya que la informacion proporcionada no los incluye. El proceso de cuantizacion si esta documentado: conversion de FP8 a BF16 con `convert_hf_to_gguf.py`, generacion de una importance matrix con `calibration_datav3` en bloques de 4096 tokens, y cuantizacion con `llama-quantize --imatrix` y `LLAMA_ROCMFPX_TENSOR_SCALE=1`. Este ultimo ajuste multiplica cada tensor de pesos (cada experto en las capas MoE) por una potencia de dos antes de cuantizar y guarda la inversa en un tensor `.scale` que el fork aplica a la salida del matmul, evitando la perdida de precision que sufririan los pesos pequenos con la escala fija por bloque de 32 pesos de ROCmFPX.

## Capacidades

- Generacion de texto conversacional en aleman e ingles.
- Razonamiento explicito en modo de razonamiento (reasoning mode), con etiquetas think segun la model card.
- Soporte de tool calling / function calling.
- Capacidad de agentes y razonamiento multi-paso.
- Contexto largo gracias a la atencion dispersa del modelo base.
- Capacidades multilingues limitadas a aleman e ingles.
- No se mencionan capacidades de vision, audio ni otras modalidades en la informacion disponible.

## Casos de uso

- Atencion al cliente en aleman: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a la atencion dispersa, y su soporte nativo de aleman lo hace adecuado para mercados DACH sin traduccion intermedia.
- Asistentes de codigo con tool calling: puede integrarse en pipelines donde el modelo invoque funciones o herramientas externas, aprovechando el modo de razonamiento para descomponer tareas antes de emitir llamadas.
- Agentes autonomos multi-paso: el soporte de razonamiento y tool calling permite construir flujos donde el modelo planifica, ejecuta herramientas y revisa resultados en varias iteraciones.
- Despliegue local en estaciones de trabajo AMD: con la cuantizacion de 4 bits (40,2 GB) cabe en un Strix Halo de 128 GB, lo que permite ejecutar un MoE de 75B en hardware AMD sin GPU de datacenter.
- Procesamiento de documentos largos en ingles y aleman: la ventana de contexto extendida y la atencion dispersa facilitan resumenes y extraccion sobre textos extensos.
- Prototipado de investigacion sobre cuantizacion de baja precision: los archivos y la metodologia documentada (imatrix, tensor scaling, KLD medido) sirven como referencia para estudiar el impacto de ROCmFPX en modelos MoE.

## Benchmarks y rendimiento

El autor publica mediciones de calidad de cuantizacion sobre WikiText-2 (8 fragmentos de 4096 tokens, backend CPU del fork), tomando como referencia un `Q8_0` estandar de llama.cpp del modelo BF16 (PPL 8.540). Solo se midio texto en ingles.

| Archivo | Tamano | PPL | KLD | Same top |
|---|---:|---:|---:|---:|
| `Kolibri-1.1-Q8_0_ROCMFPX.gguf` | 77,6 GB | 8,577 | 0,0712 | 91,52% |
| `Kolibri-1.1-Q4_0_ROCMFP4_STRIX.gguf` | 40,2 GB | 8,641 | 0,1433 | 86,40% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: unos 77,6 GB para la cuantizacion de 8 bits y unos 40,2 GB para la de 4 bits, mas el overhead de contexto KV.
- GPU recomendadas: el autor apunta a Strix Halo (gfx1151) con 128 GB de memoria como objetivo principal; no se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: la variante de 4 bits (40,2 GB) esta pensada para sistemas con 128 GB de memoria unificada como Strix Halo; no cabe en GPUs consumer con 24 GB.
- Opciones de despliegue: exclusivamente el fork HV3002/ROCmFPX de llama.cpp (rama `main`), compilado con `-DGGML_VULKAN=ON` o `-DGGML_HIP=ON -DAMDGPU_TARGETS=gfx1151`, usando `llama-server`. No cargan en llama.cpp estandar, LM Studio, Ollama ni builds antiguas de ROCmFPX.
- Latencia y throughput: no disponibles; el autor advierte que con Vulkan las operaciones pequenas (redondeo NVFP4 y atencion dispersa) se ejecutan en CPU porque aun no hay kernels Vulkan, lo que reduce la velocidad.
- Nota de ejecucion: con mas de una secuencia paralela, la atencion dispersa requiere `--kv-unified`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kolibri-1.1-ROCmFPX (esta ficha) | 75,1B totales, ~3,4B activos | No disponible | Apache-2.0 | GGUF ROCmFPX, requiere fork |
| Aleph-Alpha/Kolibri-1.1-GGUF | 75,1B totales, ~3,4B activos | No disponible | Apache-2.0 | GGUF estandar de llama.cpp |
| Aleph-Alpha/Kolibri-1-BF16 | 75,1B totales, ~3,4B activos | No disponible | Apache-2.0 | BF16, ~75 GB |

La diferencia clave frente a las publicaciones oficiales de Aleph Alpha es el formato de cuantizacion: ROCmFPX ofrece tipos de baja precision para AMD con una receta especifica (tensor scaling e imatrix) y mediciones de KLD, pero exige el fork y no esta probado en hardware AMD segun el autor. La version oficial GGUF funciona en llama.cpp estandar.

## Limitaciones y advertencias

- Los archivos no se han probado en hardware AMD real; el propio autor lo advierte explicitamente.
- Requieren un build actual de la rama `main` de HV3002/ROCmFPX; llama.cpp estandar, LM Studio, Ollama y builds antiguas de ROCmFPX no los cargan.
- Con Vulkan no existen kernels para `ROUND_NVFP4`, `LIGHTNING_INDEXER` ni `TOP_K_MASK`, por lo que esas operaciones caen a CPU y el rendimiento baja.
- Con mas de una secuencia paralela es obligatorio `--kv-unified`.
- Solo se midio calidad de cuantizacion en texto en ingles; no hay evaluaciones en aleman ni de tareas de razonamiento o codigo.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion proporcionada.
- Cobertura linguistica limitada a aleman e ingles.
- Es un release no oficial de Aleph Alpha; conviene seguir la guia de uso responsable del modelo base.
- Licencia Apache-2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base y su documentacion de uso responsable.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Harsha001/Kolibri-1.1-ROCmFPX
- Modelo base: https://huggingface.co/Aleph-Alpha/Kolibri-1.1
- GGUF oficial de Aleph Alpha: https://huggingface.co/Aleph-Alpha/Kolibri-1.1-GGUF
- Kolibri-1-BF16: https://huggingface.co/Aleph-Alpha/Kolibri-1-BF16
- Guia de uso responsable: https://huggingface.co/Aleph-Alpha/Kolibri-1.1/blob/main/RESPONSIBLE_USE.md
- Fork ROCmFPX: https://github.com/HV3002/ROCmFPX
- PR de llama.cpp para soporte de Kolibri 1.1: PR #32891 (referenciado en la model card)
