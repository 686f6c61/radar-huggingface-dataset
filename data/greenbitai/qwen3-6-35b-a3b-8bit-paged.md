# GreenBitAI/Qwen3.6-35B-A3B-8bit-paged

## Resumen

Qwen3.6-35B-A3B-8bit-paged es una redistribución del modelo multimodal Qwen/Qwen3.6-35B-A3B, publicada por GreenBitAI, en la que los pesos se han cuantizado a 8 bits y se han reorganizado en disco para permitir la ejecución de un modelo de mezcla de expertos (MoE) en máquinas que no pueden mantener todos los pesos en memoria. El repositorio no altera los pesos en sí: según la model card, la salida es bit a bit idéntica a la de los mismos pesos en su disposición ordinaria, y esa comprobación se realiza durante la construcción del repositorio y queda registrada en él.

La innovación principal es el esquema de paginación de expertos. En un MoE solo se activan unos pocos expertos por token, pero un checkpoint convencional mantiene todos residentes en memoria. Aquí los tensores de los expertos se almacenan por separado con una disposición que permite leer cualquier experto de forma individual. En tiempo de carga, el motor detecta la memoria disponible: si cabe el modelo completo, los expertos se leen en memoria y la ejecución es idéntica al original; si no cabe, los expertos permanecen en disco y cada capa mantiene una caché acotada de los que está usando, leyendo el resto según lo pida el enrutamiento.

El modelo está pensado para Apple Silicon (macOS 15 o superior, sin build para Intel) mediante la librería mlx y para NVIDIA DGX Spark (GB10) en Linux con gbx-lm v0.8.1 o posterior. El pipeline declarado es image-text-to-text, por lo que conserva la capacidad multimodal del modelo base. La licencia es Apache 2.0 y el repositorio ocupa 38,6 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, familia Qwen3.5 (tag `qwen3_5_moe`) |
| Parametros totales | 2.894.927.216 según safetensors del repo; el nombre del modelo base indica 35B-A3B (35B totales, 3B activos), dato no verificado en la información disponible |
| Parametros activos | 3B según la nomenclatura A3B del modelo base (no confirmado en la model card) |
| Longitud de contexto | no disponible (se han probado prompts de 54k tokens en las mediciones de rendimiento) |
| Tipos de cuantizacion | 8 bits (variante paged); no se detallan otros formatos en este repositorio |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con expertos almacenados en disposición paginable; librería mlx; ejecución mediante gbx-lm |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.6-35B-A3B, un transformer de mezcla de expertos de la familia Qwen3.5, con capacidad multimodal image-text-to-text. GreenBitAI no entrena ni afina el modelo: su aportación es exclusivamente de empaquetado y cuantización. Los pesos se cuantizan a 8 bits y los tensores de los expertos se extraen de los ficheros safetensors para almacenarse en una disposición que permite lectura individual por experto, sin duplicar tensores, de modo que el repositorio no crece por ello.

El mecanismo de paginación funciona en dos modos automáticos según la memoria del equipo. Con memoria suficiente, todos los expertos se cargan y el resultado es idéntico al del checkpoint original. Sin memoria suficiente, cada capa mantiene una caché acotada de expertos residentes y el resto se lee del disco cuando el router los selecciona. La variable de entorno `GBX_PAGING=off` desactiva el streaming por completo. El motor gbx-lm incluye además un cabezal de borrador (draft head) para decodificación especulativa, que eleva el throughput de decodificación de 53 a 83 tok/s en prompts cortos. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de RLHF o DPO del modelo base.

## Capacidades

- Generación de texto conversacional multi-turno con API compatible con OpenAI.
- Comprensión de imágenes: acepta entradas `image_url` (URL http(s) o data URL en base64) junto con texto.
- Razonamiento y respuesta a instrucciones heredados del modelo base Qwen3.6-35B-A3B.
- Ejecución en memoria limitada mediante paginación de expertos desde SSD.
- Decodificación especulativa mediante cabezal de borrador, con mejora medida en código (93 tok/s) y en prompts cortos en general.
- Caché de prompt para reutilizar trabajo en conversaciones continuadas.
- Servidor HTTP con endpoint `/v1/chat/completions` en el puerto 11688 por defecto.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Cobertura multilingüe: no disponible en la información proporcionada.

## Casos de uso

- Asistencia conversacional local en Mac: el modelo se sirve con `gbx_lm --model GreenBitAI/Qwen3.6-35B-A3B-8bit-paged` y expone una API compatible con OpenAI, lo que permite conectar clientes existentes sin adaptar código y mantener los datos en la máquina.
- Análisis de imágenes en flujos de trabajo de escritorio: al aceptar partes `image_url`, se puede enviar una captura o fotografía junto a una pregunta y obtener una descripción o extracción de información en la misma conversación.
- Prototipado en equipos con memoria ajustada: en un Mac con menos memoria que el tamaño completo del modelo, la paginación mantiene la caché de expertos acotada y lee del SSD el resto, permitiendo ejecutar un MoE de 35B donde de otro modo no cabría.
- Evaluación de modelos multimodal en DGX Spark: en un equipo de 128 GB el modelo cabe entero y no se pagina; con gbx-lm v0.8.3 se miden 5015 tok/s en prompts de 4k tokens y 4059 tok/s en prompts de 54k, adecuado para procesar documentos largos con imágenes.
- Generación de código interactiva: la decodificación alcanza 93 tok/s en código con el cabezal de borrador en DGX Spark, lo que hace viable un asistente de programación con respuesta fluida en local.
- Procesamiento por lotes de prompts largos: la caché de prompt reduce el coste de las conversaciones continuadas, por lo que es apto para tareas iterativas sobre un mismo documento o hilo.
- Despliegue de un endpoint interno compatible con OpenAI: el servidor en el puerto 11688 permite integrar el modelo en herramientas internas que ya hablan el protocolo de OpenAI, sin depender de servicios externos.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros). Sí incluye mediciones de rendimiento de inferencia en NVIDIA DGX Spark (128 GB), donde el modelo cabe en memoria y no se pagina, con la mediana de tres ejecuciones sobre las mismas máquinas y prompts:

| Metrica | gbx-lm v0.8.2 | gbx-lm v0.8.3 |
|---|---|---|
| Prompt de 4k tokens (tok/s) | 2838 | 5015 |
| Prompt de 16k tokens (tok/s) | 2829 | 4927 |
| Prompt de 54k tokens (tok/s) | 2531 | 4059 |
| Decodificación en prompts cortos (tok/s) | 48 | 53 |
| Decodificación con cabezal de borrador (tok/s) | no disponible | 83 (93 en código) |

En un Mac Studio de 512 GB con memoria de sobra, el modelo se estabiliza en unos 35 GB residentes. El rendimiento con paginación activa depende de la memoria disponible y de la velocidad del SSD; el autor no proporciona cifras para máquinas que paginan.

## Requisitos de hardware

- Mac: macOS 15.0 o superior, chip Apple Silicon (arm64) exclusivamente; no existe build para Intel. El binario incluye todo lo necesario, sin Python.
- Linux: únicamente NVIDIA DGX Spark (GB10), arm64 con glibc 2.39 o superior (DGX OS / Ubuntu 24.04) y driver NVIDIA con soporte CUDA 13; no se requiere toolkit de CUDA.
- VRAM/memoria: no es una cifra fija en un build paginado; el modelo llena lo que cabe y transmite el resto desde disco. En un Mac Studio de 512 GB ocupa unos 35 GB residentes. En DGX Spark (128 GB) cabe completo.
- GPU de consumo: no se documenta soporte para GPUs consumer tipo RTX 4090; las plataformas soportadas son Apple Silicon y DGX Spark.
- Despliegue: exclusivamente mediante el binario gbx-lm (versión v0.8.1 o posterior en Linux), que sirve una API compatible con OpenAI en el puerto 11688. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en DGX Spark, 5015 tok/s de procesamiento de prompt a 4k tokens, 4059 tok/s a 54k, y 53 tok/s de decodificación (83 con cabezal de borrador). En máquinas con paginación activa, la latencia depende de la velocidad del SSD y del porcentaje de expertos residentes; el autor no da cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|
| GreenBitAI/Qwen3.6-35B-A3B-8bit-paged | 35B-A3B (nomenclatura del base; safetensors del repo: 2,89B) | no disponible | 8 bits paged | Apache 2.0 | Apple Silicon, DGX Spark |
| Qwen/Qwen3.6-35B-A3B (modelo base) | 35B-A3B | no disponible | pesos originales | Apache 2.0 (según herencia del repo derivado) | requiere memoria para el modelo completo |
| Otras cuantizaciones de Qwen3.6-35B-A3B | 35B-A3B | no disponible | no disponible | Apache 2.0 | no disponible |

No se dispone de datos de benchmarks que permitan comparar la calidad frente al modelo base ni frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- La paginación de expertos desde disco es más lenta que mantener el modelo en memoria; el impacto es mayor en el primer procesamiento de un prompt largo y menor en conversaciones continuadas gracias a la caché de prompt.
- El rendimiento con paginación depende de la memoria disponible y de la velocidad del SSD; el autor no ha medido este comportamiento en distintos tamaños de máquina.
- Soporte de plataformas muy restringido: solo Apple Silicon en macOS 15 o superior y NVIDIA DGX Spark en Linux. No hay build para Intel ni soporte general para otras máquinas Linux.
- El repositorio no incluye información sobre sesgos, tasas de alucinación ni cobertura idiomática; estos riesgos deben evaluarse sobre el modelo base Qwen3.6-35B-A3B.
- Los parámetros totales declarados en safetensors (2.894.927.216) no concuerdan con la nomenclatura 35B-A3B del modelo base; conviene verificar la configuración real antes de dimensionar el despliegue.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base deben confirmarse por separado.
- El binario gbx-lm se distribuye desde GitHub, no desde el Hub; la instalación requiere descargar y ejecutar un binario externo.
- `GBX_PAGING=off` desactiva el streaming y exige memoria suficiente para el modelo completo.
- En Mac, un `Killed: 9` indica restos de una versión anterior en el directorio de desempaquetado; hay que borrar `~/.libra/cache/onefile/gbx_lm` antes de actualizar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/GreenBitAI/Qwen3.6-35B-A3B-8bit-paged
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Releases de gbx-lm (binarios): https://github.com/GreenBitAI/gbx-lm/releases/latest
- Organización GreenBitAI en GitHub: https://github.com/GreenBitAI
