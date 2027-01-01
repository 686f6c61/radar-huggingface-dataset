# Frosty40/Muse-Glimmer-1.5-30B-Turbo-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Turbo-GGUF es la familia de cuantizaciones GGUF "Turbo-Shift" publicada por el usuario Frosty40 sobre el modelo multimodal `Muse-Glimmer-1.5-30B` de Meta Superintelligence Labs (licencia Apache-2.0). El modelo base es un transformer denso de aproximadamente 27.854 millones de parámetros con 52 capas, de las cuales 39 emplean atención deslizante de ventana de 2.048 tokens y solo 13 son capas de atención global completa, lo que le permite manejar contextos ultralargos (hasta 1M de tokens en 32 GB de VRAM según el autor).

El aporte de esta ficha no es un modelo nuevo, sino un conjunto de cuantizaciones optimizadas mediante GPTQ con matrices Hessian completas, realimentación de error en FP32/BF16 y matrices Gram de activaciones en FP32 recogidas en 416 puntos del bloque más la cabeza de salida, con atención de ventana deslizante intercalada con RoPE más allá de los 2.048 tokens. Se distribuyen cuatro niveles de cuantización (H6g, H5Xg, H5g y S4s), junto con el proyector de visión (`mmproj` en Q8_0 y BF16) y la matriz de importancia `imatrix-4k.gguf`.

La relevancia actual reside en que permite ejecutar un modelo multimodal de ~28B con contexto de 1M de tokens en GPUs de 24-32 GB (validado en Intel Arc Pro B70 32 GB con SYCL), y en su compatibilidad con el borrador especulativo DFlash-2 de Meta, lo que eleva el throughput en decodificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atención mixta: 39 capas `sliding_attention` (ventana 2.048 tokens) y 13 capas `full_attention` globales (capas 3, 7, 11, ..., 51) |
| Parametros totales | 27.854.794.240 (~27,85B) segun metadatos del Hub |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Contexto nativo del base no disponible; el autor reporta ejecución con hasta 1M de tokens en 32 GB de VRAM con KV asimétrico (`-ctk q8_0 -ctv q5_1`) |
| Tipos de cuantizacion | GGUF: H6g (Q6, 22,40 GiB), H5Xg (Q5-XL, 20,27 GiB), H5g (Q5-L, 18,40 GiB), S4s (≤Q4 estricto, 14,60 GiB); proyector de visión en Q8_0 y BF16; `mmproj` y `imatrix-4k.gguf` |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (librería `llama.cpp`), con proyector multimodal `mmproj` separado |

## Arquitectura y entrenamiento

El modelo base `Muse-Glimmer-1.5-30B` de Meta Superintelligence Labs es un transformer denso de 52 capas con un esquema híbrido de atención: 39 capas usan atención deslizante con ventana de 2.048 tokens y solo 13 capas mantienen atención global completa. Según la model card, toda dependencia de largo alcance más allá de 2.048 tokens pasa exclusivamente por esas 13 capas globales. La arquitectura también incorpora RoPE y un pipeline `image-text-to-text` (multimodal visión-lenguaje) con proyector de visión separado.

El proceso de cuantización "Turbo-Shift" de este repo se aparta de RTN/imatrix estándar: recoge matrices Gram de activaciones en FP32 en 416 puntos del bloque más la cabeza de salida, con atención deslizante intercalada con RoPE más allá de 2.048 tokens; aplica GPTQ con Hessian completa por bloques con realimentación de error FP32/BF16 y búsqueda en retícula sobre CPU; y añade reescalado de entradas de la FFN y corrección de trayectoria en el nivel de 4 bits S4s. Los detalles sobre datos de entrenamiento, número de tokens, composición del dataset y técnicas de alineamiento (RLHF/DPO) del modelo base no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto conversacional (pipeline `conversational` y `image-text-to-text`).
- Comprensión de imágenes y texto combinados mediante el proyector de visión (`mmproj` Q8_0 o BF16).
- Razonamiento con modo de esfuerzo configurable (`--reasoning-effort low` en los comandos de ejemplo).
- Contexto ultralargo con atención mixta de ventana deslizante y capas globales; el autor reporta ejecución estable más allá de 2.048 tokens y hasta 1M de tokens en 32 GB de VRAM.
- Compatibilidad con decodificación especulativa mediante el borrador DFlash-2 de Meta (`--spec-type draft-dflash`).
- Ejecución en `llama.cpp` / `llama-server` con cuantización KV asimétrica y `mmproj` multimodal.
- Compatible con endpoints (`endpoints_compatible` en los tags del Hub).
- Capacidades multilingües: no disponible.

## Casos de uso

- Atención al cliente multi-turno de contexto largo: el modelo puede mantener conversaciones extensas aprovechando las 13 capas de atención global que preservan dependencias más allá de los 2.048 tokens de ventana deslizante, con KV asimétrico `-ctk q8_0 -ctv q5_1` para reducir el coste de memoria.
- Análisis de documentos extensos con imágenes: al ser un modelo `image-text-to-text` con proyector de visión, puede procesar informes, facturas o capturas de pantalla combinados con texto, usando el `mmproj-Q8_0` recomendado para equilibrar precisión y tamaño (1,91 GiB).
- Despliegue en hardware de gama alta con presupuesto de memoria restringido: el nivel S4s (14,60 GiB) permite inferir en GPUs de 16-24 GB con un KLD entre 4 y 5 veces inferior al `INT4-Q4_K` de Meta según los datos del autor, a un tamaño de archivo ligeramente menor.
- Servidor de generación de código o asistencia técnica con baja latencia: combinando el nivel H6g (22,40 GiB) con el borrador DFlash-2 se obtiene decodificación especulativa; el autor reporta 130,4 tok/s de código con kernels ESIMD `IQ4_XS` en el nivel S4s.
- Investigación sobre cuantización: la `imatrix-4k.gguf` (24×4096, 26 MiB) y los datos de KLD corto y post-ventana permiten reproducir experimentos de cuantización y comparar metodologías (GPTQ con Hessian completa frente a imatrix/RTN).
- Evaluación de modelos multimodales en entornos Intel: los comandos de ejemplo usan SYCL sobre Intel Arc Pro B70 32 GB, lo que convierte a este repo en un punto de partida para pruebas de visión en GPUs Intel con `oneAPI 2026.3.0`.

## Benchmarks y rendimiento

Datos medidos por el autor en Intel Arc Pro B70 32 GB con `llama.cpp` SYCL (build `9835ebd03`), Ryzen 9 5950X, oneAPI 2026.3.0, 8 hilos. "Short KLD": 16 contextos de 512 tokens de WikiText (4.080 predicciones, KV F16; PPL BF16 7,7600). "Post-window 4.6K KLD": 3 contextos de 4.608 tokens (6.909 predicciones más allá de la ventana de 2.048 tokens, KV Q8_0; PPL BF16 4,5397).

| Modelo | Tamano | PP512 / TG128 (tok/s) | Short KLD ↓ | Short Top-1 ↑ | Post-Window 4.6K KLD ↓ | Post-Window Top-1 ↑ |
|---|---:|---:|---:|---:|---:|---:|
| Turbo-Shift-H6g (autor) | 22,40 GiB | 1106,5 / 23,34 | 0,000826 | 99,00% | 0,001273 | 98,67% |
| Bartowski `Q6_K_L` | 22,41 GiB | 1113,5 / 23,36 | 0,001395 | 98,55% | 0,001825 | 98,45% |
| Turbo-Shift-H5Xg (autor) | 20,27 GiB | 1164,1 / 25,41 | 0,001946 | 98,41% | 0,002859 | 98,23% |
| Unsloth `UD-Q5_K_XL` | 20,28 GiB | 1162,2 / 25,66 | 0,002876 | 97,55% | 0,003885 | 97,61% |
| Turbo-Shift-H5g (autor) | 18,40 GiB | 1206,1 / 27,65 | 0,002991 | 97,92% | 0,004024 | 97,76% |
| Unsloth `UD-Q5_K_L` | 18,41 GiB | 1205,5 / 27,52 | 0,003663 | 97,33% | 0,005296 | 97,51% |
| Turbo-Shift-S4s (autor) | 14,60 GiB | 1164,0 / 23,59 | 0,011827 | 95,44% | 0,014256 | 95,53% |
| Meta `INT4-Q4_K` (QAD) | 14,61 GiB | 1239,0 / 35,11 | 0,049348 | — | 0,056050 | 90,95% |

No se han publicado resultados de benchmarks clásicos (MMLU, HumanEval, GSM8K) en la información proporcionada; las métricas anteriores son de fidelidad de cuantización (KLD y Top-1 sobre retención de tokens), no de capacidad de tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 14,60 GiB (nivel S4s) y 22,40 GiB (nivel H6g) solo para los pesos; hay que sumar el contexto KV y el proyector de visión (1,91 GiB Q8_0 o 3,59 GiB BF16) si se usa multimodal.
- GPUs recomendadas: el autor valida en Intel Arc Pro B70 de 32 GB con SYCL; cualquier GPU con 24-32 GB de VRAM (A100 40/80 GB, H100, RTX 4090 24 GB, RTX 5090) es un objetivo razonable según los tamaños de archivo.
- Cabe en GPU de consumo: el nivel S4s (14,60 GiB) en teoría cabe en RTX 4090/5080 de 16-24 GB, siempre que se ajuste el contexto KV; el nivel H6g (22,40 GiB) solo cabe con contexto reducido en RTX 4090 24 GB, y no cabe en GPUs de 16 GB o menos.
- Opciones de despliegue: `llama.cpp` / `llama-server` (librería declarada), con SYCL en Intel Arc y CUDA/Metal en otras plataformas; la model card solo documenta `llama-server` con KV asimétrico (`-ctk q8_0 -ctv q5_1` para 1M de contexto), decodificación especulativa DFlash-2 y `mmproj` multimodal.
- Latencia y throughput: 1106,5/1164,1/1206,1/1164,0 tok/s de prefill (PP512) y 23,34/25,41/27,65/23,59 tok/s de generación (TG128) para H6g/H5Xg/H5g/S4s en Intel Arc Pro B70 32 GB; el nivel S4s alcanza 33,36 tok/s TG128 y 130,4 tok/s de código con kernels ESIMD `IQ4_XS`, y en SYCL sin esos kernels baja a 23,59 tok/s frente a los 35,11 tok/s del `Q4_K` de Meta.

## Comparativa con modelos similares

| Modelo | Tamano | Formato | Licencia | Contexto | Notas de rendimiento | Disponibilidad |
|---|---:|---|---|---|---|---|
| Turbo-Shift-H6g (este repo) | 22,40 GiB | GGUF | Apache-2.0 | Hasta 1M declarado en 32 GB | Short KLD 0,000826; Post-window 4.6K KLD 0,001273 | HF (Frosty40) |
| Bartowski `Q6_K_L` (base Muse-Glimmer-1.5-30B) | 22,41 GiB | GGUF | Apache-2.0 | Igual que el base | Short KLD 0,001395; Post-window KLD 0,001825 | HF |
| Unsloth `UD-Q5_K_XL` (base Muse-Glimmer-1.5-30B) | 20,28 GiB | GGUF | Apache-2.0 | Igual que el base | Short KLD 0,002876; Post-window KLD 0,003885 | HF |
| Meta `INT4-Q4_K` QAD (base Muse-Glimmer-1.5-30B) | 14,61 GiB | GGUF | Apache-2.0 | Igual que el base | Short KLD 0,049348; Post-window KLD 0,056050 | HF (meta-models) |

Todos los comparables son cuantizaciones del mismo modelo base, no modelos distintos; los datos de KLD y Top-1 provienen de la model card del autor de este repo y no son verificables de forma independiente.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; la model card no documenta sesgos del modelo base ni de las cuantizaciones.
- Riesgo de alucinación: no disponible información específica; la atención de ventana deslizante en 39 de 52 capas implica que la información más allá de 2.048 tokens solo llega a través de 13 capas globales, lo que puede degradar la recuperación fiable en contextos muy largos.
- Limitaciones de contexto o idioma: el idioma y las capacidades multilingües no están documentados; el contexto máximo de entrenamiento del modelo base no se indica en la información proporcionada, aunque el autor reporta ejecución hasta 1M de tokens.
- Restricciones de licencia: Apache-2.0 en el modelo base y en esta cuantización; el uso comercial está permitido siempre que se respeten las condiciones de Apache-2.0 (atribución y avisos de licencia).
- Caveats para producción: el autor reconoce que H5g y H5Xg muestran picos peores de KLD peor caso en tokens individuales en post-ventana que H6g (1,897 y 1,489 frente a valores de H6g); S4s es más lento que `Q4_K` en SYCL sin kernels ESIMD (23,59 frente a 35,11 tok/s); la ventana de 2.048 tokens hace que la evaluación de contextos largos dependa de muy pocas capas globales; el repo tiene 0 descargas y 0 likes, por lo que no existe validación de la comunidad ni garantía de mantenimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Frosty40/Muse-Glimmer-1.5-30B-Turbo-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Enlaces adicionales: no disponibles.
