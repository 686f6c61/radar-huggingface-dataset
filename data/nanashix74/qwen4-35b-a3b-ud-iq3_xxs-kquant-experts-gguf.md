# nanashix74/Qwen4-35B-A3B-UD-IQ3_XXS-Kquant-experts-GGUF

## Resumen

Qwen4-35B-A3B-UD-IQ3_XXS-Kquant-experts-GGUF es una cuantización GGUF del modelo Qwen4-35B-A3B, publicada por el usuario nanashix74 sobre el archivo `UD-IQ3_XXS` de Unsloth. Se trata de un modelo Mixture-of-Experts (MoE) de 56.376.690.560 parámetros totales en el checkpoint base, con 35B de parámetros nominales y 3B activos por token, empaquetado en un único archivo GGUF de 29,54 GB (27,51 GiB) para su uso con llama.cpp.

La aportación concreta de esta variante es la conversión de los tensores de expertos enrutados (`ffn_gate_exps`, `ffn_up_exps`, `ffn_down_exps`) de formatos IQ a K-quants: 48 tensores IQ3_XXS a Q3_K, 40 IQ3_S a Q3_K y 24 IQ4_XS a Q4_K. El resto de tensores (atención, expertos compartidos, cabeza MTP y la tabla n-gram `per_layer_token_embd` de 11,5 GB) se copian sin cambios. El objetivo es acelerar la decodificación cuando los expertos se ejecutan en CPU mediante `--n-cpu-moe`, ya que los K-quants disponen de kernels AVX2 rápidos frente a las tablas de búsqueda de los formatos IQ.

Es relevante porque permite ejecutar un MoE de 35B con contexto de 64K en equipos modestos: el autor lo mide en un portátil con RTX 4060 Laptop de 8 GB y 24 GB de RAM DDR5-4800, obteniendo 32,8 tok/s de decodificación y alrededor de 1.100 tok/s de prefill con la configuración recomendada, a cambio de un archivo un 0,8 GB más grande que el original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con atención dispersa y cabeza MTP; cuantización GGUF para llama.cpp |
| Parametros totales | 56.376.690.560 (metadatos del Hub); el nombre del modelo indica 35B-A3B |
| Parametros activos | 3B (según el identificador A3B del modelo base) |
| Longitud de contexto | 64.000 tokens en la configuración medida por el autor (sujeta a VRAM/RAM disponibles) |
| Tipos de cuantizacion | GGUF: Q3_K y Q4_K en expertos enrutados; IQ3_XXS/IQ3_S/IQ4_XS en el original de Unsloth; KV cache f16 o q8_0 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (archivo único `Qwen4-35B-A3B-UD-IQ3_XXS-q3k-q4k.gguf`, 29,54 GB / 27,51 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture-of-Experts con expertos enrutados y expertos compartidos, atención dispersa (el autor menciona una ruta rápida para KV en f16) y una cabeza MTP (multi-token prediction). El checkpoint incluye además una tabla n-gram `per_layer_token_embd` de 11,5 GB, que el autor aprovecha para decodificación especulativa con `--spec-type ngram-mod`. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO, porque la información proporcionada solo cubre la cuantización.

La innovación de esta ficha es exclusivamente de cuantización: los 112 tensores de expertos enrutados se reconvirtieron a K-quants para que la CPU los desempaquete con kernels AVX2 en lugar de tablas de búsqueda. Según las mediciones del autor con `llama-perplexity` (16x512 tokens de código y prosa mezclados), la divergencia KL media frente al original es de 0,044, el mismo token top-1 se conserva en el 92,9% de los casos y la perplejidad pasa de 2,970 a 2,997 (+0,9%). En un benchmark de 30 tareas Python difíciles con tests ocultos y 3 intentos por tarea, las diferencias no son estadísticamente significativas: con thinking off, 78,9% frente a 76,7% (+2,2 puntos, IC 95% [-11,1, +14,4]); con thinking on y presupuesto de 4.096 tokens, 85,6% frente a 88,9% (-3,3 puntos, IC 95% [-11,1, +4,4]).

## Capacidades

- Generación de texto conversacional en formato GGUF compatible con llama.cpp y endpoints compatibles.
- Razonamiento con modo thinking activable y presupuesto de tokens (el autor lo evalúa con 4.096 tokens).
- Generación y edición de código: el autor mide tareas de reescritura de archivos de código en sesiones reales de `llama-server`.
- Recuperación en contexto largo: needle in a haystack superado 6/6 en 32K y 60K con tres posiciones de aguja.
- Decodificación especulativa mediante borrador n-gram (`--spec-type ngram-mod`), que el autor integra en la tabla de rendimiento.
- Soporte de plantilla de chat Jinja (`--jinja`) para roles de sistema, usuario y asistente.
- Capacidades multilingües: no disponible en la información proporcionada.
- Tool calling y uso como agente: no documentado explícitamente en la model card, aunque el autor menciona solicitudes laterales de un agente de código (títulos, resúmenes) y el uso de `-np 2 -kvu` para no expulsar la conversación principal de la caché.

## Casos de uso

- Asistente de código en portátil con GPU de 8 GB: el modelo cabe con `--n-cpu-moe 32-37`, mantiene 64K de contexto y, con `-ub 4096 -b 4096 --load-mode none` y borrador n-gram, alcanza unos 56 tok/s en edición de código y 1.100 tok/s de lectura de prompts de 12K tokens, suficiente para un agente de edición interactivo.
- Análisis de documentos largos en local: con 64K de contexto y recuperación 6/6 en 32K y 60K, es adecuado para resumir o consultar contratos, informes o repositorios completos sin salir del equipo.
- Servidor de chat multiusuario ligero: `-np 2 -kvu` permite dos slots compartiendo un pool de KV; el autor mide que volver a la conversación principal tras una solicitud lateral baja de 9,6 s a 0,4 s.
- Evaluación de cuantizaciones y reproducibilidad: el paquete incluye mediciones de KL, perplejidad y benchmarks pareados por tarea, útil para comparar formatos IQ frente a K-quant en hardware consumer.
- Prototipado de agentes con razonamiento: el modo thinking con presupuesto de 4.096 tokens obtiene 85,6% en tareas Python difíciles con tests ocultos, adecuado para pipelines de generación de código con verificación automática.
- Despliegue en CPU con offload de expertos: en máquinas sin GPU grande, los expertos en K-quant se ejecutan en RAM con kernels AVX2 y el resto en GPU, lo que permite servir el modelo en estaciones de trabajo con 24 GB de RAM DDR5.
- Investigación sobre decodificación especulativa: la tabla n-gram de 11,5 GB incluida en el GGUF permite experimentar con `--spec-type ngram-mod` sin entrenar un modelo borrador.

## Benchmarks y rendimiento

Mediciones del autor en RTX 4060 Laptop (8 GB), i7-13650HX (6P+8E), 24 GB DDR5-4800, Windows 11, llama.cpp b12973 y CUDA 12.9, con 64K de contexto, `-fa on`, KV `q8_0` y `-np 1`:

| Metrica | Original UD-IQ3_XXS | Este archivo | Cambio |
|---|---|---|---|
| Decodificación (escritura) | 27,9-28,9 tok/s | 32,8 tok/s | +16% |
| Prefill (prompt de 12K tokens) | 886-1.006 tok/s | 733-882 tok/s | aprox. -12% |
| Perplejidad (llama-perplexity) | 2,970 | 2,997 | +0,9% |
| Divergencia KL media | - | 0,044 | - |
| Mismo token top-1 | - | 92,9% | - |
| Needle in a haystack 32K/60K | 6/6 | 6/6 | igual |
| Código, thinking off (30 tareas) | 76,7% | 78,9% | +2,2 pts (no significativo) |
| Código, thinking on 4.096 tokens | 88,9% | 85,6% | -3,3 pts (no significativo) |

Desglose acumulativo del autor en el mismo portátil, con contexto de 64K:

| Paso | Escritura | Edición de código | Lectura 12K | Requisito |
|---|---|---|---|---|
| Original de Unsloth, valores por defecto | 29,8 tok/s | 27,7 tok/s | 342 tok/s | llama.cpp estándar |
| + este archivo (expertos K-quant) | 33,7 | 29,9 | 294 | llama.cpp estándar |
| + balanceo de MoE en CPU híbrida | 36,8 | 29,9 | 310 | PR #34600 (no fusionado) |
| + `-ub 4096 -b 4096` | - | 31,2 | 885 | llama.cpp estándar |
| + memoria privada (`--load-mode none`) | - | 33,7 | 1.104 | llama.cpp estándar |
| + borrador n-gram corto | - | 56,2 | 850-1.100 | llama.cpp estándar |
| + parche de handoff GPU-CPU | 39,9 | 62,1 | 930-1.100 | build propio, no upstream |

Con llama.cpp estándar (sin los dos parches), el autor espera unos 34 tok/s escribiendo, unos 56 tok/s editando código y unos 1.100 tok/s leyendo. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: el autor ejecuta el modelo en una GPU de 8 GB manteniendo los expertos en RAM con `--n-cpu-moe 31-37`; el archivo pesa 29,54 GB, por lo que la mayor parte reside en memoria del sistema.
- RAM: 24 GB DDR5-4800 es la configuración medida; el autor recomienda `--cache-ram 0` porque la caché de prompts por defecto de 8 GB en RAM provocó un cierre del servidor con un navegador abierto.
- GPU recomendadas: RTX 4060 Laptop de 8 GB es el mínimo medido; no hay datos para A100, H100 u otras GPU de datacenter en la información proporcionada.
- Cabe en GPU consumer: sí, con offload de expertos a CPU; el número de capas MoE en CPU (`--n-cpu-moe`) debe ajustarse a la VRAM disponible (31 con KV q8_0, 32-37 con KV f16).
- Opciones de despliegue: llama.cpp y `llama-server` (medido con b12973 y CUDA 12.9); Ollama, vLLM o TGI no están documentados en la información disponible.
- Latencia y throughput: 32,8-39,9 tok/s de escritura, 56-62 tok/s en edición de código y 733-1.104 tok/s de prefill según la configuración; el autor indica que `-ctk f16 -ctv f16` aporta +23% de escritura a 55K de contexto frente a q8_0, y que `-ub 4096` triplica la velocidad de lectura del prompt.
- Nota de plataforma: en Windows, añadir `--load-mode none` para evitar ruido por carga mapeada en memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este archivo (K-quant experts) | 56,38B totales / 3B activos | 64K | 32,8 tok/s decode, 2,997 ppl | apache-2.0 | GGUF en HF |
| unsloth/Qwen4-35B-A3B-GGUF UD-IQ3_XXS | mismo base | 64K | 27,9-28,9 tok/s decode, 2,970 ppl | apache-2.0 | GGUF en dos shards (28,74 GB) |
| Qwen/Qwen4-35B-A3B (original) | 56,38B totales / 3B activos | no disponible | no disponible | apache-2.0 | pesos originales en HF |

La comparativa se limita al mismo modelo base en distintos formatos, porque la información proporcionada no incluye otros modelos de la misma categoría. Frente al GGUF de Unsloth, esta variante gana un 16% en decodificación y pierde aproximadamente un 12% en prefill, con una degradación de calidad inferior al 1% en perplejidad y sin diferencias significativas en el benchmark de código.

## Limitaciones y advertencias

- Es una cuantización de 3 bits en los expertos: la perplejidad empeora un 0,9% y la divergencia KL media es 0,044 frente al original; no debe usarse como referencia de calidad del modelo sin cuantizar.
- El prefill es más lento que en el archivo original (aproximadamente -12% en un prompt de 12K tokens) por el mayor tamaño y el distinto empaquetado de los expertos.
- El modelo base tiende a rechazar peticiones que parecen extracción de secretos: en la prueba needle in a haystack con la frase "secret passphrase", el original respondió 1/6 y este archivo 3/6; el autor recomienda usar formulaciones neutras en pruebas de recuperación.
- El rendimiento depende fuertemente de la configuración: sin `-ub 4096`, `--load-mode none` y borrador n-gram, la lectura de prompts cae de 1.100 a 342 tok/s.
- El parche de balanceo de MoE en CPU híbrida (PR #34600) y el parche de handoff GPU-CPU no están fusionados en llama.cpp; los mejores números del autor requieren builds propios.
- La caché de prompts por defecto de 8 GB en RAM puede provocar cierres del servidor en máquinas de 24 GB; usar `--cache-ram 0`.
- Licencia apache-2.0: permite uso comercial, pero se heredan las condiciones y avisos del modelo base Qwen/Qwen4-35B-A3B.
- Idiomas soportados no disponibles en la información proporcionada; no se puede confirmar cobertura multilingüe.
- Riesgo de alucinación no cuantificado en la información disponible; los benchmarks publicados se limitan a perplejidad, KL, needle in a haystack y 30 tareas de código.

## Enlaces

- Hugging Face: https://huggingface.co/nanashix74/Qwen4-35B-A3B-UD-IQ3_XXS-Kquant-experts-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF de referencia: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- PR de llama.cpp para balanceo de MoE en CPU híbrida: https://github.com/ggml-org/llama.cpp/pull/34600
