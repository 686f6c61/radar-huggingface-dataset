# karwin7664/AX-Muse-Glimmer-1.5-30B-NVFP4

## Resumen

AX-Muse-Glimmer-1.5-30B-NVFP4 es un repack GGUF sin pérdida (bit-exact) de los pesos QAT oficiales de Meta `meta-models/Muse-Glimmer-1.5-30B-NVFP4`, publicado por el usuario `karwin7664`. El checkpoint mantiene la cuantización NVFP4 original (4,50 bpw) y contabiliza 27.854.794.814 parámetros en los metadatos del Hub, con un tamaño de repositorio de 15,7 GB.

El objetivo del release es ofrecer una ruta de ejecución a plena velocidad nativa en GPUs Ada Lovelace (`sm_89`, como la RTX 4090 de 24 GB o la RTX 4080 de 16 GB en Linux) mediante el motor AdaXceed-Dense, con compatibilidad declarada con las variantes Blackwell (`sm_120`) y el hub unificado CUDAXceed. Frente a otro checkpoint del mismo autor (`BX-Muse-Glimmer-1.5-30B-Win16G-NVFP4-VTQ`), esta versión elimina la re-cuantización VTQ de las capas FFN y mantiene la calidad QAT completa.

Es relevante ahora porque combina un modelo denso de unos 30B parámetros con un formato de pesos de 4 bits pensado para Tensor Cores de última generación, lo que permite inferencia con contexto de 32.768 tokens dentro de una GPU de consumo de 24 GB. La model card cifra el archivo principal en unos 14,61 GiB y el uso activo de VRAM en unos 13,89 GiB si los embeddings residen en RAM del host.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (tag `adaxceed-dense`; sin detalles de capas publicados) |
| Parametros totales | 27.854.794.814 (según metadatos del Hub) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (valor usado en los ejemplos de la model card) |
| Tipos de cuantizacion | NVFP4 (4,50 bpw); cuantización QAT oficial de 4 bits; sidecars: MXFP8/NVFP4 para el proyector de visión y NVFP4 para el drafter DFlash-2 |
| Idiomas soportados | No disponible |
| Licencia | Other (etiqueta `license: other`; sin texto de licencia detallado en la información disponible) |
| Formato de pesos | GGUF (con etiquetas NVFP4 y GGUF; el repo ocupa 15,7 GB) |

## Arquitectura y entrenamiento

La información disponible identifica el modelo como denso (etiqueta `adaxceed-dense`), derivado del checkpoint QAT oficial `meta-models/Muse-Glimmer-1.5-30B-NVFP4` de Meta. Este repositorio no re-entrena ni re-cuantiza: empaqueta los pesos y las escalas (`weight_scale`, `weight_scale_2`) del checkpoint QAT en GGUF con correspondencia bit a bit, de modo que el formato resultante conserva exactamente los valores numéricos del original. No se publican detalles sobre número de capas, dimensión de atención, tamaño del diccionario ni composición del dataset de entrenamiento.

Como innovaciones operativas, la model card destaca tres elementos. Primero, una ruta de prefill "full-rate" sobre Ada con formato FP8 `F16Block128`, que el autor cifra en 660,6 TFLOPS. Segundo, decodificación especulativa opcional con un drafter DFlash-2 (`muse_glimmer_1_5_30b_dflash2_nvfp4.gguf`, 1,42 GiB), descrita como sin pérdida para temperaturas T=0.0 y T=0.7. Tercero, una ruta de cuantización "NVFP4 -> FP8 QMMA bridge" en la variante AdaXceed para GPUs Ada que no ejecutan NVFP4 de forma nativa. No hay datos sobre si el modelo base recibió RLHF o DPO.

## Capacidades

- Generación de texto autoregresiva con contexto de 32.768 tokens.
- Razonamiento y generación de código: la model card incluye ejemplos con prompts del tipo "Write a C++20 binary search".
- Capacidades multimodales (visión): el ecosistema requiere un proyector de visión separado (`muse_glimmer_1_5_vision_qat_mxfp8_nvfp4.gguf`, 1,61 GiB), lo que indica soporte VLM, aunque no se detallan tareas concretas.
- Decodificación especulativa opcional mediante drafter DFlash-2, con soporte declarado sin pérdida en T=0.0 y T=0.7.
- Ejecución en GPUs NVIDIA Ada Lovelace (`sm_89`), Blackwell (`sm_100a/103a/120a/121a`) y Hopper (`sm_90a`, mediante la rama W4A8-FP8).
- Compatibilidad con motores de la familia Xceed (CUDAXceed, AdaXceed-Dense, BlackwellXceed-Dense, HopperXceed-Dense y variantes MoE), además de la etiqueta `endpoints_compatible` del Hub.
- No se documenta soporte de tool calling, function calling, modo de razonamiento explícito (etiquetas think), audio ni agentes multi-paso.

## Casos de uso

- Asistente de código local en una estación de trabajo con RTX 4090 de 24 GB: el checkpoint cabe con unos 13,89 GiB de VRAM activa y permite generar código en un ciclo de retroalimentación corto; la decodificación especulativa con DFlash-2 reduce la latencia por token en flujos interactivos.
- Generación de código en pipelines de CI/CD: al ser un modelo de 30B denso con cuantización de 4 bits, se puede ejecutar en un único nodo con GPU de consumo para revisión automatizada de parches, generación de pruebas o documentación técnica, sin depender de API externas.
- Procesamiento de documentos largos en local: la ventana de 32.768 tokens permite resumir informes, contratos o registros de incidencias de decenas de miles de tokens en una sola pasada, útil para entornos con requisitos de privacidad.
- Análisis de capturas de pantalla o diagramas: con el proyector de visión de 1,61 GiB, el modelo puede gestionar tareas VLM sobre una GPU de 24 GB siempre que la memoria restante cubra el proyector y el KV cache.
- Investigación en cuantización: el repositorio sirve como referencia verificada (repack bit-exact) para comparar el rendimiento de NVFP4 QAT frente a otras cuantizaciones de 4 bits sobre el mismo modelo base.
- Inferencia en entornos sin acceso a formatos propietarios: el GGUF generado se ejecuta en los motores Xceed sin convertir pesos, lo que simplifica el despliegue en clústeres heterogéneos con GPUs Ada, Hopper y Blackwell.
- Pruebas de decodificación especulativa: el par modelo + drafter DFlash-2 permite medir el impacto del speculative decoding en comparativa de throughput sobre hardware Ada sin sacrificar calidad a T=0.0.

## Benchmarks y rendimiento

La información disponible indica un dato de rendimiento del prefill FP8 `F16Block128` sobre Ada: 660,6 TFLOPS. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

| Metric | Valor | Nota |
|---|---|---|
| Prefill FP8 F16Block128 (Ada) | 660,6 TFLOPS | Cifra declarada en la model card |
| Latencia de decodificación | No disponible | |
| Throughput de generación | No disponible | |
| Benchmarks de calidad | No disponible | |

## Requisitos de hardware

- VRAM estimada: unos 13,89 GiB activos según la model card, con los embeddings residiendo en RAM del host; el autor la asocia a GPUs de 24 GB o más, y a GPUs de 16 GB en Linux.
- Tamaño del archivo principal: aproximadamente 14,61 GiB; el repositorio completo ocupa 15,7 GB.
- Sidecars opcionales: drafter DFlash-2 de 1,42 GiB (decodificación especulativa) y proyector de visión de 1,61 GiB (funcionalidad VLM), ambos reutilizables desde el repositorio `BX-Muse-Glimmer-1.5-30B-Win16G-NVFP4-VTQ`.
- GPUs objetivo declaradas: Ada Lovelace `sm_89` (RTX 4090 24 GB, RTX 4080 16 GB Linux, RTX 6000 Ada, L40S); compatibles Blackwell `sm_120` y Hopper `sm_90a`.
- Cabe en GPU de consumo: sí, en RTX 4090 de 24 GB de forma holgada y en RTX 4080 de 16 GB en Linux, según la model card.
- Motores de despliegue: CUDAXceed (hub principal, `sm_61..sm_121a`), AdaXceed-Dense, AdaXceed (con puente NVFP4 -> FP8 QMMA), HopperXceed-Dense/HopperXceed, BlackwellXceed-Dense/BlackwellXceed.
- Latencia y throughput: no disponibles (solo el dato de 660,6 TFLOPS de prefill).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AX-Muse-Glimmer-1.5-30B-NVFP4 (este) | 27.854.794.814 | 32.768 tokens (ejemplos de la card) | NVFP4 4,50 bpw, GGUF | Other | Hugging Face, motores Xceed |
| BX-Muse-Glimmer-1.5-30B-Win16G-NVFP4-VTQ | Derivado del mismo base de 30B | No disponible | NVFP4 + VTQ_T3P5, 12,50 GiB | Other (misma familia) | Hugging Face, orientado a Windows 16 GB WDDM |
| meta-models/Muse-Glimmer-1.5-30B-NVFP4 | 30B (nombre del modelo) | No disponible | NVFP4 QAT oficial | No disponible | Hugging Face (checkpoint base) |

No se dispone de datos de modelos comparables de otros fabricantes con resultados de benchmarks en la información proporcionada.

## Limitaciones y advertencias

- La licencia figura como "other" sin texto detallado en la información disponible; es imprescindible consultar la licencia del repositorio base de Meta antes de cualquier uso comercial o redistribución.
- No se publica información sobre idiomas soportados ni sobre sesgos conocidos; el comportamiento multilingüe o cultural del modelo base no está documentado en esta ficha.
- El formato NVFP4 y la etiqueta GGUF de este repositorio parecen orientados a los motores Xceed propios (CUDAXceed, AdaXceed y variantes); la compatibilidad con runners GGUF estándar (llama.cpp, Ollama) no está confirmada en la información disponible.
- La cuantización de 4 bits introduce degradación potencial frente al modelo en precisión completa, aunque el autor afirma que el repack es bit-exact respecto al checkpoint QAT oficial y sin re-cuantización VTQ en las capas FFN.
- Las funcionalidades de visión y decodificación especulativa requieren archivos sidecar adicionales; sin ellos, esas capacidades no están disponibles.
- El destacado de rendimiento (660,6 TFLOPS de prefill FP8 en Ada) es una cifra declarada por el autor y no está verificada de forma independiente en la información disponible.
- El factor de contexto de 32.768 tokens se deduce de los ejemplos de uso de la model card; no hay confirmación explícita de la ventana máxima configurable.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/karwin7664/AX-Muse-Glimmer-1.5-30B-NVFP4
- Hub unificado CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Simulador y configuración de GPU CUDAXceed: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks de CUDAXceed: https://github.com/wjsghk7664/CUDAXceed/discussions
- AdaXceed-Dense (principal, `sm_89`): https://github.com/wjsghk7664/AdaXceed-Dense
- AdaXceed (`sm_89`, MoE + Dense, puente NVFP4 -> FP8): https://github.com/wjsghk7664/AdaXceed
- HopperXceed-Dense (`sm_90a`): https://github.com/wjsghk7664/HopperXceed-Dense
- HopperXceed: https://github.com/wjsghk7664/HopperXceed
- BlackwellXceed-Dense (`sm_100a/103a/120a/121a`): https://github.com/wjsghk7664/BlackwellXceed-Dense
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Cuenta en X (Twitter): https://x.com/CudaXceed
- Repositorio hermano con sidecars reutilizables (drafter y proyector de visión): https://huggingface.co/karwin7664/BX-Muse-Glimmer-1.5-30B-Win16G-NVFP4-VTQ
- Checkpoint base oficial: meta-models/Muse-Glimmer-1.5-30B-NVFP4 (accesible desde los metadatos del Hub)
