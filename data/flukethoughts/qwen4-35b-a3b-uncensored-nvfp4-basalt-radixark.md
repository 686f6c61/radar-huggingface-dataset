# flukethoughts/Qwen4-35B-A3B-Uncensored-NVFP4-Basalt-RadixArk

## Resumen

Qwen4-35B-A3B-Uncensored-NVFP4-Basalt-RadixArk es un empaquetado en formato Basalt del modelo Qwen4-35B-A3B en su variante "uncensored" (abliterated), cuantizada en NVFP4 y publicada por el usuario flukethoughts. Se construye a partir del checkpoint Le-Labs/Qwen4-35B-A3B-Uncensored-NVFP4, que a su vez deriva de RadixArk/Qwen4-35B-A3B-NVFP4, y le añade un drafter DFlash2 de RadixArk para decodificación especulativa. El objetivo declarado del autor es ofrecer un paquete listo para ejecutar en una única DGX Spark (GB10, 128 GB de memoria unificada) con contexto de 1M tokens y unos 100 tok/s por petición.

El modelo es un Mixture-of-Experts (MoE) de 35B parámetros totales con 3B activos por token, según la nomenclatura del nombre. La motivación principal del pack es corregir un problema observado en el pack Basalt oficial de Le-Labs: en pruebas de tool calling, aquel seleccionaba herramientas incorrectas (por ejemplo, invocar `get_weather` cuando se pedía leer un fichero). Este pack reporta 42/42 aciertos en la misma prueba de 42 rondas con muestreo por defecto, frente a 31/42 del pack oficial.

La relevancia actual es doble: por un lado, demuestra una vía práctica de servir un MoE de 35B cuantizado en NVFP4 con contexto de un millón de tokens en hardware de escritorio con memoria unificada; por otro, documenta de forma inusualmente transparente qué se midió y qué no, incluyendo la imposibilidad de aislar la causa exacta de la mejora en tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture-of-Experts) con atención, GDN, QSA, shared experts y hyper-connections; incluye torre de visión y capa de borrador MTP |
| Parametros totales | 35B (según nomenclatura del modelo) |
| Parametros activos | 3B (según nomenclatura del modelo) |
| Longitud de contexto | 1.048.576 tokens (1M), configurado con `--max-context 1048576` |
| Tipos de cuantizacion | NVFP4 en expertos enrutados; int8 por fila (`dense_i8`) en atención, GDN, QSA y proyecciones de shared experts; int8 en cabeza de salida (`head_i8`); FP8 E4M3 en hyper-connections (`hc_fp8`); Q8_0 en tabla de embeddings n-gram y en token embedding |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Basalt (`.basalt`), fichero único de 44.494.634.244 bytes (41,4 GiB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE con 35B parámetros totales y 3B activos, según indica el nombre del modelo. El pack incluye componentes adicionales relevantes: una torre de visión (copiada byte a byte del pack Basalt oficial de Le-Labs), una capa de borrador MTP (también copiada del pack de Le-Labs) y un drafter DFlash2 de RadixArk adjuntado mediante `--drafter`, que Basalt selecciona automáticamente cuando está presente. La capa MTP no llegó a cargar en la primera build del autor (puntero nulo en el grafo de borrador de Basalt) y no se volvió a intentar; todos los resultados publicados usan DFlash2.

El proceso de conversión reorganiza los códigos y escalas NVFP4 de los expertos enrutados en bloques de 64 valores propios de Basalt, sin modificar su valor. Las proyecciones densas pasan de BF16 a int8 por fila, la cabeza de salida a int8, las hyper-connections a FP8 E4M3 y la tabla de embeddings n-gram de FP8 a Q8_0 (unos 20 GiB, frente a los 10,7 GiB que ocupa la versión IQ4_NL del pack oficial). No se dispone de información sobre el dataset de entrenamiento, el número de tokens vistos, ni sobre si hubo RLHF o DPO. El autor tampoco aísla qué diferencia concreta respecto al pack oficial explica la mejora en tool calling: los ficheros difieren al menos en los expertos enrutados (códigos NVFP4 de RadixArk frente a NVFP4 calibrado propio del pack oficial) y en la tabla de embeddings n-gram (Q8_0 frente a IQ4_NL).

## Capacidades

- Generación de texto y razonamiento en un MoE de 35B con 3B activos.
- Soporte de tool calling / function calling, con una prueba específica de 42 rondas que reporta 42/42 aciertos con muestreo por defecto (T 1.0, top_k 20, top_p 0.95).
- Modo de razonamiento ("thinking") activado por defecto en el servidor, con resultados de 40/42 y 41/42 en dos ejecuciones de la prueba de tool calling.
- Capacidades de visión mediante la torre de visión incluida en el pack (`--vision dynamic`).
- Contexto largo de hasta 1M tokens, con rendimiento medido de 88,7 tok/s de escritura tras un prompt de 90k tokens y 86,2 tok/s tras uno de 197k.
- Decodificación especulativa mediante drafter DFlash2, con tasa de lectura de prompt de 6.388 tok/s en prompts de 16k tokens.
- Caché de prefijo para conversaciones multi-turno: 0,1 s hasta el primer token en un turno de seguimiento dentro de un chat de 108k tokens.
- Capacidades multilingües: no disponible.

## Casos de uso

- Agentes de tool calling en producción: el punto fuerte declarado del pack es la fiabilidad en la selección de herramientas (42/42 frente a 31/42 del pack oficial). Se usaría como backend de un agente que decide qué función invocar en cada turno, con la ventaja de que el fallo típico del pack oficial (llamar a la herramienta equivocada) queda corregido en las pruebas del autor.
- Asistentes con contexto de un millón de tokens: el modelo mantiene 86-88 tok/s de generación tras prompts de 90k-197k tokens, lo que permite analizar repositorios completos, contratos extensos o transcripciones largas sin truncar.
- Atención al cliente multi-turno: la caché de prefijo da 0,1 s hasta el primer token en turnos de seguimiento dentro de chats de 108k tokens, adecuado para conversaciones largas con historial extenso.
- Procesamiento de documentos con visión: la torre de visión incluida permite extraer información de capturas, PDF renderizados o diagramas dentro del mismo pipeline de contexto largo.
- Despliegue en hardware de escritorio con memoria unificada: el pack está construido y probado para una DGX Spark (GB10, 128 GB), con 100,3 tok/s en una petición y 260-283 tok/s agregados con 8 peticiones concurrentes, lo que habilita servir el modelo en una máquina única sin clúster.
- Evaluación de modelos abliterated: al estar bajo Apache-2.0 y ser un derivado "uncensored", sirve para estudiar el efecto de la edición de abliteración sobre tareas de tool calling y razonamiento, comparando contra el checkpoint base sin editar.
- Generación de código asistida con especulación: el drafter DFlash2 acelera la decodificación en tareas de código, donde la estructura del texto favorece la aceptación de tokens especulados.

## Benchmarks y rendimiento

El autor no publica benchmarks estándar (MMLU, HumanEval, GSM8K). Los únicos datos son de una prueba propia de tool calling de 42 rondas y de rendimiento en una DGX Spark con el reloj de GPU limitado a 2.100 MHz.

| Prueba | Le-Labs Basalt pack | Este pack |
|---|---:|---:|
| Tool calling, 42 rondas, muestreo por defecto (T 1.0, top_k 20, top_p 0.95) | 31/42 | 42/42 |
| Tool calling, temperatura 0,6 | 37/42 | no disponible |
| Tool calling, temperatura 0 | 40/42 | no disponible |
| Tool calling con system prompt único por ronda (sin ayuda de caché de prefijo) | 32/42 | no disponible |
| Tool calling con drafter desactivado (`--spec 0`) | 37/42 | 42/42 (build anterior, Q8_0 dense) |
| Tool calling con thinking activado (por defecto en servidor) | no disponible | 40/42 y 41/42 (dos ejecuciones) |

| Rendimiento en DGX Spark (GB10, 128 GB, GPU a 2.100 MHz) | Resultado |
|---|---:|
| Una petición, respuestas de 700 tokens (media de 9) | 100,3 tok/s |
| 4 peticiones simultáneas, total | 190,0 tok/s |
| 8 peticiones simultáneas, total | 260-283 tok/s |
| Lectura de prompt de 16k tokens | 6.388 tok/s |
| Escritura tras prompt de 90k tokens | 88,7 tok/s |
| Escritura tras prompt de 197k tokens | 86,2 tok/s |
| Turno de seguimiento en chat de 108k tokens (caché de prefijo) | 0,1 s hasta primer token |

## Requisitos de hardware

- El pack se distribuye como fichero único de 41,4 GiB, por lo que la memoria mínima para cargarlo íntegro es del orden de 42 GiB, más overhead de KV cache y buffers.
- Hardware de referencia y único probado: DGX Spark con GB10, 128 GB de memoria unificada (121 GiB visibles), Ubuntu 24.04.4, kernel 6.17.0-1029-nvidia, driver NVIDIA 580.173.02, CUDA 13.0.
- Con `--max-context 1048576` y `--kv int8`, más `--ram-reserve-mib 24576` y `--conversation-cache-mib 16384`, el pack cabe en los 121 GiB visibles de la Spark.
- No hay datos de consumo de VRAM en GPU discretas (A100, H100, RTX 4090) ni de si cabe en GPU de consumo; el formato NVFP4 está orientado a hardware Blackwell y el pack está construido para memoria unificada.
- Motor de despliegue: Basalt v0.9.0 (release linux-arm64), con `basalt serve`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 100,3 tok/s en una petición, 190,0 tok/s con 4 concurrentes, 260-283 tok/s con 8 concurrentes, 0,1 s hasta primer token en turno de seguimiento con caché de prefijo.
- El reloj de GPU está limitado a 2.100 MHz por estabilidad (el boost de fábrica es 3.003 MHz); una Spark sin limitar podría leer prompts algo más rápido.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tool calling (42 rondas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este pack (flukethoughts) | 35B totales / 3B activos | 1M | 42/42 | Apache-2.0 | Hugging Face, formato Basalt |
| Le-Labs/Qwen4-35B-A3B-Uncensored-NVFP4-Basalt | 35B totales / 3B activos | no disponible | 31/42 (muestreo por defecto) | Apache-2.0 | Hugging Face, formato Basalt |
| Le-Labs/Qwen4-35B-A3B-Uncensored-NVFP4 | 35B totales / 3B activos | no disponible | 30/30 en 30 rondas con motor Atlas | Apache-2.0 | Hugging Face, checkpoint NVFP4 |
| jesdga/Qwen4-35B-A3B-Basalt (pack oficial) | 35B totales / 3B activos | no disponible | no disponible | no disponible | Hugging Face, formato Basalt |

## Limitaciones y advertencias

- El propio autor lo publica "as-is": probado en una sola máquina, con una sola versión de Basalt (v0.9.0) y con los scripts de `tests/`. Todo lo no medido está listado como no probado.
- No se ha aislado la causa de la mejora en tool calling respecto al pack oficial; los ficheros difieren en al menos dos componentes (expertos enrutados y tabla de embeddings n-gram).
- La capa de borrador MTP no carga en la primera build (puntero nulo en el grafo de borrador de Basalt) y no se volvió a intentar; todos los resultados usan DFlash2.
- El nombre interno almacenado en el fichero dice "Q8 dense", resto de la build inicial, pero los pesos densos reales son int8 (`dense_i8`).
- El modelo es una variante "uncensored"/abliterated: se ha eliminado o reducido el rechazo del modelo base, lo que implica mayor riesgo de generar contenido inapropiado o dañino y responsabilidad plena del operador en producción.
- Riesgo de alucinación: no hay evaluación publicada de fidelidad factual ni de tasas de alucinación.
- Idiomas soportados no disponibles; no hay datos de rendimiento multilingüe.
- Licencia Apache-2.0, que permite uso comercial, pero el autor no ofrece garantías ni soporte.
- El rendimiento depende fuertemente del hardware: los números son de una DGX Spark con reloj limitado a 2.100 MHz; en otras GPUs no hay datos.
- La tabla de embeddings n-gram en Q8_0 ocupa unos 20 GiB frente a 10,7 GiB en IQ4_NL del pack oficial, lo que aumenta el tamaño del fichero.
- Versiones posteriores de Basalt deberían cargar el fichero, pero no se ha probado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flukethoughts/Qwen4-35B-A3B-Uncensored-NVFP4-Basalt-RadixArk
- Modelo base: https://huggingface.co/Le-Labs/Qwen4-35B-A3B-Uncensored-NVFP4
- Pack Basalt oficial de Le-Labs: https://huggingface.co/Le-Labs/Qwen4-35B-A3B-Uncensored-NVFP4-Basalt
- Pack Basalt oficial del autor de Basalt: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Checkpoint NVFP4 de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Repositorio de Basalt: https://github.com/jesdga95/basalt
