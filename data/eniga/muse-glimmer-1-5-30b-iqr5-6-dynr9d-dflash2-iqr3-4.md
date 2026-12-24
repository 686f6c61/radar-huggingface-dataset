# eniga/Muse-Glimmer-1.5-30B-IQR5-6-DynR9D-DFlash2-IQR3-4

## Resumen

Muse-Glimmer-1.5-30B-IQR5-6-DynR9D-DFlash2-IQR3-4 es una cuantización dinámica de 5 y 6 bits del modelo meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario eniga en formato propietario Radiance (`.rad`). El paquete incluye el tronco cuantizado con trellis IQR-V4 calibrado y un drafter DFlash-2 para decodificación especulativa, con un tamaño total de 25,12 GiB que permite ejecutar un modelo de 30B en una única GPU de 32 GB o en dos (probado sobre AMD R9700).

Su relevancia inmediata es práctica: mantiene una fidelidad alta respecto al release bf16 (KL de 0,0034 y 98,24 % de coincidencia en el token top-1 frente al original) reduciendo el peso de 36,3 GiB del alternate dyn8-i8 a 25,1 GiB, y con decodificación especulativa alcanza 120,7 tokens/s en una tarjeta y 186,4 tokens/s en dos con 262k de contexto y 8 secuencias.

No hay model card con información sobre arquitectura interna, datos de entrenamiento ni idiomas soportados; esta ficha se basa únicamente en los datos publicados en el repositorio y la model card del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo base es Muse-Glimmer-1.5-30B; el drafter es DFlash-2 con atención 4-bit, MLP 3-bit y draft head 2-bit) |
| Parametros totales | 30B (según nomenclatura del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (configuración `max-model-len: 262144`; needle in a haystack verificado a 256k en dos tarjetas) |
| Tipos de cuantizacion | IQR-V4 trellis calibrado: capas 0-19 en 6 bits, capas 20-51 en 5 bits; proyecciones k/v de todas las capas en bf16; output head en int8; embeddings, normas y vision tower en bf16; drafter con atención 4-bit, MLP 3-bit y draft head 2-bit |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 (incluye LICENSE y USAGE_POLICY.md del modelo base) |
| Formato de pesos | `.rad` (formato propietario de Radiance, una sola archivo con sha256 y receta de conversión incluida) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura del modelo base Muse-Glimmer-1.5-30B (si es transformer denso, MoE o híbrido) ni sus datos de entrenamiento, número de tokens o técnicas de alineación (RLHF, DPO). Lo que se documenta es el procedimiento de cuantización: el método `DynR9D` de eniga aplica trellis IQR-V4 calibrado de forma dinámica, asignando 6 bits a las capas 0-19 y 5 bits a las capas 20-51 porque las primeras resultaron las más sensibles en las mediciones del autor. Las proyecciones k/v de todas las capas se mantienen en bf16 para preservar la precisión de la atención, y el output head se cuantiza a int8 mientras embeddings, normas y vision tower permanecen en bf16.

El componente de aceleración es DFlash-2, un drafter de decodificación especulativa cuantizado a 4 bits en atención, 3 bits en MLP y 2 bits en el draft head. Según el autor, este componente afecta solo a la velocidad y no a lo que el modelo calcula. El paquete está pensado para las releases oficiales de Radiance 2.12.0 o superiores sin parches; la 2.13.0 es la recomendada para tool calling. No hay información sobre innovaciones técnicas adicionales del modelo base (attention linear, decodificación especulativa nativa, etc.).

## Capacidades

- Generación de texto y chat multi-turno con plantilla de chat propia que acepta el parámetro `reasoning_effort` con valores low, medium, high o xhigh (por defecto xhigh); no tiene interruptor para desactivar el razonamiento.
- Razonamiento de varios pasos y modo de pensamiento extenso: los propios benchmarks de velocidad indican que casi todas las ejecuciones agotaron el límite de salida mientras el modelo seguía razonando.
- Generación de código: HumanEval+ con pass@1 en modo greedy y `reasoning_effort low` alcanza 153 de 164.
- Tool calling y function calling: la release 2.13.0 de Radiance se recomienda específicamente para tool calling; el paquete incluye `draft-coupling: "on"` para este propósito.
- Procesamiento de contexto largo: needle in a haystack a 256k tokens con 3 de 3 resultados positivos en configuración de dos tarjetas.
- Categorías de uso medidas por el autor: summarization, file_edit, json, math, chat, code, reasoning y prose, todas con 20 ejecuciones y cero peticiones fallidas.
- Capacidades de visión: el modelo base incluye vision tower en bf16 y el paquete configura `mm-max-patches: 16384`, pero la model card indica explícitamente que la entrada de imagen y vídeo no ha sido probada con este archivo.
- Idiomas soportados: no disponibles.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con el parámetro `reasoning_effort` ajustable, y con 262k tokens de contexto puede mantener historiales largos. En una tarjeta tiene capacidad para unas 1,8 conversaciones de longitud completa 262k; en dos tarjetas, para las 8 configuradas.
- Generación y edición de código en producción: HumanEval+ de 153/164 con reasoning_effort low y throughput de 108,2 tokens/s (una tarjeta) o 165,5 tokens/s (dos) en categoría code con 8 secuencias, compatible con tool calling en Radiance 2.13.0.
- Procesamiento de documentos extensos: needle in a haystack verificado a 256k tokens en dos tarjetas, con prefill de ~2.794 tokens/s a 47k tokens de entrada, adecuado para resumir contratos o informes largos (categoría summarization a 182,6-290,5 tokens/s).
- Razonamiento matemático asistido: categoría math a 148,1 tokens/s en una tarjeta y 222,5 en dos, con reasoning_effort configurable para ajustar coste frente a profundidad.
- Generación de JSON estructurado y edición de archivos: categorías json (149,6/242,5 tokens/s) y file_edit (154,0/232,2 tokens/s) con tool calling, útil para agentes que manipulan ficheros o APIs.
- Despliegue en entornos con presupuesto de memoria ajustado: 25,12 GiB totales permiten ejecutar un 30B en una única GPU de 32 GB (probado en AMD R9700 a 210 W), lo que habilita inferencia local o en nodos de un solo acelerador donde el bf16 de 36,3 GiB no cabría.
- Servicio de inferencia con múltiples peticiones concurrentes: el autor reporta el mejor throughput total con 4 peticiones simultáneas (226,9 tokens/s en una tarjeta, 343,1 en dos); a partir de 8 peticiones el total desciende ligeramente.

## Benchmarks y rendimiento

Calidad medida por eniga frente al release bf16:

| Métrica | Una tarjeta | Dos tarjetas |
|---|---:|---:|
| KL al bf16 (415 documentos, 422.259 posiciones) | 0,0035 | 0,0034 |
| Mismo token top-1 | 98,24 % | 98,24 % |
| Perplejidad (este archivo / bf16) | 4,0988 / 4,0979 | 4,0974 / 4,0979 |
| HumanEval+ (pass@1, greedy, reasoning_effort low) | 153 de 164 | no ejecutado |
| Needle in a haystack, 256k tokens | no ejecutado | 3 de 3 |

Velocidad (BetterBench, Radiance 2.13.0, contexto 262k, 8 secuencias, 15 drafts, R9700 a 210 W, KV cache bf16):

| Métrica | Una tarjeta | Dos tarjetas |
|---|---:|---:|
| Decode combinado (mediana ponderada) | 120,7 tokens/s | 186,4 tokens/s |
| Time to first token (p50) | 211 ms | 140 ms |

| Categoría, tokens/s decode | Una tarjeta | Dos tarjetas |
|---|---:|---:|
| summarization | 182,6 | 290,5 |
| file_edit | 154,0 | 232,2 |
| json | 149,6 | 242,5 |
| math | 148,1 | 222,5 |
| chat | 122,5 | 219,0 |
| code | 108,2 | 165,5 |
| reasoning | 92,6 | 138,5 |
| prose | 91,0 | 136,1 |

| Peticiones simultáneas, tokens/s total | Una tarjeta | Dos tarjetas |
|---:|---:|---:|
| 1 | 107,1 | 169,2 |
| 2 | 166,1 | 259,3 |
| 4 | 226,9 | 343,1 |
| 8 | 209,9 | 325,6 |

| Prompt tokens (aprox.) | Prefill tokens/s, una tarjeta | Dos tarjetas |
|---:|---:|---:|
| 1.640 | 2.153 | 2.833 |
| 12.000 | 2.255 | 2.978 |
| 47.200 | 2.069 | 2.794 |

Nota del autor: 20 ejecuciones por categoría, sin peticiones fallidas; casi todas las ejecuciones de velocidad alcanzaron el límite de salida mientras el modelo seguía razonando, por lo que estos números miden solo velocidad.

## Requisitos de hardware

- VRAM: el repo ocupa 27,0 GB y el archivo `.rad` pesa 25,12 GiB; la configuración de servicio recomienda `gpu-memory-mib: 31232`, es decir, entra en una GPU de 32 GB.
- GPU recomendadas: una GPU de 32 GB o dos GPUs en paralelo (`tp: 2`); probado específicamente en AMD R9700 a 210 W. No se documentan pruebas en otras GPUs.
- Capacidad de consumidor: no hay datos de ejecución en GPUs de consumo (RTX 4090, etc.) porque el modelo exige 25,12 GiB solo de pesos y la configuración referencia explícitamente un acelerador de 32 GB.
- Opciones de despliegue: servidor Radiance 2.12.0 o superior en formato `.rad`, con tensor parallel (`tp: 1` o `tp: 2`, `tp-wire: exact`), `kv-cache-dtype: bf16`, `max-model-len: 262144`, `max-num-seqs: 8`, `num-speculative-tokens: 15`, `prefix-cache-mib: 4096`, `checkpoint-slots: 32` y `draft-coupling: "on"`. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI, porque el formato `.rad` es propietario de Radiance.
- Memoria de KV cache: en una tarjeta, la caché KV contiene aproximadamente 1,8 conversaciones de la longitud completa de 262k; en dos tarjetas, las 8 secuencias configuradas.
- Latencia y throughput: TTFT de 211 ms en una tarjeta y 140 ms en dos; throughput combinado de 120,7 y 186,4 tokens/s respectivamente, con el desglose del apartado de benchmarks.

## Comparativa con modelos similares

| Modelo | Tamaño | Contexto | Calidad frente a bf16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-IQR5-6-DynR9D-DFlash2-IQR3-4 (este) | 25,1 GiB | 262.144 | KL 0,0034; 98,24 % top-1 | Apache 2.0 | Hugging Face y eniga/muse-glimmer-1.5-30b-dyn8-i8 |
| muse-glimmer-1.5-30b-dyn8-i8 | 36,3 GiB | no disponible en la información | KL 0,0020; 98,8 % top-1 | Apache 2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B (bf16, referencia) | no disponible | 262.144 (según la configuración del paquete) | referencia | Apache 2.0 | Hugging Face (meta-models) |

Los dos archivos del autor están pensados para objetivos distintos: `dyn8-i8` es más fiel al bf16 (KL 0,0020 y 98,8 % de coincidencia en el token top-1) pero ocupa 36,3 GiB y necesita dos tarjetas; este archivo reduce el peso a 25,1 GiB a costa de un KL ligeramente superior (0,0014 puntos), lo que le permite ejecutarse en una tarjeta o mejorar la velocidad en dos. No hay datos de otros modelos de terceros en la misma categoría en la información disponible.

## Limitaciones y advertencias

- Fidelidad medida, no exacta: la cuantización introduce un KL de 0,0034-0,0035 y un 98,24 % de coincidencia en el token top-1 frente al bf16; los números reportados provienen de 415 documentos y 422.259 posiciones, no de una diversidad exhaustiva.
- Riesgo de alucinación incrementado por la decodificación especulativa con 15 drafts (el drafter no cambia el cómputo, según el autor, pero puede degradar la coherencia si el modelo base no es robusto) y por el modo de razonamiento profundo por defecto (`reasoning_effort: xhigh`), que agota el límite de salida en muchas ejecuciones sin terminar la respuesta.
- Sin interruptor para desactivar el razonamiento: la plantilla de chat 1.5 no lo permite, lo que puede ser inadecuado para aplicaciones donde se requiere una respuesta directa y sin cadena de pensamiento.
- Visión no probada: aunque el paquete incluye vision tower en bf16 y existe `mm-max-patches: 16384`, el autor indica que la entrada de imagen y vídeo no ha sido probada con este archivo.
- KV cache int8 no probada con este archivo; la configuración recomendada fuerza bf16 y consume más memoria.
- Capacidad de contexto práctica en una tarjeta: con `kv-cache-dtype: bf16`, la caché KV solo contiene ~1,8 conversaciones de 262k completos; en despliegues de una tarjeta hay que reducir `max-model-len` o aceptar truncamiento.
- Dependencia del formato y servidor propietario: el archivo `.rad` solo funciona con Radiance 2.12.0 o superior; no hay pesos GGUF, safetensors ni soporte en vLLM, llama.cpp, Ollama o TGI, lo que limita la portabilidad.
- Idiomas soportados no documentados: no se puede asumir cobertura multilingüe sin verificación.
- Licencia Apache 2.0 clara para uso comercial, pero se incluye `USAGE_POLICY.md` del modelo base cuyos términos no se detallan en la información disponible; conviene revisarlo antes de producción.
- Sin datos de sesgos ni de robustez frente a prompts adversarios; los benchmarks son exclusivamente de calidad de aproximación y velocidad, no de seguridad.
- Throughput degradado con alta concurrencia: a partir de 8 peticiones simultáneas el total de tokens/s baja respecto a 4 peticiones (209,9 frente a 226,9 en una tarjeta).
- El autor no reporta resultados de HumanEval+ en dos tarjetas ni de needle in a haystack en una, por lo que no hay cobertura completa de pruebas en ambos despliegues.

## Enlaces

- Hugging Face: https://huggingface.co/eniga/Muse-Glimmer-1.5-30B-IQR5-6-DynR9D-DFlash2-IQR3-4
- Variante dyn8-i8: https://huggingface.co/eniga/muse-glimmer-1.5-30b-dyn8-i8
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo base assistant: no disponible
- Paper, blog, repositorio de código y demo: no disponibles en la información proporcionada.
