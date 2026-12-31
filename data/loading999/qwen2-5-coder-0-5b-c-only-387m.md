# Loading999/Qwen2.5-Coder-0.5B-C-Only-387M

## Resumen
Qwen2.5-Coder-0.5B-C-Only-387M es una adaptación especializada del modelo Qwen/Qwen2.5-Coder-0.5B de Alibaba Qwen, publicada por el usuario Loading999. El autor ha podado el vocabulario original (pasando de 151.643 + 22 tokens a 32.768 tokens ASCII/inglés/C) manteniendo intactas las 24 capas del transformer, lo que reduce el tamaño de 494,0M a 387,3M parámetros (-21,6 %) y reasigna la práctica totalidad del presupuesto de softmax a la generación de código C11 a partir de instrucciones en inglés.

El modelo resuelve un problema muy concreto: obtener un asistente de programación en C estándar que quepa y funcione en entornos de recursos mínimos, con foco declarado en código compilable y libre de errores de memoria o comportamiento indefinido. Es relevante ahora porque demuestra que una poda agresiva de vocabulario seguida de ajuste fino con currículum y DPO guiado por ejecución permite que un modelo de menos de 400M de parámetros supere en tareas de C a alternativas de mayor tamaño y ofrezca pesos GGUF de hasta 221 MB.

La ficha describe únicamente las afirmaciones del autor en la model card; no se dispone de verificación independiente de los resultados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 con 24 capas (arquitectura de Qwen2.5-Coder-0.5B, no se detalla más) |
| Parametros totales | 387,3M (reducidos desde 494,0M tras la poda de vocabulario) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (safetensors), GGUF con Q6_K, Q5_K_M e IQ4_XS (calibrados con llama-imatrix) |
| Idiomas soportados | Inglés (instrucciones); código fuente C11 en ASCII |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen2.5-Coder-0.5B, un transformer de 24 capas con 494,0M de parámetros y un vocabulario de 151.643 + 22 tokens. La innovación principal es la poda del vocabulario a 32.768 tokens ASCII/inglés/C, con verificación de ida y vuelta del 100 % según el autor, conservando todas las capas. El resultado son 387,3M de parámetros y un embedding y una cabeza de salida mucho menores, lo que reduce el tamaño de los pesos y la VRAM necesaria.

El proceso de entrenamiento consta de cuatro fases descritas por el autor: ajuste fino supervisado curricular (v1 + v2) en bfloat16 sobre 2.220 ejemplos de C11 verificados por compilador con `gcc -std=c11 -fsyntax-only -Werror=implicit-function-declaration`, deduplicados, solo ASCII, sin C++ y sin filtración de benchmarks; DPO guiado por ejecución (fases 3 y 4) con pares de preferencia dirigidos a corregir errores reales (underflow de `size_t`, falta de `#include <stdlib.h>`, `int c = getchar()`, guardas de `NULL` y cadenas vacías, UB en desplazamientos y formato exacto de CLI); y cuantización con matriz de importancia calibrada sobre código C11 limpio (40 chunks, PPL 1,4508). No se informa del número de tokens de entrenamiento ni de la composición detallada del dataset.

## Capacidades
- Generación de código C11: funciones, algoritmos, estructuras de datos (listas enlazadas, árboles, tablas hash, bitsets), gestión de memoria (`malloc`/`free`), CLI y código de sistemas.
- Salida orientada a compilación: el autor reporta 96,0 % de tasa de compilación con `gcc -std=c11` en C-Bench-50 y 82,0 % en McEval (C).
- Código consciente de memoria y comportamiento indefinido: las soluciones que pasan las pruebas también pasan AddressSanitizer y UndefinedBehaviorSanitizer sin fugas ni UB (32/32 en C-Bench-50 y 17/17 en McEval (C), según el autor).
- Corrección de errores (bug fixing): la suite BugFix-10 obtiene 60,0 % de aprobados.
- Seguimiento de instrucciones: 80,0 % en Instr-10, con salida solicitada en bloque de código.
- Idiomas: solo inglés como idioma de instrucción; el código generado es ASCII.
- Tool calling, función calling y agentes: no disponible.
- Modo de razonamiento, visión y audio: no disponibles.

## Casos de uso
- Asistente de programación en C integrado en un editor o IDE local: el modelo genera funciones C11 a partir de prompts en inglés y su peso reducido (221-370 MB en GGUF) permite ejecutarlo en portátiles sin GPU dedicada.
- Autocompletado y generación de utilidades de bajo nivel: dado su entrenamiento en strings, bits, punteros y gestión de memoria, encaja en tareas puntuales de utilidades C (inversión de cadenas, recuento de bits, CRC-32, parseo de IPv4) dentro de pipelines de edición.
- Revisión y corrección de bugs en código C existente: la fase DPO se orientó a errores como underflow de `size_t`, desplazamientos con UB y guardas de `NULL`, lo que lo hace útil como primer filtro en revisiones de pull requests.
- Prácticas de seguridad de memoria: la evaluación con ASan/UBSan y el objetivo declarado de código sin fugas ni UB lo convierten en una herramienta pedagógica para introducir buenas prácticas de C11.
- Desarrollo de sistemas y código de tipo kernel: la suite OS/Kernel-Dev del autor cubre arena allocators, bitmap PFA, ring buffers, tablas de páginas x86-64, schedulers y `kmemmove`, escenarios donde el modelo se ha entrenado específicamente.
- Entornos embebidos y de recursos limitados: los GGUF IQ4_XS (221 MB) y Q5_K_M (288 MB) permiten inferencia en CPU con llama.cpp o vLLM en máquinas modestas o contenedores de CI durante la evaluación de código.
- Generación de tests unitarios y arneses de compilación en C: el modelo puede producir fragmentos de C que luego se compilan con `gcc -std=c11 -O1 -lm` en un pipeline de verificación automática.

## Benchmarks y rendimiento

Los datos proceden de la model card y no han sido verificados de forma independiente.

Tabla 1. McEval (C), 50 tareas, `gcc -std=c11 -O1 -lm` + ASan/UBSan, decodificación greedy (temperatura 0):

| Modelo | Parámetros | Compila | pass@1 | ASan/UBSan limpio | easy (30) | middle (10) | hard (10) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen2.5-Coder-0.5B-C-Only-387M (F16) | 387,3M | 82,0 % | 34,0 % | 34,0 % | 11/30 | 6/10 (60 %) | 0/10 |
| qwen35-c-Q6_K-ultra.gguf | ~800M | 46,0 % | 8,0 % | 8,0 % | 4/30 | 0/10 | 0/10 |
| Qwen2.5-Coder-0.5B-Instruct (referencia) | 494M | no disponible | ~25-30 % (según el autor) | no disponible | no disponible | no disponible | no disponible |

Tabla 2. Master 88 Suite (88 tareas C11):

| Modelo | Parámetros | Compila | 0 avisos | pass + ASan/UBSan | Hard-12 | BugFix-10 | Instr-10 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen2.5-Coder-0.5B-C-Only-387M (F16) | 387,3M | 89,8 % | 75,0 % | 58,0 % | 41,7 % | 60,0 % | 80,0 % |
| qwen35-c-Q6_K-ultra.gguf | ~800M | 69,3 % | 63,6 % | 38,6 % | 0,0 % | 40,0 % | 40,0 % |

Tabla 3. Cuantizaciones GGUF y rendimiento en C-Bench-50 (PPL de referencia 1,4508):

| Fichero | Tamaño | Compila | 0 avisos | pass | Notas |
|---|---:|---:|---:|---:|---|
| model.safetensors (BF16) | 739 MB | 96,0 % | 82,0 % | 64,0 % | Pesos completos |
| qwen25-c-387m-Q6_K-imatrix.gguf | 370 MB | 92,0 % | 82,0 % | 62,0 % | Casi sin pérdida |
| qwen25-c-387m-Q5_K_M-imatrix.gguf | 288 MB | 88,0 % | 76,0 % | 62,0 % | Mejor equilibrio tamaño/calidad (embd/head q8_0) |
| qwen25-c-387m-IQ4_XS-imatrix.gguf | 221 MB | 90,0 % | 74,0 % | 52,0 % | Ultrarremoligero (embd/head q8_0) |

Según la model card, la tasa de bucles de repetición es del 0,0 %, la fuga de caracteres no ASCII del 0,0 % y los headers inventados del 0,0 % en C-Bench-50.

## Requisitos de hardware
- VRAM estimada: los pesos BF16 ocupan 739 MB, por lo que la inferencia completa cabe cómodamente en una GPU de 2-4 GB; con GGUF IQ4_XS (221 MB) la huella de pesos es mínima y el estado KV ocupa unos pocos cientos de MB adicionales según el contexto.
- GPU recomendadas: cualquier GPU consumer moderna sirve; con 0,4B parámetros no se necesita un acelerador de clase de centro de datos (A100, H100) salvo que se quiera servir con mucha concurrencia.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso GPUs integradas y CPU por encima de 2 GB de RAM.
- Opciones de despliegue: llama.cpp (llama-cli y llama-server) con los GGUF, transformers con bfloat16, vLLM/TGI para endpoints HTTP y Ollama mediante importación de GGUF.
- Latencia y throughput: no se publican mediciones. Dado el tamaño de 387M, se espera latencia por debajo del segundo por petición de 256 tokens en GPU consumer, pero es una estimación, no un dato del autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en C | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Qwen2.5-Coder-0.5B-C-Only-387M (este) | 387,3M | no disponible | 96,0 % compilación y 64,0 % pass en C-Bench-50 según el autor | Apache 2.0 | Hugging Face, GGUF incluido |
| Qwen2.5-Coder-0.5B (base) | 494,0M | 32.768 tokens (según la documentación de Qwen2.5-Coder, no en la información proporcionada) | no disponible para C aislado | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-0.5B-Instruct | 494M | no disponible | pass@1 ~25-30 % en McEval (C) según el autor | Apache 2.0 | Hugging Face |
| qwen35-c-Q6_K-ultra.gguf | ~800M | no disponible | 46,0 % compilación en McEval (C) y 69,3 % en Master 88 | no disponible | GGUF citado en la model card |

## Limitaciones y advertencias
- Modelo exclusivamente de C11 con instrucciones en inglés: no se espera buen rendimiento en Python, JavaScript, Rust, C++, ni en conversación general o conocimiento.
- Tamaño muy reducido (387M): los benchmarks son autoinformados por el autor, sin evaluación independiente. Las tareas de dificultad alta muestran 0/10 en McEval (C), por lo que el rendimiento en problemas complejos es limitado.
- Riesgo de alucinación en documentación y APIs de C: aunque el autor reporta 0,0 % de headers inventados en C-Bench-50, se trata de una única suite y no garantiza ausencia de errores en código arbitrario.
- Sesgos: al restringir el vocabulario a ASCII/inglés/C, el modelo no puede representar comentarios ni cadenas con caracteres no ASCII; las respuestas a prompts en otros idiomas serán deficientes.
- Licencia Apache 2.0: permite uso comercial con atribución, pero el autor no ofrece garantías de corrección del código generado; en producción conviene verificar con compilador y ASan/UBSan antes de fusionar.
- Dependencias de versión: el rendimiento se ha medido con `gcc -std=c11 -O1 -lm`; otros compiladores (MSVC, clang) o estándares distintos a C11 pueden alterar la tasa de compilación.
- La selección de cuantización depende del caso: IQ4_XS reduce el tamaño a 221 MB pero cae hasta un 52,0 % de pass en C-Bench-50 frente al 64,0 % del BF16.

## Enlaces
- Hugging Face: https://huggingface.co/Loading999/Qwen2.5-Coder-0.5B-C-Only-387M
- Directorio GGUF del repositorio: https://huggingface.co/Loading999/Qwen2.5-Coder-0.5B-C-Only-387M/tree/main/gguf
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B
- Requisitos de transformers y llama.cpp: no se incluyen URLs en la model card; consúltese la documentación oficial de transformers y llama.cpp.
- Paper, blog o demo adicionales: no disponible.
