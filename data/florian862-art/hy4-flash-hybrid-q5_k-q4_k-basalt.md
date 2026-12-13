# florian862-art/Hy4-flash-Hybrid-Q5_K-Q4_K-Basalt

## Resumen

Hy4-flash Hybrid 25L-Q5_K / 16L-Q4_K-Q5_K for Basalt es un empaquetado cuantizado no oficial del modelo multimodal tencent/Hy4-flash, publicado por el usuario florian862-art. El modelo base es un transformer disperso de tipo Mixture of Experts (MoE) con 220 000 millones de parametros totales y 12 000 millones activos, desarrollado por Tencent, que procesa entradas de imagen y texto y genera texto (pipeline image-text-to-text). Este pack concreto redistribuye los pesos en formato `.basalt` v2 para el motor de inferencia Basalt, con una mezcla de cuantizaciones K-quant por capas.

La relevancia de este empaquetado radica en que reduce el peso en disco a 159,67 GiB y la carga en RAM+VRAM a 98,2 GiB, frente a los 169,60 GiB y 107,2 GiB de la variante Q6_K/NVFP4 del mismo autor, manteniendo una divergencia media (KLD) muy cercana. Ademas, elimina la dependencia de NVFP4 y de hardware Blackwell, por lo que funciona en GPUs Ada y Ampere (RTX 3090, RTX 4090) ademas de las RTX 50-series. Esta pensado para despliegues locales en estaciones de trabajo con 128-192 GB de RAM y una o dos GPUs de 16 GB.

El pack se construyo directamente desde el checkpoint BF16 oficial de Tencent (148 shards) con redondeo determinista y sin datos de calibracion ni `imatrix`, lo que lo convierte en una opcion reproducible para quienes quieran ejecutar Hy4-flash en Basalt sin depender de pesos de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text); 25 capas MoE sensibles en Q5_K y 16 capas menos sensibles en Q4_K (gate/up) + Q5_K (down) |
| Parametros totales | 220 000 millones (220B) |
| Parametros activos | 12 000 millones (12B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q5_K, Q4_K, Q8_0 (densas), F8_E4M3_RAW (Engram), BF16 (head, vision SigLIP2, drafter DFly2) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | tencent-hy-license (licencia propia de Tencent, enlazada desde el modelo base) |
| Formato de pesos | `.basalt` v2 (archivo autocontenido); no incluye safetensors ni GGUF |
| Tamano en disco | 171 442 325 083 bytes (159,67 GiB / 171,44 GB) |
| RAM+VRAM cargada | 98,2 GiB (la tabla Engram de 59,01 GiB queda mapeada en SSD via `mmap`) |
| Motor de inferencia | Basalt, upstream `main` (PR #1239 y PR #955 fusionados); releases > v0.6.2 |
| SHA-256 | c1f5fd552db143f3acbd66fee4c861a18a7a826c0865feac2b011670b0a71ff7 |

## Arquitectura y entrenamiento

El modelo base Hy4-flash es un transformer disperso de tipo Mixture of Experts con 220B parametros totales y 12B activos por token, lo que permite un coste de computo por token comparable a un modelo denso de 12B. La variante multimodal incorpora un codificador de vision SigLIP2 (mantenido en BF16 en este pack) para procesar imagenes junto con texto, y un drafter DFly2 en BF16 que habilita decodificacion especulativa. El pack incluye ademas una tabla Engram de 59,01 GiB almacenada en formato F8_E4M3_RAW y mapeada en disco, que no se carga en memoria.

Este empaquetado concreto no reentrena ni calibra el modelo: parte del checkpoint BF16 oficial de Tencent (148 shards) y aplica redondeo determinista y no calibrado, sin pesos de terceros ni datos de calibracion. La estrategia de cuantizacion es por capas segun sensibilidad: las 25 capas MoE mas sensibles usan Q5_K, y las 16 restantes usan Q4_K en las proyecciones `gate`/`up` y Q5_K en `down`. Las capas densas se guardan en Q8_0, y el head, la vision y el drafter permanecen en BF16. Los detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento a partir de entradas multimodales (imagen + texto) gracias al codificador SigLIP2.
- Procesamiento de imagenes y texto en un unico pipeline image-text-to-text.
- Decodificacion especulativa mediante el drafter DFly2 incluido en BF16, orientada a reducir latencia.
- Soporte multilingue limitado a ingles y chino.
- Ejecucion en CPU con kernels AVX2 K-quant multi-token (PR #955) y soporte de down-projection MoE agrupada en Q5_K (PR #1239).
- Compatibilidad con reparto de expertos en VRAM entre dos GPUs de 16 GB (hasta 242 slots de expertos en este pack).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos escaneados con imagenes: el modelo puede recibir una pagina como imagen junto a una pregunta en texto y generar una respuesta o extraccion de datos, aprovechando el pipeline image-text-to-text y el codificador SigLIP2.
- Asistentes locales de investigacion en ingles y chino: al ejecutarse en una estacion de trabajo con 128-192 GB de RAM, permite conversaciones privadas sin enviar datos a la nube, con la ventana de contexto que ofrezca el modelo base.
- Procesamiento por lotes de imagenes con descripcion o clasificacion: el pack cabe en configuraciones de 96-128 GB y puede alimentar pipelines offline de etiquetado o resumen de imagenes.
- Despliegue en hardware Ada/Ampere: al no requerir NVFP4 ni Blackwell, se puede montar en servidores con RTX 3090 o RTX 4090, lo que abarata la infraestructura frente a soluciones que exigen GPUs de nueva generacion.
- Reparto multi-GPU en dos tarjetas de 16 GB: el pack ofrece 242 slots de expertos en VRAM (154/88), lo que permite servir el modelo en una workstation domestica con dos RTX 5070 Ti 16 GB.
- Evaluacion y comparacion de cuantizaciones: con metricas KLD publicadas (0,14435 de media y 2,4083 en p99 sobre 25 500 filas), sirve como referencia para medir el impacto de distintas estrategias de cuantizacion en modelos MoE multimodales.
- Integracion en el motor Basalt: util para desarrolladores que ya usan Basalt y quieren probar Hy4-flash sin descargar el checkpoint BF16 completo ni depender del pack oficial NVFP4.

## Benchmarks y rendimiento

Los datos disponibles son metricas de divergencia de cuantizacion medidas con `basalt-bench --kld 100 --kld-t 1 --kld-base hy4flash-bf16-base.kld --kv fp8` sobre 25 500 filas (PPL base 18,4162):

| Pack | Tamano en disco | RAM+VRAM cargada | KLD medio (100-ch) | KLD p99 | Top-1 |
|---|---:|---:|---:|---:|---:|
| 25L-Q6_K / 16L-NVFP4 | 169,6 GiB | 107,2 GiB | 0,13973 | 2,4752 | 89,29% |
| **25L-Q5_K / 16L-Q4_K-Q5_K (este pack)** | **159,7 GiB** | **98,2 GiB** | **0,14435** | **2,4083** | **88,86%** |
| Hy4-flash-NVFP4 oficial | 147,8 GiB | 85,4 GiB | 0,209 | ~3,21 | 86,14% |
| 25L-Q4_K / 16L-Q3_K (Compact) | 139,7 GiB | 78,2 GiB | 0,23735 | 3,7949 | 85,08% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las cifras anteriores miden fidelidad de cuantizacion, no calidad en tareas.

## Requisitos de hardware

- VRAM: aproximadamente 7,2 GiB en GPU para el pack completo; el resto (unos 91,0 GiB) se carga en RAM del sistema. La tabla Engram de 59,01 GiB permanece mapeada en SSD NVMe y no cuenta en memoria cargada.
- RAM recomendada: 128-192 GB para este pack. Con 128 GB el margen es ajustado; 192 GB es la recomendacion holgada.
- GPU: funciona en Blackwell (RTX 50-series), Ada (RTX 4090) y Ampere (RTX 3090), sin requisito de NVFP4. El autor lo construyo y probo en una estacion con 2x RTX 5070 Ti 16 GB.
- Reparto multi-GPU: en dos GPUs de 16 GB caben 242 slots de expertos en VRAM (154/88), 37 mas que el pack Q6_K/NVFP4.
- Opciones de despliegue: motor Basalt, compilado desde `main` o desde un release posterior a v0.6.2 (los binarios v0.6.2 previos a la fusion de #1239 no incluyen el soporte de down-projection MoE en Q5_K). No hay soporte indicado para vLLM, llama.cpp, Ollama ni TGI, ya que el formato es `.basalt`.
- Latencia y throughput: no disponible en la informacion proporcionada. El pack incluye kernels AVX2 K-quant multi-token y decodificacion especulativa con DFly2, orientados a mejorar velocidad en CPU, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo / pack | Parametros | Contexto | KLD medio | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| Hy4-flash Hybrid Q5_K/Q4_K (este pack) | 220B totales / 12B activos | no disponible | 0,14435 | tencent-hy-license | `.basalt` v2, comunidad |
| Hy4-flash Hybrid Q6_K/NVFP4 | 220B / 12B activos | no disponible | 0,13973 | tencent-hy-license | `.basalt` v2, comunidad |
| Hy4-flash-NVFP4 oficial | 220B / 12B activos | no disponible | 0,209 | tencent-hy-license | `.basalt` v2, oficial |
| Hy4-flash Hybrid Q4_K/Q3_K Compact | 220B / 12B activos | no disponible | 0,23735 | tencent-hy-license | `.basalt` v2, comunidad |

No se dispone de datos de benchmarks de tareas que permitan comparar con modelos de otros fabricantes de tamano o categoria similares.

## Limitaciones y advertencias

- Es un pack no oficial de la comunidad: no lo publica Tencent y su calidad depende del proceso de cuantizacion del autor.
- La licencia tencent-hy-license es una licencia propia de Tencent; es necesario revisar sus terminos antes de cualquier uso comercial, ya que puede imponer restricciones adicionales.
- Solo soporta ingles y chino; no hay soporte declarado de castellano ni de otros idiomas.
- La longitud de contexto del modelo base no se documenta en la informacion disponible, lo que impide planificar despliegues con requisitos de contexto largo.
- La cuantizacion introduce divergencia respecto al BF16: KLD medio de 0,14435 y p99 de 2,4083, con un Top-1 del 88,86%. Aunque el KLD medio queda a 0,0046 del pack Q6_K, la cola de la distribucion sigue siendo imperfecta.
- Requiere el motor Basalt y una version compilada desde `main` o posterior a v0.6.2; los binarios v0.6.2 previos no incluyen el soporte necesario para este pack.
- El modelo puede alucinar, como cualquier LLM; no se han publicado evaluaciones de sesgo ni de robustez en la informacion disponible.
- El requisito de 128-192 GB de RAM limita su uso a estaciones de trabajo o servidores; no cabe en equipos de consumo convencionales.
- El formato `.basalt` no es portable a otros motores de inferencia, lo que reduce la flexibilidad de despliegue.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/florian862-art/Hy4-flash-Hybrid-Q5_K-Q4_K-Basalt
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Licencia del modelo base: https://huggingface.co/tencent/Hy4-flash/blob/main/LICENSE
- Repositorio del motor Basalt: https://github.com/jesdga95/basalt
- PR #1239 (soporte Q5_K en down-projection MoE): https://github.com/jesdga95/basalt/pull/1239
- PR #955 (kernels AVX2 K-quant multi-token): https://github.com/jesdga95/basalt/pull/955
- Documentacion de Hy4-flash en Basalt: https://github.com/jesdga95/basalt/blob/main/docs/models/hy4-flash.md
- Informe de precision de packs hibridos: https://github.com/jesdga95/basalt/blob/main/docs/precision/hy4-flash.md
- Pack oficial Hy4-flash-NVFP4: https://huggingface.co/jesdga/Hy4-flash-Basalt
- Pack Q6_K/NVFP4 del mismo autor: https://huggingface.co/florian862-art/Hy4-flash-Hybrid-Q6_K-NVFP4-Basalt
- Pack Q4_K/Q3_K Compact del mismo autor: https://huggingface.co/florian862-art/Hy4-flash-Hybrid-Q4_K-Q3_K-Basalt
