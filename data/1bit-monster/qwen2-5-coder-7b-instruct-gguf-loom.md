# 1bit-MONSTER/Qwen2.5-Coder-7B-Instruct-GGUF-loom

## Resumen

Qwen2.5-Coder-7B-Instruct-GGUF-loom es un paquete de inferencia (tarjeta Loom con programas `.loom` y `model.json`) preparado por 1bit-MONSTER para ejecutar el modelo Qwen2.5-Coder-7B-Instruct de Qwen en GPUs AMD mediante la ruta Loom y `hrx-loom`. El repositorio no contiene los pesos: estos se descargan del repositorio oficial de Qwen (revisión fijada con SHA-256), concretamente el fichero `qwen2.5-coder-7b-instruct-q5_k_m.gguf` de 5,07 GB, elegido como el cuantizado más pequeño que supera el umbral interno del 95 % de coincidencia en el token top-1 respecto al modelo FP16 de referencia.

El valor diferencial del paquete es que documenta de forma reproducible la degradación de cuantización frente a FP16 (divergencia KL y coincidencia top-1 sobre wikitext-2-raw) y el rendimiento medido en un AMD Ryzen AI Max+ 395 (gfx1151, Strix Halo): 41,55 tok/s en decodificación y hasta 1.911,6 tok/s en prefill con Q5_K_M. Esto lo convierte en una referencia útil para evaluar despliegues locales de un modelo de código de 7B en hardware AMD de consumo, comparando cuantizaciones según precisión y velocidad en lugar de asumir que todas son equivalentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen2.5-Coder-7B-Instruct) |
| Parametros totales | 7B (según nomenclatura del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | Q5_K_M (paquete de esta tarjeta, 5,07 GB), Q8_0 (8,10 GB) y Q4_K_M (4,68 GB) como referencias medidas; FP16 (15,24 GB) como referencia de precisión |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (pesos no alojados en este repositorio; se descargan del repositorio upstream de Qwen) |

## Arquitectura y entrenamiento

La tarjeta no documenta el entrenamiento del modelo base: es un paquete de despliegue sobre pesos GGUF sin modificar de `Qwen/Qwen2.5-Coder-7B-Instruct` (revisión `13fb94bfda8c8cf22497dc57b78f391a9acb426a`). Los programas Loom derivan de `loom-fun/bartowski-Qwen2.5-7B-Instruct-loom@7a755e3f`, con el checkpoint re-apuntado al modelo de código. Toda la ingeniería propia del autor está en la selección de cuantización y la medición de fidelidad.

La selección de cuantización usa una regla explícita: el cuantizado más pequeño que supera el 95 % de coincidencia en el token top-1 frente al modelo FP16 con un margen de al menos un error estándar. Sobre wikitext-2-raw (16 ventanas de 512 tokens, `llama-perplexity --kl-divergence` en un fork de llama.cpp, solo CPU): FP16 de referencia con PPL 11,6494 ± 0,53770; Q8_0 con KLD 0,0004 y 98,85 ± 0,17 % de coincidencia; Q5_K_M con KLD 0,004532 y 96,912 ± 0,271 % (7,0 errores estándar por encima del umbral); Q4_K_M con KLD 0,0133 y 94,53 ± 0,36 %, por debajo del umbral. Por eso esta tarjeta pasa de Q4_K_M a Q5_K_M.

## Capacidades

- Generación y finalización de código en múltiples lenguajes, heredadas del modelo base Qwen2.5-Coder-7B-Instruct.
- Escritura y reparación de código mediante conversación multi-turno (perfil `chat` con renderizado de prompt verificado: 40/40 en modo conversacional con etiquetas think activadas y desactivadas).
- Ejecución local en hardware AMD Ryzen AI Max+ 395 con la pila `hrx-loom` y el servidor `loom-serve` (compatible con una API `/v1/chat/completions`).
- Descarga reproducible de pesos con `loom-fetch` y verificación de SHA-256.
- Modo de razonamiento heredado del modelo base, gestionado en el renderizado del prompt mediante etiquetas think.
- Tool calling, function calling, capacidades de agente, matemáticas y multilingüismo: no disponibles como datos explícitos en la información proporcionada de esta tarjeta (dependen del modelo base).

## Casos de uso

- Servidor local de código en un Ryzen AI Max+ 395: con `loom-serve --preset=chat`, el modelo atiende peticiones a través de una API compatible con `/v1/chat/completions` y alcanza 41,55 tok/s en decodificación y ~1.900 tok/s de prefill en prompts de 2k, útil para asistentes de edición de código con baja latencia en máquina única.
- Autocompletado y generación de código en superficie de escritorio: el TTFT medido de 43,74 ms (rango 43,2–45,7) permite ediciones interactivas sin esperas perceptibles en flujos de trabajo individuales.
- Integración en flujos conversacionales de larga duración en local: el mantenimiento de 43,34 tok/s tras un prompt de ~4k tokens (frente a 39,39 en la medición greedy tras 2k) lo hace viable para sesiones de asistencia de código con historial amplio.
- Despliegue en hardware APU sin GPU dedicada: los pesos Q5_K_M (5,07 GB) caben en la memoria unificada de una APU Strix Halo y la ruta Loom evita herramientas de NVIDIA, adecuado para entornos donde solo hay silicona AMD.
- Evaluación y benchmarking de cuantizaciones: la tarjeta incluye el instrumento (`perf.py`, `llama-perplexity --kl-divergence`) con las métricas y condiciones exactas (ventanas, SHA-256, revisión, versión de `hrx-loom`), reutilizable como plantilla para decidir cuantizaciones en otros modelos.
- Reproducción en CI o bancos de pruebas móviles: el par `loom-fetch` + verificación de SHA-256 con revisión fijada (`13fb94bf`) permite fijar exactamente los pesos y auditar despliegues; el modo greedy sin drafter da resultados deterministas medibles.
- Puerta de calidad de precisión para producción: el uso del umbral de coincidencia top-1 (95 % con margen de 1 SE) sirve como criterio de aceptación antes de poner un cuantizado en servicio, evitando seleccionar Q4_K_M cuando el paquete exige más fidelidad.

## Benchmarks y rendimiento

Fidelidad frente al modelo FP16 de referencia (wikitext-2-raw, 16 ventanas × 512 tokens, CPU, llama.cpp fork `345dbad3c`):

| Fichero | Tamano | KLD media vs FP16 | Same top-1 token |
|---|---|---|---|
| `qwen2.5-coder-7b-instruct-fp16.gguf` (referencia) | 15,24 GB | 0,0000 | 100,00 % |
| `qwen2.5-coder-7b-instruct-q5_k_m.gguf` (esta tarjeta) | 5,07 GB | 0,004532 | 96,912 ± 0,271 % |
| `qwen2.5-coder-7b-instruct-q8_0.gguf` | 8,10 GB | 0,0004 | 98,85 ± 0,17 % |
| `qwen2.5-coder-7b-instruct-q4_k_m.gguf` | 4,68 GB | 0,0133 | 94,53 ± 0,36 % |

Rendimiento en AMD Ryzen AI Max+ 395 (gfx1151), `loom-benchmark perf.py`, 2026-12-17:

| Paquete | Modo | Decode tok/s (300 tokens) | Decode tok/s tras prompt ~2k (256) | Prefill tok/s (~1k) | Prefill tok/s (~2k) |
|---|---|---|---|---|---|
| Q5_K_M (esta tarjeta) | greedy sin drafter | 41,55 | 39,39 | 1911,6 | 1901,7 |
| Q8_0 | greedy sin drafter | 27,84 | 27,00 | 1813,5 | 1935,0 |

Comparativa de la ruta Loom frente a llama.cpp-HRX sobre paquete 4-bit (medición anterior, 2026-12-16):

| Arm | TTFT ms | pp512 tok/s | tg128 tok/s | tg @4k tok/s |
|---|---|---|---|---|
| Esta tarjeta (loom-serve) | 43,74 (43,2–45,7) | 1515,4 (1502,7–1571,7) | 46,9 (44,2–47,0) | 43,34 (40,9–43,4) |
| 1bit engine llama.cpp-HRX (referencia) | 64,14 (43,8–85,6) | 1754,26 (1010,2–1949,2) | 46,26 (46,1–46,3) | 34,87 (33,1–35,3) |

Puerta de precisión engine#3158: 100,0 % de coincidencia en ambos brazos (greedy, thinking off, 64 tokens × 8 prompts) y renderizado de prompt 40/40 en modo thinking off/on. No se publican resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria requerida: 5,07 GB para los pesos Q5_K_M; Q8_0 requiere 8,10 GB, Q4_K_M 4,68 GB y FP16 15,24 GB (más overhead de contexto y de la pila de servicio).
- GPU compatible: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), única plataforma en la que está medido; la tarjeta de origen (loom-fun) también lista dispositivos gfx1201, no re-medidos aquí.
- No hay datos de ejecución en GPUs NVIDIA (A100, H100, RTX 4090) ni en consumer GPUs x86 conmemoria dedicada: la ruta Loom es específica de AMD.
- Despliegue: `pipx install "hrx-loom[hf]==0.3.0"`, `loom-fetch` (descarga y verifica SHA-256) y `loom-serve --model=... --preset=chat --device=amdgpu://...`. Existe ruta alternativa llama.cpp-HRX (fallback GGUF).
- Latencia y throughput medidos (Q5_K_M, greedy): TTFT 43,74 ms, prefill ~1.915 tok/s, decodificación 41,55 tok/s (300 tokens) y 39,39 tok/s tras prompt de ~2k.
- El modelo se sirve con memoria unificada del APU, por lo que la "VRAM" corresponde a la asignación de la iGPU (grado de asignación no disponible).

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion esta tarjeta | Contexto | Rendimiento medido | Licencia | Notas |
|---|---|---|---|---|---|---|
| Qwen2.5-Coder-7B-Instruct-GGUF-loom (Q5_K_M) | 7B | Q5_K_M (5,07 GB) | No disponible | 41,55 tok/s dec., 1.911 tok/s prefill en Strix Halo | Apache 2.0 | Solo ruta AMD Loom |
| Qwen2.5-Coder-7B-Instruct-GGUF-loom (Q8_0) | 7B | Q8_0 (8,10 GB) | No disponible | 27,84 tok/s dec., 1.813 tok/s prefill | Apache 2.0 | Mayor fidelidad (98,85 %), menor velocidad |
| Qwen2.5-Coder-7B-Instruct-GGUF (upstream) | 7B | GGUF oficial | No disponible | No disponible | Apache 2.0 | Pesos sin programa Loom; sirve de referencia FP16 para la fidelidad |
| Modelos de 7B de código comparables (p. ej. CodeLlama-7B) | 7B | No disponible | No disponible | No disponible | No disponible | Sin datos en la información proporcionada |

## Limitaciones y advertencias

- La tarjeta es un paquete de despliegue específico de AMD gfx1151: no hay validación publicada en otras GPUs (incluidas las gfx1201 que menciona la tarjeta de origen).
- Q5_K_M tiene una pérdida de fidelidad del 3,09 % de coincidencia top-1 frente a FP16; si el uso es sensible a precisión (p. ej. razonamiento de código complejo), Q8_0 existe en el mismo repositorio.
- La ruta Loom no devuelve logprobs, por lo que la KLD no se mide en el brazo Loom; solo hay puerta de precisión por coincidencia de salidas y por renderizado de prompt.
- Los pesos no están en el repositorio: la reproducibilidad depende de la disponibilidad del repositorio upstream de Qwen en la revisión fijada.
- No hay datos sobre sesgos, alucinación, idiomas o tool calling en la información proporcionada; aplica lo que documente la model card del modelo base Qwen2.5-Coder-7B-Instruct.
- Licencia Apache 2.0 permite uso comercial, pero la ruta de ejecución (`hrx-loom`, `loom-fun`) tiene sus propios ficheros de licencia (`LICENSE-programs.md`) que deben revisarse por separado.
- El contexto no está explicitado en la tarjeta; las mediciones de rendimiento con prompts de ~4k implican que la ventana debe cubrir al menos ese tamaño, pero no se confirma el máximo.

## Enlaces

- Hugging Face: https://huggingface.co/1bit-MONSTER/Qwen2.5-Coder-7B-Instruct-GGUF-loom
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct-GGUF
- Repositorio HRX/Loom de AMD (referenciado): https://github.com/ROCm/hrx-system
- Tarjeta de origen (loom-fun): https://huggingface.co/loom-fun
- Perfil del autor: https://huggingface.co/1bit-MONSTER
