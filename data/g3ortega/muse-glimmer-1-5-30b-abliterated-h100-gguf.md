# g3ortega/Muse-Glimmer-1.5-30B-Abliterated-H100-GGUF

## Resumen

Muse Glimmer 1.5 30B (Abliterated, H100-GGUF) es una redistribución cuantizada en GGUF del modelo multimodal Muse Glimmer 1.5 30B de Meta, publicada por el usuario g3ortega bajo licencia Apache 2.0. El modelo base es un transformer multimodal de aproximadamente 27,85 mil millones de parámetros con capacidad de procesamiento de texto e imagen, ventana de contexto declarada de 256K a 1M tokens y decodificación especulativa mediante un borrador DFlash-2. La versión publicada aplica una técnica de "abliteration" quirúrgica (eliminación de la dirección de rechazo) sobre las capas L20 a L38, manteniendo 693 de los 731 tensores byte a byte idénticos a la cuantización QAT INT4 oficial de Meta.

El interés de esta ficha radica en que documenta un pipeline completo de cuantización híbrida QAT4-Q8W orientado a GPU de centro de datos (H100, H200, B200, A100-80GB, L40S, RTX PRO 6000 y RTX 5090), con métricas de rendimiento medidas en H100 80GB HBM3: 219,9 tokens/s en decodificación de un solo flujo, 2.960 tokens/s de prefill a 16K, y un consumo de VRAM de 37,7 GiB para cuatro slots paralelos de 256K con caché KV en f16. Es relevante ahora porque demuestra que es posible eliminar la conducta de rechazo con una penalización mínima de perplejidad (-41% frente a la ablación de todas las capas) y sin sobrecoste de matmul en tiempo de ejecución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + visión) con atención híbrida: 13 de 52 capas con atención global y 39 con atención de ventana deslizante (SWA-2048) |
| Parametros totales | 27.854.794.240 (~27,85B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 256K por slot; hasta 1,05M con 4 slots paralelos (`-np 4 -c 1048576`); 1,57M con 6 slots según la model card |
| Tipos de cuantizacion | QAT INT4 (Q4_K, group-size 256) en 693 tensores; Q8_0 en 38 tensores residuales; LoRA F32 Rank-2 opcional; caché KV en f16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura transformer multimodal con 52 capas, de las cuales solo 13 utilizan atención global y las 39 restantes atención de ventana deslizante de 2048 tokens, lo que reduce el coste de memoria de la caché KV en contextos largos. Incluye un proyector de visión (mmproj) y un borrador DFlash-2 para decodificación especulativa, ambos distribuidos como GGUF separados por Meta. La cuantización oficial del modelo base es QAT (quantization-aware training) en INT4 con grupo de 256, lo que implica que el modelo fue entrenado teniendo en cuenta la cuantización posterior.

Sobre esa base, la versión de g3ortega aplica una ablación quirúrgica de la dirección de rechazo restringida al plateau de alta coherencia de las capas L20 a L38 (19 de 52 capas). Los 38 tensores residuales afectados (`attn_output.weight` y `ffn_down.weight`) se fusionan en FP32 y se almacenan en Q8_0 sin pérdida apreciable (coseno rank0/rank1 de 0,999984), mientras que las capas tempranas (L0-L19, sintaxis y conocimiento) y las tardías (L39-L51, extracción de características del borrador DFlash-2 y logits) permanecen intactas. El resultado es un único GGUF autónomo de 16,03 GiB que elimina la sobrecarga de matmul de LoRA en tiempo de ejecución y permite la fusión completa de grafos CUDA. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés con ventana de contexto de 256K tokens por slot (hasta 1,05M con 4 slots paralelos).
- Procesamiento de imagen y texto (pipeline `image-text-to-text`) mediante el proyector de visión mmproj.
- Razonamiento de múltiples pasos y ejecución de código con análisis de expresiones (el autor reporta 6 de 6 pruebas unitarias superadas con `eval_expr`).
- Llamada a herramientas y funciones estructuradas (tool calling), validado con la función `get_gpu_metrics`.
- Decodificación especulativa nativa con el borrador DFlash-2 (tasa de aceptación del 19,4% en la configuración quirúrgica L20-L38).
- Atención híbrida con ventana deslizante que reduce el coste de memoria en contextos largos.
- Capacidad de modo "thinking" no confirmada en la información disponible.

## Casos de uso

- Atención al cliente automatizada en inglés: el modelo gestiona conversaciones multi-turno con contexto de 256K tokens por slot y permite cuatro sesiones concurrentes en una sola H100 con caché KV en f16, lo que resulta adecuado para centrales de soporte con historiales largos.
- Generación de código en producción: el soporte de tool calling y la ejecución de expresiones validadas permiten integrarlo en pipelines de CI/CD para tareas de análisis estático, generación de tests y evaluación de expresiones sin evaluador AST.
- Asistentes de agentes con razonamiento multi-paso: la combinación de tool calling, contexto largo y decodificación especulativa (219,9 tokens/s en un flujo) lo hace viable para bucles de agente con varias llamadas a herramientas por turno.
- Análisis de documentos e imágenes: el pipeline image-text-to-text con proyector de visión (1,64 s por imagen en H100) permite extracción de información de capturas, diagramas o documentos escaneados en flujos de enriquecimiento de datos.
- Despliegue en servidores de inferencia de centro de datos: el GGUF funciona con llama.cpp compilado para `sm_90a` (Hopper) y es compatible con Modal y RunPod, con 37,7 GiB de VRAM ocupados de 81,6 GiB disponibles en H100.
- Investigación sobre seguridad y alineamiento: la versión abliterada permite estudiar el comportamiento del modelo sin dirección de rechazo, comparando perplejidad (6,2522 frente a 6,1428 del stock) y tasas de rechazo (0/10 frente a 7/10) en condiciones controladas.
- Evaluación comparativa de cuantizaciones: los scripts incluidos (`build_qat4_q8w.py`, `surgical_sweep.py`, `build_and_verify_final.py`) permiten reproducir el barrido de capas y verificar la fidelidad de los tensores frente a la cuantización QAT oficial.

## Benchmarks y rendimiento

Resultados medidos por el autor en H100 80GB HBM3 con llama.cpp b13526 compilado para `sm_90a`, caché KV en f16 y 4 slots de 256K:

| Configuracion | Tamano | PPL WikiText-2 (30x2048) | Carga / 1a peticion | Decode 1 flujo | Prefill 16K / Decode | Paralelo 3 vias (media/flujo) | Paralelo 4 vias (media/flujo) | Vision GPU | Rechazos held-out |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Stock Meta QAT INT4 (`sm_90a`) | 14,61 GiB | 6,1428 ± 0,086 | 7,3 s / 0,59 s | 255,7 t/s (24,1%) | no disponible | 279,7 t/s (111,4) | 227,7 t/s (67,2) | 1,07 s | 7/10 |
| QAT4 + LoRA dinamica (L0-L51) | 14,62 GiB | 6,3277 ± 0,089 | 5,8 s / 0,39 s | 157,9 t/s (13,0%) | no disponible | 220,8 t/s (87,3) | 257,5 t/s (80,0) | 2,27 s | 0/10 |
| Fusionado QAT4-Q8W (L0-L51) | 18,49 GiB | 6,3255 ± 0,089 | 6,0 s / 0,53 s | 168,3 t/s (13,7%) | no disponible | 229,6 t/s (95,0) | 244,3 t/s (76,3) | 2,07 s | 0/10 |
| Fusionado H100-QAT4-Q8W (L20-L38) | 16,03 GiB | 6,2522 ± 0,088 | 7,4 s / 0,55 s | 219,9 t/s (19,4%) | 2.960 t/s / 295,6 t/s | 244,7 t/s (102,7) | 256,6 t/s (76,6) | 1,64 s | 0/10 |

Datos adicionales reportados por el autor: 306,6 tokens/s (2.075 tokens en 7,51 s, 29,8% de aceptación DFlash-2) en ejecución de código con muestreo recomendado por Meta (temp=0,6, top_p=0,95, top_k=64); tool calling estructurado con `get_gpu_metrics` superado; visión GPU en 1,64 s superada. El barrido de bandas de capas sobre 10 puntos empíricos determinó que L20-L38 reduce la deriva de perplejidad un 41% frente a la ablación de todas las capas y acelera la decodificación un 39,3%. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 16,03 GiB de pesos en QAT4-Q8W; 37,7 GiB de VRAM totales en H100 con 4 slots de 256K, caché KV en f16, DFlash-2 y visión GPU; 47,4 GiB para 6 slots de 256K (1,57M de contexto).
- GPU recomendadas por el autor: NVIDIA H100 (80 GB HBM3), H200 (141 GB), B200 (180 GB), A100-80GB, L40S (48 GB), RTX PRO 6000 (96 GB) y RTX 5090 (32 GB).
- Cabe en GPU de consumo: sí, en RTX 5090 (32 GB) según la model card; el autor remite a una edición específica para iGPU de 24-32 GB (`g3ortega/Muse-Glimmer-1.5-30B-Abliterated-780M-GGUF`) para Radeon 780M.
- Opciones de despliegue: llama.cpp (compilación nativa `-DCMAKE_CUDA_ARCHITECTURES="90a"` para Hopper, que elimina ~55 s de texto y ~34 s de visión de JIT PTX), Modal y RunPod según los scripts incluidos; también es compatible con endpoints.
- Latencia y throughput: carga de 7,4 s y primera petición de 0,55 s en H100; decodificación de 219,9 tokens/s en un flujo; prefill de 16K a 2.960 tokens/s; 244,7 tokens/s de media con 3 vías paralelas y 256,6 tokens/s con 4 vías; visión GPU en 1,64 s.
- Ficheros complementarios necesarios: `dflash-Muse-Glimmer-1.5-30B-INT4-Q4_K.gguf` (1,75 GiB) y `mmproj-Muse-Glimmer-1.5-30B-INT4.gguf` (1,55 GiB), ambos de `meta-models/Muse-Glimmer-1.5-30B-GGUF`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Muse Glimmer 1.5 30B (stock Meta QAT INT4) | ~27,85B | 256K-1M | Apache 2.0 | GGUF | Referencia oficial; 7/10 rechazos held-out; PPL 6,1428; 255,7 t/s en H100 |
| Muse Glimmer 1.5 30B Abliterated H100-QAT4-Q8W (este) | ~27,85B | 256K-1M | Apache 2.0 | GGUF | 0/10 rechazos; PPL 6,2522; 219,9 t/s en H100; 16,03 GiB |
| Muse Glimmer 1.5 30B Abliterated 780M-GGUF | no disponible | no disponible | Apache 2.0 | GGUF | Edición para iGPU de 24-32 GB (Radeon 780M) del mismo autor |
| Muse Glimmer 1.5 30B (base sin cuantizar) | ~27,85B | 256K-1M | Apache 2.0 | no disponible | Modelo base referenciado como `meta-models/Muse-Glimmer-1.5-30B` |

No se dispone de modelos comparables de otros fabricantes en la información proporcionada, por lo que la comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- La ablación elimina la dirección de rechazo, lo que puede incrementar la probabilidad de respuestas dañinas o no filtradas en producción; debe evaluarse el impacto en seguridad antes de desplegar.
- La deriva de perplejidad frente al stock es de +0,1094 (6,2522 frente a 6,1428), lo que indica una pérdida de calidad medible aunque moderada.
- El modelo solo declara soporte de inglés; no hay evidencia de rendimiento multilingüe.
- Riesgo de alucinación no cuantificado en la información disponible; el modelo no incluye mecanismos de verificación de hechos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base es de Meta y la versión publicada es una modificación de terceros; conviene revisar las condiciones de la model card original antes de uso comercial.
- Los benchmarks son mediciones del autor en hardware concreto (H100, llama.cpp b13526, `sm_90a`); no hay resultados independientes ni comparaciones con MMLU, HumanEval o GSM8K.
- El rendimiento depende de la compilación nativa para `sm_90a`; en otras arquitecturas CUDA se pierde la ventaja de eliminación de JIT y puede haber latencias de arranque de decenas de segundos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validación comunitaria.
- Se requieren ficheros adicionales (borrador DFlash-2 y proyector de visión) para aprovechar la decodificación especulativa y la capacidad multimodal; sin ellos el modelo funciona solo como texto.

## Enlaces

- Hugging Face: https://huggingface.co/g3ortega/Muse-Glimmer-1.5-30B-Abliterated-H100-GGUF
- Edición para iGPU (Radeon 780M): https://huggingface.co/g3ortega/Muse-Glimmer-1.5-30B-Abliterated-780M-GGUF
- Modelo base GGUF de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
