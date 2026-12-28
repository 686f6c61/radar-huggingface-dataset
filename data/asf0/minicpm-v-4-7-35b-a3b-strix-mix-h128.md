# asf0/MiniCPM-V-4.7-35B-A3B-Strix-Mix-H128

## Resumen
MiniCPM-V-4.7-35B-A3B-Strix-Mix-H128 es una cuantización exclusiva para AMD Strix Halo (`gfx1151`) del modelo multimodal `openbmb/MiniCPM-V-4.7`, publicada por el usuario asf0. Se trata de un modelo MoE de 35B de parámetros totales con 3B activos (indicado por el sufijo 35B-A3B), orientado a tareas de imagen-texto-a-texto, que combina expertos enrutados cuantizados con rotación Hadamard-128 y una capa densa superpuesta en W8-g32, manteniendo el codificador de visión en BF16 intacto.

El modelo resuelve el problema de ejecutar un modelo multimodal de gran tamaño en placas con memoria unificada y GPU integrada AMD Strix Halo, mediante kernels LUT16 y W8 específicos del stack `libstrix`. El repositorio ocupa 23,9 GB en disco, y el autor reporta verificación en `strix-vllm` con KL-divergence frente a BF16 y una prueba pareada de GSM8K.

Su relevancia actual es que permite despliegue local de un modelo multimodal MoE en hardware AMD con NPU XDNA2, aprovechando kernels personalizados y decodificación especulativa DSpark, aunque con dependencia estricta del ecosistema `libstrix`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (transformer con expertos enrutados) según tags; detalles no disponibles |
| Parametros totales | 35B (según nombre del modelo) |
| Parametros activos | 3B (según nombre del modelo, sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | LUT16-g32 en expertos enrutados; W8-g32+H128 en capa densa; W8 en 3 capas MoE outlier; codificador de visión en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (tamaño del repo: 23,9 GB) |

## Arquitectura y entrenamiento
La variante se construye a partir de `openbmb/MiniCPM-V-4.7` mediante cuantización con rotación Hadamard-128 sobre los expertos enrutados en formato LUT16-g32, tres capas MoE "outlier" en W8 y una capa densa superpuesta íntegramente en W8-g32+H128. El codificador de visión (`vpm.*`) se conserva sin modificar en BF16. El proceso incluye un ajuste end-to-end KL-QAD de 160 pasos (según la model card).

Los datos de entrenamiento del modelo base no se detallan en la información disponible. La cuantización está optimizada para `gfx1151` y depende de kernels específicos de `asf0/libstrix`: normas fusionadas con Hadamard-128, kernels LUT16 o W5, y carga de `strix_overlay_v1`.

## Capacidades
- Generación multimodal imagen-texto-a-texto (pipeline `image-text-to-text`).
- Arquitectura MoE con 3B parámetros activos, orientada a inferencia eficiente.
- Compatible con vLLM mediante el stack `strix-vllm`.
- Soporte de decodificación especulativa DSpark (según benchmarks del autor).
- Ejecución en GPU integrada AMD Strix Halo y NPU XDNA2 para prefill.
- Capacidades multilingües: no disponibles en la información.
- Tool calling, agentes y razonamiento multi-paso: no disponibles en la información.

## Casos de uso
- **Inferencia local multimodal en equipos AMD Strix Halo**: el modelo permite ejecutar un MoE de 35B (3B activos) en memoria unificada con kernels LUT16 y W8, usando la receta `minicpm-4.7-35b-strix-mix-ds.yaml` de `libstrix` con `docker compose`.
- **Procesamiento de documentos e imágenes en el borde**: al conservar el codificador de visión en BF16, puede emplearse para descripción de imágenes, OCR o VQA en entornos sin GPU NVIDIA, siempre que el hardware sea Strix Halo.
- **Razonamiento con decodificación especulativa**: el autor reporta hasta 200,3 tok/s con DSpark (`s=4`, `n=4`), adecuado para asistentes interactivos con baja latencia en local.
- **Aceleración de prefill en NPU XDNA2**: el autor reporta 4.056 tok/s (2k) y 5.009 tok/s (8k) con `STRIX_NPU=1` y `banks3`, útil en cargas con prompts largos o contexto de visión extenso.
- **Evaluación y benchmarking de cuantizaciones**: el modelo sirve como referencia para medir degradación KL frente a BF16 (BOS-KLD 0,02149 a 2k) en pipelines de compresión MoE.
- **Despliegue en contenedores vLLM personalizados**: integrable en entornos CI/CD que usen la imagen Docker `strix-vllm` para servir endpoints compatibles con la API de vLLM.

## Benchmarks y rendimiento
Datos reportados por el autor en AMD Strix Halo (`gfx1151`, `strix-vllm`):

| Metrica | Valor |
|---|---|
| BOS-KLD @ 2k (`STRIX_NPU=1`, vs BF16) | 0,02149 (p95 = 0,0873; 95,21% top-1; PPL 3,723 -> 3,698, -0,68%) |
| GSM8K pareado (n=250, vs FP8 242/250) | 243/250 (97,2%), McNemar p = 1,0000 |
| Prefill XDNA2 NPU (`banks3`, `had=1`) | 4.056 tok/s (2k) / 5.009 tok/s (8k, +24,1% vs GPU) |
| DSpark Spec Speed (`s=4`, `n=1 / n=4`) | 112,4 / 200,3 tok/s (3,31 tok/step); decodificación simple 64,2–65,5 tok/s |

## Requisitos de hardware
- **VRAM/memoria**: 23,0 GiB en disco según la model card; el repo ocupa 23,9 GB. Requiere memoria unificada suficiente en AMD Strix Halo (el autor no detalla el mínimo exacto).
- **GPU objetivo**: AMD Strix Halo con `gfx1151` y `libstrix`. No está pensado para NVIDIA ni otras AMD sin el stack personalizado.
- **Aceleración NPU**: soporte XDNA2 con `STRIX_NPU=1` para prefill.
- **Consumer GPU**: no compatible con GPUs de consumo estándar (RTX, etc.) sin adaptación; el autor recomienda la colección GSQ-RCO Universal W4A16 para vLLM stock en NVIDIA/AMD.
- **Despliegue**: imagen Docker `strix-vllm` dentro de `asf0/libstrix`, mediante la receta `minicpm-4.7-35b-strix-mix-ds.yaml`.
- **Latencia/throughput**: 64,2–65,5 tok/s en decodificación simple; hasta 112,4 / 200,3 tok/s con DSpark (`n=1 / n=4`); prefill 4.056–5.009 tok/s en NPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MiniCPM-V-4.7-35B-A3B-Strix-Mix-H128 | 35B totales / 3B activos | no disponible | Apache-2.0 | HF, requiere `libstrix` en Strix Halo |
| openbmb/MiniCPM-V-4.7 (base) | 35B / 3B activos (según nombre) | no disponible | Apache-2.0 | HF, uso general con transformers/vLLM |
| Colección GSQ-RCO Universal W4A16 (vLLM) | variable | no disponible | según modelo base | HF, vLLM stock NVIDIA/AMD |

No se dispone de datos de rendimiento comparativos detallados frente a otras cuantizaciones del mismo modelo base, salvo la comparación interna frente a FP8 en GSM8K (243/250 vs 242/250).

## Limitaciones y advertencias
- **Dependencia estricta de `libstrix`**: requiere `strix-vllm` y kernels específicos (Hadamard-128, LUT16/W5, `strix_overlay_v1`); no funciona con vLLM stock.
- **Hardware restringido**: exclusivo para AMD Strix Halo (`gfx1151`); no apto para NVIDIA ni otras GPUs sin adaptación.
- **Sesgos y alucinaciones**: no se documentan sesgos ni tasas de alucinación en la información disponible; el modelo base es multimodal y puede alucinar en tareas de visión.
- **Idiomas y contexto**: no se especifican idiomas soportados ni longitud de contexto.
- **Licencia**: Apache-2.0 en la variante, pero conviene verificar las condiciones del modelo base `openbmb/MiniCPM-V-4.7`.
- **Validación limitada**: los benchmarks provienen del autor, con `n=250` en GSM8K y KLD sobre WikiText-2; no hay evaluación amplia de terceros.
- **Repositorio reciente**: 0 descargas y 0 likes en el momento de la consulta; madurez del soporte no verificada.

## Enlaces
- Hugging Face: https://huggingface.co/asf0/MiniCPM-V-4.7-35B-A3B-Strix-Mix-H128
- Modelo base: https://huggingface.co/openbmb/MiniCPM-V-4.7
- Repositorio `libstrix`: https://github.com/asf0/libstrix
- Receta de despliegue: https://github.com/asf0/libstrix/blob/main/docker/recipes/minicpm-4.7-35b-strix-mix-ds.yaml
- Colección GSQ-RCO Universal W4A16 (vLLM): https://huggingface.co/collections/asf0/gsq-rco-universal-w4a16-vllm-6b2b65be55a93c00ea0d837c
