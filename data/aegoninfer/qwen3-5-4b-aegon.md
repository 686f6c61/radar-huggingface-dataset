# AegonInfer/Qwen3.5-4B-aegon

## Resumen

Qwen3.5-4B-aegon es un empaquetado en formato `.aegon` v1 del modelo Qwen3.5-4B, cuantizado y preparado para inferencia on-device en Android por AegonInfer. El motor Aegon es un runtime de inferencia sin SDK propietario que aprovecha el GPU Adreno mediante Vulkan y la NPU Hexagon v75 de los chips Snapdragon 8 Gen 3. El paquete incluye el codificador de visión embebido y un drafter MTP (Multi-Token Prediction) para decodificación especulativa.

El modelo base es Qwen/Qwen3.5-4B, un decoder híbrido de 32 capas con arquitectura 3:1 Gated DeltaNet + GQA (hidden size 2560, intermediate size 9216), que combina atención lineal DeltaNet con atención por grupos. La versión empaquetada mantiene el pipeline image-text-to-text y se distribuye bajo licencia Apache 2.0. Es relevante porque permite ejecutar un modelo multimodal de 4B parámetros completamente en un smartphone de gama alta sin conexión a la nube, con rendimientos medidos de 18,6 tok/s en decodificación simple y hasta 35,4 tok/s con decodificación grounded.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder híbrido 3:1 Gated DeltaNet + GQA, 32 capas, hidden size 2560, intermediate size 9216, con codificador de visión embebido y drafter MTP |
| Parametros totales | Modelo base de 4B (el repositorio ocupa 6,1 GB; archivos cuantizados de 2,80-3,06 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `q4` (Q4_G32, 4,5 bits/peso, simétrico grupo-32 SoA) y `q3_m` (perfil mixto: Q3_G32 en proyecciones MLP de capas intermedias, Q4_G32 en capa 0, últimas 2 capas, atenciones, DeltaNet, PLE, embeddings y lm_head) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.aegon` v1 (zero-copy mmap, alineación 128 bytes), drafter en `mtp.safetensors`, config en JSON |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B emplea una arquitectura híbrida de 32 capas que combina capas Gated DeltaNet (atención lineal con estado recurrente) y capas de atención GQA en proporción 3:1. El hidden size es de 2560 y el intermediate size de 9216. El paquete `.aegon` embebe el codificador de visión (procedente de `mmproj-F16.gguf` de unsloth) directamente en cada archivo, de modo que no requiere descargar un archivo `mmproj` separado. Los pesos se empaquetaron desde la versión BF16 sin cuantizar de `unsloth/Qwen3.5-4B-GGUF` para evitar la doble cuantización.

El repositorio incluye un drafter MTP (`qwen_mtp`) extraído de Qwen/Qwen3.5-4B (`drafter/config.json` y `drafter/mtp.safetensors`, 230,03 MiB) que habilita decodificación especulativa. Aegon soporta tres backends en Snapdragon 8 Gen 3: Vulkan puro (Adreno 750), Hexagon v75 NPU y modo híbrido (prefill en Vulkan + decode en Hexagon). No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO en el modelo base a partir de la información proporcionada.

## Capacidades

- Generación de texto y razonamiento en el modelo base Qwen3.5-4B.
- Comprensión de imagen y texto (pipeline image-text-to-text) gracias al codificador de visión embebido.
- Decodificación especulativa mediante drafter MTP, que acelera la generación en modo prose y grounded.
- Ejecución on-device en Android sin SDK propietario, con backends Vulkan, Hexagon NPU e híbrido.
- Inferencia zero-copy mediante mmap con tensores alineados a 128 bytes.
- Verificación de integridad SHA-256 en la descarga desde Aegon Bench.
- Capacidades de tool calling, agentes, matemáticas o multilingüismo del modelo base: no disponibles en la información proporcionada.

## Casos de uso

- Asistente multimodal offline en smartphone: el modelo puede describir imágenes capturadas por la cámara y responder preguntas sobre ellas sin conexión, aprovechando el codificador de visión embebido y el backend Hexagon NPU con un pico de RSS de 2105 MiB.
- Traducción o resumen en dispositivo: con 18,6 tok/s en decodificación simple en Vulkan y 28,6 tok/s con drafter en modo prose, es viable procesar textos de varios párrafos localmente en un S24 Ultra.
- Accesibilidad en tiempo real: la decodificación grounded a 35,4 tok/s en Vulkan permite generar descripciones de escenas o lecturas de texto en imagen con latencia interactiva.
- Automatización de tareas con contexto visual: integración en apps Android que necesiten extraer información de capturas o documentos fotografiados, usando el modo híbrido (prefill Vulkan + decode Hexagon) con handoff de 26,0 ms.
- Prototipado de agentes on-device: el drafter MTP y el soporte de `--draft-model` en `aegon-cli` permiten experimentar con generación especulativa en dispositivos Snapdragon 8 Gen 3.
- Evaluación de cuantización en producción móvil: los perfiles `q4` y `q3_m` permiten comparar calidad y huella de memoria (3,06 GB frente a 2,80 GB) para elegir el compromiso adecuado en cada dispositivo.

## Benchmarks y rendimiento

Mediciones verificadas en Samsung Galaxy S24 Ultra (SM-S928U1), Snapdragon 8 Gen 3, `--temp 0`, sin SDK propietario. Nota: los números se midieron sobre packs `.aegon` del mismo perfil construidos desde el GGUF `Q4_K_M` upstream, mientras que los archivos de este repositorio se empaquetaron desde BF16 sin cuantizar.

| Backend | Prefill (tok/s) | Decode simple (tok/s) | Prose + drafter (tok/s) | Grounded decode (tok/s) | Handoff | Peak RSS |
|---|---|---|---|---|---|---|
| Vulkan (Adreno 750) | 99,1 (Q4) | 18,6 | 28,6 | 35,4 | — | 4339 MiB |
| Hexagon v75 | 45,1 | 16,5 | 23,5 | 28,0 | — | 2105 MiB |
| Hybrid | 89,5 | 16,2 | 23,8 | 30,2 | 26,0 ms | 4344 MiB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: pico de RSS de 4339 MiB en Vulkan, 2105 MiB en Hexagon v75 y 4344 MiB en modo híbrido, medidos en S24 Ultra.
- GPU/NPU recomendadas: Snapdragon 8 Gen 3 (Adreno 750 Vulkan 1.3 + Hexagon v75 NPU). No hay datos de compatibilidad con otras plataformas.
- Tamaño en disco: 3,06 GB (`q4`) o 2,80 GB (`q3_m`), más 230,03 MiB del drafter MTP.
- Despliegue: Aegon Bench (Android) o `aegon-cli` con `--backend vulkan`, `--backend hexagon` o modo híbrido, y `--draft-model ./drafter` para decodificación especulativa.
- Latencia y throughput: prefill de 99,1 tok/s (Vulkan) y decode de 18,6 tok/s simple; hasta 35,4 tok/s en grounded con drafter.
- Compatibilidad con GPU de escritorio (A100, H100, RTX 4090) o runtimes como vLLM, llama.cpp, Ollama o TGI: no disponible; el formato `.aegon` es específico del motor Aegon para Android.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| Qwen3.5-4B-aegon | 4B | No disponible | Sí (visión embebida) | Apache 2.0 | `.aegon` v1, motor Aegon Android |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | Sí | Apache 2.0 | Safetensors / GGUF, múltiples runtimes |
| unsloth/Qwen3.5-4B-GGUF | 4B | No disponible | Sí (mmproj separado) | Apache 2.0 | GGUF (Q4_K_M, BF16, etc.) |

La diferencia principal frente al modelo base y a la versión GGUF de unsloth es el empaquetado zero-copy `.aegon` con visión embebida, drafter MTP incluido y backends optimizados para Snapdragon 8 Gen 3. No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El formato `.aegon` v1 es específico del motor Aegon y no es directamente consumible por vLLM, llama.cpp, Ollama o TGI.
- Los benchmarks publicados se midieron con packs construidos desde GGUF `Q4_K_M`, no desde los archivos BF16 de este repositorio; el rendimiento real puede diferir.
- Solo se documenta compatibilidad con Snapdragon 8 Gen 3 (Adreno 750 + Hexagon v75); no hay datos de otros SoC.
- La cuantización `q3_m` degrada a 3 bits las proyecciones MLP de capas intermedias, lo que puede afectar la calidad en tareas sensibles.
- No se dispone de información sobre sesgos, riesgo de alucinación, idiomas soportados ni longitud de contexto del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el motor Aegon y su formato pueden tener condiciones propias no detalladas en la información disponible.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay validación comunitaria del empaquetado.

## Enlaces

- Hugging Face: https://huggingface.co/AegonInfer/Qwen3.5-4B-aegon
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Pesos GGUF de origen: https://huggingface.co/unsloth/Qwen3.5-4B-GGUF
- Motor Aegon: https://aegoninfer.dev
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
