# exalandru/Qwen4-35B-A3B-Dflash2-MLX-4bit

## Resumen

Qwen4-35B-A3B-Dflash2-MLX-4bit es una cuantización en 4 bits del drafter DFlash2 de RadixArk para el modelo Qwen4-35B-A3B, publicada por el usuario exalandru en formato MLX. No es un modelo generativo autónomo: es un modelo auxiliar de decodificación especulativa que predice bloques de tokens candidatos para que el modelo objetivo (Qwen4-35B-A3B) los verifique en una sola pasada. El resultado es una aceleración de la inferencia sin alterar la salida final del modelo grande.

El checkpoint original (RadixArk/Qwen4-35B-A3B-Dflash2) es un drafter de 395 millones de parámetros construido con cinco capas GQA de ventana deslizante que leen las capas 19, 23, 27, 31 y 35 del modelo objetivo, proponiendo bloques de 8 tokens (un ancla más 7 propuestas). Esta versión concreta aplica cuantización afín de 4 bits con grupo de 64 sobre las 47 capas lineales, manteniendo los codebooks del selector de candidatos y las normas en BF16.

Su relevancia es práctica: permite acelerar entre 1,65x y 2,2x la decodificación de Qwen4-35B-A3B en Apple Silicon a través de oMLX 0.8.6 o superior, con exactamente las mismas respuestas que el modelo objetivo sin especulación. Está pensado para desarrolladores que ejecutan Qwen4 en hardware Mac con memoria unificada y quieren reducir la latencia de generación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer drafter con 5 capas GQA de ventana deslizante (DFlash2) |
| Parametros totales | 395.158.784 (~395 M) |
| Parametros activos | no disponible (no es MoE; el nombre A3B corresponde al modelo objetivo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Afín 4-bit, group size 64 (capas lineales); BF16 en codebooks y normas |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El drafter DFlash2 es un modelo auxiliar de 395 millones de parámetros compuesto por cinco capas de atención GQA con ventana deslizante. A diferencia de un modelo independiente, no tiene embeddings, cabeza de salida ni tokenizador propios: toma prestados los del modelo objetivo Qwen4-35B-A3B. Cada paso de especulación lee los estados ocultos de las capas 19, 23, 27, 31 y 35 del modelo grande y propone un bloque de 8 tokens (un ancla más 7 propuestas) que el objetivo verifica en una única pasada, aceptando únicamente los tokens coincidentes.

El entrenamiento se realizó sobre el Qwen4-35B-A3B original, no sobre fine-tunes. RadixArk reporta una longitud media de aceptación de 4,35 tokens por paso de verificación (4,66 en modo greedy) medida en SGLang sobre GSM8K, MATH-500, AIME 2026, HumanEval, MBPP y MT-Bench. Esta versión cuantizada aplica cuantización afín de 4 bits con grupo de 64 a las 47 capas lineales (fc, atención q/k/v/o, MLP gate/up/down, proyecciones del kernel de convolución y proyección del selector), mientras que los dos codebooks del selector de candidatos (2 × 248.320 × 256, 254 MB en total) y las normas y kernels base de convolución permanecen en BF16. El resultado ocupa 405 MB frente a los 790 MB del original en BF16.

## Capacidades

- Decodificación especulativa: propone bloques de 8 tokens candidatos que el modelo objetivo verifica en una sola pasada.
- Aceleración de inferencia sin pérdida de calidad: las respuestas son idénticas palabra por palabra a las del modelo objetivo sin especulación.
- Compatibilidad con múltiples cuantizaciones del objetivo: funciona con oQ4h, oQ5h, oQ6h y oQ8h de Qwen4-35B-A3B.
- Integración con oMLX 0.8.6 o superior mediante el mecanismo DFlash2.
- No soporta generación autónoma, tool calling, agentes, visión ni audio: es exclusivamente un componente auxiliar de aceleración.

## Casos de uso

- Aceleración de inferencia local en Mac: desplegar Qwen4-35B-A3B con oMLX y este drafter para reducir la latencia de decodificación entre 1,65x y 2,2x en hardware Apple Silicon.
- Servicio de chat interactivo: al reducir el tiempo por token, mejora la percepción de fluidez en conversaciones multi-turno con el modelo objetivo.
- Generación de código en local: los mayores incrementos (hasta 2,9x) se observan en prompts de matemáticas y código, lo que lo hace adecuado para asistentes de programación en Mac.
- Evaluación comparativa de métodos de especulación: permite medir DFlash2 frente al MTP integrado del objetivo (1,4x–1,55x) en el mismo entorno.
- Prototipado de pipelines de inferencia con memoria limitada: al ocupar solo 405 MB, deja más memoria unificada disponible para el modelo objetivo y el contexto.
- Investigación sobre decodificación especulativa: sirve como referencia para estudiar la aceptación de drafters cuantizados frente a BF16 en distintos niveles de bits.

## Benchmarks y rendimiento

Datos de velocidad medidos en oMLX 0.8.6rc1 sobre Apple Silicon (petición única, greedy, 3 prompts, media de tok/s de decodificación sobre 448 tokens, una ejecución por configuración):

| Configuracion | Objetivo oQ8h | Objetivo oQ6h | Objetivo oQ4h |
|---|---:|---:|---:|
| Sin especulacion | 64 (1.0x) | 81 (1.0x) | 85 (1.0x) |
| MTP integrado | 99 (1.55x) | 112 (1.4x) | 129 (1.5x) |
| DFlash, drafter BF16 | 117 (1.8x) | 140 (1.7x) | 156 (1.8x) |
| DFlash, drafter 8-bit | 132 (2.1x) | 148 (1.8x) | 157 (1.85x) |
| DFlash, drafter 6-bit | 139 (2.2x) | 139 (1.7x) | 154 (1.8x) |
| DFlash, drafter 5-bit | 140 (2.2x) | 134 (1.65x) | 157 (1.85x) |
| DFlash, drafter 4-bit | 143 (2.2x) | 135 (1.65x) | 158 (1.85x) |

Las ganancias dependen del prompt (de aproximadamente 1,3x en prosa a 2,9x en matemáticas) y las diferencias entre niveles de cuantización del drafter están dentro del ruido entre ejecuciones. RadixArk reporta una longitud media de aceptación de 4,35 tokens por paso de verificación (4,66 en greedy) sobre GSM8K, MATH-500, AIME 2026, HumanEval, MBPP y MT-Bench en SGLang. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) para este checkpoint cuantizado en la información disponible.

## Requisitos de hardware

- VRAM/memoria: 405 MB para el drafter cuantizado en 4 bits; el modelo objetivo Qwen4-35B-A3B requiere su propio presupuesto de memoria según la cuantización elegida.
- Hardware objetivo: Apple Silicon con memoria unificada, ejecutando oMLX 0.8.6 o superior (soporte DFlash2).
- GPU dedicadas (NVIDIA, AMD): no soportado por este checkpoint, que usa el formato MLX.
- Cabe en cualquier Mac con memoria suficiente para el modelo objetivo más 405 MB adicionales para el drafter.
- Despliegue: exclusivamente mediante oMLX; no es compatible con vLLM, llama.cpp, Ollama ni TGI en este formato.
- Latencia y throughput: 143–158 tok/s de decodificación con objetivo oQ8h/oQ4h y drafter 4-bit en las pruebas citadas; la ganancia frente a sin especulación varía de 1,3x a 2,9x según el tipo de prompt.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Dflash2-MLX-4bit (este) | 395 M | Drafter especulativo MLX 4-bit | no disponible | no disponible | Hugging Face (exalandru) |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 395 M | Drafter especulativo BF16 | no disponible | no disponible | Hugging Face (RadixArk) |
| MTP integrado en Qwen4-35B-A3B | no disponible | Especulación nativa del objetivo | no disponible | no disponible | Integrado en el modelo objetivo |

No se dispone de datos de otros drafters comparables (EAGLE, Medusa) en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no puede usarse de forma autónoma para texto, código ni ninguna otra tarea sin el modelo objetivo Qwen4-35B-A3B.
- Solo funciona con oMLX 0.8.6 o superior; no es compatible con otros motores de inferencia.
- Requiere desactivar MTP en el objetivo, ya que oMLX ejecuta un solo método de especulación a la vez.
- Entrenado sobre Qwen4-35B-A3B original: con fine-tunes (como las variantes uncensored) la tasa de aceptación puede ser inferior a las cifras de RadixArk.
- No debe activarse la cuantización del drafter en tiempo de carga, porque el checkpoint ya está cuantizado.
- Las diferencias de rendimiento entre niveles de cuantización del drafter (4, 5, 6, 8 bits, BF16) están dentro del ruido entre ejecuciones, por lo que no debe esperarse una mejora sistemática al subir de bits.
- Licencia no disponible: verificar condiciones antes de cualquier uso comercial o redistribución.
- Idiomas soportados no disponibles; hereda el comportamiento del modelo objetivo, pero no se documenta explícitamente.
- Riesgo de alucinación y sesgos: no aplica directamente al drafter, pero la salida final depende del modelo objetivo y de su verificación.

## Enlaces

- [Hugging Face: exalandru/Qwen4-35B-A3B-Dflash2-MLX-4bit](https://huggingface.co/exalandru/Qwen4-35B-A3B-Dflash2-MLX-4bit)
- [Modelo base: RadixArk/Qwen4-35B-A3B-Dflash2](https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2)
- [oMLX (repositorio)](https://github.com/jundot/omlx)
- [Qwen4-35B-A3B-Uncensored-oQ4h-mtp](https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ4h-mtp)
- [Qwen4-35B-A3B-Uncensored-oQ5h-mtp](https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ5h-mtp)
- [Qwen4-35B-A3B-Uncensored-oQ6h-mtp](https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ6h-mtp)
- [Qwen4-35B-A3B-Uncensored-oQ8h-mtp](https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ8h-mtp)
