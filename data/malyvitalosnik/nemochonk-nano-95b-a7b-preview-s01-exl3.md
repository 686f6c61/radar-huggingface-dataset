# MalyVitalosnik/NemoChonk-Nano-95B-A7B-Preview-S01-EXL3

## Resumen

NemoChonk-Nano-95B-A7B-Preview-S01-EXL3 es una build cuantizada de 26,7 GB del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, publicada de forma no oficial por el usuario MalyVitalosnik. Se trata de una cuantización de baja precisión (EXL3 a 2 bits en los expertos enrutados y 4 bits en atención y capas densas) pensada exclusivamente para el motor Shelf sobre una única GPU Radeon AI PRO R9700 de 32 GB, con una ventana de contexto declarada de 393.216 tokens.

El modelo conserva la naturaleza MoE del original (nomenclatura A7B, que sugiere unos 7.000 millones de parámetros activos sobre un total nominal de 95.000 millones), pero elimina la capa MTP y el codificador de visión, por lo que es un build estrictamente textual. Su relevancia radica en demostrar que un MoE grande puede ejecutarse íntegramente en una tarjeta consumer/prosumer de 32 GB con contexto de casi 400.000 tokens, a cambio de una degradación medible de calidad (≈ -3,6 puntos en GPQA, con intervalos que no permiten afirmar pérdida significativa).

El uso está sujeto a la Mistral 5 Ecosystem Open-Weight License y el autor advierte explícitamente de que solo Shelf (un commit concreto, build gfx1201, ROCm 7.2.4) ha sido probado; no se espera que cargue en Transformers, vLLM, llama.cpp ni ExLlamaV3 estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (nomenclatura A7B), transformer, pesos convertidos a EXL3 |
| Parametros totales | 95B nominales (según nomenclatura del nombre); recuento sin verificar |
| Parametros activos | A7B (≈7B activos nominales, no verificado) |
| Longitud de contexto | 393.216 tokens |
| Tipos de cuantizacion | Expertos enrutados EXL3 2 bits (28 capas, 28.672 matrices); atención, FFN densa y expertos compartidos EXL3 4 bits (253 matrices); 3 matrices en BF16 original; embedding y output head int8 con una escala por cada 32 pesos; otros tensores BF16/F32 originales |
| Idiomas soportados | no disponible (solo inglés probado) |
| Licencia | Mistral 5 Ecosystem Open-Weight License (license: other) |
| Formato de pesos | safetensors (116.516 tensores, 220 ficheros, 26.712.943.801 bytes) |

## Arquitectura y entrenamiento

El modelo es una cuantización del base `mistralai/NemoChonk-Nano-95B-A7B-Preview` (revisión upstream `8b1fcd46eae2d962c3ccdab0d1dc929990ac2a07`). La conversión usó las herramientas del proyecto Shelf y calibración con el corpus de texto que incluye Shelf. El esquema de cuantización combina EXL3 a 2 bits por peso en los expertos enrutados de 28 capas (28.672 matrices), EXL3 a 4 bits en los 253 tensores de atención, feed-forward denso y expertos compartidos, int8 con una escala por cada 32 pesos en embedding y cabeza de salida, y mantiene en BF16/F32 originales los tensores restantes. Además, hay 3 matrices de feed-forward y expertos compartidos en BF16 original.

Cambios respecto al original: se eliminaron la capa MTP y los tensores de visión, se convirtieron los expertos y la mayoría de matrices grandes a EXL3, se pasó embedding y cabeza a int8 y se repartieron los pesos en 220 ficheros. El autor advierte de que algunos campos resumen de `config.json` y de la cabecera de `quantization_config.json` (`bits`, `storage_bpw`, `head_bits`, `trunk_bits`, `mtp_bits` y campos `expert_*_bits`) están desactualizados y provienen de una receta anterior; las entradas de `tensor_storage` son las correctas. No se documenta si el modelo base tuvo RLHF/DPO ni el número de tokens de entrenamiento.

## Capacidades

- Generación de texto en inglés (único idioma efectivamente probado).
- Razonamiento de alto esfuerzo: la evaluación GPQA del autor se ejecutó con "high reasoning effort" y hasta 32.768 tokens de salida.
- Contexto largo extremo: ventana declarada de 393.216 tokens, retrieval sintético verificado en 84 de 84 hechos entre 4.096 y 385.024 tokens.
- Decodificación con contexto largo: 64-67 tokens/s con 262.144 tokens o más en contexto sobre una R9700.
- No soporta visión: el codificador de visión se eliminó y el servidor se arranca con `--no-vision`.
- No soporta MTP: la capa MTP se eliminó y se arranca con `--no-mtp`.
- tool calling / function calling: no probado por el autor.
- Uso multi-turno y agentes: no documentado; el test de contexto largo se hizo con una sola petición concurrente (`--max-concurrent-requests 1`).
- Capacidades especiales documentadas: cuantización EXL3 compatible con Shelf sobre ROCm; soporte de KV cache en FP8 para la ventana completa.

## Casos de uso

- Análisis de documentos muy extensos en local: la ventana de 393.216 tokens permite cargar libros técnicos, contratos o expedientes completos en una única petición; el retrieval sintético dio 84/84 aciertos, aunque la calidad con texto real a esa longitud no se midió.
- Evaluación de modelos en GPU AMD prosumer: sirve como prueba de concepto de despliegue MoE grande sobre una Radeon AI PRO R9700 (32 GB) con Shelf y ROCm 7.2.4, útil en entornos que evitan CUDA.
- Procesamiento batch de razonamiento corto: con picos de 29,95 GB de VRAM y 64-67 tokens/s a contexto largo, encaja en pipelines de resumen o extracción sobre entradas medianas, siempre en inglés.
- Estudio de cuantización de MoE a 2 bits: la build documenta la degradación (KL media 0,131, top-1 87,0 %) frente al original y el aumento de ≈13 % de tokens por respuesta correcta, lo que la convierte en un caso de referencia para analizar trade-offs de compresión.
- Reproducción académica de resultados con contexto extremo: permite repetir el test de retrieval sintético de 4.096 a 385.024 tokens en hardware de una sola tarjeta.
- Base para benchmarks de GPQA en entornos internos: el autor publica resultados con un seed y hasta 32.768 tokens de salida, útil como línea base de comparación frente al modelo original (138/166 vs 144/166).

## Benchmarks y rendimiento

| Prueba | Resultado este build | Resultado original |
|---|---|---|
| GPQA, 166 preguntas, 1 seed, hasta 32.768 tokens de salida | 138 aciertos (83,1 %) | 144 aciertos (86,7 %) |
| Cortadas por el límite de 32.768 tokens (contadas como error) | 10 | 8 |
| Tokens de salida por respuesta correcta | 8.042 | 7.096 |
| KL media frente al original (36 textos no usados en ajuste) | 0,131 [0,111; 0,152] | — |
| Acuerdo top-1 con el original | 87,0 % | — |

Diferencia de precisión en GPQA: -3,6 puntos con intervalo de confianza al 95 % de -7,8 a +0,6; el auto​r indica que una pérdida pequeña es probable pero este test no la demuestra. El aumento de tokens por acierto fue ≈13 % (intervalo 1 % a 29 %). En contexto largo: pico de VRAM 29,95 GB (4,25 GB libres) y 64-67 tokens/s con ≥262.144 tokens de contexto, con KV cache en FP8 y una sola petición. Una petición de 262.144 tokens de entrada y 131.072 de salida se aceptó pero el modelo terminó antes; no se probó la generación completa.

## Requisitos de hardware

- VRAM: pico medido de 29,95 GB con ventana completa de 393.216 tokens, KV cache FP8 y sin offload, sobre una Radeon AI PRO R9700 de 32 GB (quedan 4,25 GB libres).
- GPU recomendada: Radeon AI PRO R9700 (gfx1201) con ROCm 7.2.4. No se probó otro hardware.
- Consumer GPU: no cabe en tarjetas de 24 GB; requiere al menos 30-32 GB de VRAM para el modo medido.
- Software: Shelf en el commit `eecc10e745ab7da4465fd98f9ac83b0c9a5293e0`, compilado para `gfx1201`. No se espera que cargue en Transformers, vLLM, llama.cpp ni ExLlamaV3 estándar.
- Entorno recomendado por el autor: contenedor con límite de 46 GB de RAM y `memlock` ilimitado; en máquinas NUMA con dos tarjetas se observaron pausas por escaneo NUMA (esta build se ejecutó con memoria ligada a un nodo NUMA).
- Latencia y throughput: 64-67 tokens/s de decodificación con ≥262.144 tokens en contexto; `--max-concurrent-requests 1` en las pruebas documentadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precisión de pesos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-S01-EXL3 | 95B totales / A7B activos | 393.216 tokens | EXL3 2-4 bits, int8, BF16/F32 | Mistral 5 Ecosystem Open-Weight | Hugging Face, requiere Shelf en gfx1201 |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (original) | 95B / A7B | no disponible en la información | BF16 (original) | Mistral 5 Ecosystem Open-Weight | Hugging Face, modelo base oficial |
| NemoChonk-Nano-95B-A7B-Preview-M2-EXL3 (build mayor) | 95B / A7B | no disponible en la información | EXL3 con pesos de expertos originales, para dos tarjetas | Mistral 5 Ecosystem Open-Weight | Hugging Face, del mismo autor |

El original rindió 86,7 % en GPQA frente al 83,1 % de esta build. La build M2 conserva los pesos de expertos originales y requiere dos tarjetas; no se han publicado resultados numéricos comparativos en la información disponible.

## Limitaciones y advertencias

- Compresión agresiva: 2 bits por peso de experto enrutado; el autor recomienda usar la build M2 o el modelo original si la calidad es prioritaria.
- Riesgo de alucinación: no medido; la KL de 0,131 y el acuerdo top-1 del 87,0 % indican predicciones claramente distintas al original.
- Idiomas: solo inglés probado; el resto no está evaluado.
- Capacidades no probadas: tool use, entrada de imagen (eliminada), idiomas distintos del inglés y más de una petición simultánea con la ventana completa.
- Contexto largo: el test de 393.216 tokens usó texto sintético y KV cache FP8; no se midió calidad en tareas reales a esa longitud.
- Restricciones de licencia: la Mistral 5 Ecosystem Open-Weight License exige licencia comercial separada a Mistral si se opera el modelo como servicio (Model-as-a-Service) o si la organización y sus afiliadas superan 1.000 millones de dólares de ingresos en cualquier periodo de 12 meses. El texto de `LICENSE.md` prevalece sobre resúmenes.
- Compatibilidad: no probado fuera de Shelf en el commit indicado y ROCm 7.2.4; otros motores no cargarán los pesos.
- Ficheros: los campos resumen de `config.json` y la cabecera de `quantization_config.json` para bits provienen de una receta anterior; las entradas de `tensor_storage` son las fiables.
- Integridad: `SHA256SUMS` cubre los ficheros del modelo y la licencia, pero no la model card.
- Licencia filed under `other` en la plataforma; atribución exigida: "2026 - Mistral".

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MalyVitalosnik/NemoChonk-Nano-95B-A7B-Preview-S01-EXL3
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Build mayor para dos tarjetas: https://huggingface.co/MalyVitalosnik/NemoChonk-Nano-95B-A7B-Preview-M2-EXL3
- Motor Shelf: https://github.com/kusuriya-labs/shelf
- Licencia del modelo: LICENSE.md y LICENSE_NOTICE.md en el repositorio de Hugging Face
