# egavrin/HexPiston-Qwen4-35B-A3B

## Resumen

HexPiston-Qwen4-35B-A3B es un modelo borrador (draft model) opcional para decodificación especulativa dentro del proyecto HexPiston, orientado a ejecutar inferencia de Qwen4-35B-A3B en el DSP Qualcomm Hexagon v81 de dispositivos Android. Lo publica el usuario egavrin y deriva del checkpoint RadixArk/Qwen4-35B-A3B-Dflash2 (revisión 162f0a5), bajo licencia Apache 2.0. No es un modelo generativo autónomo: el modelo objetivo (target) aporta el tokenizador, los embeddings, la proyección de vocabulario y la decisión greedy final, mientras que este borrador propone hasta cinco tokens de continuación que el target verifica antes de emitirlos.

El artefacto se distribuye en un formato binario propio de HexPiston llamado QXDFL2, con dos variantes: una cuantización mixta Q4_K/Q8_0 de 296.965.248 bytes y una versión Q8 completa de 420.172.928 bytes. El borrador consume características ocultas de cinco capas del target, emplea una ventana de atención deslizante de 2.048 tokens y un selector de rango 256 sobre 16 candidatos. Su relevancia es acotada pero específica: permite acelerar la decodificación en móvil sin cambiar el modelo target ni su precisión de salida, siempre que el hardware y el runtime sean compatibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo borrador de decodificación especulativa (draft) con cinco bloques lineales, proyección de características y selector; depende de un modelo target Qwen4-35B-A3B |
| Parametros totales | No disponible (el repo pesa 0,7 GB; el checkpoint fuente tiene 81 tensores BF16, sin recuento de parámetros publicado) |
| Parametros activos | No disponible |
| Longitud de contexto | Ventana de atención deslizante de 2.048 tokens en el borrador; bloque causal original de ocho posiciones |
| Tipos de cuantizacion | Q8_0 (v1) y mixta Q4_K/Q8_0 (v2); normalización y convolución base en FP32 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | QXDFL2 (formato binario específico de HexPiston); no compatible con Transformers ni GGUF |

## Arquitectura y entrenamiento

El borrador es un módulo de decodificación especulativa que no genera texto por sí mismo. Toma características ocultas de cinco capas del modelo target, aplica una ventana de atención deslizante de 2.048 tokens y utiliza un selector de rango 256 sobre 16 candidatos para proponer hasta cinco tokens de continuación. HexPiston decide cuántos tokens verificar en función de las puntuaciones, y el target valida cada propuesta antes de emitirla. El checkpoint original presenta un bloque causal de ocho posiciones.

No se realizó entrenamiento adicional: ambas variantes son repaquetados del mismo checkpoint BF16 de 81 tensores. La versión 1 emplea códigos matriciales de ocho bits con signo, una escala FP16 por cada 32 valores, matrices de proyección en mosaicos de 32 canales de salida, proyección de características dividida por capa del target y vectores de normalización y convolución base en FP32; los dos libros de códigos del selector usan bloques cuantizados en orden de filas. La versión 2 sustituye las 45 matrices lineales de los cinco bloques del borrador por Q4_K en mosaicos (cada grupo de 32 valores con escala y desplazamiento afines, ocho grupos compartiendo dos factores FP16), manteniendo la proyección de características de entrada y las matrices del selector en Q8_0, y normalización y convolución base en FP32.

## Capacidades

- Propuesta de hasta cinco tokens de continuación para decodificación especulativa verificada por el modelo target.
- Selección adaptativa del número de tokens a verificar según las puntuaciones del selector.
- Consumo de características ocultas de cinco capas del target, con ventana de atención deslizante de 2.048 tokens.
- Ejecución en DSP Qualcomm Hexagon v81 mediante el runtime HexPiston y su librería cDSP.
- No genera texto de forma autónoma: requiere el modelo target, el tokenizador y la proyección de vocabulario del target.
- No dispone de soporte documentado de tool calling, agentes, visión, audio ni modo de razonamiento.

## Casos de uso

- Aceleración de inferencia en Android de gama alta: el borrador propone tokens que el target verifica, reduciendo el número de pasos de decodificación del modelo principal en dispositivos con Hexagon v81.
- Despliegue de Qwen4-35B-A3B en móvil con HexPiston: se instala el pack v5 del target con `qx-pack` y se apunta `QX_DFLASH_PACK` al archivo `.qxdf` para activar la decodificación especulativa.
- Evaluación comparativa de rendimiento en dispositivo: la model card indica medir tokens comprometidos por segundo frente a una ejecución solo con target en el mismo teléfono, lo que permite cuantificar la ganancia real del borrador.
- Ahorro de ancho de banda de memoria en el borrador: la variante Q4_K reduce un 29,3 % el tamaño leído por las capas lineales del borrador, útil en dispositivos con memoria limitada.
- Integración en pipelines de inferencia local con runtime propio: el formato QXDFL2 y el conversor `pack-dflash.py` permiten reconstruir los artefactos desde los pesos fuente con verificación de digest SHA-256.
- Reproducibilidad y auditoría de artefactos: los manifiestos `manifest-q4-k.json`, `manifest.json` y `SHA256SUMS` permiten fijar entradas, salidas y digests del conversor en entornos de producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que esta release no hace ninguna afirmación de throughput en dispositivo y que la tasa de aceptación depende del prompt, la cuantización del target y la ruta numérica.

## Requisitos de hardware

- Hardware objetivo: DSP Qualcomm Hexagon v81 en dispositivos Android compatibles.
- VRAM/RAM: no disponible; el borrador ocupa 296.965.248 bytes (Q4_K/Q8_0) o 420.172.928 bytes (Q8) en disco, además del pack v5 del target.
- GPU recomendadas: no aplica; la ejecución es en DSP, no en GPU.
- Compatibilidad con GPU de consumo: no disponible; el formato QXDFL2 no es cargable por Transformers, llama.cpp, vLLM, TGI ni Ollama.
- Opciones de despliegue: runtime HexPiston (`qx-run`), librería cDSP con soporte DFlash2 y cliente Android de HexPiston PR #9 (commit c56624b o posterior compatible).
- Latencia y throughput: no disponibles; la model card no publica cifras y recomienda medir tokens comprometidos por segundo en el propio dispositivo.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| HexPiston-Qwen4-35B-A3B (este) | Borrador especulativo para Hexagon v81 | No disponible | 2.048 tokens (ventana deslizante) | Apache 2.0 | QXDFL2 | Hugging Face, repo de 0,7 GB |
| RadixArk/Qwen4-35B-A3B-Dflash2 | Checkpoint fuente del borrador | No disponible | Bloque causal de 8 posiciones | Apache 2.0 | Safetensors BF16 | Hugging Face, revisión 162f0a5 |
| Qwen4-35B-A3B (target) | Modelo objetivo | 35B totales, 3B activos (según nombre) | No disponible | No disponible | No disponible | Referenciado por HexPiston |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: sin el modelo target, el tokenizador y la proyección de vocabulario del target no puede generar texto.
- Formato propietario QXDFL2: requiere binarios Android y cDSP con soporte DFlash2; un cargador estándar de Transformers o GGUF no puede usarlo.
- La tasa de aceptación de las propuestas depende del prompt, de la cuantización del target y de la ruta numérica, por lo que la ganancia de velocidad no está garantizada.
- No se publican cifras de throughput ni de latencia en dispositivo; cualquier afirmación de rendimiento debe medirse en el hardware concreto.
- La variante Q4_K puede cambiar qué tokens propone el borrador respecto a la Q8; el target verifica las propuestas, pero el comportamiento no es idéntico entre variantes.
- El repositorio registra 0 descargas y 1 like en el momento de la consulta, y no declara idiomas soportados ni pipeline.
- Licencia Apache 2.0: permite uso comercial con atribución y cumplimiento de sus términos; el copyright original del checkpoint es de RadixArk (2026).
- Sesgos y riesgo de alucinación: no disponibles en la información proporcionada; al depender del target, hereda sus características.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/egavrin/HexPiston-Qwen4-35B-A3B
- Checkpoint fuente: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2/tree/162f0a55c9d0649a91eaf7d4514df15f6c5c95c8
- Repositorio HexPiston: https://github.com/egavrin/HexPiston
- Manifiesto de pesos de HexPiston: https://github.com/egavrin/HexPiston/blob/master/weights/manifest.json
- Pull request #9 de HexPiston: https://github.com/egavrin/HexPiston/pull/9
- Commit c56624b de HexPiston: https://github.com/egavrin/HexPiston/tree/c56624bcdff9033d05c4e481003a7774254d559c
