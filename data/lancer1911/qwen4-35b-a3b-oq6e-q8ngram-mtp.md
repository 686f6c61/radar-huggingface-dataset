# Lancer1911/Qwen4-35B-A3B-oQ6e-Q8ngram-mtp

## Resumen

Qwen4-35B-A3B-oQ6e-Q8ngram-mtp es un checkpoint cuantizado en formato MLX del modelo base Qwen/Qwen4-35B-A3B, publicado por el usuario Lancer1911. Se trata de un ensamblaje hibrido manual: el backbone de lenguaje se copia byte a byte desde `mlx-community/Qwen4-35B-A3B-oQ6e-mtp` (cuantizacion oQ6e) y la tabla n-gram (Engram/PLE) de 20.5B parametros se sustituye por la version de 8 bits del pack `mlx-community/Qwen4-35B-A3B-oQ8e-mtp`. No se recuantiza ningun peso; el objetivo es elevar la fidelidad de la tabla n-gram sin pagar el coste de prefill de un backbone de 8 bits.

El modelo base es un MoE multimodal (image-text-to-text) con 35.0B parametros en el backbone de lenguaje, 20.5B en la tabla n-gram, 0.45B en el encoder de vision y 0.86B en la cabeza MTP, sumando 56.8B parametros totales. La tabla n-gram representa el 36% del checkpoint y solo consulta 16 filas por token, por lo que subir su precision de 6 a 8 bits incrementa el uso de memoria pero apenas afecta a la velocidad de decodificacion. El pack ocupa 53.8 GB (50 GiB) y esta pensado para ejecutarse en Apple Silicon con MLX.

Es relevante porque demuestra una estrategia de cuantizacion mixta especifica para arquitecturas MoE con tablas de lookup: mantener el backbone en 6 bits y la tabla n-gram en 8 bits, analogo al patron Q4/Q6 + Q8 de llama.cpp. La ganancia de calidad es marginal (mejora de KLD de un solo digito) y el autor lo reconoce explicitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) multimodal con tabla n-gram (Engram/PLE), encoder de vision y cabeza MTP |
| Parametros totales | 56.8B (35.0B backbone + 20.5B tabla n-gram + 0.45B vision + 0.86B MTP) |
| Parametros activos | 3B (segun la nomenclatura A3B del modelo base) |
| Longitud de contexto | 1,048,576 tokens reportados por oMLX; 782,336 tokens autoajustados en mlx-serve |
| Tipos de cuantizacion | oQ6e en backbone (6.665 bits/peso), 8 bits grupo 32 en tabla n-gram, BF16 en vision, MTP preservado |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 10 shards, 53.8 GB (50 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer Mixture-of-Experts con 35.0B parametros en el backbone de lenguaje y 3B activos por token. Incorpora una tabla n-gram (tambien denominada Engram o PLE) de 20.5B parametros que actua como lookup de solo lectura, consultando 16 filas por token. Ademas, incluye un encoder de vision de 0.45B parametros (que habilita el pipeline image-text-to-text) y una cabeza MTP (Multi-Token Prediction) de 0.86B parametros orientada a decodificacion especulativa.

No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, composicion, ni sobre el uso de RLHF o DPO en la informacion proporcionada. La innovacion tecnica destacable de este checkpoint concreto es la cuantizacion hibrida: el backbone se mantiene en oQ6e (6.665 bits/peso) mientras la tabla n-gram se eleva a 8 bits con grupo 32. Como la tabla n-gram solo toca 16 filas por token y es de solo lectura, el incremento de precision cuesta memoria (de 6 a 8 bits por peso en 20.5B parametros) pero practicamente no penaliza la velocidad de decodificacion. El ensamblaje se realizo copiando tensores sin recuantizar: 2875 tensores de backbone y 385 tensores n-gram (128 shards x weight/scales/biases mas weight_scale). El script de build tardo 41 segundos en un Mac Studio con M2 Max.

## Capacidades

- Generacion de texto en ingles y chino.
- Razonamiento paso a paso (el autor reporta resolucion correcta de un problema de palabras de pollos y conejos con 35 cabezas y 94 patas).
- Procesamiento multimodal image-text-to-text gracias al encoder de vision de 0.45B parametros.
- Decodificacion especulativa mediante la cabeza MTP (Multi-Token Prediction).
- Soporte de contexto muy largo: hasta 1,048,576 tokens en oMLX.
- Capacidades de agente y razonamiento multi-step: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Modo thinking: el autor indica que las mediciones se hicieron con "thinking off", lo que sugiere soporte de un modo de razonamiento con etiquetas think, aunque no se detalla su funcionamiento.
- Capacidades de audio: no disponible.

## Casos de uso

- Inferencia local en Apple Silicon: el pack esta disenado para ejecutarse en Mac Studio o MacBook con memoria unificada amplia (96 GB en el entorno de pruebas) mediante oMLX o mlx-serve, ofreciendo 78-80 tok/s de decodificacion en oMLX con 53.8 GB residentes.
- Procesamiento de documentos largos en ingles o chino: el contexto de hasta 1,048,576 tokens permite analizar libros completos, expedientes o bases de codigo extensas en una sola pasada sin troceado.
- Analisis de imagenes con descripcion textual: el pipeline image-text-to-text permite tareas de captioning, extraccion de informacion de capturas o documentos escaneados combinadas con generacion de texto.
- Razonamiento matematico y problemas verbales: el modelo resuelve problemas aritmeticos paso a paso, adecuado para tutoria o generacion de explicaciones didacticas.
- Despliegue con ahorro de memoria mediante SSD n-gram offload: en maquinas con menos de 96 GB, mantener la tabla n-gram en disco reduce la memoria residente de 53.8 GB a aproximadamente 30.8 GB, permitiendo ejecutar el modelo en equipos mas modestos a costa de latencia.
- Generacion de codigo y texto tecnico bilingue: aunque no se documenta tool calling, el modelo puede usarse para generacion de codigo y documentacion en ingles y chino dentro de flujos de desarrollo asistido.
- Experimentacion en investigacion sobre cuantizacion mixta: el pack sirve como referencia reproducible para estudiar el compromiso entre precision de tablas de lookup y coste de memoria en arquitecturas MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor reporta unicamente mediciones de rendimiento de inferencia en un Mac Studio con Apple M2 Max (38-core GPU, 96 GB de memoria unificada), prompt de 1722 tokens, thinking off, 300 tokens maximos de salida, temperatura 0.3:

| Runtime | Prefill | Decode |
|---|---|---|
| oMLX 0.8.5 (MLX 0.32.5) | 822 tok/s | 78-80 tok/s |
| mlx-serve 26.12.2 (MTP + PLD) | 719-733 tok/s | 47-48 tok/s |
| mlx-serve 26.12.2 (--no-mtp --no-pld) | 758 tok/s | 57-58 tok/s |
| mlx-serve 26.12.2 (--ple-gpu) | 586 tok/s | 39-46 tok/s |

Con prompt corto (37 tokens), la decodificacion fue de 72.5 tok/s en oMLX y 51.6 tok/s en mlx-serve. El autor indica que oQ6e ya iguala a BF16 en benchmarks generales y que este pack aporta como maximo una mejora de KLD de un solo digito.

## Requisitos de hardware

- VRAM/memoria estimada: 53.8 GB de pesos residentes en oMLX (sin swap, con aproximadamente 35 GB de margen en un equipo de 96 GB). En mlx-serve, 27.4 GB RSS mas 21.5 GB de page cache al mmap de la tabla n-gram.
- Con SSD n-gram offload, la memoria residente baja a aproximadamente 30.8 GB.
- GPU recomendadas: Apple M2 Max con 38-core GPU y 96 GB de memoria unificada es el entorno medido. Para contexto de 128k o superior se recomienda SSD n-gram offload. No se dispone de datos para GPUs NVIDIA (A100, H100, RTX 4090) porque el formato es MLX.
- Cabe en consumer GPU: no aplica directamente, ya que MLX esta orientado a Apple Silicon; en equipos Apple con menos de 64 GB de memoria unificada seria necesario el offload.
- Opciones de despliegue: oMLX 0.8.5 (requiere trust_remote_code y xgrammar en el venv), mlx-serve 26.12.2 (implementacion nativa en Zig, sin dependencias Python ni trust_remote_code), y potencialmente mlx-lm / mlx-vlm como checkpoint MLX affine estandar (depende de la version y del soporte de PLE shard naming).
- Latencia y throughput: 822 tok/s de prefill y 78-80 tok/s de decode en oMLX; 719-758 tok/s de prefill y 47-58 tok/s de decode en mlx-serve segun flags.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Formato |
|---|---|---|---|---|---|
| Lancer1911/Qwen4-35B-A3B-oQ6e-Q8ngram-mtp | 56.8B (3B activos) | 1,048,576 (oMLX) | oQ6e backbone + 8-bit n-gram | Apache 2.0 | MLX safetensors |
| mlx-community/Qwen4-35B-A3B-oQ6e-mtp | 56.8B (3B activos) | no disponible | oQ6e backbone + 6-bit n-gram | Apache 2.0 (derivado del base) | MLX safetensors |
| mlx-community/Qwen4-35B-A3B-oQ8e-mtp | 56.8B (3B activos) | no disponible | oQ8e backbone + 8-bit n-gram | Apache 2.0 (derivado del base) | MLX safetensors |
| Qwen/Qwen4-35B-A3B | 56.8B (3B activos) | no disponible | BF16 | Apache 2.0 | safetensors |

El pack oQ6e-Q8ngram se posiciona entre oQ6e-mtp (menor fidelidad n-gram, mismo backbone) y oQ8e-mtp (mayor fidelidad en backbone pero mayor coste de prefill). Respecto al modelo base en BF16, ocupa aproximadamente la mitad de memoria a cambio de una perdida de calidad que el autor describe como marginal.

## Limitaciones y advertencias

- Es un derivado ensamblado a mano, no producido por el pipeline oQ de oMLX como unidad; un verificador de integridad estricto podria rechazarlo.
- No supone un salto de calidad: oQ6e ya sigue de cerca a BF16 y la mejora esperada es de un solo digito en KLD.
- El checkpoint sigue ocupando 53.8 GB; en equipos de 96 GB cabe con contexto modesto, y para 128k o mas se recomienda SSD n-gram offload.
- El modelo solo soporta ingles y chino; no se documentan otros idiomas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los packs de origen deben verificarse por separado.
- Riesgo de alucinacion: no disponible en la informacion proporcionada.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Requiere trust_remote_code en oMLX por el tokenizer personalizado `tokenization_qwen4.py`, que importa xgrammar; en mlx-serve no es necesario.
- El soporte en mlx-lm / mlx-vlm depende de la version y del manejo de PLE shard naming.
- La model card aparece truncada en la seccion de limitaciones ("8-"), por lo que podrian faltar advertencias adicionales del autor.

## Enlaces

- Hugging Face: https://huggingface.co/Lancer1911/Qwen4-35B-A3B-oQ6e-Q8ngram-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pack oQ6e de origen: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ6e-mtp
- Pack oQ8e de origen: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ8e-mtp
