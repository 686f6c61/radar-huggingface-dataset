# Misakachain/Qwen3.6-35B-A3B-PALW-runtime

## Resumen

El repositorio `Misakachain/Qwen3.6-35B-A3B-PALW-runtime` no contiene un modelo entrenado de nuevo, sino un artefacto de inferencia determinista derivado del checkpoint abliterado `huihui-ai/Huihui-Qwen3.6-35B-A3B-Claude-4.7-Opus-abliterated`. Concretamente, el autor (Misakachain) publica un fichero `.palwq36` de 33,27 GiB que empaqueta los pesos cuantizados del GGUF `Q4_K_M` original en un formato de enteros (W8A16) ejecutable sin aritmética en coma flotante en la ruta de cómputo, junto con el GGUF de referencia para poder regenerarlo.

La motivación es la prueba de cómputo verificable: si la inferencia se ejecuta solo con operaciones enteras y sin dependencias de orden de ejecución, dos máquinas distintas producen salidas idénticas bit a bit, lo que permite que un nodo de la testnet-11 de MISAKA registre el root del artefacto en el génesis y use la propia inferencia como trabajo de generación de bloques. El modelo subyacente es un transformer híbrido de 35.951.822.704 parámetros totales, con 40 capas y un vocabulario de 248.320 tokens, presumiblemente con mezcla de expertos (el sufijo A3B sugiere unos 3.000 millones de parámetros activos, aunque el dato no se confirma en la información disponible).

Es relevante ahora porque propone un modelo de consenso donde la verificación no es una comparación con tolerancia numérica sino una recalculación exacta de un paso, y porque demuestra que un modelo de 35B puede ejecutarse en un host de consumo (M4 Pro con 24 GiB) con mmap en 1,4 segundos. La contrapartida es que el contexto útil en cadena está limitado a 8 tokens, lo que restringe drásticamente su uso como modelo conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (GDN + attention con compuertas + MoE, según la model card); 40 capas |
| Parametros totales | 35.951.822.704 |
| Parametros activos | no disponible (el nombre sugiere ~3B, sin confirmar) |
| Longitud de contexto | 512 en la tabla rotary del motor; 8 tokens (`n_ctx`) en el consenso de la testnet-11 |
| Tipos de cuantizacion | GGUF Q4_K_M de origen; artefacto `.palwq36` en int8 (W8A16) |
| Idiomas soportados | inglés, japonés |
| Licencia | Apache 2.0 |
| Formato de pesos | `.palwq36` (33,27 GiB) y GGUF Q4_K_M |
| Vocabulario | 248.320 tokens |
| Tamaño del repo | 135,6 GB |
| Librería | `misaka-palw` |
| Descargas / likes | 371 / 0 |
| Fecha de creación | 2026-07-20 |

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido que combina capas GDN (gated delta network), atención con compuertas y mezcla de expertos, según la descripción de la model card. No se ha entrenado ni ajustado nada en este repositorio: el artefacto `.palwq36` es una conversión determinista del GGUF `Q4_K_M` publicado por huihui-ai, y el propio autor lo declara derivado y regenerable por cualquiera a partir de ese GGUF. No hay información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original.

La innovación técnica no está en el modelo sino en el runtime: la conversión a enteros elimina la coma flotante de la ruta de ejecución, de modo que no hay reordenamientos ni acumulaciones no deterministas. La paralelización se hace por canal de salida, de forma que el número de hilos cambia quién calcula cada elemento pero no el resultado. Se reporta que dos conversiones del mismo GGUF coinciden byte a byte en una capa de prueba. El artefacto se identifica por un root de 64 bytes (dos hashes concatenados) registrado en el génesis de la testnet-11, y el nodo rechaza en el arranque cualquier fichero cuyo root no coincida.

## Capacidades

- Generación de texto conversacional, heredada del modelo Qwen3.6 base y del ajuste abliterado.
- Razonamiento y código: capacidades propias del checkpoint de 35B, no documentadas de forma específica en esta ficha.
- Inferencia determinista bit a bit: misma entrada, misma salida en cualquier máquina, sin tolerancia numérica.
- Verificación por recálculo exacto de un paso, con apertura de divulgación para auditar ejecuciones.
- Producción de bloques en la testnet-11 de MISAKA mediante la clase `PALW-QWEN36`, con firma ML-DSA-87 y bond registrado.
- Soporte de dos idiomas declarados: inglés y japonés.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Nodo productor de la testnet-11 de MISAKA: el operador arranca `kaspad` con `--palw-class-artifact`, `--palw-produce`, clave de productor, bond y dirección de pago, y el nodo genera bloques ejecutando la inferencia canónica de 7 tokens de prefill y 2 de decode.
- Verificación independiente de artefactos: cualquier participante puede ejecutar `qwen36-run --artifact ... --root-only` y comprobar en unos 110 segundos que el root coincide con el registrado en el génesis antes de aceptar el fichero.
- Conversión sin confianza en el publicador: con `qwen36-convert` y el GGUF de origen se regenera el artefacto localmente; con `--url` y `--header` se descargan los tensores por rangos HTTP sin almacenar 22 GiB en disco.
- Auditoría y disputas en cadena: la clase tiene un espacio de pasos proyectado desde el orden del motor y un esquema de logits por baldosas (dos divulgaciones en lugar de 248.320 carriles), lo que permite resolver disputas con recálculo exacto.
- Investigación en prueba de cómputo: sirve como banco de pruebas para estudiar cómo se comporta un modelo híbrido de 35B bajo un régimen de ejecución entera y determinista, con métricas de fidelidad frente a una referencia f32 (coseno 0,9967, correlación de rangos 0,9598, top-1 151/155).
- Despliegue en hardware de consumo para experimentación: el artefacto se mapea en memoria en 1,4 segundos y ejecuta un job canónico en 7,7 segundos en un M4 Pro de 24 GiB, lo que permite probar el runtime sin GPU de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las únicas métricas publicadas son de fidelidad y rendimiento del runtime, medidas en un host de referencia M4 Pro con 24 GiB:

| Metrica | Valor |
|---|---|
| Tamaño del artefacto | 33,27 GiB, 40 capas, vocab 248.320 |
| Tiempo de mmap | 1,4 s |
| Cálculo del artifact root | 110 s (una vez al arranque) |
| Job canónico (7 prefill + 2 decode) | 7,7 s |
| Material comprometido por bloque | 8,9 MB |
| Fidelidad vs. referencia f32 (coseno) | 0,9967 |
| Fidelidad vs. referencia f32 (correlación de rangos) | 0,9598 |
| Acierto top-1 | 151/155 |
| Tamaño del peor cierre de clase | 73.636 bytes (90% del límite de 81.920 bytes por transacción de ciclo de vida) |

## Requisitos de hardware

- VRAM/RAM estimada: el artefacto ocupa 33,27 GiB; con mmap y ejecución por capas el pico de memoria es de una capa de tensores, pero el fichero debe estar accesible. Se ha validado en un host con 24 GiB de memoria unificada, lo que implica que el mapeo no exige residente completo.
- GPU recomendadas: no se especifican. El runtime de referencia es de CPU/entero y se midió en Apple M4 Pro; no hay datos de CUDA, ROCm ni Metal para esta ruta.
- GPU de consumo: no hay confirmación de ejecución en RTX 4090 u otras; el dato disponible es el M4 Pro de 24 GiB.
- Opciones de despliegue: el motor propio `misaka-palw` (`qwen36-convert`, `qwen36-run`) y el nodo `kaspad` con `--palw-class-artifact`. El GGUF Q4_K_M adjunto puede usarse con llama.cpp, pero esa ruta corresponde al runtime ComputeReceipt, que el propio autor declara no apto para mint.
- Latencia y throughput: 7,7 s por job canónico de 9 pasos en el host de referencia; 110 s para el cálculo del root al arranque. No se publica throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / ejecución | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-PALW-runtime (este) | 35,95B totales | 512 en motor; 8 en consenso | `.palwq36` int8 determinista | Apache 2.0 | Hugging Face, 371 descargas |
| Huihui-Qwen3.6-35B-A3B-Claude-4.7-Opus-abliterated | 35,95B totales | no disponible | safetensors / GGUF | no disponible en esta ficha | Hugging Face (modelo base) |
| Qwen2.5-1.5B-PALW-A16-runtime (misma familia) | 1,5B | no disponible | `.palwart` 1,7 GiB | Apache 2.0 | Hugging Face |

La comparación con modelos convencionales de tamaño similar no es directa: este artefacto no compite en calidad de generación sino en verificabilidad. Frente al checkpoint base, la diferencia es el formato y el determinismo, no los pesos. Frente al runtime de 1,5B de la misma familia, la diferencia es la clase de consenso (híbrida frente a densa) y el tamaño del artefacto.

## Limitaciones y advertencias

- El contexto en cadena es de solo 8 tokens, impuesto por el límite de tamaño de las transacciones de ciclo de vida; no es apto para conversaciones multi-turno ni para prompts largos en ese modo.
- El modelo no se ha entrenado ni ajustado: es una conversión del GGUF de huihui-ai, con la fidelidad limitada que impone la cuantización Q4_K_M de origen (coseno 0,9967 frente a f32, no identidad).
- El ajuste "abliterated" del modelo base elimina rechazos de seguridad, lo que incrementa el riesgo de generar contenido dañino sin filtros; debe considerarse antes de cualquier uso en producción orientado al público.
- Solo se declaran inglés y japonés; el rendimiento en castellano no está documentado.
- Riesgo de alucinación inherente al modelo base, no mitigado por el runtime.
- La licencia Apache 2.0 se aplica al artefacto publicado, pero la procedencia del checkpoint base (derivado de un modelo Qwen y de un ajuste de terceros) conviene revisarla antes de uso comercial.
- El artefacto debe verificarse contra el root de 64 bytes antes de usarse; un fichero con nombre correcto y root distinto contiene pesos distintos.
- El nodo funciona sin el artefacto para validar, pero no puede producir bloques de esta clase ni participar en sus disputas.
- El runtime ComputeReceipt incluido en el repositorio se declara a sí mismo no apto para mint; no debe confundirse con la ruta de consenso.
- No hay datos publicados de rendimiento en GPU ni de throughput en tokens por segundo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Misakachain/Qwen3.6-35B-A3B-PALW-runtime
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen3.6-35B-A3B-Claude-4.7-Opus-abliterated
- Runtime de la clase densa de la misma familia: https://huggingface.co/Misakachain/Qwen2.5-1.5B-PALW-A16-runtime
- llama.cpp (runtime observado en la ruta ComputeReceipt): https://github.com/ggml-org/llama.cpp
