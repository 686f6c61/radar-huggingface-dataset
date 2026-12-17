# 1bit-MONSTER/Qwen3-Coder-30B-A3B-Q4_0-H32-GGUF

## Resumen

Qwen3-Coder-30B-A3B-Q4_0-H32-GGUF es una cuantizacion experimental en formato GGUF del modelo Qwen3-Coder-30B-A3B-Instruct, publicada por el usuario 1bit-MONSTER. Se trata de un archivo Q4_0 en el que las matrices de pesos (incluidos los expertos del bloque MoE) han sido rotadas mediante una transformada de Walsh-Hadamard de 32 puntos, con el objetivo de ejecutar multiplicaciones 4-bit x 4-bit (W4A4) en las unidades matriciales de la GPU Radeon 8060S integrada en el AMD Strix Halo (Ryzen AI Max+ 395) a traves del motor 1bit.

El modelo base Qwen3-Coder-30B-A3B-Instruct es un transformer MoE de 30.532.122.624 parametros totales y aproximadamente 3.300 millones activos por token, orientado a generacion de codigo, agentes y tool calling. La rotacion Hadamard busca reducir el error de cuantizacion de activaciones a 4 bits, mejorando la precision respecto a un Q4_0 sin rotar a cambio de una velocidad de prompt-processing muy superior.

Es relevante ahora como registro de un experimento de rendimiento W4A4, no como una opcion de calidad: el propio autor advierte que el archivo queda por debajo de su umbral de calidad (91,5 % de coincidencia top-1, KLD medio 0,048 en la ruta int8 exacta) y que el motor 1bit ya no carga este formato H32 desde el PR engine#306 (5 de octubre de 2026). Ademas, llama.cpp estandar carga los pesos pero produce resultados incorrectos porque estan rotados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base: Qwen3-Coder-30B-A3B-Instruct) |
| Parametros totales | 30.532.122.624 |
| Parametros activos | No disponible (el nombre A3B sugiere ~3B, dato no confirmado en la informacion proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_0 con rotacion Hadamard H32 en proyecciones de atencion y expertos enrutados (336 tensores); embedding Q4_0 sin rotar; output head Q6_K; normas y router en F32. Tamano 16.503 MiB (4,53 bits por peso) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (Q4_0-H32, formato especifico del motor 1bit) |

## Arquitectura y entrenamiento

El archivo es una cuantizacion derivada de Qwen3-Coder-30B-A3B-Instruct, un modelo MoE de Qwen. El proceso de cuantizacion parte del Q8_0 de Unsloth (revision `b17cb02d`) y aplica la herramienta `tools/hadamard_q4_0.py` (retirada del motor en engine#306): las proyecciones de atencion y los expertos enrutados se rotan con una transformada de Walsh-Hadamard de 32 puntos y se cuantizan a Q4_0. El embedding de tokens queda en Q4_0 sin rotar (es una busqueda por fila, no un matmul), la cabeza de salida en Q6_K, y las normas y el router en F32. No se uso imatrix; las claves `quantize.imatrix.*` que contiene el archivo son heredadas del Q8_0 de Unsloth y, segun la documentacion del motor, no tienen efecto sobre un Q4_0 rotado.

La innovacion tecnica es la rotacion Hadamard para habilitar W4A4 (pesos 4 bits x activaciones 4 bits) en las unidades matriciales de la GPU Strix Halo, manteniendo las activaciones cercanas a las del modelo completo. Los datos de entrenamiento del modelo base no se detallan en la informacion proporcionada. El sha256 del archivo es `8aa9bf38cc9fd47cfd0b6e68ef40b79d69fde45ff3c1c903ffeec71de16b6b5f`.

## Capacidades

- Generacion de texto y codigo, heredadas del modelo base Qwen3-Coder-30B-A3B-Instruct.
- Soporte de tool calling / function calling y comportamiento conversacional (tags `conversational` y `endpoints_compatible`).
- Capacidades de agente y razonamiento multi-paso propias del modelo base (no verificadas en esta cuantizacion).
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidad especial de esta cuantizacion: ejecucion W4A4 en el motor 1bit sobre AMD Strix Halo (Ryzen AI Max+ 395 / Radeon 8060S), con ruta int8 exacta opcional via `GGML_W4A4_TENSORS=`.

## Casos de uso

- Evaluacion de rendimiento W4A4 en Strix Halo: reproducir el experimento de prompt-processing con prompts de 512 a 16.384 tokens y comparar con un Q4_K_M en Vulkan.
- Investigacion de cuantizacion con rotaciones Hadamard: analizar el efecto de la rotacion H32 sobre el KLD frente a un Q8_0 de referencia y frente a un Q4_0 sin rotar.
- Referencia de ingenieria para desarrolladores de motores de inferencia: el repositorio documenta el formato `onebit.hadamard_q4_0 = 32` y su retirada en engine#306.
- Benchmarking de latencia de primer token: medir el tiempo hasta el primer token con prompts largos (13,8 s frente a 24,9 s a 16K tokens en la configuracion medida).
- Desarrollo de pipelines de cuantizacion: usar el script `hadamard_q4_0.py` (retirado del motor) como base para experimentos propios de rotacion y cuantizacion.
- No es adecuado para produccion de generacion de codigo de calidad: el autor recomienda un GGUF de 5 bits o superior del mismo modelo base para ese fin.

## Benchmarks y rendimiento

Velocidad efectiva (tokens de salida / tiempo total hasta la respuesta, 256 tokens de salida, mediana de 3, motor `tools/e2e_bench.py`, Strix Halo, 2026-09-28), en tok/s:

| Prompt tokens | 512 | 2.048 | 8.192 | 16.384 |
|---|---|---|---|---|
| Vulkan, Q4_K_M | 70,7 | 52,1 | 20,3 | 8,6 |
| ROCm W4A4, este archivo | 66,6 | 55,0 | 27,0 | 13,4 |
| `1bit serve --long-model` (ambos) | 71,3 | 53,1 | 25,5 | 13,1 |

A 16K tokens de prompt, el primer token llega a los 13,8 s en lugar de 24,9 s.

Precision (KLD frente al Q8_0 de Unsloth sobre wikitext-2, 40 x 512; PPL del Q8_0 de referencia 8,489) y velocidad (llama-bench, 3 ejecuciones) en la build ROCm ligera:

| Configuracion | pp512 | pp2048 | tg128 | KLD medio | Mismo top token |
|---|---|---|---|---|---|
| Ruta int8 exacta (`GGML_W4A4_TENSORS=`) | 1.218 | 1.186 | 79,0 | 0,048 | 91,5 % |
| W4A4 en atencion y expertos (por defecto) | 2.156 | 2.048 | 79,2 | 0,081 | 88,7 % |
| W4A4 sobre Q4_0 sin rotar (comparacion) | 2.155 | 2.058 | 79,0 | 0,137 | 85,3 % |

El autor declara que el archivo queda por debajo de su umbral de calidad (barra del 95 % frente a BF16).

## Requisitos de hardware

- VRAM estimada: 16.503 MiB (unos 16,1 GiB) para los pesos; requiere memoria adicional para el contexto y el estado de inferencia.
- GPU objetivo: AMD Strix Halo (Ryzen AI Max+ 395, Radeon 8060S) con ROCm y la build ligera del motor 1bit.
- No cabe en GPUs consumer de 8-12 GB; en una RTX 4090 (24 GB) cabria en memoria, pero el archivo no es utilizable por el motor 1bit en esa plataforma y llama.cpp estandar produce resultados incorrectos por la rotacion.
- Despliegue: motor 1bit (`1bit serve`), que rechaza el archivo por nombre desde engine#306; llama.cpp estandar lo carga pero calcula basura. Para uso real, usar un GGUF ordinario del mismo modelo (por ejemplo UD-Q4_K_XL).
- Latencia y throughput medidos: pp512 de 1.218 a 2.156 tok/s, pp2048 de 1.186 a 2.048 tok/s, tg128 de 79,0 a 79,2 tok/s en la build ROCm ligera; velocidad efectiva de 66,6 tok/s (512 tokens de prompt) a 13,4 tok/s (16K tokens de prompt).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este archivo (Q4_0-H32) | 30.532.122.624 totales | No disponible | KLD 0,048-0,081; 88,7-91,5 % mismo top token | Apache-2.0 | Rechazado por el motor 1bit (engine#306) |
| Qwen3-Coder-30B-A3B-Instruct (BF16) | 30.532.122.624 totales | No disponible | Referencia de calidad | Apache-2.0 | Disponible en Hugging Face |
| Unsloth Qwen3-Coder-30B-A3B-Instruct-GGUF (Q8_0) | 30.532.122.624 totales | No disponible | PPL 8,489 en wikitext-2 (referencia del KLD) | Apache-2.0 | Disponible en Hugging Face |
| Q4_K_M en Vulkan (mismo modelo base) | 30.532.122.624 totales | No disponible | 70,7 tok/s efectivos a 512 tokens de prompt | Apache-2.0 | Disponible como GGUF estandar |

## Limitaciones y advertencias

- Calidad por debajo del umbral del autor: 91,5 % de coincidencia top-1 y KLD medio 0,048 en la ruta int8 exacta; 88,7 % y 0,081 en W4A4; la barra del autor es del 95 % frente a BF16.
- El motor 1bit ya no carga el formato H32: `1bit serve` rechaza el archivo por nombre desde engine#306 (5 de octubre de 2026); el repositorio es un registro de experimento, no una release.
- llama.cpp estandar carga el archivo pero produce resultados incorrectos porque los pesos estan rotados.
- No se uso imatrix; las claves `quantize.imatrix.*` heredadas del Q8_0 no tienen efecto.
- No es una opcion de calidad: el autor recomienda un GGUF de 5 bits o superior del mismo modelo base para uso real.
- Sesgos conocidos, riesgo de alucinacion y limitaciones de idioma del modelo base: no disponibles en la informacion proporcionada.
- Licencia Apache-2.0, igual que el modelo base; sin restricciones adicionales conocidas para uso comercial.
- Caveat de produccion: no usar este archivo en pipelines productivos; usar un GGUF estandar del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/Qwen3-Coder-30B-A3B-Q4_0-H32-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct
- GGUF de Unsloth (fuente de la cuantizacion): https://huggingface.co/unsloth/Qwen3-Coder-30B-A3B-Instruct-GGUF
- Motor 1bit: https://github.com/1bit-MONSTER/engine
- PR de retirada del formato H32: https://github.com/1bit-MONSTER/engine/pull/306
- Familias del autor: https://huggingface.co/1bit-MONSTER#families
- Punto de inicio del autor: https://huggingface.co/1bit-MONSTER#start-here
