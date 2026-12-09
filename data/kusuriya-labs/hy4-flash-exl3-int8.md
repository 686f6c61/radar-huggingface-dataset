# kusuriya-labs/Hy4-flash-EXL3-INT8

## Resumen

Hy4-flash-EXL3-INT8 es un repositorio de cuantizacion del modelo base tencent/Hy4-flash, publicado por kusuriya-labs para su motor de inferencia shelf. No se trata de un modelo nuevo, sino de un paquete de pesos cuantizados en formato EXL3-INT8 junto con artefactos auxiliares: tablas Engram Ngram4 (un modelo de n-gramas cuantizado) y un drafter DFly2 para decodificacion especulativa. El objetivo es permitir ejecutar Hy4-flash en hardware AMD ROCm (el autor cita 4x R9700) con un consumo de memoria muy inferior al de los pesos originales.

La revision principal (`4bpw`) ocupa 133,68 GiB y aplica cuantizacion EXL3-INT8 con una media de 4,0207 bits por peso en el decoder y LM head a 6 bits. Existe tambien una variante experimental `3.5bpw` (124,67 GiB) que no supero los criterios de aceptacion del autor. Las tablas Engram Ngram4 (30,73 GiB) y el drafter DFly2 (0,40 GiB) se distribuyen en ramas separadas y deben extraerse en directorios distintos.

La relevancia de esta ficha es acotada: no es cargable con Transformers, vLLM ni ExLlamaV3 estandar, y depende del runtime shelf. Ademas, la licencia Tencent Hy License 1.0 impone condiciones de redistribucion y una clausula especifica para MaaS (articulo 10). Es material de interes para quien ya opere Hy4-flash en ROCm y quiera reducir huella de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base tencent/Hy4-flash); pesos cuantizados EXL3-INT8 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3-INT8: `4bpw` (recomendado, media 4,0207 bpw, LM head 6-bit), `3.5bpw` (experimental, media 3,499996 bpw, mezcla 3/4-bit en expertos); drafter DFly2 a 4 bpw; tablas Engram en `ngram-q` v1 (`codec: lloyd-row-f16`) |
| Idiomas soportados | en, zh, ja |
| Licencia | Tencent Hy License 1.0 (no es Apache 2.0) |
| Formato de pesos | EXL3-INT8 (ramas `4bpw`, `3.5bpw`), tablas Engram (`engram-ngram4`), drafter (`dfly-4bpw`); requiere runtime shelf |

## Arquitectura y entrenamiento

El repositorio no documenta el entrenamiento del modelo base; toda la informacion disponible corresponde al proceso de cuantizacion. El cuerpo del modelo se serializa en formato EXL3-INT8 con un identificador de multiplicador (`mul1 = 0x00DCD12D`) y un promedio de 4,0207 bits por peso en el decoder, con la LM head en 6 bits. La variante `3.5bpw` mezcla precisiones de 3 y 4 bits en las capas de expertos, lo que sugiere que el modelo base emplea una arquitectura con expertos (MoE), aunque el numero de parametros totales y activos no se especifica.

Los artefactos auxiliares son los tecnicamente mas distintivos. Las tablas Engram Ngram4 se cuantizan con el perfil `ngram4` y el codec `lloyd-row-f16`, organizadas en 4 capas x 16 cabeceras = 64 tablas, con un error L2 relativo medio de 0,0891 y maximo de 0,0902 respecto a la muestra de calibracion. El drafter DFly2, de solo 0,40 GiB, se entrena para decodificacion especulativa con 5 tokens de especulacion sobre las capas objetivo `[25, 29, 33, 37, 41]` del modelo principal. La integracion de estos tres componentes (cuerpo, Engram y drafter) es lo que habilita el modo de decodificacion rapida descrito por el autor.

## Capacidades

- Generacion de texto en ingles, chino y japones, heredada del modelo base Hy4-flash.
- Decodificacion especulativa mediante el drafter DFly2, con 5 tokens de especulacion por paso.
- Uso de tablas Engram Ngram4 como componente adicional de modelado de n-gramas, integrado a traves de `--engram-dir`.
- Despliegue en hardware AMD ROCm (tag `rocm`), con soporte de tensor parallelism (TP) y expert parallelism (EP) segun la tabla de colocacion `owners.json`.
- Verificacion de integridad de las tablas Engram mediante `SHA256SUMS.ngram4.txt` y la herramienta `ngram_quantize.py verify`.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Inferencia de Hy4-flash en clústeres AMD ROCm: el paquete `4bpw` permite servir el modelo en 4x R9700 con TP=4 y EP=1, un escenario en el que los pesos en precision original no cabrian con holgura. Es el caso de uso principal declarado por el autor.
- Despliegue con latencia reducida: la combinacion de cuerpo `4bpw` y drafter `dfly-4bpw` alcanza 77,1-126,3 tok/s en decodificacion, adecuada para asistentes interactivos donde el tiempo por token es critico.
- Evaluacion comparativa de cuantizaciones: la rama `3.5bpw` sirve como referencia experimental para medir la perdida de calidad frente a `4bpw` (25,06 tok/s y L2 relativo en CPU de 0,153211), util en procesos internos de seleccion de checkpoint.
- Archivado y distribucion controlada de pesos cuantizados: la separacion en ramas (`4bpw`, `engram-ngram4`, `dfly-4bpw`) facilita descargar solo los artefactos necesarios mediante `hf download --revision`, reduciendo el ancho de banda en despliegues por etapas.
- Investigacion sobre decodificacion especulativa: el drafter DFly2 con capas objetivo fijas permite reproducir y analizar el impacto del numero de tokens de especulacion en el throughput sin reentrenar el modelo.
- Verificacion de integridad en pipelines de MLOps: los checksums SHA-256 de las tablas Engram y la herramienta de validacion de formato permiten integrar la comprobacion en un pipeline de CI antes de arrancar el servidor shelf.
- Servicio multilingue acotado a en/zh/ja: para productos dirigidos a esos tres mercados, el modelo base cubre la generacion sin necesidad de modelos adicionales, siempre que se respete la licencia.

## Benchmarks y rendimiento

Los unicos datos publicados por el autor son metricas de decodificacion y una prueba de calidad parcial, no benchmarks academicos estandar.

| Metrica | `4bpw` | `3.5bpw` |
|---|---|---|
| Throughput de decodificacion | 77,1-126,3 tok/s (4x R9700, EP=1, TP=4, con `dfly-4bpw`) | 25,06 tok/s |
| Error L2 relativo en CPU | no disponible | 0,153211 |
| PopQA (300 preguntas, coincidencia exacta) | 112/300 | no disponible |
| Error L2 relativo de tablas Engram | 0,0891 medio / 0,0902 maximo | no aplica |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM para el cuerpo `4bpw`: 133,68 GiB de pesos; con overhead de KV cache y activaciones, se recomienda un minimo de 160-192 GiB agregados en el conjunto de GPUs.
- VRAM para el cuerpo `3.5bpw`: 124,67 GiB de pesos, con requisitos agregados similares.
- VRAM adicional: 30,73 GiB para las tablas Engram Ngram4 y 0,40 GiB para el drafter DFly2, en directorios separados.
- GPU validadas por el autor: 4x AMD Radeon R9700 con ROCm (configuracion EP=1, TP=4). No se documentan pruebas en A100, H100 ni RTX 4090.
- No cabe en una GPU de consumo individual; requiere despliegue multi-GPU.
- Opciones de despliegue: exclusivamente el servidor `shelf-server` del proyecto kusuriya-labs/shelf, con flags `--model-dir`, `--engram-dir`, `--dfly-dir`, `--placement` y `--port`. No es cargable con Transformers, vLLM, llama.cpp, Ollama, TGI ni ExLlamaV3 estandar.
- Throughput medido: 77,1-126,3 tok/s en decodificacion con el drafter activo. No se publica latencia de prefill ni throughput de prompt processing.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Runtime |
|---|---|---|---|---|---|
| Hy4-flash-EXL3-INT8 (`4bpw`) | no disponible | no disponible | EXL3-INT8 4 bpw | Tencent Hy License 1.0 | shelf (ROCm) |
| tencent/Hy4-flash (original) | no disponible | no disponible | BF16/FP16 presumiblemente | Tencent Hy License 1.0 | ecosistema estandar |
| Otras cuantizaciones GGUF/AWQ de Hy4-flash | no disponible | no disponible | GGUF, AWQ | Tencent Hy License 1.0 | llama.cpp, vLLM |

No se dispone de datos suficientes en la informacion proporcionada para comparar parametros, contexto ni rendimiento con alternativas de la misma categoria. La comparativa queda limitada a la relacion entre este paquete y el modelo base.

## Limitaciones y advertencias

- Dependencia total del runtime shelf: no es cargable por Transformers, vLLM ni ExLlamaV3 upstream, lo que limita la portabilidad y ata el despliegue al proyecto kusuriya-labs.
- La variante `3.5bpw` no supero los criterios de aceptacion del autor (throughput de 25,06 tok/s y L2 relativo de 0,153211); no debe usarse en produccion.
- Solo tres idiomas declarados (en, zh, ja); el rendimiento fuera de ellos no esta documentado y probablemente sea deficiente.
- Licencia Tencent Hy License 1.0, no Apache 2.0: impone condiciones de redistribucion y una clausula especifica de MaaS (articulo 10) que afecta a quien ofrezca el modelo como servicio.
- Riesgo de alucinacion inherente al modelo base; no se documentan evaluaciones de fidelidad factual mas alla de las 112/300 coincidencias exactas en PopQA.
- Sin datos publicados sobre sesgos, robustez frente a prompts adversarios ni comportamiento en contextos largos.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validacion independiente por parte de la comunidad.
- El proceso de descarga exige separar explicitamente cuerpo, Engram y drafter en directorios distintos; un despliegue mal configurado fallara al arrancar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kusuriya-labs/Hy4-flash-EXL3-INT8
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Runtime shelf: https://github.com/kusuriya-labs/shelf
- Documentacion de Hy4-flash en shelf: https://github.com/kusuriya-labs/shelf/blob/main/docs/user/hy4_flash.md
- Licencia (Tencent Hy License 1.0): https://huggingface.co/kusuriya-labs/Hy4-flash-EXL3-INT8/blob/main/LICENSE
