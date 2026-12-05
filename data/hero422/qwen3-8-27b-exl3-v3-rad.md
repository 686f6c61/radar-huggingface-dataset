# Hero422/qwen3.8-27b-exl3-v3-rad

## Resumen

Hero422/qwen3.8-27b-exl3-v3-rad es una colección de dieciséis cuantizaciones EXL3 del modelo Qwen3.8-27B, publicadas por el usuario Hero422 para el motor de inferencia radiance. No se trata de un modelo entrenado desde cero, sino de una familia de contenedores `.rad` que empaquetan los pesos del modelo base cuantizados con asignación de ancho de bits por tensor (entre 1,5 y 7,0 bits por peso), junto con la torre de visión en bf16 y un drafter especulativo DFlash2 integrado en el mismo archivo.

La propuesta técnica es relevante porque cada tensor recibe su propio ancho de bits mediante un ajuste de sensibilidad, una mochila exacta y una búsqueda en streaming, y las multiplicaciones matriz-matriz se ejecutan en cómputo entero. Esto permite desplegar un modelo de 26.895.998.464 parámetros del lenguaje en tarjetas de 32 GB e incluso en configuraciones de gama alta de consumo, manteniendo una ventana de contexto de 262.144 tokens.

El modelo requiere radiance 2.1.0 junto con los plugins EXL3-V3 (PR #401 del fork de StillDeadcode), que introducen los kernels `exl3i`, `exl3import`, `exl3quant` y la arquitectura `qwen35_exl3`. Hasta que el PR se fusione, es necesario compilar desde la rama `qc-exl3-v3`. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura `qwen35_exl3` en radiance), con torre de visión de 27 bloques en bf16 y drafter especulativo DFlash2 |
| Parametros totales | 26.895.998.464 (modelo del lenguaje, según el recuento del challenge) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | EXL3 trellis con codebook entero único ("mad") y asignación por tensor; 16 tamaños entre 1,50 y 7,00 bpw |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor `.rad` (un único archivo por tamaño; variantes `vram/` y `host-emb/`) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.8-27B, un transformer de 26.895.998.464 parámetros del lenguaje. Sobre él, esta publicación aplica una cuantización EXL3 que combina códigos trellis con un codebook entero común y una asignación de ancho de bits por tensor derivada de un ajuste de sensibilidad, una resolución exacta tipo mochila y una búsqueda en streaming. Las GEMM resultantes se ejecutan en cómputo entero, lo que reduce el coste aritmético frente a la dequantización a punto flotante.

Cada contenedor `.rad` incluye además la torre de visión en bf16 (27 bloques) y el drafter especulativo DFlash2, que se activa por defecto y puede desactivarse con `--num-speculative-tokens 0`. La variante `host-emb/` sustituye la tabla de embeddings cuantizada por la embedding bf16 del checkpoint original (248.320 × 5.120, 2,37 GiB), verificándose byte a byte que el resto de pesos es idéntico a su gemelo de `vram/`. No se dispone de información sobre el dataset de entrenamiento del modelo base ni sobre si se aplicaron RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento sobre el modelo base Qwen3.8-27B.
- Procesamiento de imágenes en peticiones de chat gracias a la torre de visión bf16 integrada.
- Decodificación especulativa mediante el drafter DFlash2, activado por defecto.
- Contexto largo de hasta 262.144 tokens, con caché KV en bf16.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Despliegue de un modelo de 27B en una única GPU de 32 GB: los archivos de hasta ~7 bpw caben en una tarjeta de 32 GB con contexto moderado, y el contexto completo de 262k cabe hasta ~4,5 bpw, lo que permite servir el modelo sin infraestructura multi-GPU.
- Procesamiento de documentos largos con imágenes: la ventana de 262.144 tokens junto con la torre de visión bf16 permite analizar informes, contratos o expedientes que combinan texto extenso y figuras en una sola pasada.
- Inferencia de bajo coste con cuantizaciones agresivas: los tamaños de 1,50 a 2,50 bpw (7,10 a 10,23 GiB) permiten ejecutar el modelo en GPUs de consumo con VRAM limitada, aceptando la pérdida de calidad reflejada en el KLD.
- Servicio de alta fidelidad con 5,00-7,00 bpw: los contenedores de mayor tamaño (18,06 a 24,31 GiB) ofrecen top-1 del 98,5-99,2 % y KLD de 0,00225 a 0,000780, adecuados para tareas donde la fidelidad respecto al bf16 es crítica.
- Aceleración de la generación con decodificación especulativa: el drafter DFlash2 integrado reduce el número de pasos de decodificación en cargas interactivas, y puede desactivarse cuando se prioriza el uso de VRAM.
- Evaluación comparativa de cuantizaciones: la familia de 16 tamaños con métricas públicas de KLD y top-1 sobre el corpus del challenge permite seleccionar el punto óptimo de la curva calidad/memoria para un hardware concreto.
- Sustitución de la tabla de embeddings por la bf16: la variante `host-emb/` reduce el uso de VRAM entre 0,23 y 1,04 GiB respecto a `vram/` manteniendo una tabla estrictamente más precisa, útil cuando se dispone de memoria para almacenar la embedding en el host.

## Benchmarks y rendimiento

Los datos publicados corresponden a KLD frente al modelo bf16 y top-1 sobre el corpus público del challenge (596 documentos, 1,69 millones de tokens, 1,17 millones de posiciones puntuadas; KV en bf16, contexto de 262k). Los tamaños de 4,50 a 7,00 bpw se puntuaron con tensor parallelism 2 sobre dos tarjetas de 32 GB.

| Tamano (bpw) | GiB | KLD publico | Top-1 publico |
|---|---|---|---|
| 1,50 | 7,10 | 0,227 | 83,2 % |
| 1,75 | 7,88 | 0,129 | 87,0 % |
| 2,00 | 8,67 | 0,0932 | 89,5 % |
| 2,50 | 10,23 | 0,0417 | 92,9 % |
| 2,75 | 11,00 | 0,0310 | 93,9 % |
| 3,00 | 11,80 | 0,0215 | 94,9 % |
| 3,25 | 12,58 | 0,0151 | 95,8 % |
| 3,50 | 13,36 | 0,0115 | 96,4 % |
| 3,75 | 14,15 | 0,00856 | 96,9 % |
| 4,00 | 14,93 | 0,00640 | 97,3 % |
| 4,50 | 16,49 | 0,00374 | 98,0 % |
| 5,00 | 18,06 | 0,00225 | 98,5 % |
| 5,50 | 19,63 | 0,00143 | 98,8 % |
| 6,00 | 21,19 | 0,00106 | 99,0 % |
| 6,50 | 22,75 | 0,000828 | 99,2 % |
| 7,00 | 24,31 | 0,000780 | 99,2 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las puntuaciones oficiales del board sobre el corpus privado se reportarán cuando se envíen las entradas.

## Requisitos de hardware

- VRAM estimada: de 7,10 GiB (1,50 bpw) a 24,31 GiB (7,00 bpw) en la variante `vram/`; de 4,48 GiB a 20,88 GiB en `host-emb/`. Estas cifras corresponden al trunk y la cabeza; la torre de visión y el drafter DFlash2 añaden 2,58 GB al archivo y no están incluidas en el recuento bpw.
- Contexto completo: 262k tokens caben en una sola tarjeta de 32 GB hasta ~4,5 bpw; los tamaños de 5,50 a 7,00 bpw requieren dos tarjetas con `--tp 2`.
- GPU recomendadas: una GPU de 32 GB (por ejemplo, V100 32 GB o A100 40 GB) para los tamaños bajos y medios; dos GPU de 32 GB para los tamaños de 5,50 a 7,00 bpw. No se especifican modelos concretos de consumo en la información disponible.
- Despliegue: exclusivamente mediante el motor radiance 2.1.0 con los plugins EXL3-V3 (rama `qc-exl3-v3`). No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Parámetros de ejecución: `--kv-cache-dtype bf16`, `--max-model-len 262144`, fragmentos de prefill de al menos 2048 tokens (`--max-num-batched-tokens`), y `--num-speculative-tokens 0` para desactivar el drafter.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de otros modelos comparables en la información proporcionada. La comparación natural es interna, entre los propios tamaños de la familia, según la tabla de benchmarks anterior. Frente a otras cuantizaciones del mismo Qwen3.8-27B, esta propuesta se distingue por el cómputo entero, la asignación de bits por tensor y el empaquetado de visión y drafter en un único contenedor.

| Criterio | Esta familia | Otras cuantizaciones de Qwen3.8-27B |
|---|---|---|
| Parametros | 26.895.998.464 | mismos (modelo base idéntico) |
| Contexto | 262.144 tokens | no disponible |
| Rendimiento | KLD y top-1 publicados por tamaño | no disponible |
| Licencia | Apache 2.0 | no disponible |
| Disponibilidad | 16 tamaños en Hugging Face | no disponible |

## Limitaciones y advertencias

- Dependencia estricta de radiance 2.1.0 y de los plugins EXL3-V3 (PR #401); hasta su fusión es necesario compilar desde la rama `qc-exl3-v3`. Los plugins EXL3-V1/V2 no sirven estos contenedores.
- Los tamaños de 1,50 y 1,75 bpw se describen explícitamente como puntos de investigación, no como tamaños prácticos, con top-1 de 83,2 % y 87,0 % respectivamente.
- Las métricas de KLD y top-1 se han calculado sobre el corpus público del challenge y con lectura propia; las puntuaciones oficiales sobre el corpus privado aún no se han reportado.
- Los tamaños de 4,50 a 7,00 bpw se puntuaron con tensor parallelism 2, lo que introduce diferencias de redondeo bf16 (un ulp por posición, hasta 1e-4 nats absolutos en las medias del corpus).
- El recuento bpw excluye la torre de visión y el drafter DFlash2, que añaden 2,58 GB y deben tenerse en cuenta al planificar la VRAM.
- No se dispone de información sobre sesgos, riesgo de alucinación, cobertura idiomática ni restricciones adicionales de la licencia Apache 2.0 más allá de las habituales.
- El repositorio ocupa 687,4 GB, por lo que la descarga selectiva de un único archivo es imprescindible.
- El modelo base Qwen3.8-27B no está descrito en la información proporcionada; sus limitaciones intrínsecas se heredan sin documentar aquí.

## Enlaces

- Hugging Face: https://huggingface.co/Hero422/qwen3.8-27b-exl3-v3-rad
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset del challenge: https://huggingface.co/datasets/StillDeadcode/qwen3.8-27b-quant-challenge
- Motor radiance (fork): https://codeberg.org/StillDeadcode/radiance
- Pull request EXL3-V3: https://codeberg.org/StillDeadcode/radiance/pulls/401
