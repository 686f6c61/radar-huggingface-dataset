# abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-Basalt

## Resumen

NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-Basalt es un pack cuantizado en formato Basalt v8 (EXL3 nativo de anchura mixta) del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, publicado por el usuario abliter8-ai dentro del ecosistema "euroKitty". El modelo base es un Mixture-of-Experts de Mistral (familia Mistral-5) con 95,2B parámetros totales y 6,7B activos, contexto nativo de 1M tokens y capacidad multimodal de imagen a texto mediante un codificador de visión Pixtral de 30 capas.

La relevancia de este pack radica en que reduce el peso en disco a 30,36-41,30 GiB (2,18-3,16 bpw) manteniendo las proyecciones densas en EXL3_K8..K14 sin expansión a MXFP8, e incluye un drafter MTP calibrado (nextn_depth=5) y el codificador de visión completo en BF16/F32. Está orientado a GPUs NVIDIA Blackwell (sm_120/sm_121) y declara entre 78 y 116 tok/s de decodificación en GPUs consumer Blackwell de 16-24 GiB y 84,8-110,5 tok/s en DGX Spark.

El pack incluye además "abliteration" (eliminación de rechazos) aplicable por petición sin duplicar pesos, y se distribuye bajo la licencia mistral-5-ecosystem-open-weight-license.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer, familia Mistral-5; formato de cuantización EXL3 de anchura mixta (Basalt v8) |
| Parametros totales | 95,2B (modelo base) |
| Parametros activos | 6,7B |
| Longitud de contexto | 1M tokens nativo |
| Tipos de cuantizacion | EXL3 nativo de anchura mixta (EXL3_K8..K14 en proyecciones densas/salida, trellis `mul1` en expertos enrutados); packs a 2,18 bpw, 3,02 bpw y 3,16 bpw; torre de visión en BF16/F32 (6-bit EXL3 en safetensors original) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como "other") |
| Formato de pesos | Basalt v8 (`.basalt`), single-file; safetensors EXL3 como origen de conversión |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts de la familia Mistral-5 con 95,2B parámetros totales y 6,7B activos, contexto nativo de 1M tokens y soporte multimodal mediante un codificador de visión Pixtral de 30 capas (186 tensores `v.*` en BF16/F32, 3,11 GiB). El pack añade un drafter MTP calibrado en BF16 (`s125`) con `nextn_depth = 5` (5 borradores completos) para decodificación especulativa, y mantiene las proyecciones densas en EXL3_K8..K14 nativo en lugar de expandirlas a MXFP8.

La cuantización emplea "routing-weighted, sensitivity-calibrated mixed-width EXL3": los expertos enrutados usan trellis `mul1` y las proyecciones densas/salida usan EXL3 nativo de anchura variable. El pack incluye adaptadores de abliteración aplicables por petición sin duplicar pesos (PEFT LoRA de 2,3 MB según la model card). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento en un modelo MoE de 95,2B totales / 6,7B activos.
- Capacidad multimodal de imagen a texto (pipeline `image-text-to-text`) mediante el codificador Pixtral de 30 capas, activable con `--vision dynamic` para entrada `image_url` en `/v1/chat/completions`.
- Contexto nativo de 1M tokens, con `PromptPath` de contexto largo no aliasado en el motor Basalt.
- Decodificación especulativa con MTP de 5 borradores (`--spec 6`) y drafter calibrado BF16 `s125` (128/128 bit-exact según la model card).
- Abliteración por petición mediante adaptadores PEFT LoRA sin duplicación de pesos.
- Soporte de cuantización KV en FP8 (`--kv fp8`).
- No se documentan en la información disponible capacidades de tool calling, agentes, audio ni modo de razonamiento explícito.

## Casos de uso

- Asistente multimodal local en estación de trabajo: con `--vision dynamic` el modelo acepta imágenes vía `image_url` y responde en texto, adecuado para análisis de capturas, documentos escaneados o diagramas en entornos con GPU Blackwell de 24 GiB o superiores.
- Procesamiento de documentos largos: el contexto nativo de 1M tokens permite resumir, extraer y razonar sobre contratos, informes o codebases completos en una sola pasada sin troceado agresivo.
- Despliegue en DGX Spark: con 84,8-110,5 tok/s de decodificación en un solo stream y footprint de 27,25-38,19 GiB en modo solo texto, es viable como servidor de inferencia personal o de equipo pequeño.
- Inferencia en GPU consumer Blackwell: los packs de 2,18-3,02 bpw caben en GPUs de 16-24 GiB (RTX 5060 Ti, 5070 Ti, 5080, 5090) con 78-116 tok/s, útil para prototipado local de aplicaciones de visión-lenguaje.
- Servicio con concurrencia moderada: la model card reporta escalado de concurrencia de 5,5x frente al fallback estándar (139,0 vs 25,2 en el caso medido), adecuado para equipos que comparten un único servidor.
- Evaluación de modelos abliterados: los adaptadores LoRA por petición permiten comparar comportamiento con y sin abliteración sobre el mismo pack sin duplicar pesos, útil en investigación de alineamiento y seguridad.
- Generación de código y razonamiento técnico: aunque no se documenta tool calling, el modelo base Mistral-5 de 95B es adecuado para tareas de generación y revisión de código en local con contexto largo.

## Benchmarks y rendimiento

La model card incluye mediciones de rendimiento de inferencia (no de calidad de tareas). Se reproducen los datos disponibles:

| Hardware | Motor y cuantizacion | Prefill (tok/s) | Decode solo C=1 (tok/s) | Escalado de concurrencia | Footprint residente |
|---|---|---:|---:|---|---|
| NVIDIA RTX PRO 6000 (96 GB) | TensorFold CUDA (3,16 / 3,02 / 2,18) | 8.070-8.438 (4K) | 277,1 (3,02 d=4) · 224,2 (3,16) · 203,5 (8b DFlash2) | 5,5x vs fallback (139,0 vs 25,2) | 31,0-41,5 GiB VRAM |
| 2x DGX Spark (128 GB, RoCEv2 TP=2) | Hyperflare b12x (2,18 / 3,16) | 5.62... (dato truncado en la información) | no disponible | no disponible | no disponible |
| DGX Spark (single) | Basalt v8 | no disponible | 84,8-110,5 | no disponible | 27,25-38,19 GiB (solo texto) |
| GPU consumer Blackwell 16-24 GiB | Basalt v8 | no disponible | 78-116 | no disponible | no disponible |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- GPU primaria obligatoria: NVIDIA Blackwell (sm_120 / sm_121), por ejemplo RTX 5060 Ti, 5070 Ti, 5080, 5090, RTX PRO 6000 o DGX Spark. Las tarjetas Ampere/Ada (sm_80, sm_86, sm_89) no están soportadas como GPU primaria.
- VRAM estimada: 27,25 GiB (2,18 bpw solo texto), 36,93 GiB (3,02 bpw solo texto) y 38,19 GiB (3,16 bpw solo texto); con visión activa, 30,36 / 40,04 / 41,30 GiB en disco incluyendo los 3,11 GiB de la torre Pixtral.
- Cabe en GPU consumer Blackwell de 16-24 GiB según la model card (78-116 tok/s), aunque el pack de 2,18 bpw ocupa 30,36 GiB con visión, por lo que en 16-24 GiB requerirá desactivar visión o usar configuraciones específicas no detalladas.
- Despliegue: motor Basalt (github.com/abliter8-ai/basalt, commit d801dcab6 o posterior), instalador euroKitty (`uv tool install --prerelease=allow --with hf-xet euroKitty && eurokitty install --engine basalt --yes`), con opciones `--vision dynamic|off`, `--kv fp8` y `--spec 6`.
- Throughput medido: 277,1 tok/s en RTX PRO 6000 (3,02 bpw, d=4), 84,8-110,5 tok/s en DGX Spark, 78-116 tok/s en GPUs consumer Blackwell de 16-24 GiB. Prefill de 8.070-8.438 tok/s a 4K en RTX PRO 6000.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Notas |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-Basalt (este pack) | 95,2B totales / 6,7B activos | 1M | EXL3 nativo de anchura mixta, Basalt v8, 2,18-3,16 bpw | mistral-5-ecosystem-open-weight-license | Requiere GPU Blackwell; incluye visión Pixtral y abliteración |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95,2B / 6,7B activos | 1M | Pesos sin cuantizar del autor original | mistral-5-ecosystem-open-weight-license | Modelo de referencia sin cuantizar |
| Packs Basalt MXFP4 de la comunidad | 95,2B / 6,7B activos | 1M | MXFP4, ~59 GB | según pack | Mayor tamaño en disco que los EXL3 nativos |
| Packs Basalt con expansión MXFP8 | 95,2B / 6,7B activos | 1M | MXFP8 expandido | según pack | Proyecciones densas expandidas, mayor footprint |

No se dispone de comparativas con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Requiere GPU NVIDIA Blackwell (sm_120/sm_121) como GPU primaria; Ampere y Ada no son compatibles, lo que restringe el despliegue a hardware reciente.
- El pack incluye abliteración (eliminación de rechazos), lo que puede degradar la seguridad y la adherencia a políticas en producción; debe evaluarse antes de uso comercial.
- El motor Basalt debe ser el commit d801dcab6 o posterior; versiones anteriores no soportan EXL3 de anchura mixta ni MTP de 5 borradores de Mistral-5.
- La licencia mistral-5-ecosystem-open-weight-license ("other") impone condiciones específicas de uso; no se detallan en la información disponible y deben revisarse antes de uso comercial.
- No se han publicado benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible; el rendimiento en tareas no está verificado de forma independiente.
- Riesgo de alucinación inherente a modelos de lenguaje; no se documentan tasas de alucinación medidas.
- Idiomas soportados no disponibles; no se confirma cobertura multilingüe más allá de la del modelo base.
- El tamaño del repo (233,8 GB) y los footprints de 30-41 GiB implican requisitos de almacenamiento y VRAM considerables; en GPUs de 16-24 GiB puede ser necesario desactivar visión.
- La información de benchmarks de 2x DGX Spark está truncada en la fuente, por lo que no se puede verificar el dato completo de prefill.

## Enlaces

- Hugging Face: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-Basalt
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Motor Basalt: https://github.com/abliter8-ai/basalt
- Instalador euroKitty: https://github.com/abliter8-ai/euroKitty
- Informe de resultados en hardware: https://artifacts.abliter8.ai/reports/nemochonk-nano-exl3-gsq-rco-results.html
