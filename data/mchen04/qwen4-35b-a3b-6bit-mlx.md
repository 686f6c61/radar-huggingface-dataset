# mchen04/Qwen4-35B-A3B-6bit-MLX

## Resumen

El repositorio `mchen04/Qwen4-35B-A3B-6bit-MLX` es una cuantizacion de 6 bits en formato MLX del modelo multimodal `Qwen/Qwen4-35B-A3B`, publicada por el usuario mchen04 para su ejecucion en Apple Silicon mediante la libreria `mlx-vlm`. No se trata de un modelo original, sino de un checkpoint derivado del modelo base de Qwen con relacion `quantized`, orientado a reducir los requisitos de memoria de un modelo de 35.484 millones de parametros para que pueda ejecutarse en equipos Mac con memoria unificada limitada.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con capacidades de vision y lenguaje (`image-text-to-text`), y esta cuantizado a 6 bits con tamano de grupo 64. La innovacion principal de esta build es mantener la tabla n-gram PLE (tabla de embeddings externa del modelo base) en un almacen mmap externo (`ple-store.json`), de forma que no ocupa memoria GPU cableada: los pesos residentes son 27,34 GiB y la PLE externa suma 16,69 GiB, con un total en disco de 44,07 GiB.

Es relevante para desarrolladores que quieran desplegar un modelo multimodal grande en hardware de consumo Apple sin renunciar a las capacidades de texto y vision del modelo original. La build incluye un loader de memoria acotada (`run_bounded.py`) que permite ejecutarlo en un Mac de 24 GiB con un pico de memoria MLX de 8,96 GiB, a costa de una velocidad de decodificacion muy baja (en torno a 2 tok/s).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto + vision), formato MLX |
| Parametros totales | 35.484.178.323 |
| Parametros activos | no disponible (modelo base etiquetado como A3B, sin cifra activa confirmada en la informacion) |
| Longitud de contexto | no disponible (se han probado prompts de hasta 3.912 tokens sin errores) |
| Tipos de cuantizacion | 6 bits, group size 64 (MLX) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), con PLE externa en `ple-store.json` |

Datos adicionales de la build: tamano del repo 47,3 GB, tamano en disco 44,07 GiB, pesos residentes 27,34 GiB, PLE externa 16,69 GiB, bits efectivos por peso 6,617 (residente) y 6,757 (incluyendo PLE). Modelo base: `Qwen/Qwen4-35B-A3B`, revision upstream `849378c8db0d`.

## Arquitectura y entrenamiento

El checkpoint deriva del modelo base `Qwen4-35B-A3B`, un transformer de mezcla de expertos con capacidades de vision y lenguaje. La nomenclatura A3B sugiere un modelo MoE con aproximadamente 3.000 millones de parametros activos, aunque la informacion proporcionada no confirma esa cifra ni detalla la composicion del dataset de entrenamiento, el numero de tokens o si hubo fases de RLHF o DPO. No se dispone de datos sobre innovaciones de atencion o decodificacion del modelo original.

En cuanto al proceso de cuantizacion, esta build aplica cuantizacion de 6 bits con group size 64 sobre los pesos del modelo base sin podar ningun experto (unpruned). La particularidad tecnica es el tratamiento de la tabla PLE: se mantiene en un almacen mmap externo referenciado desde `text_config.ple_storage`, lo que evita el coste de memoria GPU cableada. El repositorio incluye scripts `reproduce.py` y un directorio `recipe/` para reproducir la inferencia y verificar la reconstruccion del checkpoint. No se ha aplicado poda REAP en esta variante, a diferencia de otras builds de la misma familia.

## Capacidades

- Generacion de texto y respuesta a preguntas, con calidad verificada en un conjunto de evaluacion propio (9/10 en QA de texto).
- Comprension de imagenes y respuesta a preguntas visuales (`image-text-to-text`), con 3/4 aciertos en QA de vision del autor.
- Procesamiento de prompts largos: se han probado contextos de hasta 3.912 tokens sin errores.
- Capacidades multilingues: no disponible (no se especifican idiomas).
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Modo thinking, audio u otras capacidades especiales: no disponible en la informacion.

## Casos de uso

- Asistente multimodal local en un Mac: el modelo puede recibir una imagen y una pregunta en texto y responder en el mismo equipo, gracias al pipeline `image-text-to-text` y al loader de memoria acotada que permite ejecutarlo en 24 GiB de RAM unificada.
- Prototipado y evaluacion de modelos MoE multimodales en Apple Silicon: util para investigadores que quieran probar el comportamiento del modelo base Qwen4-35B-A3B sin disponer de GPUs de datacenter, usando `mlx-vlm` y el stack de MLX.
- Analisis de documentos con imagenes en local: al soportar entradas de imagen y contextos de varios miles de tokens, puede emplearse para extraer informacion de capturas, diagramas o paginas escaneadas en un flujo offline.
- Pruebas de calidad de cuantizacion: sirve como referencia para comparar el impacto de 6 bits frente a las builds de 8 y 4 bits de la misma familia, con perplexity de 3,381 en el conjunto held-out del autor.
- Desarrollo y depuracion de pipelines MLX: el repositorio incluye `reproduce.py`, `recipe/` y un recibo de evaluacion (`eval_receipt.json`), lo que facilita validar la inferencia y la reconstruccion del checkpoint en entornos de desarrollo.
- Educacion y demos offline: permite mostrar un modelo multimodal de gran tamano funcionando en un Mac mini M4 sin conexion, con un pico de memoria de 8,96 GiB y sin errores en las pruebas de contexto realizadas.

## Benchmarks y rendimiento

Resultados publicados por el autor en un Apple M4 Mac mini con 24 GiB de RAM unificada (macOS 26.2, Python 3.12.13, `mlx 0.32.5`, `mlx-vlm 0.8.2`, `transformers 5.26.0`):

| Metrica | Valor |
|---|---|
| Tamano en disco | 44,07 GiB |
| Pesos residentes | 27,34 GiB |
| PLE externa | 16,69 GiB |
| Bits efectivos por peso (residente) | 6,617 |
| Bits efectivos por peso (incl. PLE) | 6,757 |
| Perplexity held-out (seed 42) | 3,381 |
| QA de texto held-out | 9/10 (90,0%) |
| QA de vision held-out | 3/4 (75,0%) |
| Pico de memoria MLX | 8,96 GiB |

Velocidad por longitud de contexto (decodificacion greedy, `temperature=0.0`, 1 calentamiento + 3 ejecuciones cronometradas, `max_tokens=64`):

| Contexto | Tokens de prompt | Prompt tok/s (mediana) | Decode tok/s (mediana) | Tokens generados | Pico memoria MLX | Errores |
|---|---|---|---|---|---|---|
| 128 | 153 | 3,5 | 2,4 | 64 | 7,55 GiB | 0 |
| 1024 | 1002 | 15,0 | 1,9 | 64 | 8,17 GiB | 0 |
| 4096 | 3912 | 28,8 | 2,0 | 64 | 8,96 GiB | 0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM / memoria unificada: los pesos residentes ocupan 27,34 GiB; con la PLE externa el total en disco es 44,07 GiB. El loader acotado permite ejecutarlo en un Mac de 24 GiB con un pico de memoria MLX de 8,96 GiB.
- GPU recomendadas: Apple Silicon con memoria unificada; el autor ha validado en un M4 Mac mini de 24 GiB. No se indican requisitos para GPUs NVIDIA (A100, H100, RTX 4090) porque el formato es MLX.
- Cabe en GPU de consumo: si, en Macs Apple Silicon; requiere al menos 24 GiB de RAM unificada para el modo bounded y mas memoria para cargar los pesos residentes completos con `mlx-vlm` estandar.
- Opciones de despliegue: `mlx-vlm` (version 0.8.2 probada), loader `run_bounded.py` incluido en el repo, y scripts `reproduce.py` para inferencia y verificacion. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en el M4 de 24 GiB, decodificacion de aproximadamente 1,9 a 2,4 tok/s y prompt processing de 3,5 a 28,8 tok/s segun longitud de contexto. El rendimiento es bajo y adecuado para pruebas, no para produccion interactiva.

## Comparativa con modelos similares

Comparacion con otras builds de la misma familia publicadas por el mismo autor:

| Build | Estado | Modo (Mac 24 GiB) | Disco | Pesos residentes | Pico RAM MLX |
|---|---|---|---|---|---|
| Unpruned 8-bit | verified | bounded | 56,99 GiB | 35,48 GiB | 9,36 GiB |
| Unpruned 6-bit (esta) | verified | bounded | 44,07 GiB | 27,34 GiB | 8,96 GiB |
| Unpruned 4-bit | verified | bounded | 31,15 GiB | 19,19 GiB | 9,70 GiB |
| REAP192 6-bit | verified | bounded | 37,97 GiB | 21,24 GiB | 8,96 GiB |
| REAP192 4-bit | verified | resident | 26,92 GiB | 14,96 GiB | 17,32 GiB |
| REAP128 4-bit | experimental | resident | 22,70 GiB | 10,74 GiB | 13,13 GiB |

No se dispone de datos de benchmarks estandar para comparar con modelos de otros autores de la misma categoria (por ejemplo, otros MoE multimodales de aproximadamente 35.000 millones de parametros). El autor indica que las builds de 1 bit y 2 bits no se publicaron por falta de soporte o por colapso de calidad (PPL en torno a 1000 y 0/10 en QA de texto para 2 bits).

## Limitaciones y advertencias

- Rendimiento muy bajo en el hardware validado: alrededor de 2 tok/s de decodificacion en un M4 de 24 GiB, lo que lo hace inadecuado para aplicaciones interactivas en tiempo real.
- Requiere un stack de software muy concreto y versiones fijadas (`mlx 0.32.5`, `mlx-vlm` desde un commit concreto, `transformers 5.26.0`, `huggingface_hub 2.5.0`); otras versiones pueden no funcionar.
- La PLE externa en `ple-store.json` debe gestionarse aparte; el checkpoint no es autocontenido en un unico archivo de pesos.
- Solo se ha validado en Apple Silicon; no hay soporte documentado para CUDA ni para otros backends.
- Los conjuntos de evaluacion del autor son muy pequenos (10 preguntas de texto y 4 de vision), por lo que las cifras de calidad tienen alta incertidumbre.
- No se dispone de informacion sobre sesgos, tasas de alucinacion, limitaciones de idioma ni comportamiento en dominios especializados.
- Licencia Apache-2.0, que permite uso comercial, pero el modelo base y las condiciones de su entrenamiento deben verificarse en el repositorio de Qwen.
- Al ser una cuantizacion de 6 bits, puede presentar degradacion respecto al modelo en BF16, aunque el autor reporta perplexity de 3,381 en su conjunto held-out.
- No se han publicado datos sobre tool calling, agentes o modo thinking, por lo que no deben asumirse en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mchen04/Qwen4-35B-A3B-6bit-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Coleccion Qwen4-35B-A3B (MLX): https://huggingface.co/collections/mchen04/qwen4-35b-a3b-mlx-6b16ecd034f32c704f590b79
- Build BF16: https://huggingface.co/mchen04/Qwen4-35B-A3B-BF16-MLX
- Build 8-bit: https://huggingface.co/mchen04/Qwen4-35B-A3B-8bit-MLX
- Build 4-bit: https://huggingface.co/mchen04/Qwen4-35B-A3B-4bit-MLX
- Build REAP192 8-bit: https://huggingface.co/mchen04/Qwen4-35B-A3B-REAP192-8bit-MLX
- Build REAP192 6-bit: https://huggingface.co/mchen04/Qwen4-35B-A3B-REAP192-6bit-MLX
- Build REAP192 4-bit: https://huggingface.co/mchen04/Qwen4-35B-A3B-REAP192-4bit-MLX
- Build REAP128 6-bit: https://huggingface.co/mchen04/Qwen4-35B-A3B-REAP128-6bit-MLX
- Build REAP128 4-bit: https://huggingface.co/mchen04/Qwen4-35B-A3B-REAP128-4bit-MLX
- Repositorio mlx-vlm: https://github.com/Blaizzy/mlx-vlm
