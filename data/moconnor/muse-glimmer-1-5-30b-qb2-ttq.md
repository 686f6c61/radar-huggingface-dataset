# moconnor/Muse-Glimmer-1.5-30B-QB2-ttq

## Resumen

`moconnor/Muse-Glimmer-1.5-30B-QB2-ttq` es un repositorio de pesos pre-cuantizados en formato `.ttq` (Blackhole Block Floating-Point) para servir el modelo multimodal `meta-models/Muse-Glimmer-1.5-30B` junto con su asistente `meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant` sobre hardware Tenstorrent QuietBox 2 (`2× Blackhole p300c`, 4 chips, `TP=4`). No se trata de un modelo nuevo, sino de un empaquetado hardware-nativo del backbone de 52 capas (30B parámetros), un módulo DFlash-2 de 5 capas y un encoder de visión ViT-G/14 de 50 capas, todo listo para ejecutarse en el runtime `tt-model-manager` v6.

El repositorio incluye dos perfiles de precisión: un perfil por defecto (`P*`) con cuantización mixta `BFP4_b`/`BFP8_b` y un modo de precisión (`--accuracy-mode`) con todo el backbone en `BFP8_b` y visión en `BF16` nativo. El tamaño total del repo es de 63,2 GB, y los archivos están verificados con `SHA256SUMS`.

Su relevancia radica en que permite desplegar un modelo multimodal de 30B en aceleradores Tenstorrent sin necesidad de conversión manual de pesos, algo poco común en el ecosistema open source, donde la mayoría de cuantizaciones se orientan a GPU NVIDIA o CPU vía GGUF. La licencia del modelo base es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (backbone de 52 capas + módulo DFlash-2 de 5 capas + ViT-G/14 de 50 capas para visión) |
| Parametros totales | 30B (según nombre del modelo base; desglose exacto no disponible) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `BFP4_b` (LoFi), `BFP8_b` (HiFi2), `BF16` (HiFi3), `NVFP4` (QAT en el asistente DFlash-2), formato propietario `.ttq` |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.ttq` (Blackhole Block Floating-Point, hardware-nativo Tenstorrent); no incluye safetensors ni GGUF |
| Pipeline | image-text-to-text |
| Hardware objetivo | Tenstorrent QuietBox 2 (2× Blackhole p300c, 4 chips, TP=4) |
| Tamaño del repositorio | 63,2 GB |
| Runtime requerido | `tt-model-manager` v6 (bundle `moconnor/muse-glimmer-1.5-30b-qb2-regen`) |

## Arquitectura y entrenamiento

La arquitectura combina un backbone transformer de 52 capas con un módulo auxiliar DFlash-2 de 5 capas (probablemente un módulo de decodificación especulativa o draft, aunque la model card no lo detalla explícitamente) y un encoder visual ViT-G/14 de 50 capas. El pipeline `image-text-to-text` confirma que el modelo procesa entradas de imagen y texto.

Los pesos se empaquetan en dos configuraciones de precisión. El perfil por defecto (`P*`) usa `BFP4_b` en las capas MLP del backbone y `BFP8_b` en atención y LM head, con embeddings y normalizaciones en BF16; el backbone ocupa 20,71 GB. El modo de precisión (`--accuracy-mode`) eleva todo el backbone a `BFP8_b` (31,08 GB) y la visión a `BF16` nativo (4,30 GB). El módulo DFlash-2 proviene de un asistente cuantizado con QAT (`NVFP4-assistant`), reconvertido a `BFP4_b`/`BFP8_b`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicó RLHF o DPO. La model card no documenta innovaciones de entrenamiento más allá de la cuantización QAT del asistente y el empaquetado BFP nativo para Blackhole.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `conversational`).
- Comprensión de imágenes y texto combinados (pipeline `image-text-to-text`, encoder ViT-G/14).
- Razonamiento multimodal a partir de entradas visuales y textuales.
- Soporte de decodificación asistida mediante el módulo DFlash-2 (función inferida del nombre y de la existencia del asistente NVFP4; no confirmada explícitamente en la model card).
- Ejecución en hardware Tenstorrent con tensor parallelism `TP=4`.
- Capacidades de tool calling, agentes, matemáticas, código o modo de razonamiento extendido: no disponibles en la información proporcionada.
- Idiomas soportados: no disponible.

## Casos de uso

- Inferencia multimodal en infraestructura Tenstorrent: despliegue de un modelo de 30B en QuietBox 2 con `tt-model serve`, útil para entornos que buscan alternativas a GPU NVIDIA con pesos ya adaptados al formato nativo `.ttq`.
- Análisis de documentos con imágenes: el encoder ViT-G/14 permite procesar capturas, diagramas o páginas escaneadas junto con texto para extracción de información estructurada.
- Asistentes conversacionales con entrada visual: el pipeline `image-text-to-text` y la etiqueta `conversational` lo hacen adecuado para chatbots que reciben imágenes del usuario y responden en texto.
- Evaluación de cuantización BFP: el repositorio ofrece dos perfiles (`P*` y `--accuracy-mode`) que permiten comparar el impacto de `BFP4_b` frente a `BFP8_b` en calidad de salida sobre el mismo modelo.
- Prototipado de decodificación especulativa: el módulo DFlash-2 de 5 capas incluido como asistente permite experimentar con técnicas de aceleración de inferencia en el runtime Tenstorrent.
- Investigación en formatos de pesos alternativos: útil para estudiar el empaquetado Block Floating-Point frente a GGUF o safetensors en términos de tamaño (20,71 GB frente a 31,08 GB en el backbone) y fidelidad numérica.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia Apache-2.0 del modelo base facilita el uso comercial, sujeto a `USAGE_POLICY.md`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware objetivo declarado: Tenstorrent QuietBox 2 con 2× Blackhole p300c (4 chips) y `TP=4`. No se contempla ejecución en GPU NVIDIA, CPU ni Apple Silicon con estos pesos `.ttq`.
- Tamaño de pesos por perfil:
  - Perfil `P*` (por defecto): backbone 20,71 GB + DFlash-2 1,77 GB + visión 2,30 GB = aproximadamente 24,78 GB.
  - Modo `--accuracy-mode`: backbone 31,08 GB + DFlash-2 3,05 GB + visión 4,30 GB = aproximadamente 38,43 GB.
- Memoria necesaria: debe caber en la memoria agregada de los 4 chips Blackhole p300c; la model card no especifica el requisito exacto de VRAM/HBM por chip.
- Opciones de despliegue: exclusivamente el runtime `tt-model-manager` v6 mediante el bundle `moconnor/muse-glimmer-1.5-30b-qb2-regen` y los comandos `tt-model pull` y `tt-model serve`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Compatibilidad con GPU de consumo (RTX 4090, etc.): no disponible; el formato `.ttq` es específico de Blackhole.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Hardware | Licencia |
|---|---|---|---|---|---|
| `moconnor/Muse-Glimmer-1.5-30B-QB2-ttq` | 30B | no disponible | `.ttq` (BFP) | Tenstorrent QuietBox 2 | Apache-2.0 |
| `meta-models/Muse-Glimmer-1.5-30B` (base) | 30B | no disponible | no disponible | no disponible | Apache-2.0 (según repo derivado) |
| `meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant` | no disponible (módulo asistente) | no disponible | NVFP4 | no disponible | no disponible |

No se dispone de datos de rendimiento ni de contexto para establecer una comparativa cuantitativa con alternativas de la misma categoría. La diferencia principal frente al modelo base es el formato de pesos y el hardware objetivo: este repositorio está optimizado para Blackhole, mientras que el modelo base y el asistente NVFP4 se distribuyen en formatos no especificados en la información disponible.

## Limitaciones y advertencias

- Dependencia total del hardware Tenstorrent Blackhole y del runtime `tt-model-manager` v6: los pesos `.ttq` no son portables a GPU, CPU ni a otros formatos sin reconversión.
- La cuantización `BFP4_b` en las capas MLP del perfil por defecto puede degradar la calidad respecto al modo `--accuracy-mode`; no hay benchmarks publicados que cuantifiquen esa pérdida.
- No se documentan sesgos conocidos, tasas de alucinación ni limitaciones idiomáticas.
- Longitud de contexto no disponible, lo que impide evaluar su idoneidad para tareas de contexto largo.
- El repositorio tiene 17 descargas y 0 likes, lo que indica un uso muy limitado y poca validación comunitaria.
- La licencia Apache-2.0 es permisiva, pero el repositorio incluye un `USAGE_POLICY.md` cuyas restricciones concretas no se detallan en la información proporcionada; conviene revisarlo antes de uso comercial.
- El módulo DFlash-2 se describe como asistente de decodificación, pero su función exacta y su impacto en latencia no están documentados.
- No se especifica el requisito exacto de memoria por chip en QuietBox 2, por lo que el dimensionamiento en producción debe validarse empíricamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/moconnor/Muse-Glimmer-1.5-30B-QB2-ttq
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Asistente NVFP4: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant
- Bundle de runtime: https://huggingface.co/moconnor/muse-glimmer-1.5-30b-qb2-regen
- Verificación de integridad: `SHA256SUMS` (incluido en el repositorio)
- Licencia y política de uso: `LICENSE` y `USAGE_POLICY.md` (incluidos en el repositorio)
