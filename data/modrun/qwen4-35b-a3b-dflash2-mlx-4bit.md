# modrun/Qwen4-35B-A3B-Dflash2-MLX-4bit

## Resumen

Qwen4-35B-A3B-Dflash2-MLX-4bit es una cuantizacion en 4 bits (MLX, `group_size=64`, afin, escalas y sesgos en F16) del modelo borrador (*drafter*) RadixArk/Qwen4-35B-A3B-Dflash2, preparada por modrun (TweakLabs) para decodificacion especulativa sin perdida junto al modelo objetivo Qwen4-35B-A3B en Apple Silicon mediante el motor `river`. No es un modelo generativo autonomo: es un componente auxiliar que propone tokens candidatos que el modelo objetivo verifica en cada paso de decodificacion.

El repositorio pesa 0,4 GB (el archivo safetensors cuantizado ocupa 402 MiB) y emplea un unico archivo safetensors alineado a 16 bytes para carga `mmap` cero-copia en Metal. La receta mantiene en BF16 las normas RMSNorm, los kernels de `attention_conv` y `mlp_conv` y el `candidate_selector` (`hidden_projection`, `predecessor_codebook`, `successor_codebook`), y cuantiza las 36 proyecciones lineales grandes (`fc`, proyecciones `q/k/v/o` de atencion y `gate/up/down` del MLP).

Su relevancia es practica: reduce 122 MiB frente a la variante 8-bit MLX con aceptacion identica en JSON (435/534) y Python (383/897) y solo 2,9 puntos porcentuales menos en matematicas (375/693), manteniendo incrementos de velocidad de hasta 2,81x sobre decodificacion sin borrador en contextos de 64K+.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo borrador de decodificacion especulativa DFlash-2 sobre base de proyecciones lineales cuantizadas; el modelo base declara arquitectura qwen3/qwen4 (transformer, no disponible el detalle completo) |
| Parametros totales | No disponible (recuento sin verificar; el autor advierte de no inferirlo del tamano del repo) |
| Parametros activos | No disponible (el modelo base Qwen4-35B-A3B sugiere MoE con ~3B activos, no confirmado en la informacion) |
| Longitud de contexto | No disponible de forma explicita; los benchmarks del motor validan hasta 134.025 tokens de contexto |
| Tipos de cuantizacion | 4-bit MLX afin, `group_size=64`, escalas y sesgos F16; pesos estructurales en BF16 nativo |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (unico archivo, alineado a 16 bytes), libreria mlx |

## Arquitectura y entrenamiento

El artefacto es una conversion cuantizada de `RadixArk/Qwen4-35B-A3B-Dflash2`, un borrador para decodificacion especulativa (etiquetas: `speculative-decoding`, `dflash2`). La cuantizacion afecta a 36 proyecciones lineales grandes: la proyeccion `fc`, las proyecciones de autoatencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`) y las del MLP (`gate_proj`, `up_proj`, `down_proj`) de todas las capas. Se conservan en BF16 las normas RMSNorm, los kernels base y proyecciones de `attention_conv` y `mlp_conv`, y todo el `candidate_selector` (`hidden_projection`, `predecessor_codebook`, `successor_codebook`), lo que preserva la logica de seleccion de candidatos.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de datos ni si hubo RLHF o DPO del borrador original. La innovacion tecnica relevante de este artefacto es la receta de cuantizacion y el empaquetado: alineacion a 16 bytes de cada offset de tensor para carga `mmap` instantanea en Metal y verificacion de la perdida de aceptacion frente a BF16, reportada como nula en JSON y Python y de -2,9 pp en matematicas. La decodificacion especulativa la ejecuta el motor `river` (v0.2.1+), que aplica batching continuo en el modo servidor.

## Capacidades

- Decodificacion especulativa: genera propuestas de token con `block=8` que el modelo objetivo Qwen4-35B-A3B verifica; los benchmarks reportan tasas de aceptacion de 42,7 % a 81,5 % segun carga.
- Aceleracion de generacion de codigo: cargas Python con aceptacion del 42,7 % y hasta 124,2 tok/s frente a 85,6 tok/s sin borrador.
- Aceleracion en salida estructurada: carga JSON con 81,5 % de aceptacion y 194,6 tok/s frente a 90,7 tok/s sin borrador.
- Razonamiento matematico: carga Math con `--effort low`, aceptacion del 54,1 % en 4 bits y 143,6 tok/s frente a 90,6 tok/s sin borrador.
- Escalado de contexto largo: benchmarks de 4K a 134K tokens con prefill sostenido entre 890 y 1.470 tok/s.
- Integracion en servidor compatible con OpenAI: `river serve` con HTTP/SSE, batching continuo y hasta 4 slots (`--max-slots 4`).
- No se ha documentado soporte de tool calling, agentes, vision, audio ni multilingueismo en este artefacto.

## Casos de uso

- Servidor de generacion de codigo en local para desarrolladores con Mac Apple Silicon: `river serve` con el borrador como `--draft` acelera las respuestas en cargas Python a 119,8-124,2 tok/s frente a 85,6 tok/s sin borrador, con una tasa de aceptacion del 42,7 % medida en el prompt del LRU cache.
- Generacion de JSON estructurado de baja latencia: la carga JSON alcanza 194,6 tok/s con 81,5 % de aceptacion, por encima de los 177,9 tok/s de Q8-MTP y de los 90,7 tok/s de decodificacion plana, y es adecuado para APIs de extraccion de datos o salida de formularios.
- Asistente de codigo sobre repositorios largos (64K+ tokens): en 68.422 tokens de contexto el borrador ofrece 133,6 tok/s (2,81x frente a 47,6 tok/s sin borrador), lo que lo hace practico para consultas sobre bases de codigo extensas con `--effort off`.
- Procesamiento de documentos largos (128K+): a 134.025 tokens mantiene 62,5 tok/s (1,49x) con un prefill de 890-944 tok/s, util para resumenes y recuperacion de informacion sobre documentos extensos.
- Razonamiento matematico interactivo: con `--effort low` se obtiene aceptacion del 54,1 % y 143,6 tok/s, apropiado para asistentes de resolucion paso a paso donde la latencia percibida importa.
- Despliegue con hasta cuatro sesiones concurrentes: `river serve --max-slots 4` permite servir en una sola estacion Apple Silicon con batching continuo del borrador y del objetivo.
- Prototipado en investigacion sobre decodificacion especulativa: un artefacto de 402 MiB con receta documentada, tasas de aceptacion por carga y comparativa 4-bit/8-bit/BF16 permite reproducir y ajustar bloque de propuestas y politicas de verificacion.

## Benchmarks y rendimiento

Resultados medidos por el autor en M5 Max (128 GB) con el modelo objetivo `Swift-Qwen4-35B-A3B-MLX-8bit`, greedy (`--temp 0`), `block=8`, 512 tokens de salida:

| Carga | Plano (M=1) | Q8-MTP (K=4) | DFlash-2 BF16 | DFlash-2 8-bit MLX | DFlash-2 4-bit MLX |
|---|---:|---:|---:|---:|---:|
| JSON (`--effort off`) | 90,7 tok/s | 177,9 tok/s (84,8 %) | 177,9 tok/s (81,5 %) | 193,2 tok/s (81,5 %) | 194,6 tok/s (81,5 %) |
| Python LRU (`--effort off`) | 85,6 tok/s | 88,5 tok/s (43,9 %) | 106,9 tok/s (42,7 %) | 124,2 tok/s (42,7 %) | 119,8 tok/s (42,7 %) |
| Math (`--effort low`) | 90,6 tok/s | 156,8 tok/s (74,2 %) | 137,4 tok/s (57,0 %) | 151,5 tok/s (57,0 %) | 143,6 tok/s (54,1 %) |

Escalado en contexto largo (prompts reales de un codebase Swift, `--temp 0 --effort off`, 256 tokens de salida, borrador 8-bit MLX):

| Contexto y tarea | Plano (M=1) | Q8-MTP (K=4) | DFlash-2 8-bit MLX | Prefill (Q8-MTP vs DF2-Q8) |
|---|---:|---:|---:|---:|
| 4K (3.979 tok, recall distante) | 48,0 tok/s | 109,3 tok/s (70,4 %) | 61,9 tok/s (25,6 %) | 1.470 vs 1.459 tok/s |
| 16K (14.694 tok, resumen de 2K recientes) | 47,6 tok/s | 106,3 tok/s (75,8 %) | 93,6 tok/s (50,9 %) | 1.353 vs 1.343 tok/s |
| 32K (29.913 tok, recall distante) | 48,5 tok/s | 105,1 tok/s (71,9 %) | 84,0 tok/s (40,6 %) | 1.444 vs 1.438 tok/s |
| 64K+ (68.422 tok, resumen de 2K recientes) | 47,6 tok/s | 122,3 tok/s (92,2 %) | 133,6 tok/s (77,4 %, 2,81x) | 1.348 vs 1.350 tok/s |
| 128K+ (134.025 tok, resumen de 2K recientes) | 42,0 tok/s | 47,3 tok/s (62,0 %) | 62,5 tok/s (34,4 %, 1,49x) | 890 vs 944 tok/s |

Precision frente a BF16: aceptacion identica en JSON (435/534) y Python (383/897), y 375/693 en Math (-2,9 pp frente a 8-bit MLX).

## Requisitos de hardware

- El artefacto ocupa 402 MiB en disco (0,4 GB de repo) y no requiere su propia GPU: se carga junto al modelo objetivo, por lo que la VRAM vendra dominada por el objetivo (en el ejemplo, `Swift-Qwen4-35B-A3B-MLX-8bit`).
- Requiere Apple Silicon con soporte Metal 4 y el motor `river` v0.2.1+; la configuracion medida es un M5 Max con 128 GB de memoria unificada.
- No hay datos de VRAM o memoria unificada minima publicados para el borrador ni para combinaciones de objetivo; no disponible para GPUs NVIDIA o AMD.
- Opciones de despliegue documentadas: `river run` (CLI) y `river serve` (servidor HTTP/SSE compatible con OpenAI con batching continuo y `--max-slots`).
- Rendimiento medido en M5 Max: entre 61,9 y 194,6 tok/s de generacion y entre 890 y 1.470 tok/s de prefill segun contexto y carga; latencia no disponible de forma independiente.
- Descarga: aproximadamente 0,4 GB para el borrador; el objetivo de ejemplo se descarga aparte.

## Comparativa con modelos similares

| Modelo | Tamano del drafter | Contexto validado | Tok/s JSON | Tok/s Math | Licencia |
|---|---|---:|---:|---:|---|
| DFlash-2 4-bit MLX (este) | 402 MiB | hasta 134.025 tok | 194,6 | 143,6 | Apache 2.0 |
| DFlash-2 8-bit MLX | 524 MiB | hasta 134.025 tok | 193,2 | 151,5 | Apache 2.0 |
| DFlash-2 BF16 | 754 MiB | hasta 134.025 tok | 177,9 | 137,4 | Apache 2.0 |
| Q8-MTP (K=4) | Parte del modelo objetivo | hasta 134.025 tok | 177,9 | 156,8 | Apache 2.0 |

Frente al propio DFlash-2 en BF16 ahorra 352 MiB y mejora en JSON y Python, con un coste minimo en Math. Frente a Q8-MTP es mas rapido en JSON y en contextos de 64K+ (133,6 frente a 122,3 y 62,5 frente a 47,3 tok/s), pero Q8-MTP gana en 4K, 16K, 32K y en Math. No hay comparacion con otros borradores de Qwen4 en la informacion disponible.

## Limitaciones y advertencias

- Es un borrador de decodificacion especulativa: no puede usarse como modelo generativo autonomo; necesita un modelo objetivo compatible (Qwen4-35B-A3B / Swift-Qwen4-35B-A3B-MLX-8bit) y `river` v0.2.1+.
- Plataforma limitada: solo Apple Silicon con Metal; no hay soporte documentado para CUDA, ROCm ni CPU.
- Datos de parametros y contexto no publicados en la model card; el recuento de parametros aparece sin verificar y no debe inferirse del tamano del repo.
- Las tasas de aceptacion dependen de la carga: en Python la aceptacion es del 42,7 % y en Math la cuantizacion a 4 bits pierde 2,9 pp de aceptacion frente a 8-bit, con 143,6 frente a 151,5 tok/s.
- En contextos de 4K, 16K y 32K el borrador rinde notablemente por debajo de Q8-MTP (61,9 frente a 109,3 tok/s en 4K); conviene evaluar por caso de uso.
- En 128K+ tanto la velocidad de generacion como la de prefill caen (62,5 tok/s y 890 tok/s frente a 48,0 tok/s y ~1.470 tok/s en 4K).
- Los benchmarks proceden de una unica configuracion (M5 Max de 128 GB, `--temp 0`, `block=8`) y de un autor; no hay validacion independiente.
- Licencia Apache 2.0 heredada de los modelos base; permite uso comercial, pero se recomienda revisar los terminos de los modelos base RadixArk/Qwen4-35B-A3B-Dflash2 y Qwen/Qwen4-35B-A3B.
- Idiomas soportados no disponibles; no se ha evaluado el comportamiento multilingue del borrador.
- El repositorio no tiene descargas ni likes y fue creado y actualizado el mismo dia: madurez y soporte comunitario no verificables.

## Enlaces

- [Hugging Face: modrun/Qwen4-35B-A3B-Dflash2-MLX-4bit](https://huggingface.co/modrun/Qwen4-35B-A3B-Dflash2-MLX-4bit)
- [Modelo base BF16: RadixArk/Qwen4-35B-A3B-Dflash2](https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2)
- [Modelo objetivo: Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [Objetivo cuantizado de ejemplo: ukisai/Swift-Qwen4-35B-A3B-MLX-8bit](https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-MLX-8bit)
- [Motor de inferencia: modrun/river](https://huggingface.co/modrun/river)
- [Repositorio GitHub de river (tweak-labs)](https://github.com/tweak-labs/river)
- [TweakLabs](https://tweaklabs.org)
