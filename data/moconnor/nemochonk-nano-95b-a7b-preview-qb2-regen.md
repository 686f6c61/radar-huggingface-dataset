# moconnor/nemochonk-nano-95b-a7b-preview-qb2-regen

## Resumen

NemoChonk-Nano-95B-A7B-Preview es un modelo multimodal de tipo MoE (mixture of experts) desarrollado por Mistral AI, con 95,2 millares de millones de parámetros totales y 6,7 millares de millones activos por token. Combina una arquitectura híbrida de 32 capas GDP con 8 capas DSA de atención dispersa MQA, un MoE de 512 expertos con Latent Shortcut, un borrador secuencial MTP-3 de 1 capa y un codificador visual Pixtral ViT de 30 capas. Su ventana de contexto alcanza 1.048.576 tokens.

El repositorio analizado, publicado por el usuario moconnor, no redistribuye pesos: es un paquete de despliegue bare-metal en C++20 (`runtime/tt-lab`) con 32 firmwares ELF RISC-V Blackhole embebidos, empaquetado como bundle v6 de `tt-model-manager` para Tenstorrent QuietBox 2 (2× p300c, 4 chips, 128 GiB GDDR6). Descarga los pesos originales de Mistral AI en el primer arranque y los convierte a su formato `.ttq`.

Es relevante ahora porque demuestra inferencia de un MoE multimodal de 95B con contexto de 1M tokens sobre aceleradores Tenstorrent sin Python, sin PyTorch, sin TT-Metal, sin Docker y sin calentamiento JIT, con servidor compatible con OpenAI y rendimiento medido de hasta 568,5 tok/s agregados a B=8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE: 32 capas GDP + 8 capas DSA Sparse MQA, MoE de 512 expertos con Latent Shortcut, borrador MTP-3 secuencial de 1 capa y codificador visual Pixtral ViT de 30 capas |
| Parametros totales | 95,2 millares de millones |
| Parametros activos | 6,7 millares de millones |
| Longitud de contexto | 1.048.576 tokens (1.572.095 tokens máximos de prompt) |
| Tipos de cuantizacion | Performance Mode P* Tier 1b (BFP4 along-K en MoE enrutado, BFP8 en denso/GDP/DSA/KV) y All-BFP8 Accuracy Mode; formato propietario `.ttq` |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia `other`) |
| Formato de pesos | Safetensors en el modelo base (≈59 GiB) y `.ttq` tras la conversión local (≈57 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido con 32 capas GDP y 8 capas DSA de atención dispersa MQA. El componente MoE contiene 512 expertos con Latent Shortcut y activa 6,7 millares de millones de parámetros por token sobre un total de 95,2 millares de millones. Incluye un borrador secuencial MTP-3 de una capa para decodificación especulativa y un codificador visual Pixtral ViT de 30 capas para entrada de imagen y texto. La ventana de contexto es de 1.048.576 tokens.

El paquete de inferencia es un motor bare-metal en C++20 (`runtime/tt-lab`) con 32 firmwares ELF RISC-V embebidos (BRISC, NCRISC, TRISC0-2, ERISC1) que se ejecutan sobre 4 chips Blackhole p300c (480 núcleos Tensix). Implementa prefill con Ulysses SP=4 G=8 (2×8Q) de atención dispersa, sharding cíclico de 128 tokens, split-KV adaptativo LPT de 120c, propuesta MTP Top-64 sin pérdida en dispositivo con lectura de banda dividida de 64B, indexador DSA con 5 RISC (QSELECT y subbin256) y `decode_tail_max=64` dinámico a partir de 8K de contexto. La conversión inicial de pesos se realiza en C++ nativo con archivos temporales atómicos y bloqueo `flock`. No se dispone de información sobre el dataset de entrenamiento, el número de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento con modo de esfuerzo de razonamiento (`reasoning_effort="high"`).
- Comprensión de imagen y texto: pipeline `image-text-to-text` con codificador Pixtral ViT de 30 capas.
- Soporte de tool calling y function calling (verificable con `tt-model check --tools`).
- Despliegue como servidor compatible con OpenAI en `http://127.0.0.1:20000` (o puerto configurable con `./run.sh --port`).
- Decodificación especulativa nativa con MTP-3 adaptativo (MTP-3/1).
- Atención dispersa DSA con indexador y enmascarado en dispositivo.
- Contexto largo de hasta 1.048.576 tokens con pool KV CoW de 1,57M tokens.
- Multiusuario concurrente: hasta 8 usuarios simultáneos (`--users 8`).
- No se especifican capacidades multilingües ni de audio.

## Casos de uso

- Atención al cliente automatizada: con 1.048.576 tokens de contexto, el modelo puede mantener conversaciones multi-turno con historial extenso y documentos adjuntos sin truncar, sirviendo hasta 8 usuarios concurrentes con TTFT p50 de 0,73-0,81 s.
- Análisis de documentos e imágenes: el pipeline `image-text-to-text` con Pixtral ViT permite extraer información de capturas, diagramas o documentos escaneados junto con texto largo en una sola pasada.
- Asistentes de código con tool calling: el soporte de function calling y el servidor compatible con OpenAI permiten integrarlo en IDE y pipelines de CI/CD como endpoint local sin dependencias de Python ni Docker.
- Procesamiento de repositorios completos: el contexto de 1M tokens permite ingerir bases de código extensas para revisión, búsqueda semántica o generación de parches en una única solicitud.
- Inferencia de borde en aceleradores Tenstorrent: el motor bare-metal C++20 con arranque en caliente de 13-14 s y 653-682 W de consumo de placa lo hace adecuado para despliegues en QuietBox 2 sin pila de software pesada.
- Evaluación comparativa de MoE de 95B: útil como banco de pruebas para medir throughput y eficiencia energética (hasta 0,833 tok/s/W a B=8) de arquitecturas MoE con atención dispersa.
- Verificación de herramientas y multimodalidad en CI: los comandos `tt-model check --no-tools`, `--tools` y `--task image-text-to-text` permiten validar el despliegue de forma automatizada.

## Benchmarks y rendimiento

Rendimiento medido con `SPEED-Bench low_entropy`, sin caché de prefijo, muestreo T=1.0, top_p=1.0, min_p=0.005, top_k=0, `reasoning_effort="high"`, 1.024 tokens de salida y potencia INA228 de placa completa (2× p300c), con prefill/vision a 1.100 MHz y decode a 1.350 MHz:

| Concurrencia | Agregado E2E (tok/s) | Agregado estable (tok/s) | E2E por usuario (tok/s) | Decode por usuario (tok/s) | TTFT p50 (s) | Potencia de placa (W) | Eficiencia (tok/s/W) |
|---:|---:|---:|---:|---:|---:|---:|---:|
| B=1 | 224,5 | — | 225,1 | 269,0 | 0,760 | 653,4 | 0,344 |
| B=2 | 324,0 | 340,8 | 164,5 | 189,5 | 0,732 | 662,2 | 0,489 |
| B=4 | 453,6 | 479,8 | 116,0 | 131,3 | 0,768 | 677,6 | 0,669 |
| B=8 | 568,5 | 609,3 | 74,2 | 82,9 | 0,815 | 682,4 | 0,833 |

El resumen del modelo indica además 569 t/s @ 8k con B=8 (314 t/s con B=1 @ 1k). No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: Tenstorrent QuietBox 2 (2× p300c, 4 chips, 480 núcleos Tensix, 128 GiB GDDR6) con KMD >= 2.11.0 y Linux x86_64.
- Disco: aproximadamente 125 GiB libres (~59 GiB de safetensors de Mistral AI + ~57 GiB de caché `.ttq` en Performance Mode; ~100 GiB adicionales para All-BFP8 Accuracy Mode).
- Memoria: el modelo cabe íntegramente en los 128 GiB GDDR6 de la QuietBox 2; no se indica VRAM para GPU convencionales.
- No hay datos de compatibilidad con GPU consumer (RTX 4090) ni con A100/H100; el motor es específico para Blackhole.
- Opciones de despliegue: `tt-model-manager` v6 (`tt-model pull`, `tt-model serve`, `tt-model stop`) o lanzamiento directo con `./run.sh` (sin Python). El servidor expone API compatible con OpenAI.
- Arranque: conversión inicial de 90-150 s (una sola vez); arranque en caliente de 13-14 s cargando por BAR4 WC a ~5,1 GiB/s.
- Latencia y throughput: TTFT p50 de 0,732-0,815 s a 8K de entrada; hasta 568,5 tok/s agregados E2E y 609,3 tok/s estables a B=8.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview (base) | 95,2B / 6,7B | 1.048.576 | mistral-5-ecosystem-open-weight-license | Hugging Face (mistralai) |
| nemochonk-nano-95b-a7b-preview-qb2-regen (este bundle) | 95,2B / 6,7B | 1.048.576 | mistral-5-ecosystem-open-weight-license | Hugging Face (moconnor), pesos descargados del base |
| Alternativas de misma categoría | no disponible | no disponible | no disponible | no disponible |

No se proporcionan datos de modelos comparables de la misma categoría en la información disponible, por lo que no es posible comparar rendimiento con alternativas.

## Limitaciones y advertencias

- El repositorio no contiene pesos (tamaño 0,0 GB); requiere descargar ~59 GiB de Mistral AI y convertir localmente, con ~125 GiB de disco libre.
- Dependencia estricta de hardware: solo funciona en Tenstorrent Blackhole QuietBox 2 con KMD >= 2.11.0 y Linux x86_64.
- La licencia es `mistral-5-ecosystem-open-weight-license`, con condiciones específicas de uso comercial que deben revisarse en el enlace de la licencia del modelo base; no es una licencia open source estándar.
- No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K), solo de rendimiento de servicio.
- El rendimiento medido corresponde a Performance Mode P* Tier 1b con cuantización BFP4/BFP8; el Accuracy Mode All-BFP8 requiere ~100 GiB adicionales de caché.
- No se dispone de información sobre idiomas soportados, sesgos conocidos ni tasas de alucinación.
- Zero likes y descargas: paquete reciente (creado el 21 de diciembre de 2026) sin validación comunitaria.
- El código fuente y los firmwares se incluyen en `extra_code/nemochonk_nano_95b_regen/`, pero no hay evidencia de auditoría externa.

## Enlaces

- Repositorio del bundle: https://huggingface.co/moconnor/nemochonk-nano-95b-a7b-preview-qb2-regen
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
