# karwin7664/NemoChonk-Nano-95B-A7B-Preview-FITQ-4.0bpw

## Resumen

NemoChonk-Nano-95B-A7B-Preview-FITQ-4.0bpw es un checkpoint cuantizado del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, publicado por el usuario karwin7664 en Hugging Face. Se trata de una conversión automática realizada con FITQ 1.0 (Fewest-Instruction Trellis Quantization), un esquema de cuantización con trellis que reduce el tamaño de los pesos a 4,00 bits por peso (bpw), dejando el repositorio en 50,49 GB.

El modelo está pensado para ejecutarse en entornos con una ventana de VRAM de 64 GiB y KV cache en bf16, manteniendo una longitud de contexto objetivo de 128k. Su relevancia radica en que el formato `.fitq` es determinista y neutral respecto al hardware: el mismo archivo funciona en runtimes CUDA (`sm_70+`, `sm_80+`, `sm_89`, `sm_90`, `sm_100`, `sm_120`) y en Apple Metal sin reconversión por arquitectura, lo que facilita desplegar un MoE de 95B parámetros en GPUs de gama profesional y algunas consumer de gama alta.

La librería asociada es `fitq` y el pipeline es text-generation. La licencia heredada del modelo base es `mistral-5-ecosystem-open-weight-license` (categoría "other").

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (según nomenclatura del modelo base; detalles internos no disponibles) |
| Parametros totales | aproximadamente 95B (según nombre del modelo) |
| Parametros activos | aproximadamente 7B (según nombre del modelo) |
| Longitud de contexto | 128k (objetivo de cuantización) |
| Tipos de cuantizacion | FITQ 1.0, trellis quantization a 4,00 bpw |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | `.fitq` (nativo de FITQ 1.0) |

Tamaño del repositorio: 50,5 GB. Fecha de creación: 2026-12-18. Última actualización: 2026-12-28. Verificación de integridad: `fitq verify PASS` (SHA-256 disponible en `SHA256SUMS.txt`).

## Arquitectura y entrenamiento

El modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview` es un modelo de tipo Mixture of Experts con aproximadamente 95.000 millones de parámetros totales y unos 7.000 millones activos por token, según la nomenclatura del identificador. No se proporciona información detallada sobre número de capas, número de expertos, ratio de activación, mecanismo de atención (full, sliding window o lineal) ni sobre el dataset de entrenamiento o el proceso de alineamiento (RLHF, DPO u otros).

La capa de cuantización aplicada en este checkpoint es FITQ 1.0 (Fewest-Instruction Trellis Quantization), un esquema de cuantización trellis que comprime los pesos a 4,00 bits por peso con el objetivo de encajar el modelo en un presupuesto de 64 GiB de VRAM manteniendo 128k de contexto y KV en `bf16`. El autor indica que el formato es determinista y portable entre arquitecturas CUDA y Metal: la misma conversión sirve para Ampere (RTX 30, A100), Ada (RTX 40, L40S, RTX 6000 Ada), Hopper (H100, H200, GH200), Blackwell (B200, B300, RTX PRO 6000, RTX 50, DGX Spark), Volta (V100, Titan V) y Turing (T4, 2080 Ti, Quadro RTX 6000/8000). La cuantización se ejecutó en la pipeline "EPYC2 FITQ Model Factory" con el perfil `--quality fast` y la verificación de integridad (`fitq verify`) pasó correctamente.

## Capacidades

- Generación de texto en pipeline `text-generation`.
- Modelo de arquitectura MoE con aproximadamente 7B de parámetros activos, lo que reduce el coste computacional por token frente a un modelo denso de tamaño equivalente.
- Contexto objetivo de 128k tokens, adecuado para tareas con documentos extensos o diálogos largos.
- No se especifica en la información disponible soporte explícito de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- Capacidades multilingües: no están documentadas en este checkpoint; el modelo base declara idiomas "no disponibles" en los metadatos.

## Casos de uso

- Análisis de documentación técnica extensa: con 128k de contexto objetivo, el modelo permite ingerir manuales, informes o repositorios documentales completos y responder preguntas sobre ellos sin truncar información.
- Generación de texto de larga duración: útil para redacción de informes, resúmenes por capítulos o borradores extensos con coherencia a lo largo de muchas iteraciones.
- Soporte de chat en producción sobre hardware de gama profesional: al caber en 64 GiB de VRAM, se puede desplegar en una única H100, A100 de 80 GB o RTX 6000 Ada, simplificando la infraestructura frente a modelos MoE más grandes.
- Evaluación e investigación sobre cuantización: el checkpoint permite comparar la calidad de FITQ 4,00 bpw frente a otras cuantizaciones (GPTQ, AWQ, GGUF) del mismo modelo base en cargas reales.
- Despliegue en entornos heterogéneos: gracias a la naturaleza hardware-neutra del formato `.fitq`, puede ejecutarse con el mismo archivo en nodos con V100, A100, H100, RTX 40/50 o Apple Silicon (Metal), simplificando la gestión de artefactos.
- Procesamiento por lotes de textos largos: la combinación de MoE con pocos parámetros activos y contexto de 128k permite procesar volúmenes altos de documentos con menor coste de cómputo por token.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Presupuesto de VRAM objetivo declarado: 64 GiB con KV cache en `bf16`.
- Tamaño de pesos del checkpoint: 50,49 GB a 4,00 bpw.
- GPUs compatibles según el autor: NVIDIA Volta (`sm_70`), Ampere (`sm_80`/`sm_86`), Ada (`sm_89`), Hopper (`sm_90a`), Blackwell (`sm_100a`/`sm_103a`/`sm_120a`/`sm_121a`) y Apple Metal.
- Ejemplos concretos: A100 80 GB, H100 SXM5/PCIe/NVL, H200, GH200, RTX 6000 Ada, L40S, B200, B300, RTX PRO 6000, DGX Spark, V100, T4, RTX 2080 Ti.
- En GPUs consumer: modelos con 24 GB (RTX 4090, RTX 3090) o 16 GB (RTX 5080, RTX 4080) no alcanzan los 64 GiB de presupuesto objetivo; harían falta configuraciones multi-GPU o presupuestos de VRAM más reducidos (no descritos).
- Motores de inferencia indicados por el autor: CUDAXceed (hub unificado) y sus forks por arquitectura (AmpereXceed, VoltaXceed, TuringXceed, HopperXceed, AdaXceed, BlackwellXceed), además de la herramienta de cuantización fitq-Volta.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-FITQ-4.0bpw | ~95B totales / ~7B activos | 128k objetivo | FITQ 1.0 (4,00 bpw) | mistral-5-ecosystem-open-weight-license | Este checkpoint |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | ~95B totales / ~7B activos | no disponible | no disponible (modelo original) | mistral-5-ecosystem-open-weight-license | Modelo base sin cuantizar |
| Otras cuantizaciones del mismo modelo base | ~95B / ~7B | no disponible | no disponible | mistral-5-ecosystem-open-weight-license | No se han identificado checkpoints comparables en la información disponible |

No se dispone de información que permita comparar este checkpoint con modelos similares de otros fabricantes.

## Limitaciones y advertencias

- La cuantización a 4,00 bpw con perfil `--quality fast` introduce una pérdida de precisión frente al modelo base; no se publican evaluaciones que cuantifiquen esa degradación.
- Los metadatos del modelo base declaran idiomas "no disponibles", por lo que no hay garantía explícita de calidad multilingüe fuera del inglés.
- No se documenta soporte de tool calling, agentes ni razonamiento extendido; quienes necesiten estas funciones deben verificar manualmente su comportamiento antes de llevarlo a producción.
- La licencia es `mistral-5-ecosystem-open-weight-license` (categoría "other"), con términos completos en `LICENSE.md`. Es imprescindible revisar esas condiciones antes de cualquier uso comercial.
- El repositorio lo mantiene un autor individual (karwin7664) con 0 likes y 442 descargas, y el formato `.fitq` depende de un ecosistema de runtimes propio (CUDAXceed y forks); la sostenibilidad y el soporte a largo plazo de esta toolchain no están garantizados.
- Riesgo de alucinación: propio de un modelo de lenguaje de su tamaño; no hay datos de evaluación que lo acoten.
- No se publican resultados de benchmarks que permitan contrastar la calidad del checkpoint frente al original.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/NemoChonk-Nano-95B-A7B-Preview-FITQ-4.0bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: https://huggingface.co/karwin7664/NemoChonk-Nano-95B-A7B-Preview-FITQ-4.0bpw/blob/main/LICENSE.md
- Hub unificado CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Simulador y configuración GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Fork Ampere: https://github.com/wjsghk7664/AmpereXceed
- Fork Volta: https://github.com/wjsghk7664/VoltaXceed
- Fork Turing: https://github.com/wjsghk7664/TuringXceed
- Fork Hopper: https://github.com/wjsghk7664/HopperXceed
- Fork Ada: https://github.com/wjsghk7664/AdaXceed
- Fork Blackwell: https://github.com/wjsghk7664/BlackwellXceed
- Herramienta FITQ: https://github.com/wjsghk7664/fitq-Volta
- Especificación FITQ 1.0: https://github.com/Morrowmake/fitq/blob/main/FORMAT.md
- X (Twitter): https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
