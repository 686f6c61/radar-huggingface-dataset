# kapitoshkina-ai/EmbeddingGemma-Biomed-WHT128-HLUT4

## Resumen

EmbeddingGemma-Biomed-WHT128-HLUT4 es un checkpoint de embeddings biomédicos multimodal derivado de `google/embeddinggemma-biomed` mediante cuantización post-entrenamiento determinista. Lo produce el proyecto `bespoke ontology` (denominado `the kitchen`) y está orientado a inferencia en hardware heterogéneo: `3x Tenstorrent Blackhole P150A` usando la SRAM L1 on-die de los núcleos Tensix, y `5x AMD Instinct MI50` (`gfx906`) con verificación en FP32.

El modelo conserva el 100% del backbone multimodal activo de 440M parámetros (271M de texto/single-cell con 24 capas y 167,8M de visión con 16 capas) y elimina la torre de audio de 300M parámetros, que no se utiliza. Sobre esa base aplica rotaciones ortonormales firmadas de Walsh-Hadamard `WHT128` con Rademacher (`kappa_2 = 1`) y cuantización `HLUT4`/`HLUT6`/`Q8`, generando un grafo de cómputo empaquetado de 216.628.288 bytes y un artefacto Safetensors único alineado a DMA de 8.192 bytes. No hay entrenamiento por gradiente adicional ni fine-tuning con datos de pacientes: es una transformación matemática determinista del modelo base.

Su relevancia radica en que demuestra una ruta de despliegue de embeddings biomédicos de dimensión Matryoshka (768, 512 y 256) sobre aceleradores no-GPU (Tenstorrent) con telemetría de paridad cross-silicon publicada, además de incluir estudios de validación sobre datos single-cell y tareas clínicas. Es un artefacto muy especializado, con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (backbone de embeddings) con rotaciones Walsh-Hadamard WHT128 y cuantizacion HLUT4/HLUT6/Q8; derivado de google/embeddinggemma-biomed |
| Parametros totales | 440M activos (271M texto/single-cell 24L + 167,8M vision 16L); torre de audio de 300M eliminada |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (verificado en stress test de longitud 8192) |
| Tipos de cuantizacion | HLUT4, HLUT6, Q8; BF16 en la ruta P150A; FP32 en verificacion MI50 |
| Idiomas soportados | no disponible |
| Licencia | health-ai-developer-foundations (Health AI Developer Foundations Terms of Use) |
| Formato de pesos | Safetensors (artefacto unico alineado a DMA de 8.192 B; grafo empaquetado de 216.628.288 B) |

## Arquitectura y entrenamiento

El checkpoint parte de `google/embeddinggemma-biomed` y aplica una transformación post-entrenamiento determinista sin gradientes. El backbone multimodal activo comprende una torre de texto/single-cell de 271M parámetros con 24 capas y una torre de visión de 167,8M parámetros con 16 capas; la torre de audio de 300M parámetros se elimina por completo. Sobre los pesos se aplican rotaciones ortonormales firmadas de Walsh-Hadamard `WHT128` con matrices de Rademacher (`kappa_2 = 1`), seguidas de cuantización `HLUT4`/`HLUT6`/`Q8`. El resultado se empaqueta en un grafo de cómputo de 216.628.288 bytes y un único artefacto Safetensors alineado a DMA de 8.192 bytes.

La innovación técnica destacable es la combinación de rotaciones WHT (que dispersan valores atípicos antes de cuantizar, reduciendo el error de cuantización) con tablas de búsqueda de baja precisión (`HLUT4`/`HLUT6`) y la orientación explícita a SRAM L1 on-die de los núcleos Tensix en Tenstorrent Blackhole P150A, con cero bytes de pesos en GDDR6. La verificación se realiza contra `5x AMD Instinct MI50` (`gfx906`) en FP32. La telemetría Gate-0 reporta coseno mínimo de 0,9999040 (BF16 L1) y 0,9974332 (HLUT4 L1) frente a EPYC en dimensión 768, con 0 NaN/Inf, 0 errores AER y 0 errores EDAC no corregibles. El estudio 1 procesa 225.113 células de 53 donantes (P150A: 59.105 células y 378.272.000 tokens; MI50: 166.010 células y 800.761.502 tokens) con un rendimiento de 16,86 células por segundo y un wall time de 13.351,75 s.

## Capacidades

- Generación de embeddings multimodales (texto y visión) con dimensiones Matryoshka de 768, 512 y 256.
- Embeddings de datos single-cell (perfil transcripcional) integrados en la misma torre de texto/single-cell.
- Recuperación semántica y similitud coseno sobre contenido biomédico y clínico.
- Procesamiento de secuencias de hasta 8.192 tokens (verificado en stress test).
- Inferencia determinista y byte-exacta en rutas golden single-cell.
- Ejecución sobre Tenstorrent Blackhole P150A (SRAM L1) y AMD MI50 (FP32).
- Soporte de tool calling / function calling: no disponible (es un modelo de embeddings, no generativo).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking, audio: no disponible (torre de audio eliminada explícitamente).

## Casos de uso

- Búsqueda semántica en literatura biomédica: indexar artículos y guías clínicas con embeddings de 768/512/256 dimensiones y recuperar pasajes relevantes por similitud coseno, aprovechando la ventana de 8.192 tokens para documentos largos.
- Búsqueda multimodal clínica: combinar texto de informes con imágenes médicas en un mismo espacio de embeddings gracias a la torre de visión de 167,8M parámetros.
- Análisis de datos single-cell: generar embeddings de perfiles transcripcionales (como en el estudio 1 con 225.113 células de 53 donantes) para agrupar poblaciones celulares y comparar subcohortes (AqH, PBMC, JIA).
- Despliegue en aceleradores no-GPU: ejecutar la inferencia en Tenstorrent Blackhole P150A usando SRAM L1 on-die sin pesos en GDDR6, útil en entornos con restricciones de memoria o de proveedor de GPU.
- Verificación de paridad cross-silicon: usar el checkpoint como referencia determinista para validar que un pipeline en P150A (BF16/HLUT4) reproduce los embeddings de una ruta FP32 en MI50 con coseno ≥ 0,997.
- Clasificación y filtrado de contenido clínico: emplear los embeddings en tareas de fact-checking, adherencia a guías clínicas y planes de tratamiento, aunque los resultados del estudio 2 muestran márgenes negativos en esas formulaciones (ver limitaciones).
- Deduplicación y clustering de registros biomédicos: agrupar informes o perfiles celulares similares en pipelines de curación de datos antes de entrenar otros modelos.

## Benchmarks y rendimiento

Telemetría Gate-0 de paridad cross-silicon (coseno mínimo frente a EPYC):

| Dimension | EPYC_vs_MI50_text_min_cos | EPYC_vs_MI50_vision_cos | EPYC_vs_P150A_BF16_L1_min_cos | EPYC_vs_P150A_HLUT4_L1_min_cos |
|---|---|---|---|---|
| 768 | 1.0000000 | 1.0000000 | 0.9999040 | 0.9974332 |
| 512 | 1.0000000 | 1.0000000 | 0.9999085 | 0.9975723 |
| 256 | 1.0000000 | 1.0000000 | 0.9999171 | 0.9978781 |

Estudio 1 (single-cell, R² por dimensión):

| Dimension | tissue_R2_pooled | subcohort_total_R2_pooled | residual_within_tissue_R2 | delta_cos_obs | delta_cos_ci99_lo | delta_cos_ci99_hi |
|---|---|---|---|---|---|---|
| 256d | 0.132675 | 0.175352 | 0.042677 | 0.008758 | -0.034198 | 0.018020 |
| 512d | 0.121999 | 0.163685 | 0.041685 | 0.010555 | -0.033824 | 0.019715 |
| 768d | 0.119505 | 0.160990 | 0.041485 | 0.013175 | -0.030946 | 0.022828 |

Estudio 2 (márgenes H2 menos H1, bootstrap 10k, IC 99%):

| Framing | Dimension | n_favor_H2 | mean_margin_H2_minus_H1 | ci99_lo | ci99_hi |
|---|---|---|---|---|---|
| FactChecking | 768d | 6 | -0.018184 | -0.029884 | -0.005928 |
| ClinicalGuideline | 768d | 4 | -0.027324 | -0.038286 | -0.015292 |
| TreatmentPlan | 768d | 6 | -0.019011 | -0.030161 | -0.007221 |
| SymmetricSimilarity | 768d | 4 | -0.022115 | -0.031810 | -0.011128 |
| AdversarialCounterPrompt | 768d | 21 | 0.012637 | 0.003950 | 0.021732 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible; la telemetría anterior corresponde a estudios internos de validación del autor.

## Requisitos de hardware

- VRAM estimada: el grafo empaquetado ocupa 216.628.288 B (unos 207 MiB) y el artefacto Safetensors 8.192 B de alineación DMA; el repo completo pesa 0,6 GB. En la ruta P150A los pesos residen en SRAM L1 on-die con 0 bytes en GDDR6.
- GPU recomendadas: `3x Tenstorrent Blackhole P150A` (ruta principal, SRAM L1 Tensix) y `5x AMD Instinct MI50` (`gfx906`) para verificación FP32.
- Cabe en GPU consumer: no disponible; el autor no documenta rutas para GPU consumer.
- Opciones de despliegue: librería `bespoke-ontology-cpp17` (C++17) con el grafo empaquetado; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 16,860186 células por segundo en el estudio 1; wall time de 13.351,750392 s para el conjunto completo; stress test de 8.192 tokens con wall time de 730,7554630 ms en MI50.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| EmbeddingGemma-Biomed-WHT128-HLUT4 | 440M activos (271M texto/single-cell + 167,8M vision) | 8.192 tokens | health-ai-developer-foundations | Hugging Face, 0 descargas |
| google/embeddinggemma-biomed (modelo base) | no disponible en la informacion | no disponible | health-ai-developer-foundations | Hugging Face (referenciado como base) |
| Alternativas biomedicas de embeddings | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que la comparativa se limita al modelo base declarado.

## Limitaciones y advertencias

- Los intervalos de confianza al 99% de `delta_cos` en el estudio 1 cruzan cero en las tres dimensiones, por lo que la mejora observada no es concluyente.
- Los ratios `GRK2`-to-`ADORA2A` elevados en subcohortes con `ADORA2A` igual a cero son artefactos del suelo del denominador, según el propio autor.
- En el estudio 2, los márgenes `H2 minus H1` son negativos en FactChecking, ClinicalGuideline, TreatmentPlan y SymmetricSimilarity (IC 99% por debajo de cero); solo AdversarialCounterPrompt favorece a H2.
- La licencia `health-ai-developer-foundations` impone los Health AI Developer Foundations Terms of Use; es obligatorio revisar las restricciones de uso comercial y clínico antes de desplegar.
- El modelo es un artefacto de embeddings, no generativo: no soporta tool calling, agentes ni razonamiento multi-paso.
- La torre de audio está eliminada, por lo que no hay capacidad de audio.
- No se documentan idiomas soportados ni sesgos conocidos.
- La librería `bespoke-ontology-cpp17` y las rutas de hardware (P150A, MI50) son específicas del autor; no hay soporte documentado para stacks estándar de inferencia.
- El modelo tiene 0 descargas y 0 likes, sin validación externa conocida.
- Las etiquetas de cumplimiento (ISO 27001, ISO 42001, IEC 62304, NIST FIPS 205, California AB2013) aparecen como tags del autor sin documentación de auditoría en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/kapitoshkina-ai/EmbeddingGemma-Biomed-WHT128-HLUT4
- Modelo base: https://huggingface.co/google/embeddinggemma-biomed
- Licencia (Health AI Developer Foundations Terms of Use): https://developers.google.com/health-ai-developer-foundations/terms
