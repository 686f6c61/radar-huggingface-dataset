# karwin7664/AX-Muse-Glimmer-1.5-30B-NVFP4

## Resumen

AX-Muse-Glimmer-1.5-30B-NVFP4 es un repack en formato GGUF del checkpoint oficial QAT de Meta `meta-models/Muse-Glimmer-1.5-30B-NVFP4`, publicado por el usuario karwin7664. Se trata de un volcado sin pérdida (bit-exact) que conserva los pesos y escalas (`weight_scale`, `weight_scale_2`) del modelo original en cuantización NVFP4 pura, con un tamaño de archivo de aproximadamente 14,61 GiB y unos 13,89 GiB de VRAM activa cuando los embeddings residen en RAM del host.

El modelo está orientado a GPUs Ada Lovelace (`sm_89`), como la RTX 4090 de 24 GB, la RTX 4080 de 16 GB en Linux, la RTX 6000 Ada y la L40S, mediante el runtime AdaXceed-Dense (`adx`), y mantiene compatibilidad con BlackwellXceed-Dense (`sm_120`) y CUDAXceed. Su relevancia radica en ofrecer la precisión QAT original sin re-cuantización VTQ en las capas FFN, lo que permite ejecutar un modelo de ~27,85 mil millones de parámetros en GPUs de consumo de 24 GB a pleno rendimiento de prefill FP8 (`F16Block128`, 660,6 TFLOPS en Ada).

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no incluye pipeline declarado ni idiomas especificados en los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo denso, segun tag `adaxceed-dense`) |
| Parametros totales | 27.854.794.814 (~27,85 B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (valor usado en los ejemplos de la model card) |
| Tipos de cuantizacion | NVFP4 puro (4,50 bpw); el repo hermano ofrece NVFP4 + VTQ_T3P5 |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | GGUF (repack del checkpoint NVFP4 de Meta) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base (transformer, MoE, híbrido, etc.), por lo que este dato no está disponible. Los tags indican que se trata de un modelo denso (`adaxceed-dense`) y que el checkpoint original de Meta fue entrenado con QAT (Quantization-Aware Training) en precisión NVFP4.

El repositorio no aporta información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La innovación técnica destacable es el propio repack: un volcado GGUF 100 % bit-exact de los pesos y escalas del checkpoint QAT de Meta, sin re-cuantización adicional en las capas FFN, pensado para ejecutarse con el runtime AdaXceed-Dense y con soporte de decodificación especulativa DFlash-2 (drafter de 1,42 GiB) y proyector de visión (1,61 GiB), ambos reutilizables desde el repositorio hermano `karwin7664/BX-Muse-Glimmer-1.5-30B-Win16G-NVFP4-VTQ`.

## Capacidades

- Generación de texto autoregresiva en GGUF con el runtime `adx dense`.
- Generación de código: los ejemplos de la model card muestran prompts de implementación en C++20 (búsqueda binaria).
- Capacidad de visión: el repositorio referencia un proyector de visión (`muse_glimmer_1_5_vision_qat_mxfp8_nvfp4.gguf`) reutilizable desde el repo hermano, lo que indica soporte multimodal.
- Decodificación especulativa sin pérdida con DFlash-2 (`T=0.0` y `T=0.7` según la model card).
- Contexto de hasta 32.768 tokens en los ejemplos proporcionados.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- Soporte de tool calling, agentes, modo thinking o multilingüismo: no disponible en la información proporcionada.

## Casos de uso

- Generación de código en local: ejecutar el modelo en una RTX 4090 de 24 GB con `adx dense run --ctx 32768` para tareas de programación (por ejemplo, implementar algoritmos en C++20), aprovechando que los ~13,89 GiB de VRAM activa dejan margen para el contexto.
- Asistente de programación con decodificación especulativa: combinar el modelo con el drafter DFlash-2 para reducir la latencia de generación en flujos interactivos de autocompletado o revisión de código.
- Procesamiento de documentos largos: usar la ventana de 32.768 tokens para resumir, extraer información o responder preguntas sobre contratos, informes o documentación técnica en una sola pasada.
- Análisis de imágenes en local: cargar el proyector de visión reutilizado del repo hermano para tareas de descripción de imágenes o extracción de información de capturas y diagramas, sin salir del entorno local.
- Despliegue en servidores con GPU Ada profesionales: ejecutar el modelo en L40S o RTX 6000 Ada con el runtime AdaXceed-Dense para servir inferencia a través de endpoints compatibles.
- Evaluación de precisión QAT frente a cuantizaciones agresivas: usar este checkpoint NVFP4 puro como referencia bit-exact para comparar calidad frente a la variante NVFP4 + VTQ_T3P5 en tareas concretas.
- Prototipado en Linux con GPU de 16 GB: la model card indica compatibilidad con RTX 4080 de 16 GB en Linux, lo que permite probar el modelo en equipos de consumo con menos VRAM que una 4090.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo menciona un dato de rendimiento del runtime: 660,6 TFLOPS de prefill FP8 `F16Block128` en Ada Lovelace.

## Requisitos de hardware

- VRAM estimada: ~13,89 GiB de VRAM activa con embeddings residentes en RAM del host; archivo GGUF de ~14,61 GiB.
- GPUs recomendadas: RTX 4090 24 GB, RTX 5090, RTX 4080 16 GB (Linux), RTX 6000 Ada, L40S; compatible también con Blackwell (`sm_120`).
- Cabe en GPU de consumo: sí, en RTX 4090 de 24 GB a plena VRAM y en RTX 4080 de 16 GB bajo Linux.
- Opciones de despliegue: runtime AdaXceed-Dense (`adx dense run`), BlackwellXceed-Dense y CUDAXceed; no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; la model card solo cita 660,6 TFLOPS de prefill FP8 en Ada y el uso opcional de decodificación especulativa DFlash-2 para acelerar la generación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AX-Muse-Glimmer-1.5-30B-NVFP4 (este) | ~27,85 B | 32.768 | NVFP4 puro (4,50 bpw) | other | GGUF, runtime `adx` |
| BX-Muse-Glimmer-1.5-30B-Win16G-NVFP4-VTQ | ~27,85 B (mismo base) | no disponible | NVFP4 + VTQ_T3P5 (12,50 GiB) | other | GGUF, orientado a Windows 16 GB |
| meta-models/Muse-Glimmer-1.5-30B-NVFP4 | ~27,85 B | no disponible | NVFP4 QAT oficial | other | checkpoint original de Meta |

No se dispone de datos de benchmarks para establecer comparaciones de rendimiento entre estas variantes.

## Limitaciones y advertencias

- Licencia "other": no se detallan los términos; es necesario revisar el texto completo de la licencia antes de cualquier uso comercial.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día (23 de diciembre de 2026), por lo que no hay validación comunitaria de su funcionamiento.
- El modelo depende de runtimes específicos (AdaXceed-Dense, BlackwellXceed-Dense, CUDAXceed) y no se indica compatibilidad con herramientas estándar como llama.cpp, vLLM u Ollama.
- Los sidecars necesarios (drafter DFlash-2 y proyector de visión) no están incluidos y deben descargarse del repositorio hermano `BX-Muse-Glimmer-1.5-30B-Win16G-NVFP4-VTQ`.
- No se especifican idiomas soportados, sesgos conocidos ni tasas de alucinación.
- La ventana de contexto de 32.768 tokens es la empleada en los ejemplos de la model card; no se confirma si es el máximo del modelo base.
- El requisito de GPU Ada (`sm_89`) o Blackwell (`sm_120`) excluye hardware anterior (Ampere, Turing).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/karwin7664/AX-Muse-Glimmer-1.5-30B-NVFP4
- Repositorio hermano con sidecars (drafter DFlash-2 y proyector de visión): https://huggingface.co/karwin7664/BX-Muse-Glimmer-1.5-30B-Win16G-NVFP4-VTQ
- Modelo base oficial de Meta: `meta-models/Muse-Glimmer-1.5-30B-NVFP4` (referenciado en los metadatos del Hub; no se proporciona URL directa)
