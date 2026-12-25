# ktquant/nemochonk-nano-95B-a7b-preview-ktq

## Resumen

`ktquant/nemochonk-nano-95B-a7b-preview-ktq` es una familia de cuantizaciones KTQ-v1 ("Knapsack Trellis Quant") del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, publicada por el usuario ktquant el 18 de diciembre de 2026. Se distribuye en formato nativo `.rad` para el motor de inferencia Radiance y está orientada a GPUs AMD con arquitectura RDNA 4 (`gfx1201`), una combinación poco habitual en el ecosistema open source, dominado por builds GGUF, safetensors y MXFP4 para CUDA.

El objetivo de estos builds es comprimir el tronco denso del modelo a 8 bits (`IQ8R`, grupo 128) dejando intactos la mayoría de los expertos enrutados en MXFP4 nativo, de modo que un modelo de 95B de parámetros totales con visión y contexto de hasta 1M de tokens quepa íntegramente en VRAM en dos tarjetas de 32 GiB (por ejemplo, R9700 en TP2). El repo ocupa 386,6 GB e incluye dos variantes: `h406` (53,07 GiB, hasta unos 860K tokens de KV en FP8) y `h382` (50,70 GiB, 1.056.544 tokens de KV, contexto de 1M real).

La ficha es relevante para desarrolladores que despliegan modelos MoE con modalidad imagen-texto en hardware AMD y necesitan conocer el compromiso entre tamaño, contexto y degradación de calidad medido frente al checkpoint oficial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE híbrida con torre de visión Pixtral (base `mistralai/NemoChonk-Nano-95B-A7B-Preview`) |
| Parámetros totales | 95B (según el nombre del modelo; no se detalla en la model card) |
| Parámetros activos | 7B (según el nombre del modelo, sufijo A7B) |
| Longitud de contexto | Hasta 1.048.576 tokens (variante `h382`); 524.288 configurados en el ejemplo de `h406` |
| Tipos de cuantización | KTQ-v1 sobre tronco denso: `IQ8R` uniforme rotado con grupo `g128` (216/216); expertos enrutados conservados en MXFP4 OCP (24 de 29 capas MoE byte-exact en `h406`); cabezal draft MTP a 2 bits con rerank exacto en int8; KV cache en FP8 |
| Idiomas soportados | No disponible (el campo de idiomas aparece como no disponible en Hugging Face) |
| Licencia | `mistral-5-ecosystem-open-weight-license` (etiquetada como `other` en Hugging Face) |
| Formato de pesos | `.rad` nativo del motor Radiance (variantes `h406` y `h382`), más archivos de recetas en `recipes/` y `SHA256SUMS` |

## Arquitectura y entrenamiento

La model card no describe el entrenamiento del modelo base, por lo que no hay datos disponibles sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO. La arquitectura declarada es de tipo MoE con 29 capas de expertos (implícito en la descripción de las compresiones) y una torre de visión Pixtral ejecutada en BF16 en memoria de host, con 98.304 tokens de contexto para el cabezal draft MTP. El sistema usa decodificación especulativa con hasta 3 tokens por paso (`num-speculative-tokens: 3`) y sufijos de longitudes variables.

La innovación principal es el esquema KTQ-v1 aplicado en este repo: cuantización del tronco denso a `IQ8R` con matriz rotada y grupo 128, mientras que los expertos permanecen en MXFP4 nativo y las capas de MTP linears se cuantizan igualmente. Los autores desglosan el impacto de cada paso en la pérdida de calidad: cuantizar solo el tronco denso a 8 bits y dejar expertos MXFP4 sin tocar lleva la perplejidad de wikitext-2 de 7,7158 a 7,7208 (+0,00504 KLD, -3,27 pp Top-1); la compresión KTQ-v1 de los expertos añade solo +0,00211 en `h406` y +0,00505 en `h382`.

## Capacidades

- Generación de texto y razonamiento multimodal (`image-text-to-text`) mediante la torre Pixtral integrada.
- Procesamiento de entradas de imagen y texto combinadas.
- Contexto extendido de hasta 1M de tokens en la variante `h382`.
- Decodificación especulativa con cabezal draft MTP de 98.304 tokens y rerank exacto en `int8`.
- Modo de razonamiento configurable (`reasoning-effort: high` en los ejemplos de despliegue).
- Soporte de despliegue multi-GPU en tensor parallel con kernel específico `libr4d_nemochonk`.
- Compatibilidad con cuantización de caché KV en FP8 y caché de estado en FP32.
- No se documentan capacidades de tool calling, agentes o idiomas específicos en la información disponible.

## Casos de uso

- Análisis de documentos largos con imágenes: gracias al contexto de 1M de tokens (variante `h382`) y la torre Pixtral, se puede procesar documentación técnica con diagramas extensos en una sola pasada, algo imposible con ventanas de 128K.
- Asistencia sobre bases de código con capturas de pantalla: el modelo puede recibir capturas de errores o interfaces junto a fragmentos largos de código para diagnósticos integrados.
- Servidores de inferencia en clústeres AMD RDNA 4: el formato `.rad` y los kernels `libr4d` permiten desplegar un 95B-A7B completo en 2×32 GiB, un caso de uso habitual en organizaciones que no trabajan con CUDA.
- Evaluación comparativa de técnicas de cuantización: los datos de Delta KLD y Top-1 frente a MXFP4 oficial lo convierten en referencia para estudiar el impacto de KTQ-v1 frente a builds alternativos.
- Extracción estructurada de información de capturas y PDFs en pipelines internos: la combinación de contexto largo y modalidad imagen-texto permite clasificar y resumir lotes de capturas.
- Generación de descripciones de alta fidelidad sobre catálogos de producto con imágenes y fichas largas en un solo contexto.
- Investigación en decodificación especulativa: el cabezal draft MTP con rerank exacto y el soporte de sufijos sirve para experimentar con variantes de draft y verificación.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card son métricas de fidelidad de la cuantización sobre wikitext-2, comparadas con el checkpoint oficial de Mistral en BF16 con expertos MXFP4:

| Variante | Tamaño | KV FP8 | Wikitext-2 PPL | Delta KLD vs MXFP4 | Delta Top-1 vs MXFP4 | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| `h406` | 53,07 GiB | 860.224 tok | 7,7353 | +0,00714 | -3,80 pp | 96,20 % |
| `h382` | 50,70 GiB | 1.056.544 tok | 7,7515 | +0,01008 | -4,40 pp | 95,60 % |
| Referencia MXFP4 oficial | 58,80 GiB | — | 7,7158 | — | — | — |
| Tronco denso IQ8R con expertos intactos | 55,16 GiB | — | — | +0,00504 | -3,27 pp | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Tampoco hay datos de latencia o throughput absolutos.

## Requisitos de hardware

- VRAM: 53,07 GiB para `h406` y 50,70 GiB para `h382`, ambos en colocación `all_vram` sobre dos tarjetas de 32 GiB (R9700 en TP2), con embeddings y torre de visión en RAM de host.
- GPU recomendadas: AMD Radeon AI PRO R9700 (RDNA 4, `gfx1201`). El formato `.rad` con kernels `libr4d_nemochonk` está orientado a ROCm/RDNA 4; las GPUs NVIDIA no tienen soporte documentado para este formato.
- No cabe en una GPU consumer; requiere dos tarjetas de 32 GiB en tensor parallel o más capacidad.
- Opciones de despliegue: Radiance `stilldeadcode/radiance:2.12.0` con el plugin `keptn42/radiance-ktq` (mínimo `ktq-2.12.0-r0.7.5`); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Configuración: `max-num-batched-tokens: 4096`, `max-num-seqs: 8`, `kv-cache-dtype: fp8`, `state-cache-dtype: f32`.
- Latencia y throughput: no disponible. La model card solo indica el uso de decodificación especulativa con 3 tokens y sufijos como mecanismos de aceleración.
- Requiere `draft-coupling: off` en Radiance 2.12.0 para evitar un fallo conocido (issue upstream #1596) hasta la versión 2.12.1 o posterior.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / hardware | Notas |
|---|---|---|---|---|---|
| `ktquant/...ktq` (este) | 95B totales, 7B activos | Hasta 1M | Mistral 5 Ecosystem Open Weight | `.rad`, AMD RDNA 4 | Cuantización KTQ-v1, +0,007 KLD sobre MXFP4 |
| `mistralai/NemoChonk-Nano-95B-A7B-Preview` | 95B totales, 7B activos | No disponible | Mistral 5 Ecosystem Open Weight | BF16 + MXFP4 (58,8 GiB) | Checkpoint oficial de referencia |
| Modelos MoE de tamaño similar en GGUF/Q4 | No disponible | No disponible | Variada | GGUF, CUDA/CPU | Alternativa genérica en ecosistema NVIDIA/CPU, sin datos concretos en esta ficha |

No se dispone de información sobre otros modelos comparables publicados de forma específica para este caso.

## Limitaciones y advertencias

- Licencia `mistral-5-ecosystem-open-weight-license`: es una licencia propia de Mistral, no estándar, y puede imponer restricciones de uso comercial según tamaño y despliegue; debe revisarse antes de producción.
- Degradación de calidad frente al oficial: pérdida de entre 3,8 y 4,4 puntos porcentuales de Top-1 en wikitext-2 y aumento de perplejidad de +0,02 en las variantes `h406` y `h382`.
- Dependencia de un stack poco extendido: solo hay soporte documentado para Radiance y el plugin `keptn42/radiance-ktq`; no se mencionan incorporaciones a vLLM, llama.cpp u otros motores, lo que limita la portabilidad.
- Requisito de hardware muy específico: GPUs AMD RDNA 4 (`gfx1201`); no se documenta funcionamiento en NVIDIA, en ROCm con generaciones anteriores ni en CPU.
- Requiere `v2.12.0+` de Radiance y un plugin mínimo concreto (`ktq-2.12.0-r0.7.5`); versiones anteriores no son compatibles.
- Falta de datos de benchmarks generales: no hay resultados publicados de MMLU, HumanEval, GSM8K ni de rendimiento de visión, solo perplejidad y Top-1 sobre wikitext-2.
- No se documenta la lista de idiomas soportados ni datos de sesgo, por lo que un uso multilingüe debe validarse antes de producción.
- Riesgo de alucinación: inherente a todos los modelos de lenguaje; no se publican evaluaciones de factualidad ni mitigaciones adicionales.
- Tamaño del repo (386,6 GB) elevado para descarga y almacenamiento; requiere verificación con `SHA256SUMS`.
- El ejemplo de configuración advierte de un bug conocido en Radiance 2.12.0 (issue upstream #1596) que obliga a mantener `draft-coupling: off` hasta la versión 2.12.1.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ktquant/nemochonk-nano-95B-a7b-preview-ktq
- Modelo base oficial: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Motor Radiance: https://codeberg.org/StillDeadcode/radiance
- Plugin `keptn42/radiance-ktq` (releases): https://codeberg.org/keptn42/radiance-ktq/releases
- Ejemplos de despliegue del plugin: https://codeberg.org/keptn42/radiance-ktq/src/branch/main/examples
- Recetas de cuantización y checksums: incluidos en el repositorio (`recipes/`, `SHA256SUMS`)
