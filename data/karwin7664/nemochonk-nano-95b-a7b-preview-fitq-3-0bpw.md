# karwin7664/NemoChonk-Nano-95B-A7B-Preview-FITQ-3.0bpw

## Resumen

NemoChonk-Nano-95B-A7B-Preview-FITQ-3.0bpw es un checkpoint cuantizado en formato FITQ 1.0 (Fewest-Instruction Trellis Quantization) del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, publicado por el usuario karwin7664 en Hugging Face. Se trata de una derivación de cuantización (base_model_relation: quantized) orientada a hacer viable la inferencia de un modelo de aproximadamente 95.000 millones de parámetros en un presupuesto de 48 GiB de VRAM mediante un bitrate efectivo de 3,00 bits por peso (bpw) y un tamaño en disco de 38,68 GB.

El interés del checkpoint reside en su formato: FITQ 1.0 es un formato hardware-neutral (archivo .fitq) que, según la documentación del autor, se ejecuta sin reconversión específica por arquitectura en CUDA sm_70+, sm_80+, sm_86, sm_89, sm_90, sm_100, sm_120 y Apple Metal. El modelo está pensado para ejecutarse con el ecosistema CUDAXceed (hub unificado) o sus forks por arquitectura (AmpereXceed, AdaXceed, HopperXceed, BlackwellXceed, VoltaXceed, TuringXceed), más la herramienta de cuantización fitq-Volta.

El checkpoint se publicó el 18 de diciembre de 2026, se actualizó el 28 de diciembre de 2026, cuenta con 444 descargas y 0 likes, y hereda la licencia mistral-5-ecosystem-open-weight-license del modelo base. La model card está mayoritariamente centrada en el formato de cuantización y el ecosistema de ejecución, y no detalla arquitectura interna, datos de entrenamiento ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivado cuantizado de mistralai/NemoChonk-Nano-95B-A7B-Preview; arquitectura interna del base no detallada en la model card (el nombre "A7B" sugiere aproximadamente 7.000 millones de parámetros activos, no confirmado) |
| Parametros totales | Aproximadamente 95.000 millones (según el nombre del modelo); cifra exacta no disponible |
| Parametros activos | Aproximadamente 7.000 millones (inferido del sufijo "A7B"; no confirmado en la model card) |
| Longitud de contexto | 128k tokens (presupuesto de conversión declarado) |
| Tipos de cuantizacion | FITQ 1.0 / FITQ-128 trellis quantization, 3,00 bpw efectivos; KV en bf16 |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (heredada del modelo base; licencia "other" en metadatos) |
| Formato de pesos | FITQ 1.0 (.fitq), archivo hardware-neutral; repositorio de 38,7 GB |
| Biblioteca | fitq |
| Etiquetas | fitq, nemochonk, quantized, trellis-quantization, portable, 48gb, tensorfold, text-generation |
| Pipeline | text-generation |
| Verificación de integridad | fitq verify PASS (SHA-256: 7e0db43eb1545febbc11db1e...; listado completo en SHA256SUMS.txt) |
| Fecha de publicación | 2026-12-18 05:20:43 UTC |
| Fecha de actualización | 2026-12-28 12:46:39 UTC |
| Descargas / likes | 444 descargas / 0 likes |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview. El sufijo "95B-A7B" sugiere un modelo de mezcla de expertos (MoE) de aproximadamente 95.000 millones de parámetros totales con unos 7.000 millones activos por token, pero esta interpretación no está confirmada en la información disponible. Tampoco se detallan la composición del dataset de entrenamiento, el número de tokens empleados ni si hubo fases de RLHF, DPO o similares.

Lo que sí documenta la model card es el proceso de cuantización: el checkpoint se convirtió automáticamente en la EPYC2 FITQ Model Factory al formato FITQ 1.0 (Fewest-Instruction Trellis Quantization), un formato de cuantización en trellis. La conversión se realizó con presupuesto de 48 GiB de VRAM, KV en bf16, contexto objetivo de 128k y perfil --quality fast, alcanzando 3,00 bpw efectivos y 38,68 GB de tamaño. Según la especificación FITQ 1.0 referenciada, los checkpoints .fitq son deterministas y hardware-neutral: el mismo archivo se ejecuta en runtimes CUDA sm_80, sm_86, sm_89, sm_90, sm_100 y sm_120, así como en Apple Metal, sin reconversión específica por arquitectura; solo el presupuesto de VRAM, el contexto y el dtype de KV determinan la asignación de cuantización.

## Capacidades

- Generación de texto en inglés y otros idiomas: el pipeline declarado es text-generation, pero los idiomas soportados no están documentados.
- Razonamiento, código y matemáticas: no hay documentación específica en la model card sobre estas capacidades; dependen del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, cuyas capacidades no se detallan aquí.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (campo de idiomas vacío en los metadatos).
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Ejecución portátil entre arquitecturas: el formato .fitq permite usar el mismo checkpoint en GPU NVIDIA Volta, Turing, Ampere, Ada, Hopper y Blackwell, así como en Apple Metal, siempre que se respete el presupuesto de 48 GiB de VRAM.
- Contexto largo de hasta 128k tokens a 3,00 bpw con KV en bf16, según el resumen de conversión.

## Casos de uso

- Inferencia de un modelo de aproximadamente 95B en una GPU de 48 GiB: el formato FITQ de 3,00 bpw reduce el peso en disco a 38,68 GB, de modo que un solo acelerador con 48 GiB (por ejemplo, A100 de 80 GB, L40S de 48 GB o RTX PRO 6000 de 48 GB) puede alojar el modelo con KV en bf16 y contexto de hasta 128k; es el caso de uso principal declarado en la model card.
- Despliegue en flotas heterogéneas: al ser un checkpoint hardware-neutral, el mismo archivo .fitq sirve para nodos con Ampere (A100), Ada (L40S, RTX 40), Hopper (H100/H200) y Blackwell (B200, RTX 50) sin reconvertir, lo que simplifica la gestión de artefactos en clústeres mixtos.
- Procesamiento de documentos largos: con 128k de contexto en KV bf16, el modelo puede resumir, extraer información o responder preguntas sobre contratos, informes o expedientes extensos en una sola pasada, siempre que la calidad del modelo base a 3,00 bpw sea aceptable.
- Prototipado de aplicaciones de generación de texto: las 444 descargas y el ecosistema CUDAXceed (hub y forks por arquitectura: AmpereXceed, AdaXceed, HopperXceed, BlackwellXceed, VoltaXceed, TuringXceed) facilitan pruebas locales en una sola GPU antes de escalar.
- Evaluación comparativa de cuantización: el checkpoint es útil para investigar la degradación de calidad entre el modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview y su versión a 3,00 bpw, dado que la conversión verificó integridad (fitq verify PASS).
- Ejecución en GPUs legacy Volta (V100 / Titan V) o Turing (T4, 2080 Ti) mediante VoltaXceed y TuringXceed: permite aprovechar hardware antiguo con el mismo artefacto .fitq, aunque el presupuesto de 48 GiB de VRAM exigirá repartir el modelo entre varias tarjetas o reducir contexto.
- Integración con Apple Silicon vía Metal: la portabilidad declarada a Metal permite trabajar con el checkpoint en equipos Mac con memoria unificada, fuera del ecosistema CUDA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: 48 GiB para el presupuesto de conversión declarado, con KV en bf16 y contexto objetivo de 128k; el archivo .fitq ocupa 38,68 GB en disco.
- GPU recomendadas (según el ecosistema CUDAXceed documentado):
  - Blackwell: B200, B300 Ultra, RTX PRO 6000, RTX 50, DGX Spark (sm_100a/103a/120a/121a).
  - Hopper: H100 SXM5, H100 PCIe, H100 NVL, H200, GH200 (sm_90a).
  - Ada Lovelace: RTX 40, L40S, RTX 6000 Ada (sm_89).
  - Ampere: A100, CMP 170HX, RTX 30 (sm_80/86).
  - Legacy: V100, Titan V (sm_70) y T4, 2080 Ti, Quadro RTX 6000/8000 (sm_75), mediante VoltaXceed y TuringXceed.
- GPU de consumo: con 48 GiB de requisito, las tarjetas consumer de 24 GB (RTX 4090, RTX 5090) no caben en una sola unidad; sería necesario repartir el modelo entre varias o reducir drásticamente el contexto. Las RTX PRO 6000 (48 GB) y DGX Spark están dentro del ecosistema Blackwell.
- Opciones de despliegue: el checker no funciona con vLLM, llama.cpp, Ollama ni TGI; requiere el formato FITQ 1.0 y los runtimes del ecosistema CUDAXceed (hub unificado o forks AmpereXceed, AdaXceed, HopperXceed, BlackwellXceed, VoltaXceed, TuringXceed) o Metal. La herramienta fitq-Volta contiene el cuantizador y verificador FITQ 1.0 / FITQ-128.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-FITQ-3.0bpw (esta ficha) | ~95B totales / ~7B activos (inferido) | 128k | FITQ .fitq, 3,00 bpw, 38,68 GB | mistral-5-ecosystem-open-weight-license | Hugging Face, 444 descargas | Sin benchmarks publicados |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base, sin cuantizar) | ~95B totales / ~7B activos (inferido) | no disponible | Safetensors (probable, no confirmado) | mistral-5-ecosystem-open-weight-license | Hugging Face | Sin benchmarks en la información disponible |
| Modelos cuantizados GGUF / AWQ / GPTQ de tamaño similar | no disponible | no disponible | GGUF, AWQ, GPTQ | variable | amplia | no disponible |

No hay datos suficientes en la información proporcionada para comparar el rendimiento con alternativas concretas; la única referencia directa es el modelo base sin cuantizar.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al no describirse el dataset de entrenamiento del modelo base, no es posible evaluar sesgos.
- Riesgo de alucinación: no cuantificado; el uso de 3,00 bpw con perfil --quality fast implica una compresión agresiva que puede degradar la fidelidad respecto al modelo base, aunque no se aportan mediciones.
- Limitaciones de contexto o idioma: el campo de idiomas está vacío en los metadatos; los 128k de contexto corresponden al presupuesto de conversión de la cuantización, no necesariamente a la ventana efectiva del modelo base.
- Restricciones de licencia: la licencia mistral-5-ecosystem-open-weight-license (marcada como "other" en metadatos) condiciona el uso comercial del modelo base y de sus derivados; es imprescindible revisar LICENSE.md antes de cualquier despliegue en producción.
- Dependencia del ecosistema de ejecución: el formato .fitq no es compatible con vLLM, llama.cpp, Ollama ni TGI; requiere CUDAXceed o sus forks y, para la mayoría de GPUs, compilaciones específicas por arquitectura. Esto limita la portabilidad real a una sola biblioteca.
- Presupuesto de 48 GiB: el modelo no cabe en GPUs consumer de 24 GB sin reparto o reducción de contexto.
- Modelo en estado Preview: el nombre del base indica "Preview", por lo que puede haber cambios en la versión definitiva.
- Baja adopción: 0 likes y 444 descargas; faltan benchmarks independientes y validación externa de calidad.
- Repositorio con documentación mayoritariamente en coreano, chino y japonés en los enlaces del ecosistema, lo que puede dificultar el soporte en inglés o castellano.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/karwin7664/NemoChonk-Nano-95B-A7B-Preview-FITQ-3.0bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- CUDAXceed (hub unificado): https://github.com/wjsghk7664/CUDAXceed
- Simulador y configuración interactiva de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks de CUDAXceed: https://github.com/wjsghk7664/CUDAXceed/discussions
- Forks por arquitectura: https://github.com/wjsghk7664/AmpereXceed, https://github.com/wjsghk7664/VoltaXceed, https://github.com/wjsghk7664/TuringXceed, https://github.com/wjsghk7664/HopperXceed, https://github.com/wjsghk7664/AdaXceed, https://github.com/wjsghk7664/BlackwellXceed
- Herramienta de cuantización fitq-Volta: https://github.com/wjsghk7664/fitq-Volta
- Especificación FITQ 1.0: https://github.com/Morrowmake/fitq/blob/main/FORMAT.md
- X (Twitter) del proyecto: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
- Licencia: LICENSE.md dentro del repositorio del checkpoint
- Integridad: SHA256SUMS.txt dentro del repositorio del checkpoint
