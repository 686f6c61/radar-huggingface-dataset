# kuromo-01/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-Basalt

## Resumen

Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-Basalt es una conversion independiente al formato Basalt v2 (`.basalt`) realizada por el usuario kuromo-01 a partir de los pesos BF16 verificados de HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-BF16, que a su vez deriva del modelo base Qwen/Qwen4-35B-A3B. Se trata de un modelo multimodal de tipo image-text-to-text con arquitectura MoE de 35.000 millones de parametros totales y 3.000 millones activos, en su variante "Uncensored" con ajuste "Aggressive".

La relevancia de esta publicacion reside en su empaquetado: cuantiza los 40x256 expertos enrutados a NVFP4 mediante cuantizacion RTN (round-to-nearest) sin calibracion, aplica un layout canonico "one-copy" con proyecciones densas en int8 (`--dense-i8 only`), cabeza de salida en int8 (`--head-i8`), `--ple-q q8_0` y `--hc-fp8`, e incluye un drafter DFlash 2 convertido (proveniente de RadixArk/Qwen4-35B-A3B-Dflash2, Apache 2.0) para decodificacion especulativa. El resultado es un repositorio de 44,5 GB que reduce sustancialmente el peso respecto al BF16 original (33 shards safetensors).

El modelo se distribuye bajo licencia `apache-2.0-with-hauhaucs-addendum`, con obligaciones de atribucion publica y divulgacion de hashes SHA-256 upstream para uso comercial. El pack esta orientado a inferencia multimodal con vision, tool calling y decodificacion especulativa mediante MTP (multi-token prediction) y DFlash 2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) multimodal image-text-to-text; 40 expertos enrutados por capa x 256, con proyecciones densas, cabeza de salida y modulos auxiliares en el layout Basalt "one-copy" |
| Parametros totales | 35B (según la denominacion del modelo) |
| Parametros activos | 3B aprox. (denominacion "A3B") |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 con RTN (sin calibracion ni pasada GPTQ) en expertos enrutados; int8 en proyecciones densas y cabeza de salida; q8_0 en PLE; fp8 en HC |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0-with-hauhaucs-addendum (categoria `other`) |
| Formato de pesos | Basalt v2 (`.basalt`); BF16 original de referencia en safetensors (33 shards) |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE multimodal heredado de Qwen/Qwen4-35B-A3B, con 40 expertos enrutados por capa y 256 per Expert, segun los argumentos de cuantizacion documentados (`--expert-device cuda --expert-batch 64`, `--expert` sobre "40 x 256"). El pack Basalt incluye componentes especiales: PLE cuantizado a q8_0 (`--ple-q q8_0`), proyecciones densas e `head` en int8 (`--dense-i8 only`, `--head-i8`), modulos HC en fp8 (`--hc-fp8`) y el layout canonico "one-copy". Se acompaña de un drafter DFlash 2 convertido para decodificacion especulativa, ademas de soporte MTP (multi-token prediction).

La conversion parte de revision concreta del BF16 (`4731480cd413a6bd17e54d05b8829dcf33a370bf`), generada con `jesdga95/basalt` en el commit `d4ea895400434f29eff655e791c356eb245f211f`. Los expertos enrutados se cuantizaron con NVFP4 RTN directamente desde BF16, lo que evita la fase de calibracion de activaciones pero puede introducir mayor error de cuantizacion que una pasada GPTQ con calibracion. No se dispone de informacion detallada sobre el entrenamiento (numero de tokens, composicion del dataset, RLHF/DPO) en la informacion disponible; el modelo deriva de Qwen/Qwen4-35B-A3B y de su ajuste posterior "Uncensored-HauhauCS-Aggressive".

## Capacidades

- Generacion de texto multimodal: pipeline `image-text-to-text`, con capacidad de proceso conjunto de imagenes y texto (tag `vision`, `multimodal`).
- Razonamiento y generacion de codigo y matematicas: heredados del Qwen4-35B-A3B base, aunque sin benchmarks publicados en la informacion disponible.
- Soporte de decodificacion especulativa mediante drafter DFlash 2 y multi-token prediction (MTP).
- Inferencia en formato Basalt v2 (`basalt` como libreria), con cuantizacion NVFP4 optimizada para aceleradores con soporte fp4 (arquitectura hopper/blackwell).
- Modelo desinhibido ("Uncensored" con ajuste "Aggressive"): menor adherencia a restricciones de contenido del modelo original.
- Idiomas y tool calling: no disponibles explicitamente en la informacion proporcionada.

## Casos de uso

- Atencion al cliente multimodal en produccion: el modelo acepta texto e imagen, y con 35B/3B activos permite atender conversaciones multi-turno con coste de inferencia de un modelo "A3B", aunque la longitud de contexto no esta documentada en este pack.
- Analisis de imagen y generacion de descripcion tecnica: casos como inspeccion visual de componentes o extraccion de datos de capturas de pantalla y documentos, usando el pipeline `image-text-to-text` en entornos Basalt.
- Generacion de codigo asistida en IDE o CI/CD: el modelo base Qwen4-35B-A3B esta orientado a codigo; este pack moviliza solo 3B activos con cuantizacion NVFP4, adecuado para throughput alto en GPUs modernas si el runtime Basalt lo soporta.
- Despliegue con decodificacion especulativa: iteraciones en las que la latencia por token sea critica pueden aprovechar el drafter DFlash 2 incluido para acelerar la generacion sin cambiar el modelo objetivo.
- Experimentacion de investigacion en sujetos desinhibidos: entornos academicos que analizan comportamiento de modelos "uncensored" para estudios de seguridad, sesgo o adherencia a politicas.
- Evaluacion y validacion de cuantizacion paralela: comparar los pesos NVFP4 RTN frente al BF16 original permite medir perdida de calidad por cuantizacion en un MoE multimodal de 35B.
- Inferencia en servidores con acceleradores FP4: despliegue en entornos con soporte NVFP4 nativo, aprovechando el layout "one-copy" para reducir copias de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 44,5 GB; el peso cuantizado NVFP4 de expertos mas int8 en densos y cabezas situa la inferencia en torno a ese orden de magnitud, sin cifras oficiales de VRAM en inferencia documentadas.
- GPU recomendadas: no disponible; las etiquetas NVFP4 y fp8 implican aceleradores con soporte de formato float4/float8 (familia H100/H200/Blackwell B200, o equivalentes en otras plataformas si el runtime Basalt lo permite).
- Cabeza en consumer GPU: no disponible; 44,5 GB excede una RTX 4090 (24 GB) en una sola tarjeta en la configuracion publicada.
- Opciones de despliegue: inferencia orientada al runtime/modelo Basalt v2 (`.basalt`) con el drafter DFlash 2; vLLM, llama.cpp, Ollama y TGI no estan documentados para este formato en la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmark | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive (Basalt NVFP4) | 35B totales / ~3B activos (MoE) | no disponible | no disponible | apache-2.0-with-hauhaucs-addendum | Hugging Face (basalt v2, 44,5 GB) |
| HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-BF16 | 35B totales / ~3B activos (MoE) | no disponible | no disponible | no disponible | Hugging Face (BF16, 33 shards safetensors) |
| Qwen/Qwen4-35B-A3B | 35B totales / ~3B activos (MoE) | no disponible | no disponible | no disponible | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 (drafter) | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Cuantizacion NVFP4 RTN sin calibracion: al redondear directamente desde BF16 sin pass de calibracion/GPTQ en los 40x256 expertos enrutados, es esperable una degradacion de calidad superior a la de una cuantizacion calibrada; no hay mediciones publicadas que cuantifiquen la perdida.
- Sesgos y alucinaciones: no hay informacion publicada sobre evaluaciones de sesgos o alucinacion; el modelo base Qwen y el ajuste "Uncensored Aggressive" implican una reduccion de filtros de seguridad, lo que aumenta el riesgo de contenido perjudicial o inapropiado en produccion.
- Idiomas, contexto y comportamiento de tool calling: no documentados en la informacion disponible; no asumir capacidades no confirmadas.
- Licencia restrictiva: `apache-2.0-with-hauhaucs-addendum` exige para uso comercial atribucion publica prominente a HauhauCS, enlace directo al lanzamiento oficial y divulgacion de los SHA-256 upstream aplicables; ademas, el drafter DFlash 2 esta bajo Apache 2.0 con su propia atribucion.
- Integridad: el manifest firmado cubre solo el lanzamiento BF16 original; el archivo Basalt convertido (SHA-256 `24cf60396422fef9b780f9162f273b0cf78a6fed7b4bdfde17e3c4eb6c583d21`) no esta cubierto por dicho manifest, por lo que conviene verificar el hash manualmente.
- Runtime: el repo usa la libreria `basalt` con formato `.basalt`, no estandar en ecosistemas como GGUF o safetensors; la cadena de herramientas es menos madura que vLLM/llama.cpp y puede requerir soporte especifico de aceleradores NVFP4.
- Repositorio recien creado (descargas y likes a 0 en el momento de la consulta): sin validacion comunitaria de calidad ni de estabilidad de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kuromo-01/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-Basalt
- Modelo Base BF16 (HauhauCS): https://huggingface.co/HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-BF16
- Modelo Base Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash 2 (RadixArk): https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Licencia del drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2/blob/162f0a55c9d0649a91eaf7d4514df15f6c5c95c8/LICENSE
- Herramienta de conversion Basalt: https://github.com/jesdga95/basalt (commit `d4ea895400434f29eff655e791c356eb245f211f`)
- Archivos de licencia y NOTICE del repositorio: `./LICENSE` y `./NOTICE`
- Manifest de hashes de HauhauCS: `./HauhauCS-RELEASE-MANIFEST.json`
