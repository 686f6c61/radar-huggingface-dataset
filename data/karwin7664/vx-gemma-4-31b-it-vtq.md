# karwin7664/VX-Gemma-4-31B-it-VTQ

## Resumen

VX-Gemma-4-31B-it-VTQ es una cuantización en formato GGUF del modelo Google Gemma 4 31B IT, publicada por el usuario karwin7664 bajo el ecosistema de inferencia VoltaXceed-Dense (CUDAXceed). El modelo pesa 30.697.345.340 parámetros en precisión completa y se distribuye en tres artefactos: dos variantes cuantizadas del modelo principal (VTQ_T3P5 a ~3,65 bits por peso y 12,05 GiB, y VTQ_T4 uniforme a ~4,13 bits por peso y 14,76 GiB) más un modelo borrador (drafter) de decodificación especulativa de 5 capas y bloque 16 derivado de z-lab/gemma-4-31B-it-DFlash.

Su interés radica en que permite ejecutar un modelo denso de ~31B parámetros y su borrador especulativo en una única GPU V100 de 16 GB, algo habitualmente imposible con pesos de 16 bits: el drafter de decodificación especulativa está integrado en el mismo repositorio y el cuantizador VTQ declara SQNR de 22,3 dB para la variante T4. El repositorio tiene 4116 descargas y fue actualizado el 30 de diciembre de 2026.

La información disponible procede exclusivamente de los metadatos del Hub y de la model card del autor; no se publican detalles sobre arquitectura base, datos de entrenamiento ni evaluaciones de calidad en benchmarks estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Densa (capa base google/gemma-4-31B-it); formato de ejecución VoltaXceed-Dense (vxd) |
| Parametros totales | 30.697.345.340 (pesos completos del modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la model card (la tabla de requisitos menciona KV a 32K con la variante T3P5 en 16 GB) |
| Tipos de cuantizacion | GGUF v3 VTQ: VTQ_T3P5 FFN + VTQ_T4 para atención/cabeza (~3,65 bpw); VTQ_T4 uniforme (~4,13 bpw, SQNR 22,3 dB) |
| Idiomas soportados | No disponibles en los metadatos del Hub |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | GGUF (también tags cuda y speculative-decoding) |

Tamaño de los artefactos:

| Archivo | Cuantizacion | Tamano | GPU recomendada segun el autor |
|---|---:|---:|---|
| `gemma4_31b_it_vtq_t3p5.gguf` | VTQ_T3P5 FFN + VTQ_T4 Attn/Head (~3,65 bpw) | 12,05 GiB | 1× V100 16 GB en VRAM con drafter DFlash y KV de 32K |
| `gemma4_31b_it_vtq_t4.gguf` | VTQ_T4 uniforme (~4,13 bpw, SQNR 22,3 dB) | 14,76 GiB | 1× V100 32 GB o RTX 3090 24 GB en VRAM con drafter DFlash |
| `gemma4_31b_it_dflash_vtq_t4.gguf` | DFlash 5 capas, bloque 16, VTQ_T4 (SQNR 22,31 dB) | 756 MiB | Borrador especulativo integrado |

## Arquitectura y entrenamiento

El modelo base es google/gemma-4-31B-it, un transformer denso de aproximadamente 30,7 mil millones de parámetros. Esta ficha no puede describir con precisión su arquitectura interna, la composición de su dataset ni si se aplicó RLHF o DPO, porque la model card disponible no incluye esos detalles. Los únicos datos técnicos verificables son el recuento de parámetros, el identificador de modelo base y la licencia Gemma.

Lo específico de esta publicación es la cadena de herramientas VoltaXceed-Dense/CUDAXceed y el cuantizador VTQ 1.0 (descrito como «calibration-free vector/lattice quantizer» para GGUF v3). La variante T3P5 combina VTQ_T3P5 en las capas FFN con VTQ_T4 en atención y cabeza de salida; la variante T4 aplica cuantización uniforme T4. Junto al modelo se distribuye un borrador de decodificación especulativa (DFlash, 5 capas, bloque 16) cuantizado en VTQ_T4. El autor indica que todos los artefactos están verificados en hardware físico con checksums en `SHA256SUMS.txt` y que se ha comprobado generación coherente en inglés y coreano y verificación especulativa sin pérdida.

## Capacidades

- Generación de texto y razonamiento de nivel instructivo propios de Gemma 4 31B IT (capacidades concretas de codificación, matemáticas y visión no están documentadas en la model card).
- Modo instructivo (sufijo `-it` en el modelo base).
- Decodificación especulativa mediante el borrador DFlash incluido, lo que acelera la generación sin alterar la salida.
- Ejecución en GPU NVIDIA desde Volta (`sm_61`) hasta Blackwell (`sm_121a`) a través del hub CUDAXceed y sus forks por arquitectura.
- Compatible con endpoints del Hub (etiqueta `endpoints_compatible`).
- Soporte de tool calling, function calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en los metadatos (la verificación del autor menciona inglés y coreano).

## Casos de uso

- Despliegue en GPUs Volta de segunda mano: el pack permite cargar un modelo denso de 31B en una V100 16 GB con cuantización T3P5, escenario atractivo para universidades y laboratorios con hardware antiguo.
- Inferencia local en RTX 3090 / L40S: la variante T4 (14,76 GiB) entra holgadamente en 24 GB, dejando margen para KV cache, el drafter DFlash (756 MiB) y otras tareas auxiliares.
- Servicio de chat instructivo con decodificación especulativa: el borrador de 5 capas reduce la latencia de decodificación, útil en atención al cliente o asistentes interactivos donde importa el tiempo hasta el primer token y tokens por segundo.
- Evaluación de métodos de cuantización: el cuantizador VTQ declara SQNR 22,3 dB y ofrece dos niveles (T3P5 y T4), lo que permite a investigadores comparar fidelidad frente a memoria en un modelo denso grande.
- Integración en pipelines CUDA de investigación sobre especulative decoding: el repositorio CUDAXceed incluye secciones de discusiones y benchmarks, y los checksums permiten reproducir los resultados en hardware físico.
- Prototipado en entornos sin H100/A100: al cubrir desde Volta a Blackwell con un mismo formato, equipos con GPUs heterogéneas pueden usar la misma cuantización.

## Benchmarks y rendimiento

La model card incluye una cabecera de tabla de benchmarks en GPU física («Verified Real-Silicon Benchmarks», conjunto `sparkDash` EN y `sparkDash-KO`, best-of-3) pero los datos de la tabla están truncados en la información disponible: solo aparecen las columnas «Configuration», «Prompt Suite», «Temp» y «Throughput (tok/s)», sin cifras de throughput ni el resto de columnas. Por tanto:

No se han publicado resultados de benchmarks completos en la información disponible (no hay MMLU, HumanEval ni GSM8K).

| Datos disponibles | Valor |
|---|---|
| Verificación en hardware físico | Sí (generación coherente EN y KO, verificación especulativa sin pérdida, checksums SHA256SUMS.txt) |
| SQNR de cuantización | 22,3 dB (VTQ_T4), 22,31 dB (DFlash VTQ_T4) |
| Throughput (tok/s) | No disponible (tabla truncada) |

## Requisitos de hardware

- VRAM estimada para inferencia:
  - Variante T3P5: 12,05 GiB de pesos; el autor la recomienda para 1× V100 16 GB con drafter DFlash y KV de 32K.
  - Variante T4: 14,76 GiB de pesos; recomendada para 1× V100 32 GB o RTX 3090 24 GB con drafter DFlash.
  - Drafter DFlash: 756 MiB adicionales.
- GPU recomendadas (según la matriz de forks del autor): Volta (V100, Titan V), Turing (Quadro RTX 6000/8000, 2080 Ti, T4), Ampere (A100, RTX 30), Ada (RTX 40, L40S, RTX 6000 Ada), Hopper (H100, H200, GH200) y Blackwell (B200, B300, RTX PRO 6000, RTX 50, DGX Spark).
- Cabe en GPU consumer: sí; la RTX 3090 (24 GB) se cita explícitamente. No se indica soporte en RTX 4090 ni en GPUs de 8/12 GB.
- Opciones de despliegue: CUDAXceed (hub principal) y forks VoltaXceed-Dense, TuringXceed-Dense, AmpereXceed-Dense, AdaXceed-Dense, HopperXceed-Dense y BlackwellXceed-Dense; también plantillas de 1 clic en Vast.ai y RunPod. Compatibilidad con vLLM, llama.cpp, Ollama o TGI no disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada (la tabla de benchmarks está truncada).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y compresion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VX-Gemma-4-31B-it-VTQ | 30,7B (denso) | no disponible (32K mencionado para KV) | GGUF VTQ (~3,65 y ~4,13 bpw) | Gemma | HF, 4116 descargas |
| google/gemma-4-31B-it (base) | 30,7B (denso) | no disponible | Pesos completos del Hub | Gemma | HF (modelo base) |
| z-lab/gemma-4-31B-it-DFlash (drafter) | no disponible | no disponible | Drafter especulativo VTQ_T4 | no disponible | HF |
| Otras cuantizaciones GGUF del mismo modelo (llama.cpp) | 30,7B | no disponible | GGUF con esquemas tipo Q4_K_M | Gemma | No disponible en la información |

No se proporcionan datos de rendimiento comparados ni modelos alternativos de la misma categoría con cifras verificables, por lo que la comparativa se limita a formato, licencia y disponibilidad.

## Limitaciones y advertencias

- La model card no documenta sesgos, idiomas soportados ni resultados de evaluación de calidad; el usuario debe validar el comportamiento del modelo por su cuenta.
- La cuantización T3P5 (~3,65 bpw) degrada más la fidelidad que T4; el único indicador de calidad publicado es el SQNR (22,3 dB en T4), que no equivale a calidad de tarea.
- La tabla de benchmarks está incompleta en la información disponible: no hay evidencia pública de rendimiento en tareas estándar para estas variantes.
- El repositorio depende del ecosistema CUDAXceed y sus forks; no se declara compatibilidad con motores estándar como llama.cpp, Ollama, vLLM o TGI, lo que limita la portabilidad.
- El formato VTQ 1.0 GGUF v3 puede no ser interpretable por herramientas genéricas de GGUF si no implementan el esquema VTQ.
- Licencia Gemma: impone términos de uso y política de uso prohibido; es necesario revisar las obligaciones de redistribución y atribución antes de uso comercial.
- El autor advierte de que la verificación se realizó con generación coherente en inglés y coreano; no hay evidencia publicada sobre español u otros idiomas.
- Riesgo de alucinación no cuantificado en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/VX-Gemma-4-31B-it-VTQ
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Drafter especulativo DFlash: https://huggingface.co/z-lab/gemma-4-31B-it-DFlash
- CUDAXceed (hub): https://github.com/wjsghk7664/CUDAXceed
- VoltaXceed-Dense: https://github.com/wjsghk7664/VoltaXceed-Dense
- Herramienta VTQ: https://github.com/wjsghk7664/VTQ
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Simulador y configuración de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Plantilla de despliegue en la nube: https://github.com/wjsghk7664/cudaxceed-cloud
- Red social del autor: https://x.com/CudaXceed
