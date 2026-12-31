# AXERA-TECH/NemoChonk-Nano-95B-A7B-Preview-AX8860-llama.cpp

## Resumen
NemoChonk-Nano-95B-A7B-Preview es un modelo multimodal de tipo Latent-MoE desarrollado por AXERA-TECH (a partir del checkpoint base de ggml-org) y empaquetado específicamente para su ejecución en el SoC NPU AX8860P mediante llama.cpp y el backend ggml-axera. Combina 95.000 millones de parámetros totales con 7.000 millones activos por token, lo que permite inferencia 100 % en NPU sobre una única placa de 112 GiB de CMM sin retorno a CPU.

El modelo integra visión de 30 capas tipo Pixtral (mmproj Q8_0), decodificación especulativa con DFlash2 y MTP nativo, y una ventana de contexto de hasta 256K tokens. La relevancia actual radica en que demuestra la viabilidad de servir un modelo de casi 100B parámetros en hardware edge/NPU con cuantización MXFP4 nativa, alcanzando 26,7-26,8 tok/s en decodificación autoregresiva y hasta 36,5 tok/s con especulación en tareas de matemáticas.

La ficha describe la variante empaquetada para AX8860/AX8860P, que incluye binarios ARM64, scripts de arranque y pesos en GGUF; el modelo base subyacente es ggml-org/NemoChonk-Nano-95B-A7B-Preview-GGUF.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Latent-MoE con 3-stream HC, Rank-3 GDN y atención dispersa QSA; vision encoder Pixtral de 30 capas |
| Parámetros totales | 95B (95.000 millones) |
| Parámetros activos | 7B (7.000 millones) |
| Longitud de contexto | Hasta 256K tokens (configurable; 32K por defecto en el script de servicio) |
| Tipos de cuantización | MXFP4 (pesos principales), Q8_0 (mmproj de visión), BF16 (draft DFlash2), MXFP4 (MTP) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | mistral-research-license (etiquetada como "other") |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento
La arquitectura es un transformer de mezcla de expertos con mecanismo Latent-MoE que activa 7B de los 95B parámetros por token. Incorpora tres innovaciones técnicas destacadas: atención dispersa QSA (Query Sparse Attention), Rank-3 GDN (una variante de atención lineal de bajo rango) y una estructura de tres flujos HC. La torre de visión corresponde a un codificador Pixtral de 30 capas y se distribuye como peso separado en formato Q8_0 (mmproj), lo que permite desacoplar la carga multimodal del modelo de lenguaje.

El modelo soporta además dos mecanismos de decodificación especulativa: DFlash2, con un modelo borrador BF16 de 5 capas que recomienda `n_max=5` como punto óptimo, y MTP (Multi-Token Prediction) integrado. No se dispone de información detallada sobre el dataset de entrenamiento, número de tokens, composición del corpus ni si se aplicó RLHF o DPO, ya que la model card se centra en el proceso de despliegue en hardware AX8860P.

## Capacidades
- Generación de texto conversacional y razonamiento de propósito general.
- Generación de código y matemáticas, beneficiada por la decodificación especulativa (DFlash2 y MTP).
- Comprensión multimodal de imagen y texto: el encoder Pixtral de 30 capas permite OCR y descripción de escenas a distintas resoluciones (256, 768 y full).
- Soporte de contextos largos de hasta 256K tokens, con prefill 100 % en NPU.
- Servicio compatible con la API de OpenAI (`/v1/chat/completions`).
- Concurrencia de 4 vías (`-np 4`) con un throughput total de 80,41 tok/s.
- Decodificación especulativa: DFlash2 (borrador BF16, `n_max=5` recomendado) y MTP nativo.
- Idiomas: inglés y chino según metadatos; no hay evidencia de soporte robusto para castellano.

## Casos de uso
- Servicio de chat multimodal en placa: con la API compatible OpenAI y los binarios ARM64 incluidos, se puede desplegar un endpoint conversacional con visión y contexto de 32K por defecto sobre una única placa AX8860P, alcanzando 26,7 tok/s sostenidos.
- OCR y lectura de documentos en edge: el encoder Pixtral Q8_0 procesa imágenes de 768 tokens con TTFT de ~2,5 s y OCR preciso, lo que sirve para digitalizar cartelería, facturas o tickets sin salida a la nube.
- Asistencia de código en producción con tareas largas: el modo MTP acelera la generación de código hasta 31,53 tok/s (1,18× respecto a la decodificación nativa) y permite integrar el modelo en pipelines de asistencia al desarrollador.
- Razonamiento matemático acelerado: con DFlash2 `n_max=5` se obtienen 36,5 tok/s (1,36×) en razonamiento matemático, adecuado para aplicaciones de resolución de problemas en tiempo real.
- Servicio multi-cliente: con `-np 4` se sirven cuatro conversaciones simultáneas con 80,41 tok/s totales y un pico de 60,12 GiB de CMM, útil para pequeños despachos o despliegues on-premise.
- Análisis de documentos extensos: la ventana de 256K permite procesar manuales o expedientes largos en una sola pasada con prefill de hasta 1.633 tok/s (pp2048) y 1.085 tok/s (pp8192).
- Evaluación de calidad de cuantización: la ficha publica métricas de perplejidad (WikiText-2 PPL 5,2097 frente a 5,0971 de referencia), KLD 0,0312 y consistencia Same Top-1 del 91,96 %, que sirven para validar que MXFP4 preserva la fidelidad del modelo base.

## Benchmarks y rendimiento

| Métrica | AX8860P (MXFP4) | Notas |
|---|---:|---|
| Prefill pp512 | 1.002,6 tok/s | 100 % NPU |
| Prefill pp2048 | 1.633,8 tok/s | lote completo |
| Prefill pp4096 | 1.349,1 tok/s | — |
| Prefill pp8192 | 1.084,9 tok/s | — |
| Decode tg128 | 25,59 tok/s | llama-bench |
| Server 1 vía | 26,7-26,8 tok/s | autoregresivo |
| 4 vías concurrentes | 80,41 tok/s | ~20,1 tok/s por vía |
| MTP (QA técnica) | 27,74 tok/s | paso medio 2,02 |
| MTP (código) | 31,53 tok/s (1,18×) | paso medio 2,31 |
| DFlash2 n_max=5 (matemáticas) | 36,50 tok/s (1,36×) | mean_len 2,55 |
| DFlash2 n_max=5 (código Python) | 35,44 tok/s (1,32×) | mean_len 2,51 |

Precisión numérica (WikiText-2, 4 chunks):

| Métrica | AX8860P | Referencia |
|---|---:|---|
| Mean PPL | 5,2097 | 5,0971 |
| Mean KLD | 0,0312 | — |
| Same Top-1 | 91,96 % | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- Hardware principal: placa AX8860P con 112 GiB de CMM (4 núcleos NPU), ejecución 100 % NPU.
- CMM consumida: 60,12 GiB en modo 4 vías; ~63,47-65,94 GiB en DFlash2/visión.
- RAM del SO: pico de 2,09 GiB.
- No es un modelo desplegable en GPUs de consumo (RTX 4090, etc.) bajo el empaquetado específico AX8860; el backbone GGUF MXFP4/hermanos requerirían hardware mucho mayor por el tamaño de 95B parámetros.
- Despliegue: `llama.cpp` con backend `ggml-axera` (build `1d7921bc5`), incluido en `bin/` del repositorio; scripts `run.sh` y `bench.sh`.
- Latencia de visión: TTFT 2.306 ms (256 tokens de imagen), 2.496 ms (768) y 6.809 ms (full 2116).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview (AX8860) | 95B / 7B activos | 256K | mistral-research | GGUF en HF |
| NemoChonk-Nano-95B-A7B-Preview (base ggml-org) | 95B / 7B activos | no disponible | mistral-research | GGUF en HF |
| Alternativas de tamaño comparable | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos directamente comparables en la información proporcionada; la referencia más cercana es el propio checkpoint base `ggml-org/NemoChonk-Nano-95B-A7B-Preview-GGUF`, del que este repositorio es una cuantización/reempaquetado específico para AX8860.

## Limitaciones y advertencias
- Licencia `mistral-research-license`: restringe usos comerciales según los términos del archivo LICENSE.md; revisar antes de producción.
- Idiomas: el modelo declara inglés y chino; el soporte de castellano no está verificado.
- El paquete está optimizado para el SoC AX8860/AX8860P; la portabilidad a otras plataformas no está garantizada.
- Los binarios incluidos son ARM64 y requieren las librerías estándar `/opt/lib` y `/soc/lib`; no son ejecutables en x86 sin recompilación.
- La decodificación especulativa DFlash2/MTP puede introducir divergencias en casos no cautelosos: el autor reporta generación greedy idéntica en pruebas, pero no hay validación exhaustiva publicada.
- El prefill y el decode dependen del compilado de formas en `AXERA_CACHE_DIR`; la primera ejecución de nuevas formas implica compilación y latencia extra.
- La cuantización MXFP4 introduce una ligera deriva numérica (PPL 5,2097 frente a 5,0971), aceptable pero no idéntica al modelo base.
- Riesgo de alucinación típico de modelos de lenguaje sin RLHF/DPO documentado; no hay datos de seguridad o mitigaciones publicadas.
- El repositorio ocupa ~105 GB; el almacenamiento en la placa debe dimensionarse en consecuencia.

## Enlaces
- Hugging Face: https://huggingface.co/AXERA-TECH/NemoChonk-Nano-95B-A7B-Preview-AX8860-llama.cpp
- Modelo base: https://huggingface.co/ggml-org/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Licencia: LICENSE.md en el repositorio del modelo.
