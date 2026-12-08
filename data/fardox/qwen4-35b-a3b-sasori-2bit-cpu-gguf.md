# FardoX/Qwen4-35B-A3B-Sasori-2bit-CPU-GGUF

## Resumen

Qwen4-35B-A3B-Sasori-2bit-CPU-GGUF es una cuantización extrema de 2 bits del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario FardoX bajo licencia Apache 2.0. Su objetivo no es otro que hacer viable la inferencia de un modelo MoE de gran tamaño en un portátil convencional sin GPU, reduciendo el peso en disco a 14,9 GB (variante compact) o 16,9 GB (variante quality) frente a los 32,9 GB del Q4_K estándar. El modelo base es un transformer MoE de Qwen con 55.518.065.792 parámetros totales, del que se activan aproximadamente 3.000 millones por token (de ahí el sufijo A3B).

La propuesta técnica es singular: en lugar de aplicar una cuantización convencional con llama.cpp, el autor emplea una herramienta propia llamada Sasori que combina codebooks aditivos aprendidos (CAN-128), una rotación de Hadamard en bloques de 512 y GPTQ con Hessians por experto. El resultado requiere un parche específico sobre llama.cpp (`can4_moe.patch`) y un procesador x86-64 con AVX2 y FMA; ni Ollama, ni LM Studio, ni el llama.cpp de serie pueden cargar estos ficheros. Esto limita enormemente su adopción pero habilita escenarios de despliegue en hardware modesto.

La relevancia actual del modelo es doble. Por un lado, demuestra que es posible llevar un MoE de más de 55.000 millones de parámetros a un portátil de 15 GB de RAM con velocidades de 11,9 tok/s (compact) o 6,6 tok/s (quality). Por otro, evidencia el coste de esa compresión: la perplejidad en WikiText-2 empeora notablemente frente a cuantizaciones IQ2/IQ3 de Unsloth y el rendimiento en GSM8K cae en la variante compact.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts), modelo base Qwen4-35B-A3B |
| Parametros totales | 55.518.065.792 |
| Parametros activos | Aproximadamente 3.000 millones por token (sufijo A3B) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 2 bits (CAN-128 con codebooks aditivos, rotacion Hadamard, GPTQ); dos variantes: compact y quality |
| Idiomas soportados | No disponible; el autor solo midio en ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos ficheros por variante, split en 00001-of-00002 y 00002-of-00002) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura de mezcla de expertos (MoE) en el que, de los 55.518 millones de parámetros totales, se activan aproximadamente 3.000 millones por token. La model card no detalla la composición del dataset de entrenamiento original, el número de tokens ni si hubo fases de RLHF o DPO; esa información corresponde al modelo base y no se reproduce aquí.

La innovación técnica de esta ficha reside en el proceso de cuantización, no en el entrenamiento. Sasori almacena cada matriz de pesos como un código aditivo de 2 bits (CAN-128): pequeños codebooks aprendidos y compartidos por tensor, una rotación de Hadamard en bloques de 512 y GPTQ con Hessians por experto calibrado sobre 256 bloques de 768 tokens de C4. La variante compact cuantiza todas las matrices a 2 bits y afina por destilación las escalas por bloque y las normas; la variante quality solo aplica 2 bits a los expertos enrutados (la mayor parte del modelo), manteniendo atención, experto compartido, router y embeddings copiados sin cambios desde el fichero Q4_K. El autor advierte que el header GGUF imprime "Q4_K - Medium" por herencia del fichero original, aunque los pesos no son Q4_K.

## Capacidades

- Generación de texto conversacional (pipeline text-generation), con plantilla de chat compatible con `--jinja`.
- Razonamiento matemático: la model card reporta resultados en GSM8K (0,830 en compact, 0,885 en quality sobre 200 problemas).
- Razonamiento general: no se han medido benchmarks adicionales más allá de GSM8K y perplejidad.
- Modo thinking: el modelo base lo soporta presumiblemente, pero el autor indica explícitamente que no lo ha medido en esta cuantización.
- Tool calling / function calling: no medido por el autor.
- Capacidades de agente y razonamiento multi-paso: no medidas.
- Capacidades multilingües: no medidas; el autor solo evaluó en inglés.
- Contexto largo: no medido.
- Capacidades de visión o audio: no disponibles (la model card indica "text only").

## Casos de uso

- Inferencia local en portátiles sin GPU: un equipo con Intel Core i5-1334U, 15 GB de RAM y 4 hilos puede ejecutar la variante compact a 11,9 tok/s consumiendo 8 GB de RAM, lo que permite asistentes conversacionales offline en hardware de oficina.
- Prototipado y experimentación con MoE de gran tamaño en CPU: investigadores sin acceso a GPU pueden estudiar el comportamiento de un MoE de 55.000 millones de parámetros usando la variante quality (9,8 GB de RAM, 6,6 tok/s) como aproximación razonable al modelo completo.
- Generación de texto en entornos air-gapped: al ser un GGUF ejecutable con llama.cpp parcheado, puede desplegarse en máquinas aisladas sin conexión, útil en entornos con requisitos de confidencialidad.
- Pruebas de razonamiento matemático de baja exigencia: la variante quality mantiene un 0,885 en GSM8K, suficiente para tareas de aritmética y problemas de nivel escolar en producción de bajo riesgo.
- Educación y demostraciones: sirve para ilustrar en charlas o docencia cómo funciona un MoE y qué supone cuantizar a 2 bits, comparando directamente con IQ2/IQ3 en la misma máquina.
- Evaluación comparativa de técnicas de cuantización: el repositorio incluye datos de perplejidad y GSM8K que permiten reproducir la comparación entre Sasori, Unsloth UD-IQ2_XXS/UD-IQ3_XXS y Q4_K en CPU.
- Despliegue en servidores CPU sin GPU dedicada: con `llama-server` y el parche aplicado, puede montarse un endpoint compatible con la API de OpenAI en máquinas con AVX2 y suficiente RAM, aunque con throughput limitado.

## Benchmarks y rendimiento

Datos reportados por el autor. GSM8K sobre 200 problemas, plantilla de chat, thinking desactivado, decodificación greedy, límite de 768 tokens, mismas 200 preguntas para todos los modelos, en máquinas cloud con CPU AMD EPYC 4564P. Perplejidad con `llama-perplexity` sobre WikiText-2 raw test split, `-c 2048 --chunks 32`.

| Modelo | Tamano | RAM en portatil | Generacion (tok/s) | GSM8K (N=200) | Perplejidad WikiText-2 |
|---|---|---|---|---|---|
| Sasori compact | 14,9 GB | 8,0 GB | 11,9 | 0,830 | 7,46 |
| Sasori quality | 16,9 GB | 9,8 GB | 6,6 | 0,885 / 0,875 | 7,37 |
| Unsloth UD-IQ2_XXS | 23,4 GB | 11,9 GB | 6,9 | 0,855 | 6,52 |
| Unsloth UD-IQ3_XXS | 28,7 GB | no medido | no medido | 0,890 | 6,52 |
| Q4_K (ggml-org) | 32,9 GB | falla por defecto (repack necesita 18,1 GB) | 5,7 con `--no-repack` | 0,900 | 6,80 |

Notas del autor: quality no difiere de forma medible de Q4_K (p = 0,68) ni de UD-IQ2_XXS (p = 0,57) con 200 problemas; compact sí está por debajo de Q4_K (p = 0,013). En perplejidad, ambos ficheros Sasori son claramente peores que Unsloth y Q4_K. En una prueba adicional en portátil con 100 problemas, quality obtuvo 90/100 frente a 88/100 de UD-IQ2_XXS. En un Ryzen 7 5700X (Windows, 8 hilos) un fichero previo sin destilación del mismo formato que compact alcanzó 16,2 tok/s frente a 11,1 de UD-IQ2_XXS y 9,1 de UD-IQ3_XXS.

## Requisitos de hardware

- RAM estimada: 8,0 GB para la variante compact y 9,8 GB para quality (memoria residente máxima durante generación real).
- CPU: x86-64 con AVX2 y FMA obligatoriamente; no hay soporte para ARM, Apple Silicon ni GPU.
- GPU: no soportada en esta cuantización; el parche `can4_moe.patch` solo cubre CPU.
- Portátil de referencia del autor: Intel Core i5-1334U, 15 GB de RAM, NVMe, Linux, llama.cpp en commit `8b42ea7` con el parche, `-t 4`.
- Otras CPU probadas: AMD EPYC 4564P (cloud) para benchmarks; Ryzen 7 5700X (Windows, 8 hilos) para velocidad.
- Despliegue: exclusivamente llama.cpp parcheado (compilación manual con `git apply can4_moe.patch`). Ollama, LM Studio y llama.cpp de serie no pueden cargar estos ficheros.
- Windows: compilar con `-DGGML_CUDA=OFF -DGGML_NATIVE=ON -DLLAMA_CURL=OFF -DGGML_OPENMP=OFF -D_WIN32_WINNT=0x0A00`, o usar WSL2 con las instrucciones de Linux; de lo contrario el kernel de CPU puede ir varias veces más lento.
- Latencia y throughput: 11,9 tok/s (compact) y 6,6 tok/s (quality) en el portátil de referencia con `llama-bench -p 512 -n 64 -r 5`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Sasori compact (este) | 55.518 M totales / ~3.000 M activos | no disponible | 0,830 | 7,46 | Apache 2.0 | GGUF, requiere llama.cpp parcheado |
| Sasori quality (este) | 55.518 M totales / ~3.000 M activos | no disponible | 0,885 | 7,37 | Apache 2.0 | GGUF, requiere llama.cpp parcheado |
| Unsloth UD-IQ2_XXS | mismo modelo base | no disponible | 0,855 | 6,52 | Apache 2.0 | GGUF, llama.cpp estándar |
| Unsloth UD-IQ3_XXS | mismo modelo base | no disponible | 0,890 | 6,52 | Apache 2.0 | GGUF, llama.cpp estándar |
| Q4_K (ggml-org) | mismo modelo base | no disponible | 0,900 | 6,80 | Apache 2.0 | GGUF, llama.cpp estándar |

La comparativa se limita a cuantizaciones del mismo modelo base porque la model card no ofrece datos frente a otros modelos de la categoría. La ventaja de Sasori es el tamaño y el consumo de RAM; la desventaja, la perplejidad y la necesidad de un runtime parcheado.

## Limitaciones y advertencias

- La perplejidad en WikiText-2 es peor que la de Unsloth UD-IQ2_XXS, UD-IQ3_XXS y Q4_K; cabe esperar más errores pequeños en texto general.
- La variante compact rinde significativamente peor en GSM8K que Q4_K (0,830 frente a 0,900, p = 0,013); no es apta para tareas matemáticas donde la precisión importe.
- Solo se ha evaluado en inglés; no hay datos sobre otros idiomas, y el modelo base podría degradarse de forma distinta en cada uno.
- No se han medido tool calling, modo thinking, contexto largo ni capacidades de agente; no hay garantías de que funcionen correctamente en esta cuantización.
- Requiere un parche no oficial de llama.cpp en un commit concreto (`8b42ea7`); cualquier actualización del runtime puede romper la compatibilidad.
- Solo funciona en x86-64 con AVX2 y FMA; sin soporte para ARM, Apple Silicon ni GPU.
- El header GGUF declara "Q4_K - Medium" por herencia, lo que puede confundir a herramientas de inspección y a pipelines automáticos.
- Riesgo de alucinación inherente al modelo base, agravado por la cuantización agresiva a 2 bits.
- La licencia Apache 2.0 permite uso comercial, pero el parche y la herramienta Sasori se distribuyen en un repositorio de GitHub aparte; conviene revisar sus términos antes de integrarlos en producción.
- No se han publicado datos de sesgos; al ser una cuantización del modelo base, hereda los del original, que no se detallan en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FardoX/Qwen4-35B-A3B-Sasori-2bit-CPU-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta Sasori: https://github.com/Adriel007/sasori
- llama.cpp (repositorio oficial): https://github.com/ggml-org/llama.cpp
- Ficheros incluidos en el repo: `can4_moe.patch` y `SHA256SUMS`
