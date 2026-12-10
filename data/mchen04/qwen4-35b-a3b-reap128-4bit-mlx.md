# mchen04/Qwen4-35B-A3B-REAP128-4bit-MLX

## Resumen

Este repositorio contiene un checkpoint cuantizado a 4 bits y podado con REAP128 del modelo Qwen4-35B-A3B, adaptado para su ejecucion en Apple Silicon mediante la libreria MLX y mlx-vlm. El autor, mchen04, mantiene una coleccion de nueve variantes del modelo base (Qwen/Qwen4-35B-A3B) que cubren distintos niveles de cuantizacion (BF16, 8, 6 y 4 bits) y de poda (REAP128 y REAP192), con el objetivo de hacer viable la inferencia de un modelo MoE de vision-lenguaje en equipos de memoria unificada limitada, como un Mac mini M4 de 24 GiB.

El modelo base es un MoE con capacidades de vision-lenguaje (pipeline image-text-to-text). Esta variante concreta aplica poda de saliencia REAP conservando 128 expertos y cuantizacion 4 bits con group size 64, y traslada la tabla PLE (n-gram) a un almacen externo mmap (`ple-store.json`) para no consumir memoria de GPU cableada. El resultado ocupa 22,70 GiB en disco, con 10,74 GiB de pesos residentes y 11,92 GiB de PLE externa, alcanzando un pico de memoria MLX de 13,13 GiB.

Es relevante porque demuestra que es posible ejecutar un MoE multimodal con contexto de 4096 tokens en hardware consumer de Apple con 24 GiB, a costa de sacrificar parte de la calidad (el autor marca explicitamente esta build como experimental tras fallar una prueba factual no vista). Para produccion, el propio autor recomienda la variante REAP192 4-bit verificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con vision-lenguaje (qwen4_moe), inferencia via mlx-vlm |
| Parametros totales | 19.367.565.203 (checkpoint; el base se denomina 35B-A3B) |
| Parametros activos | no disponible (el nombre indica A3B, pero no se detalla en la informacion) |
| Longitud de contexto | no disponible como maximo; se reportan pruebas hasta 4096 tokens |
| Tipos de cuantizacion | 4-bit MLX, group size 64 (esta build); la coleccion incluye 8, 6 y 4 bits, BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), con PLE externa en `ple-store.json` (mmap) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con capacidad de vision-lenguaje, identificado en los tags como `qwen4_moe` y `vision-language`. Esta variante aplica poda de saliencia REAP reteniendo 128 expertos, calibrada con 96 muestras de `gsm8k_train`, `wikitext2_train` y `mbpp_train` (seed 42, ponderacion de activaciones por router). Posteriormente se cuantiza a 4 bits con group size 64 en formato MLX.

La innovacion tecnica destacable es la gestion de la tabla PLE (n-gram) mediante un almacen externo mmap referenciado desde `text_config.ple_storage`, lo que evita que dicha tabla consuma memoria de GPU cableada y permite que el modelo residente quepa en 24 GiB. No se detalla en la informacion el numero de tokens de entrenamiento del modelo base ni si hubo RLHF/DPO; el autor indica que el modelo base fue publicado por Qwen (revision `849378c8db0d`).

## Capacidades

- Generacion de texto y razonamiento, con modo de razonamiento que emite etiquetas think (el fallo reportado consiste en no cerrar la etiqueta think en 256 tokens).
- Comprension de imagenes (image-text-to-text): descripcion de imagenes y QA visual.
- Respuesta a preguntas factuales y QA de texto (10/10 en la prueba held-out de texto).
- Capacidades multilingues: no disponibles en la informacion.
- Tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades de audio: no disponibles.

## Casos de uso

- Inferencia local en Mac con 24 GiB: el modelo cabe residente con un pico de 13,13 GiB, lo que permite ejecutarlo en un Mac mini M4 sin swap, adecuado para prototipado y demos offline.
- Descripcion de imagenes en local: mediante `mlx_vlm.generate` con `--image`, util para etiquetado automatico o accesibilidad sin enviar datos a la nube.
- QA visual sobre documentos o capturas: el modelo mantiene capacidades de vision (3/4 en la prueba held-out de vision), apropiado para extraccion de informacion de imagenes en entornos con requisitos de privacidad.
- Procesamiento de contexto medio (hasta 4096 tokens): con 34,8 tok/s de decodificacion a 4096 tokens, sirve para resumir conversaciones o documentos de extension moderada en local.
- Evaluacion e investigacion de tecnicas de poda y cuantizacion: la coleccion de nueve builds permite comparar el impacto de REAP128/REAP192 y de 4/6/8 bits sobre calidad y memoria.
- Desarrollo de aplicaciones MLX con mlx-vlm: sirve como referencia para integrar modelos MoE multimodales en pipelines de Apple Silicon, aunque por su estado experimental no deberia usarse como backend de produccion sin validacion previa.

## Benchmarks y rendimiento

Resultados medidos por el autor en un Apple M4 (24 GiB de RAM unificada, macOS 26.2, mlx 0.32.5, mlx-vlm 0.8.2, transformers 5.26.0), decodificacion greedy:

| Metrica | Valor |
|---|---|
| Tamano en disco | 22,70 GiB |
| Pesos residentes | 10,74 GiB |
| PLE externa | 11,92 GiB |
| Bits efectivos por peso (residente) | 4,763 |
| Bits efectivos por peso (incl. PLE) | 4,885 |
| Perplejidad held-out (seed 42) | 4,105 |
| QA de texto held-out | 10/10 (100,0%) |
| QA de vision held-out | 3/4 (75,0%) |
| Pico de memoria MLX | 13,13 GiB |

Velocidad por longitud de contexto:

| Contexto | Tokens de prompt | Prompt tok/s (mediana) | Decode tok/s (mediana) | Tokens generados | Pico MLX | Errores |
|---|---|---|---|---|---|---|
| 128 | 153 | 283,3 | 39,4 | 64 | 11,77 GiB | 0 |
| 1024 | 1002 | 350,0 | 38,8 | 64 | 12,45 GiB | 0 |
| 4096 | 3912 | 348,1 | 34,8 | 64 | 13,13 GiB | 0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM unificada: pico de 13,13 GiB en MLX; 10,74 GiB de pesos residentes mas PLE externa de 11,92 GiB en disco (mmap).
- GPU recomendadas: Apple Silicon con al menos 24 GiB de memoria unificada (probado en M4 Mac mini de 24 GiB). No aplica a GPU NVIDIA en este formato.
- Cabe en GPU consumer: si, en Apple Silicon de 24 GiB; en GPUs NVIDIA consumer no es directamente desplegable por el formato MLX.
- Opciones de despliegue: mlx-vlm (CLI y Python), con la pila exacta `mlx==0.32.5`, `mlx-vlm` en el commit `f7fcdbe`, `transformers==5.26.0`, `huggingface_hub==2.5.0`.
- Latencia y throughput: 39,4 tok/s de decodificacion a contexto 128, 38,8 a 1024 y 34,8 a 4096; prompt processing en torno a 283-350 tok/s.

## Comparativa con modelos similares

Comparativa con las otras builds de la misma coleccion (todas sobre Qwen4-35B-A3B, MLX, Apache-2.0):

| Build | Estado | Modo (Mac 24 GiB) | Disco | Pesos residentes | Pico MLX |
|---|---|---|---|---|---|
| BF16 lossless | verificado | bounded | 105,84 GiB | 105,84 GiB | 14,03 GiB |
| 8-bit sin poda | verificado | bounded | 56,99 GiB | 35,48 GiB | 9,36 GiB |
| 6-bit sin poda | verificado | bounded | 44,07 GiB | 27,34 GiB | 8,96 GiB |
| 4-bit sin poda | verificado | bounded | 31,15 GiB | 19,19 GiB | 9,70 GiB |
| REAP192 8-bit | verificado | bounded | 49,02 GiB | 27,51 GiB | 9,35 GiB |
| REAP192 6-bit | verificado | bounded | 37,97 GiB | 21,24 GiB | 8,96 GiB |
| REAP192 4-bit | verificado | resident | 26,92 GiB | 14,96 GiB | 17,32 GiB |
| REAP128 6-bit | experimental | resident | 31,87 GiB | 15,14 GiB | 17,14 GiB |
| REAP128 4-bit (este) | experimental | resident | 22,70 GiB | 10,74 GiB | 13,13 GiB |

Frente a modelos de otros ecosistemas, no se dispone de datos comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Build marcada como experimental y no verificada: fallo una prueba factual no vista al no cerrar la etiqueta think en 256 tokens.
- La poda REAP degrada matices de vision: en una imagen sintetica de prueba (cuadrado rojo con circulo azul) todas las builds podadas con REAP reportan "blue oval" en lugar de "blue circle".
- La cuantizacion a 2 bits se descarto por colapso de calidad (perplejidad ~1000, 0/10 en QA de texto); la de 1 bit no esta soportada por mlx-vlm.
- La tabla PLE vive en almacen externo mmap; su gestion incorrecta puede afectar al rendimiento o a la memoria.
- No se detallan sesgos conocidos, idiomas soportados ni comportamiento de alucinacion mas alla del fallo factual reportado.
- Licencia Apache-2.0 permite uso comercial, pero el estado experimental desaconseja su uso en produccion sin validacion; el autor recomienda REAP192 4-bit para inferencia verificada.
- Dependencia de versiones concretas de mlx, mlx-vlm y transformers; otras combinaciones pueden no funcionar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mchen04/Qwen4-35B-A3B-REAP128-4bit-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Coleccion Qwen4-35B-A3B (MLX): https://huggingface.co/collections/mchen04/qwen4-35b-a3b-mlx-6b16ecd034f32c704f590b79
- Build recomendada REAP192 4-bit: https://huggingface.co/mchen04/Qwen4-35B-A3B-REAP192-4bit-MLX
- Build BF16 lossless: https://huggingface.co/mchen04/Qwen4-35B-A3B-BF16-MLX
- Build 8-bit sin poda: https://huggingface.co/mchen04/Qwen4-35B-A3B-8bit-MLX
- Build 6-bit sin poda: https://huggingface.co/mchen04/Qwen4-35B-A3B-6bit-MLX
- Build 4-bit sin poda: https://huggingface.co/mchen04/Qwen4-35B-A3B-4bit-MLX
- Build REAP192 8-bit: https://huggingface.co/mchen04/Qwen4-35B-A3B-REAP192-8bit-MLX
- Build REAP192 6-bit: https://huggingface.co/mchen04/Qwen4-35B-A3B-REAP192-6bit-MLX
- Build REAP128 6-bit: https://huggingface.co/mchen04/Qwen4-35B-A3B-REAP128-6bit-MLX
- Libreria mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Revision de mlx-vlm probada: https://github.com/Blaizzy/mlx-vlm/commit/f7fcdbe30c6258aee2c4cc0455f61ecfa0bd3c0d
