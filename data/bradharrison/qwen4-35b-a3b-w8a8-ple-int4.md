# bradharrison/Qwen4-35B-A3B-W8A8-PLE-INT4

## Resumen

Qwen4-35B-A3B-W8A8-PLE-INT4 es una cuantización GPTQ de 8 bits del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario bradharrison. Se trata de un checkpoint derivado (relación `quantized` respecto al modelo original) que aplica cuantización únicamente a los expertos enrutados de la arquitectura MoE, manteniendo el resto de la red en BF16. El resultado es un repositorio de 48,5 GiB distribuido en 11 shards con 124.140 tensores, pensado para reducir el peso en memoria de los 30.720 lineales de expertos sin degradar la precisión del backbone.

El modelo conserva la arquitectura multimodal del original: 40 capas, dimensión oculta de 2048, 256 expertos con 8 activos por token, torre de visión y una mezcla de capas de atención lineal Gated DeltaNet (30 capas) y atención completa con indexador disperso (10 capas, en las posiciones 3, 7, 11... 39). La cuantización emplea GPTQ con group size 128, simétrico, `desc_act=false` y escalas en fp16, generada con `gptqmodel:7.15.0` en modo true-sequential y activation-group-aware. La tabla PLE (embedding posicional/n-gram) se cuantiza aparte en int4 porque, al ser un embedding y no un lineal, GPTQ no puede absorberla.

Su relevancia práctica es acotada pero específica: está orientado a despliegue en GPUs AMD con arquitectura gfx906 (las Radeon Instinct MI50/MI60 y Radeon VII), un nicho donde las alternativas de cuantización de alto rendimiento escasean. El tokenizer, la plantilla de chat y las configuraciones se heredan sin cambios del checkpoint original, y la licencia es Apache 2.0, lo que facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (GDN lineal + self-attention GQA con indexador) + torre de visión + MTP |
| Parametros totales | 35B (según nombre del modelo; recuento no verificado) |
| Parametros activos | 3B (según nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GPTQ 8-bit (w8a8, group size 128, simétrico, `desc_act=false`) en expertos enrutados; PLE en int4; resto en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato GPTQ estándar: `qweight`, `qzeros`, `scales`, `g_idx`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina 40 capas con una dimensión oculta de 2048 y una capa MoE con 256 expertos de los que se activan 8 por token. La atención es híbrida: 30 capas usan Gated DeltaNet (atención lineal con estado recurrente, con proyecciones `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`, `conv1d`, `dt_bias`, `A_log` y normalización) y 10 capas (3, 7, 11... 39) usan self-attention con GQA y un indexador disperso (`indexer.*`). Cada capa incorpora además hiper-conexiones (`attn_hyper_connection`, `mlp_hyper_connection`), un router (`mlp.gate`), un expert compartido (`mlp.shared_expert`) y su gate. La capa 1 añade las proyecciones PLE y metadatos de n-gram heads. El modelo incluye torre de visión (patch_embed, pos_embed, 27 bloques y merger) y un módulo MTP (multi-token prediction) con una capa adicional.

Esta publicación no entrena el modelo: es una cuantización post-entrenamiento del checkpoint original. Según la model card, se aplicó GPTQ 8-bit con `gptqmodel:7.15.0` en modo true-sequential y activation-group-aware, con group size 128, simétrico y `desc_act=false`, dejando `lm_head` sin cuantizar y las escalas en fp16. Los 30.720 lineales de expertos enrutados (`mlp.experts.{0…255}.gate_proj`, `.up_proj`, `.down_proj` en las 40 capas) son los únicos tensores en 8-bit; el backbone GDN + expert compartido, las hiper-conexiones, la torre de visión, el MTP y el router permanecen en BF16. La tabla PLE se cuantiza por separado en int4. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento multimodal (pipeline `image-text-to-text`, con torre de visión retenida).
- Procesamiento de imágenes junto con texto en una única conversación.
- Razonamiento multi-paso y uso como modelo conversacional (tag `conversational`).
- Capacidades de código y matemáticas: no confirmadas explícitamente en la información disponible, pero esperables en la familia Qwen; no disponibles como dato verificado.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles (el campo de idiomas no está informado).
- Capacidades especiales: cabecera PLE con n-gram heads (capa 1) y módulo MTP (multi-token prediction) presentes en el checkpoint.

## Casos de uso

- Despliegue en GPUs AMD gfx906 (MI50/MI60, Radeon VII): el checkpoint está etiquetado explícitamente para esta arquitectura, por lo que es adecuado para entornos con hardware AMD de generación antigua donde las cuantizaciones estándar de 4 bits no están optimizadas. El formato GPTQ w8a8 con group size 128 es compatible con kernels de inferencia para estas GPUs.
- Servicio multimodal de imágenes y texto: al conservar la torre de visión en BF16, el modelo puede recibir imágenes y texto en la misma petición, útil para clasificación de imágenes con instrucciones, descripción de capturas o extracción de información de documentos escaneados.
- Reducción de huella de memoria en inferencia: al mantener el backbone en BF16 y cuantizar solo los expertos, se reduce el peso de los 30.720 lineales de expertos sin tocar la precisión de las capas de atención y del expert compartido, lo que permite servir el modelo en nodos con menos VRAM que el checkpoint original.
- Experimentación en investigación sobre cuantización selectiva: el mapa de precisión por capa publicado (qué tensores son 8-bit y cuáles BF16) sirve como referencia reproducible para estudiar el impacto de cuantizar solo expertos en modelos MoE.
- Integración con la librería `transformers`: al usar el formato GPTQ estándar y heredar tokenizer y plantilla de chat del modelo original, se puede cargar en pipelines existentes de `transformers` sin adaptar el preprocesado.
- Evaluación comparativa de calidad tras cuantización: útil para medir la degradación de un MoE de 35B/3B activos al pasar los expertos a 8 bits, comparando contra el checkpoint BF16 de Qwen/Qwen4-35B-A3B.
- Prototipado de asistentes conversacionales con contexto multimodal: el tag `conversational` y el pipeline `image-text-to-text` permiten montar un chatbot que acepte imágenes y texto, siempre que la ventana de contexto (no disponible) sea suficiente para el caso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 48,5 GiB en 11 shards; con overhead de activaciones y KV cache, se recomienda al menos 64 GB de VRAM para cargar el checkpoint completo en BF16/8-bit mixto. No se dispone de estimaciones oficiales de VRAM por cuantización adicional.
- GPU recomendadas: el checkpoint está etiquetado para AMD `gfx906` (Radeon Instinct MI50/MI60, Radeon VII). No se indica compatibilidad con NVIDIA, aunque el formato GPTQ estándar es portable.
- GPU de consumo: no disponible; el tamaño del repositorio (48,5 GiB) supera la VRAM de cualquier GPU de consumo actual, por lo que no cabe en una RTX 4090 (24 GB) ni en una RTX 3090 (24 GB) sin descarga a memoria del sistema o sharding.
- Opciones de despliegue: `transformers` (librería declarada), formato GPTQ estándar compatible con kernels GPTQ; vLLM, llama.cpp, Ollama o TGI no están confirmados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-W8A8-PLE-INT4 (este) | 35B totales / 3B activos | no disponible | GPTQ 8-bit en expertos + int4 PLE + BF16 backbone | Apache 2.0 | Hugging Face, 19 descargas |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | BF16 | Apache 2.0 | Hugging Face (modelo base) |
| Alternativas de cuantizacion de Qwen4-35B-A3B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos sobre otras cuantizaciones publicadas del mismo modelo base ni sobre modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El recuento de parámetros (35B totales, 3B activos) procede del nombre del modelo y no está verificado; no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.
- La cuantización GPTQ de 8 bits introduce error numérico en los expertos enrutados; no se han publicado evaluaciones de la degradación de calidad frente al checkpoint BF16.
- La tabla PLE se cuantiza en int4, lo que puede afectar a la calidad de las representaciones posicionales/n-gram; no hay datos de impacto.
- La longitud de contexto no está informada, lo que impide planificar casos de uso con ventanas largas.
- Los idiomas soportados no están informados; no se puede garantizar cobertura multilingüe.
- No se confirma soporte de tool calling, function calling ni uso agéntico en la información disponible.
- Aunque la licencia es Apache 2.0 (permisiva para uso comercial), el modelo base Qwen/Qwen4-35B-A3B debe verificarse por separado para confirmar que su licencia y términos son compatibles.
- El checkpoint está orientado a AMD gfx906; el rendimiento en otras GPUs no está garantizado ni documentado.
- Riesgo de alucinación y sesgos: no hay información específica en la model card; aplican los riesgos habituales de los modelos de lenguaje de su familia.
- El repositorio tiene solo 19 descargas y 0 likes, por lo que no hay validación comunitaria extensa del funcionamiento del checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/bradharrison/Qwen4-35B-A3B-W8A8-PLE-INT4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
