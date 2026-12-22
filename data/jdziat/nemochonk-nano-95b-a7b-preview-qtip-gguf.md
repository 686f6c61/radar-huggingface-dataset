# jdziat/NemoChonk-Nano-95B-A7B-Preview-QTIP-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-QTIP-GGUF es un conjunto de builds GGUF cuantizados del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, publicado por el usuario jdziat. El modelo original es un Mixture-of-Experts (MoE) de 95,19B de parámetros totales con aproximadamente 6,7B activos por token, desarrollado sobre la arquitectura híbrida propietaria `nemochonk` (GDP de 32 capas con r=3, atención híbrida MQA+DSA de 8 capas, MoE latente de 512 expertos en 28 capas, residuales de 3 flujos `hc_*` y una cabeza MTP de borrador de 1 capa). Este repositorio ofrece conversiones GGUF en múltiples formatos de cuantización, desde Q8_0 hasta compresiones de 2 bits con QTIP-2b, con el objetivo de reducir el peso del modelo y permitir su despliegue en hardware de consumo o estaciones de trabajo de gama alta.

La relevancia de este repositorio es doble. Por un lado, demuestra técnicas de cuantización agresivas (QTIP-2b, MXFP4, PolarQuant PQ4_1, SpQR, KBVQ, Super-Experts) que, según el autor, permiten que una versión comprimida a 34,41 GiB obtenga una perplejidad de 1,457 en datos de holdout, mejor que los 1,823 del modelo base sin cuantizar de 54,02 GiB. Por otro, requiere un runtime específico (Newt) porque `llama.cpp` upstream no soporta los formatos empleados. El modelo está entrenado con SFT empaquetado de 4K, pulido de horizonte largo de 8K, RLVR con DAPO en sandbox (6.400 rollouts) y WiSE-FT con alpha=0,75, y solo soporta inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida `nemochonk`: 32 capas GDP r=3, 8 capas atención híbrida MQA+DSA, 28 capas MoE latente de 512 expertos, residuales de 3 flujos `hc_*`, cabeza MTP de 1 capa |
| Parametros totales | 95,19B (según model card); 36.341.149.583 según metadatos del Hub |
| Parametros activos | ~6,7B por token |
| Longitud de contexto | No disponible en la información proporcionada (el ejemplo de arranque usa `-c 16384`) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q4_K_M, MXFP4, AllPQ4_1 (PolarQuant 4-bit, 4,125 bpw, QK=128), QTIP-2b con FLUTE-4b, SpQR 0,2%, KBVQ, Super-Experts Top-4; cabezas MTP en BF16+MXFP4 |
| Idiomas soportados | Inglés (en) |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other") |
| Formato de pesos | GGUF (multi-shard en variantes grandes, hasta 3 shards; archivo único en la variante QTIP-2b) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura híbrida denominada `nemochonk` que combina capas GDP (probablemente un mecanismo de atención lineal o gated, con r=3), capas de atención MQA+DSA (multi-query con atención dispersa) y capas de MoE latente con 512 expertos. Los residuales de 3 flujos (`hc_*`) y la cabeza MTP (multi-token prediction) de 1 capa habilitan decodificación especulativa. El autor indica que el checkpoint nativo usa BF16 en las capas densas y MXFP4 en el MoE de 512 expertos.

El post-entrenamiento se describe como una secuencia de fases: SFT empaquetado de 4K con datos "Frontier", DQ-OPD y K3 KL, seguido de un pulido de horizonte largo a 8K, RLVR con DAPO en sandbox sobre 6.400 rollouts y fusión WiSE-FT con alpha=0,75. El repositorio incluye además builds cuantizados con técnicas como QTIP-2b (cuantización de 2 bits con transformadas), FLUTE-4b, PolarQuant PQ4_1, SpQR con 0,2% de valores dispersos, KBVQ, bypass de Super-Experts Top-4 y un proceso de "KL healing" de 60 pasos con compuerta canary para recuperar calidad tras la compresión. Según la model card, la variante QTIP-2b curada alcanza una perplejidad de 1,457 en holdout frente a 1,823 del base sin cuantizar.

## Capacidades

- Generación de texto en inglés con razonamiento y matemáticas (entrenado con RLVR sobre tareas verificables en sandbox).
- Generación de código y resolución de problemas de varios pasos, potenciada por el entrenamiento RLVR.
- Decodificación especulativa mediante la cabeza MTP incluida (archivo `MTP-BF16-MXFP4.gguf` de 4,76 GiB), que acelera la generación multi-token.
- Soporte de cuantización extrema (2 bits) con recuperación de calidad mediante KL healing.
- Capacidad de extracción de características (etiqueta `feature-extraction` en el Hub).
- No se menciona soporte de tool calling, function calling, visión, audio ni modo de pensamiento en la información disponible.
- Capacidades multilingües limitadas al inglés según la model card.

## Casos de uso

- Despliegue en estación de trabajo con una sola GPU de 48 GB: la variante QTIP-2b curada (34,41 GiB) cabe en una GPU de 48 GB o en un equipo con 64 GB de memoria unificada, con un throughput reportado de 92,34 t/s en ROCm gfx942, lo que permite servir el modelo en local sin infraestructura de centro de datos.
- Inferencia de alta fidelidad en clústeres de 2×64–96 GB: la variante Q8_0 (94,29 GiB) ofrece la máxima fidelidad tradicional y es adecuada para tareas donde la precisión del modelo es crítica y el hardware lo permite.
- Evaluación comparativa de técnicas de cuantización: el repositorio ofrece seis variantes (Q8_0, Q6_K, Q4_K_M, MXFP4, AllPQ4_1, QTIP-2b) que permiten medir el impacto de cada esquema en perplejidad y velocidad sobre el mismo modelo base.
- Aceleración de generación con decodificación especulativa: emparejando cualquier variante con la cabeza MTP (`-md`) se reduce la latencia por token en aplicaciones interactivas como chat o asistencia en línea.
- Investigación en arquitecturas MoE híbridas: el modelo combina GDP, MQA+DSA, MoE latente y residuales multi-flujo, lo que lo convierte en un banco de pruebas para estudiar el comportamiento de arquitecturas híbridas a gran escala.
- Servicio de texto en inglés con requisitos de memoria reducidos: la variante AllPQ4_1 (45,88 GiB) está orientada a decodificación rápida en GFX11/CUDA y encaja en 64 GB de memoria unificada o 2×32 GB, útil para entornos con restricciones de VRAM.
- Prototipado de pipelines de RLVR: el entrenamiento con DAPO en sandbox sugiere que el modelo puede emplearse en tareas de razonamiento verificable, como resolución de problemas matemáticos o generación de código con comprobación automática.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| Perplejidad en holdout (QTIP-2b curado) | 1,457 | Variante de 34,41 GiB, tras 60 pasos de KL healing |
| Perplejidad en holdout (base sin cuantizar) | 1,823 | Checkpoint de 54,02 GiB |
| Perplejidad en holdout (MXFP4 WiSE-FT) | 1,337–1,360 | Variante flagship de 54,04 GiB |
| Throughput (QTIP-2b, gfx942) | 92,34 t/s | ROCm gfx942 |
| Throughput (MXFP4 WiSE-FT, gfx942) | 127,91 t/s | ROCm gfx942 |
| Reducción de tamano (QTIP-2b vs MXFP4) | -36,3% | 34,41 GiB frente a 54,04 GiB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 34,41 GiB (QTIP-2b), 45,88 GiB (AllPQ4_1), 54,04 GiB (MXFP4), 54,96 GiB (Q4_K_M), 72,84 GiB (Q6_K), 94,29 GiB (Q8_0).
- GPU recomendadas: una GPU de 48 GB para la variante QTIP-2b; 64–96 GB para MXFP4, Q4_K_M y AllPQ4_1; 96 GB para Q6_K; 2×64–96 GB o 128 GB de memoria unificada para Q8_0.
- Cabe en GPU de consumo: la variante QTIP-2b cabe en un equipo con 64 GB de memoria unificada; no se indica compatibilidad con GPUs de consumo de 16–24 GB.
- Opciones de despliegue: runtime Newt (github.com/jdziat/newt) con `llama-cli` o `llama-server`; `llama.cpp` upstream no soporta estos formatos. El ejemplo de arranque usa `-ngl 99 -ngld 99 -fa on -c 16384`.
- Latencia y throughput: 92,34 t/s para QTIP-2b y 127,91 t/s para MXFP4 WiSE-FT, ambos en ROCm gfx942.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview (base) | 95,19B totales / ~6,7B activos | No disponible | PPL holdout 1,823 | mistral-5-ecosystem-open-weight-license | Hugging Face |
| NemoChonk-Nano-95B-A7B-Preview-QTIP-GGUF (QTIP-2b) | 95,19B totales / ~6,7B activos | No disponible | PPL holdout 1,457 | mistral-5-ecosystem-open-weight-license | Hugging Face |
| NemoChonk-Nano-95B-A7B-Preview-QTIP-GGUF (MXFP4) | 95,19B totales / ~6,7B activos | No disponible | PPL holdout 1,337–1,360 | mistral-5-ecosystem-open-weight-license | Hugging Face |

No se dispone de datos de modelos alternativos de otros desarrolladores en la información proporcionada para establecer comparaciones.

## Limitaciones y advertencias

- Solo soporta inglés; no hay evidencia de capacidades multilingües.
- Requiere el runtime Newt; `llama.cpp` upstream no es compatible con los formatos QTIP-2b, FLUTE, PolarQuant, SpQR, KBVQ ni Super-Experts.
- La cuantización a 2 bits, aunque recuperada con KL healing, puede degradar tareas específicas no medidas por la perplejidad.
- No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K), por lo que el rendimiento en tareas concretas es desconocido.
- Riesgo de alucinación no cuantificado en la información disponible.
- La licencia mistral-5-ecosystem-open-weight-license puede imponer restricciones para uso comercial; debe revisarse el archivo LICENSE.md del repositorio.
- El tamaño del repositorio (387,8 GB) implica descargas muy grandes si se quieren todas las variantes.
- Los metadatos del Hub indican 36.341.149.583 parámetros de pesos completos, en discrepancia con los 95,19B declarados en la model card; conviene verificar la cifra real antes de planificar hardware.
- La fecha de creación (2026-12-21) y el reducido número de likes (0) sugieren un proyecto reciente con poca validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jdziat/NemoChonk-Nano-95B-A7B-Preview-QTIP-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Runtime Newt (repositorio): https://github.com/jdziat/newt
- Runtime Newt (releases): https://github.com/jdziat/newt/releases
