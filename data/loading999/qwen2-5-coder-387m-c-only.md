# Loading999/Qwen2.5-Coder-387M-C-Only

## Resumen

Qwen2.5-Coder-387M-C-Only es un modelo derivado de Qwen/Qwen2.5-Coder-0.5B, creado por el usuario Loading999, especializado exclusivamente en generacion de codigo C11 a partir de instrucciones en ingles. La modificacion principal consiste en una poda del vocabulario original de 151.643 + 22 tokens a solo 32.768 tokens centrados en ASCII, ingles y C, lo que reduce el modelo de 494M a 387,3M parametros (-21,6%) sin alterar las 24 capas del transformer.

El modelo resuelve un problema concreto: los modelos pequenos generalistas diluyen su capacidad entre multiples lenguajes y idiomas. Al eliminar esa dispersion, el presupuesto de la softmax se concentra en instrucciones en ingles que producen codigo C11 compilable, limpio y compatible con AddressSanitizer y UndefinedBehaviorSanitizer. Es relevante para desarrolladores que necesitan un generador de C muy ligero, desplegable en entornos con recursos muy limitados, con versiones GGUF cuantizadas de hasta 221 MB.

El modelo esta pensado exclusivamente para C11 con prompts en ingles. No soporta otros lenguajes de programacion ni conversacion general. Su licencia es Apache 2.0 y se distribuye en formato safetensors (BF16) y GGUF con cuantizacion imatrix.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (24 capas, sin cambios respecto al base) |
| Parametros totales | 387.258.240 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q6_K, Q5_K_M, IQ4_XS (GGUF con imatrix); embd/head en q8_0 en Q5_K_M e IQ4_XS |
| Idiomas soportados | Ingles (prompts); codigo C11 |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) y GGUF |

## Arquitectura y entrenamiento

Arquitectura transformer Qwen2 de 24 capas, derivada de Qwen/Qwen2.5-Coder-0.5B. La innovacion tecnica principal es la poda de vocabulario: de 151.643 + 22 tokens a 32.768 tokens ASCII/ingles/C, verificada con round-trip del 100%. Esto reduce el tamano de 494M a 387,3M parametros y redirige la capacidad del modelo hacia un dominio muy concreto.

El entrenamiento consta de cuatro fases. Primero, la poda de vocabulario mencionada. Segundo, SFT por currriculum (v1 y v2) con fine-tuning completo en bfloat16 sobre 2.220 ejemplos C11 verificados por compilador (`gcc -std=c11 -fsyntax-only -Werror=implicit-function-declaration`), deduplicados, solo ASCII, sin C++ y sin filtracion de benchmarks. Tercero, DPO guiado por ejecucion (fases 3 y 4) con pares de preferencia que corrigen bugs reales de C: underflow de `size_t`, falta de `#include <stdlib.h>`, `int c = getchar()`, guardas de NULL/vacio, UB en desplazamientos y formateo exacto de CLI. Cuarto, cuantizacion con matriz de importancia calibrada sobre codigo C11 limpio (imatrix.dat, 40 chunks, PPL 1,4508).

## Capacidades

- Generacion de codigo C11 a partir de instrucciones en ingles, con enfasis en compilabilidad y ausencia de warnings.
- Generacion de codigo seguro en memoria: las soluciones evaluadas en los benchmarks pasan AddressSanitizer y UndefinedBehaviorSanitizer.
- Resolucion de tareas de sistemas: cadenas, bits, punteros, malloc/free, listas enlazadas, arboles, algoritmos y herramientas CLI.
- Tareas de desarrollo de SO y kernel: asignadores arena, bitmap PFA, ring buffer, PTE x86-64, planificadores, kmemmove.
- Correccion de bugs: deteccion y reparacion de underflow de `size_t`, off-by-one, fugas de memoria, guardas NULL.
- Seguimiento estricto de instrucciones (instr-10: 80,0% de exito).
- Sin tool calling ni function calling documentado.
- Sin capacidades multimodales, de audio ni de vision.
- Multilingue: no; solo ingles y C.

## Casos de uso

- Generacion de utilidades C en pipelines de CI: el modelo produce funciones C11 que pueden integrarse en un pipeline que compile con `gcc -std=c11 -Werror` y ejecute ASan/UBSan, rechazando automaticamente las salidas que no pasen.
- Asistencia en programacion de sistemas embebidos: con 221 MB en IQ4_XS, puede ejecutarse en portatiles o Raspberry Pi para generar rutinas de bajo nivel (acceso a bits, buffers circulares) sin depender de la nube.
- Correccion automatica de bugs en codigo C heredado: con un 70,0% de exito en BugFix-10, es adecuado para sugerir parches en problemas de memoria, underflow o guardas de NULL en revisiones de codigo.
- Generacion de codigo para desarrollo de kerneles y drivers: los tests especificos de OS/kernel (asignadores arena, bitmap PFA, PTE x86-64) indican que puede generar esqueletos de estructuras de datos de sistema operativo.
- Prototipado rapido de algoritmos en C: con 60% en tareas de dificultad media en McEval (C), puede servir para esbozar implementaciones de algoritmos y luego refinarlas manualmente.
- Entornos sin conexion y con VRAM muy limitada: un modelo de 387M parametros con GGUF de 221 MB permite inferencia local en CPU o GPU de gama baja para desarrolladores que trabajan con codigo propietario y no pueden enviarlo a servicios externos.
- Generacion de herramientas CLI con formato de salida estricto: la tarea instr-10 (80,0%) y las correcciones DPO de formato exacto de CLI lo hacen adecuado para scripts que esperan una salida concreta.

## Benchmarks y rendimiento

### McEval (C) oficial (generation/C.jsonl, 50 tareas), `gcc -std=c11 -O1 -lm` + ASan/UBSan, greedy

| Modelo | Parametros | Compile | pass@1 | ASan/UBSan clean | easy (30) | middle (10) | hard (10) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen2.5-Coder-387M-C-Only (F16) | 387,3M | 92,0% | 40,0% | 40,0% | 14/30 | 6/10 (60%) | 0/10 |
| Qwen2.5-Coder-0.5B-Instruct (referencia) | 494M | no disponible | ~25-30% | no disponible | no disponible | no disponible | no disponible |
| Qwen2.5-Coder-1.5B-Instruct (referencia) | 1,5B | no disponible | ~45-50% | no disponible | no disponible | no disponible | no disponible |

### Suite Master 88 (88 tareas C11 diversas)

| Modelo | Parametros | Compile | 0 warnings | Pass | ASan/UBSan | Hard-12 | BugFix-10 | Instr-10 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen2.5-Coder-387M-C-Only (F16) | 387,3M | 92,0% | 78,4% | 61,4% | 59,1% | 41,7% | 70,0% | 80,0% |
| Qwen2.5-Coder-0.5B (base) | 494,0M | 0,0% | 0,0% | 0,0% | 0,0% | no disponible | no disponible | no disponible |

### C-Bench-50 por cuantizacion

| Fichero | Tamano | Compile | 0 warnings | Pass |
|---|---:|---:|---:|---:|
| model.safetensors (BF16) | 739 MB | 96,0% | 82,0% | 64,0% |
| gguf/qwen25-c-387m-Q6_K-imatrix.gguf | 370 MB | 92,0% | 82,0% | 62,0% |
| gguf/qwen25-c-387m-Q5_K_M-imatrix.gguf | 288 MB | 88,0% | 76,0% | 62,0% |
| gguf/qwen25-c-387m-IQ4_XS-imatrix.gguf | 221 MB | 90,0% | 74,0% | 52,0% |

PPL de referencia para la cuantizacion imatrix: 1,4508.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en BF16 ocupan aproximadamente 739 MB; en Q5_K_M, 288 MB; en IQ4_XS, 221 MB. Con los buffers de KV, el modelo cabe en menos de 1 GB en BF16 y en torno a 300-400 MB en IQ4_XS.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM funciona; tambien es viable en CPU por su tamano reducido.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo (incluso iGPU con memoria compartida) usando IQ4_XS o Q5_K_M.
- Opciones de despliegue: llama.cpp (llama-cli con GGUF), transformers (AutoModelForCausalLM en bfloat16), text-generation-inference y endpoints compatibles segun las etiquetas del repositorio.
- Latencia y throughput: no disponible. El autor indica que el modelo es ligero y ejecutable en cualquier sitio, pero no publica medidas de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en C | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Qwen2.5-Coder-387M-C-Only | 387,3M | no disponible | 40,0% pass@1 en McEval (C); 96,0% compile en C-Bench-50 (BF16) | Apache 2.0 | Hub de Hugging Face, safetensors y GGUF |
| Qwen2.5-Coder-0.5B-Instruct | 494M | no disponible | ~25-30% pass@1 en McEval (C) segun el autor | Apache 2.0 | Hub de Hugging Face |
| Qwen2.5-Coder-1.5B-Instruct | 1,5B | no disponible | ~45-50% pass@1 en McEval (C) segun el autor | Apache 2.0 | Hub de Hugging Face |

La comparativa solo dispone de datos de referencia aproximados para los modelos base y de 1.5B en McEval (C), aportados por el autor. No se dispone de datos de contexto ni de otras metricas para los modelos comparados.

## Limitaciones y advertencias

- Solo C11 y solo ingles: el modelo no debe usarse para otros lenguajes de programacion ni para conversacion general; esa capacidad se elimino deliberadamente.
- Tamano muy reducido (387M): en tareas de dificultad alta de McEval (C) obtiene 0/10, y en Hard-12, 41,7%; conviene revisar manualmente las soluciones complejas.
- Riesgo de alucinacion: aunque el autor reporta 0,0% de leakage no-ASCII, 0,0% de bucles de repeticion y 0,0% de cabeceras inventadas en C-Bench-50, se trata de metricas del propio autor y no de una evaluacion independiente.
- Documentacion incompleta: la model card se corta en la seccion de limitaciones ("Small 387M model: g..."), por lo que no se conocen todas las advertencias previstas por el autor.
- La longitud de contexto no esta documentada; no se recomienda asumir la ventana nativa de Qwen2.5 sin verificar.
- Licencia Apache 2.0: permite uso comercial, pero el modelo hereda las condiciones del base Qwen/Qwen2.5-Coder-0.5B, que tambien es Apache 2.0.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion de la comunidad ni soporte garantizado.
- Todos los benchmarks fueron ejecutados por el autor del modelo; no existen evaluaciones independientes publicadas.

## Enlaces

- Hugging Face: https://huggingface.co/Loading999/Qwen2.5-Coder-387M-C-Only
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B
- Carpeta GGUF del repositorio: https://huggingface.co/Loading999/Qwen2.5-Coder-387M-C-Only/tree/main/gguf
- Paper de referencia McEval: no disponible en la informacion proporcionada
- Repositorio de llama.cpp: no disponible en la informacion proporcionada
- Demos: no disponible
