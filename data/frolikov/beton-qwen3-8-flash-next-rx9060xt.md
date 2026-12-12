# Frolikov/beton-Qwen3.8-Flash-Next-RX9060XT

## Resumen

beton es un fork del motor de inferencia Strata (release 0.2.29, engine 0.1.78) optimizado específicamente para GPUs AMD RDNA4 bajo Windows. Lo desarrolla Frolikov y su propósito no es publicar un modelo nuevo, sino documentar y medir cómo un motor de inferencia ajustado permite ejecutar un modelo de gran tamaño en hardware de consumo. Concretamente, beton sirve el modelo Qwen3.8-Flash-Next, un mixture-of-experts de aproximadamente 125.000 millones de parámetros totales con unos 6.000 millones activos por token, sobre una Radeon RX 9060 XT de 16 GB.

El repositorio de Hugging Face no contiene pesos: es un registro de benchmarks y de las modificaciones del motor. Los pesos utilizados son una cuantización de terceros, ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF en formato IQ2_XS de 68 GB, servida sin modificar. El modelo base es Qwen/Qwen3.8-Flash-Next, distribuido bajo la Qwen Community License 1.0.

La relevancia del proyecto es práctica: demuestra que un MoE de 125B puede alcanzar del orden de 82 tok/s de generación y unos 1.085 tok/s de procesamiento de prompt con 8.500 tokens en una GPU de 16 GB, gracias a técnicas como atención con matrix cores (WMMA), decodificación especulativa con el drafter DFlash2 y estado recurrente GDN en FP16. Los datos están orientados a desarrolladores que quieran replicar el despliegue en hardware AMD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (modelo base Qwen3.8-Flash-Next); motor de inferencia Strata/beton |
| Parametros totales | ~125B (modelo base) |
| Parametros activos | ~6B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_XS (68 GB, usada en las pruebas); IQ4_XS (kernel denso mencionado); Q2_0 |
| Idiomas soportados | en, ru (segun tags del repositorio) |
| Licencia | no disponible para el repositorio; modelo base bajo Qwen Community License 1.0; Strata bajo MIT |
| Formato de pesos | GGUF (cuantizacion de ISTA-DASLab); el repositorio no contiene pesos |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un transformer con arquitectura mixture-of-experts de aproximadamente 125B parámetros totales y 6B activos por token. La model card de este repositorio no aporta detalles sobre el dataset de entrenamiento, el número de tokens, ni si hubo RLHF o DPO; esa información correspondería a la model card del modelo base de Qwen y no está incluida en la información disponible.

La innovación técnica documentada aquí pertenece al motor, no al modelo. beton activa por defecto la atención con matrix cores (WMMA) que Strata ofrece como opción en Windows mediante la variable `STRATA_HIP_WMMA=1`, e incorpora tres switches de decodificación para gfx12, una mariposa de residuo conmutada transpuesta con presupuesto de swap adaptativo, estado recurrente GDN en FP16 (activable con `STRATA_GDN_H16=0` para volver a FP32) y kernels densos IQ4_XS con tabla de unroll. Las mediciones controladas reportan mejoras de entre el 0,8% y el 5,6% por cambio, medidas sobre bases distintas y no acumulables. El estado recurrente en FP16 es lossy: coincide con FP32 en el 95,92% de los tokens top-1 (KL 0,0147 sobre 4.995 posiciones).

## Capacidades

- Generación de texto mediante el modelo base Qwen3.8-Flash-Next servido por el motor beton.
- Decodificación especulativa con el drafter DFlash2, que acelera la generación.
- Procesamiento de prompts largos con caché de tokens: en sesión de agente, el 81% de los tokens de prompt se sirvieron desde caché.
- Soporte de sesiones de agente multi-turno (las pruebas se hicieron en una sesión de agente).
- Capacidades multilingües limitadas a inglés y ruso según los tags del repositorio.
- Tool calling, visión, audio o modo de razonamiento explícito: no disponible en la información proporcionada.

## Casos de uso

- Despliegue de un MoE de 125B en hardware de consumo AMD: beton permite servir Qwen3.8-Flash-Next en una RX 9060 XT de 16 GB con cuantización IQ2_XS, lo que hace viable experimentar con modelos de gran escala sin GPUs de datacenter.
- Evaluación de motores de inferencia en RDNA4: el repositorio documenta metodología de medición (pares intercalados, comparaciones controladas) útil para quien quiera reproducir o comparar Strata, llama.cpp u otros motores en Windows con ROCm.
- Sesiones de agente con contexto largo: la caché de prompt (81% de tokens servidos desde caché) reduce el coste de reenviar historial en conversaciones multi-turno o pipelines de agente.
- Prototipado de asistentes en inglés y ruso: los idiomas soportados según los tags cubren casos de atención al cliente o generación de contenido en esos dos idiomas.
- Benchmarking de cuantizaciones: el uso de IQ2_XS, IQ4_XS y Q2_0 con mediciones de latencia por ventana (ms/window) sirve para estudiar el equilibrio calidad/velocidad en cuantizaciones agresivas.
- Investigación sobre decodificación especulativa: la integración del drafter DFlash2 y su efecto en tok/s es un caso práctico para estudiar aceleración de decodificación en GPUs de gama media.
- Validación de precisión numérica: la comparación FP16 vs FP32 del estado GDN (95,92% de coincidencia top-1) es un ejemplo de análisis de degradación por precisión reducida.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos en RX 9060 XT 16 GB (gfx1200), Ryzen 9 9900X, 64 GB DDR5-4800, Windows 11, ROCm 10.2.0a20260930:

| Métrica | Strata 0.1.78 | beton | Nota |
|---|---:|---:|---|
| Procesamiento de prompt, 8.5K tokens | 757 tok/s | ≈1.085 tok/s | mismo PC, mismo prompt |
| Generación | ≈68 tok/s (63–71) | ≈82 tok/s | no es un A/B controlado |
| Tokens de prompt desde caché (sesión de agente) | 49% | 81% | ajuste de tamaño de caché, sesiones distintas |

Mediciones controladas (pares intercalados):

| Cambio | Antes → después | Salida |
|---|---|---|
| Tres switches de decodificación gfx12 en Windows | 72,8 → 76,0 tok/s (+4,4%) | no bit-exact |
| Mariposa de residuo conmutada transpuesta, swap adaptativo, reintento de pinning | 73,7 → 77,8 tok/s (+5,6%) | ejecución completa no comparada |
| Estado recurrente GDN en FP16 | 78,7 → 80,7 tok/s (+2,5%) | lossy, activo por defecto |
| Nuevo kernel denso IQ4_XS y tabla de unroll | 32,52 → 31,99 ms por ventana (−1,6%) | bit-exact |
| Llamada única al pool de CPU para Q2_0 | 32,35 → 31,89 ms por ventana (−1,4%) | bit-exact |
| Tabla de variantes GEMM del drafter para ≤16 WGP | 32,24 → 31,98 ms por ventana (−0,8%) | bit-exact |

No se ejecutaron benchmarks de tarea (MMLU, HumanEval, GSM8K u otros) para estos cambios; la model card lo indica explícitamente.

## Requisitos de hardware

- VRAM: 16 GB suficientes con cuantización IQ2_XS de 68 GB gracias al offload del motor; la GPU de prueba es una RX 9060 XT de 16 GB (gfx1200).
- GPU recomendadas: AMD RDNA4 (gfx12), probado en RX 9060 XT; el motor está ajustado para RDNA4 bajo Windows. Otras GPUs no están documentadas.
- CPU y RAM del sistema de prueba: Ryzen 9 9900X con 64 GB DDR5-4800, lo que sugiere que parte del modelo reside en memoria del sistema.
- Cabe en GPU de consumo: sí, en la RX 9060 XT de 16 GB con la cuantización indicada.
- Despliegue: motor Strata (fork beton) con ROCm 10.2.0a20260930 en Windows 11; variables relevantes `STRATA_HIP_WMMA=1` y `STRATA_GDN_H16=0`.
- Rendimiento: ≈82 tok/s de generación y ≈1.085 tok/s de procesamiento de prompt con 8.5K tokens; latencia por ventana de decodificación en torno a 32 ms.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next (via beton) | ~125B totales, ~6B activos | no disponible | ≈82 tok/s en RX 9060 XT 16 GB | Qwen Community License 1.0 | Pesos en HF (Qwen) y cuantización GGUF (ISTA-DASLab) |
| Strata 0.1.78 (motor base) | mismo modelo | no disponible | ≈68 tok/s generación; 757 tok/s prompt | MIT (motor) | GitHub de Niko1221 |
| Otros motores GGUF (llama.cpp y similares) | mismo modelo | no disponible | no disponible en esta información | varía | amplia |

No se dispone de datos de benchmarks de tarea ni de comparaciones con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos: es un registro de benchmarks y modificaciones del motor; para usarlo hay que descargar la cuantización de ISTA-DASLab y el modelo base de Qwen.
- Las cifras de generación (≈68 vs ≈82 tok/s) no provienen de un A/B controlado: distinto número de tokens por respuesta, días distintos y binario descargado frente a compilado desde fuente.
- Los porcentajes de las mediciones controladas se midieron sobre bases distintas y no deben sumarse.
- El estado recurrente GDN en FP16 es lossy y está activo por defecto; reduce la fidelidad numérica (95,92% de coincidencia top-1 con FP32, KL 0,0147).
- La atención WMMA y los switches rápidos de decodificación alteran los bits bajos; no se ejecutaron benchmarks de tarea para validar el impacto en calidad.
- La licencia del repositorio no está disponible; el uso comercial queda sujeto a la Qwen Community License 1.0 del modelo base y a la licencia MIT del motor Strata.
- Idiomas limitados a inglés y ruso según los tags; no hay información sobre otros idiomas.
- No hay datos sobre sesgos, alucinación o robustez del modelo base en esta información.
- El soporte está orientado a AMD RDNA4 y Windows 11 con ROCm; no se documenta compatibilidad con otras plataformas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Frolikov/beton-Qwen3.8-Flash-Next-RX9060XT
- Código y diario de ingeniería: https://github.com/FrolikovEA/beton
- Motor Strata: https://github.com/niko1221/strata
- Cuantización GGUF: https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
