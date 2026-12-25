# AmaLS367/Qwen3.5-2B-AmaFloat

## Resumen

Qwen3.5-2B-AmaFloat es un reempaquetado sin pérdida de los pesos BF16 del modelo Qwen/Qwen3.5-2B, publicado por el usuario AmaLS367. No se trata de un modelo nuevo ni de un ajuste fino: es el mismo modelo base de 2.000 millones de parámetros aproximados, almacenado en un formato propietario denominado AmaFloat (extensión `.amaf`) que reduce el espacio en disco y la memoria de vídeo ocupada por los pesos en aproximadamente un 32,69 % respecto al fichero `safetensors` original.

La técnica se basa en codificar con Huffman el byte alto de cada peso BF16 (bit de signo y 7 bits de exponente) y mantener el byte bajo sin comprimir. El repositorio ocupa 3,1 GB y contiene un único fichero de pesos de 3.061.275.074 bytes (frente a los 4.548.221.488 bytes del original). La verificación con `amafloat verify` confirma la reconstrucción bit a bit de los 632 tensores.

Es relevante para desarrolladores que despliegan modelos de 2B en GPUs con poca VRAM, como una Tesla T4, donde el reempaquetado reduce el uso de memoria de 3922 MiB a 2898 MiB sin degradar la velocidad de decodificación (63,52 tok/s frente a 63,43 tok/s en la misma ejecución de referencia). La contrapartida es que requiere el runtime AmaFloat en lugar de librerías estándar como Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.5-2B); detalle interno no disponible |
| Parametros totales | No disponible en la documentacion (modelo base de 2B por denominacion) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No es cuantizacion: pesos BF16 sin perdida en formato `.amaf`; opcion de descompresion a `safetensors` BF16 |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | `.amaf` (formato propio, fichero unico `model.amaf`, 3.061.275.074 bytes); restaurable a `safetensors` BF16 |

## Arquitectura y entrenamiento

El repositorio no redefine la arquitectura: contiene los pesos del modelo base Qwen/Qwen3.5-2B (commit `15852e8c16360a2fea060d615a32b45270f8a8fc`) reempaquetados. La model card no detalla el número de capas, la dimensión oculta, el mecanismo de atención ni la longitud de contexto; para esos datos hay que consultar la ficha del modelo base.

La innovación técnica está en el códec: cada peso BF16 de 16 bits se descompone en un byte alto (signo y 7 bits de exponente) codificado mediante Huffman canónico y un byte bajo (1 bit de exponente y mantissa) almacenado en bruto. Con la opción `--hz`, el kernel CUDA decodifica los pesos en registros durante la inferencia, de modo que en VRAM reside la representación comprimida. Se reporta reconstrucción bit-exacta de los 632 tensores, aunque la garantía se limita a los pesos y no a los resultados de coma flotante entre kernels distintos. No se ha realizado cuantizacion ni fine-tuning adicional.

## Capacidades

- Generacion de texto autoregresiva en modo chat, con plantilla de conversacion incluida en el repositorio.
- Inferencia en precision BF16 sin perdida respecto al modelo original.
- Ejecucion con el runtime AmaFloat (`amafloat-run` con backend CUDA, opcion `--hz` y modo `--chat`).
- Descompresion a un fichero `safetensors` BF16 estandar mediante `amafloat decompress`, para usar el modelo con herramientas convencionales.
- Soporte de tool calling, agentes, razonamiento multi-paso, matemáticas o capacidades multilingues: no disponible en la documentacion; depende del modelo base Qwen3.5-2B.
- Capacidades de vision: el propio autor indica que solo se ha probado generacion de texto y que la inferencia de vision no se evaluo.

## Casos de uso

- Despliegue de un modelo de 2B en GPUs de gama de entrada con poca memoria: en una Tesla T4 el reempaquetado reduce el uso reportado de 3922 MiB a 2898 MiB, lo que permite dejar mas margen de VRAM para el KV cache o para un contexto mayor.
- Entornos de datos o hardware con almacenamiento limitado: el fichero de pesos baja de 4,548 GB a 3,061 GB, facilitando la distribucion del modelo en contenedores o en nodos con disco reducido.
- Prototipado rapido en notebooks gratuitas: el repositorio incluye un notebook de Colab pensado para T4 que carga directamente el identificador `AmaLS367/Qwen3.5-2B-AmaFloat`.
- Evaluacion de formatos de compresion sin penalizacion de velocidad: al mantenerse en 63,52 tok/s frente a 63,43 tok/s del BF16 original en el mismo runner, sirve como base para comparativas de despliegue.
- Integracion con pipelines existentes que requieren `safetensors`: se descarga el `.amaf` y se restaura con `amafloat decompress` para cargar el modelo con Transformers u otro servidor de inferencia.
- Investigacion sobre almacenamiento comprimido en GPU: la opcion `--hz` decodifica en registros, lo que resulta util para estudiar tecnicas de pesos comprimidos residentes en VRAM sin cuantizacion.

## Benchmarks y rendimiento

Datos publicados por el autor, medidos en Google Colab con Tesla T4, AmaFloat v0.1.0, CUDA y formato `.amaf` v3. Prompt `The capital of France is`, `--max-tokens 128 --ignore-eos`, 127 pasos de decodificacion cronometrados:

| Metrica | BF16 `.safetensors` | `.amaf` + `--hz` |
|---|---:|---:|
| Peso en disco | 4,548 GB | 3,061 GB |
| VRAM reportada por el runner | 3922 MiB | 2898 MiB |
| Decode mediano (tok/s) | 63,43 | 63,52 |
| Precision | 632/632 tensores bit-exactos | 632/632 tensores bit-exactos |

Ejecuciones individuales: originales 63,43, 63,45 y 63,31 tok/s; comprimido 64,07, 63,52 y 61,39 tok/s. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 2898 MiB con `.amaf` y `--hz` en una Tesla T4 (3922 MiB con el BF16 equivalente), segun los datos del autor; la memoria depende del contexto y del runtime.
- GPU recomendadas: cualquier GPU con CUDA sm_75 o superior segun la documentacion; la referencia publicada es Tesla T4.
- GPU de consumo: no se publican mediciones para RTX 3090, 4090 ni similares; con 2898 MiB de pesos cabe previsiblemente en cualquier GPU con al menos 4 GB de VRAM, pero no hay datos que lo confirmen.
- Opciones de despliegue: runtime AmaFloat v0.1.0 con backend CUDA y bundle de GitHub Releases; Transformers, vLLM, llama.cpp, Ollama o TGI no pueden cargar `.amaf` directamente y requieren descomprimir antes a `safetensors`.
- Latencia y throughput: 63,52 tok/s de decode mediano (127 pasos) en Tesla T4; no se publica rendimiento de prefill ni latencia total de respuesta.

## Comparativa con modelos similares

| Modelo | Formato y tamano en disco | VRAM de pesos (ref. T4) | Decode (T4) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Qwen3.5-2B-AmaFloat | `.amaf`, 3,061 GB | 2898 MiB | 63,52 tok/s | Apache-2.0 | Hugging Face y runtime AmaFloat |
| Qwen/Qwen3.5-2B (original) | `safetensors` BF16, 4,548 GB | 3922 MiB | 63,43 tok/s | Apache-2.0 | Hugging Face, Transformers |
| Otros modelos de ~2B en formato comprimido | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Transformers y otras librerias estandar no pueden cargar `model.amaf`; es obligatorio usar el runtime AmaFloat o descomprimir previamente a `safetensors`.
- El indice de `safetensors` del repositorio original no aplica a este fichero unico comprimido.
- Solo se ha probado generacion de texto; la inferencia de vision no se evaluo, pese a que el modelo base la pudiera soportar.
- La verificación bit-exacta se refiere a los pesos reconstruidos, no a la equivalencia numerica de resultados de coma flotante entre kernels distintos.
- Los datos de VRAM y velocidad dependen de la GPU, la longitud de contexto y el runtime; no hay mediciones fuera de Tesla T4.
- La compression se basa en codificacion Huffman estadistica del byte alto: la tasa de 67,31 % es especifica de estos pesos y no esta garantizada para otros modelos.
- Riesgos de sesgo, alucinacion, limites de idioma y restricciones adicionales de licencia dependen del modelo base Qwen3.5-2B; la model card no aporta informacion al respecto.
- El numero de descargas es 78 y la ficha tiene fecha de diciembre de 2026; los resultados son iniciales y sin validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AmaLS367/Qwen3.5-2B-AmaFloat
- Repositorio del codec y runtime: https://github.com/AmaLS367/AmaFloat
- Notas de la version AmaFloat v0.1.0: https://github.com/AmaLS367/AmaFloat/releases/tag/v0.1.0
- Notebook de Colab: https://colab.research.google.com/github/AmaLS367/AmaFloat/blob/master/notebooks/amafloat_colab.ipynb
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Commit del modelo base referenciado: https://huggingface.co/Qwen/Qwen3.5-2B/tree/15852e8c16360a2fea060d615a32b45270f8a8fc
- Coleccion AmaFloat: https://huggingface.co/collections/AmaLS367/amafloat
- Avatar: https://huggingface.co/AmaLS367/Qwen3.5-2B-AmaFloat/resolve/main/assets/amafloat-avatar.webp
