# mavis-ai/Qwen4-Small-MoE-Q5T

## Resumen

Qwen4-Small-MoE-Q5T es una cuantización data-free del checkpoint multimodal Qwen4-35B-A3B, publicada por mavis-ai para su ejecución en el sistema cognitivo local R.E.V.I.S. sobre Apple silicon. El modelo base es un mixture-of-experts multimodal de 35B parámetros totales con 3B activos por token, 40 capas (30 Gated DeltaNet y 10 Qwen Sparse Attention), 256 expertos enrutados con 8 activos más 1 compartido, tamaño oculto 2048, vocabulario de 248320 tokens y una longitud de contexto nativa de 1.048.576 tokens.

Esta build Q5T comprime los expertos enrutados con codificación trellis de 5 bits por peso y mantiene el resto de matrices lineales del modelo de texto en 8 bits afín con grupo de 64, dejando en BF16 el router, las compuertas, las proyecciones del Gated DeltaNet, las normas y la torre de visión. El resultado son 24,23 GB de pesos (22,6 GiB) que, junto con una tabla de embeddings n-gram de 20B parámetros descargada aparte, permiten ejecutar el modelo en Mac con macOS 27 o superior.

La relevancia de esta ficha es doble: por un lado documenta una técnica de cuantización poco habitual (trellis frente a los formatos afines o de bloque convencionales), y por otro ilustra un caso de empaquetado fuertemente acoplado a un motor propietario, R.E.V.I.S. v1.3.5 o posterior, lo que condiciona por completo su portabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE: 30 capas Gated DeltaNet + 10 capas Qwen Sparse Attention, cada una seguida de mezcla de expertos; multimodal con torre de visión |
| Parametros totales | 16.199.817.107 en safetensors del pack; el modelo base declara 35B totales con 3B activos, más 20B de embedding n-gram y 2B de módulo MTP |
| Parametros activos | 3B por token (8 expertos enrutados de 256 + 1 compartido) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | Q5T: expertos enrutados en trellis de 5 bits; lineales no experto en 8 bits afín con grupo 64; router, compuertas, proyecciones Gated DeltaNet, indexer, normas y tensores de estado en BF16; torre de visión en BF16; caché KV en 8 bits en tiempo de ejecución |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (1 archivo core + 8 archivos de expertos), con index.json; requiere decodificación trellis propietaria |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina capas de atención lineal (Gated DeltaNet) con capas de atención dispersa (Qwen Sparse Attention) en una proporción de 30 a 10, cada una seguida de un bloque de mezcla de expertos con 256 expertos enrutados de tamaño intermedio 512 y 8 activos por token más un experto compartido. Incorpora además una tabla de embeddings n-gram de 20B parámetros (bigramas y trigramas, 160.003.584 filas de 128 valores) leída en la capa 2, y un módulo MTP (multi-token prediction) de 2B parámetros que actúa como drafter para decodificación especulativa. La torre de visión procesa entrada de texto, imagen y vídeo.

Esta publicación concreta no entrena nada: es una cuantización data-free, sin calibración, del checkpoint BF16 oficial (revisión `c06f0c19d9411aba77f8d5948f69ae825c7161cb`). La innovación técnica está en el esquema de compresión: los expertos enrutados se almacenan como tensores con codificación trellis de 5 bits que exigen un cálculo de decodificación específico, y el resto de matrices lineales del modelo de texto (416 matrices, incluyendo embeddings de token y LM head) usan cuantización afín de 8 bits con grupo 64 y reajuste de escala y sesgo por mínimos cuadrados. El pack incluye el drafter MTP `Qwen4-35B-A3B-Draft-Q8` más un `ProposalHead` (1,14 GB en total).

## Capacidades

- Generación de texto multimodal: acepta texto, imágenes y vídeo como entrada (pipeline `image-text-to-text`).
- Razonamiento y conversación multi-turno con ventanas de hasta 1.048.576 tokens.
- Decodificación especulativa mediante el módulo MTP incluido, orientada a reducir latencia en Apple silicon.
- Procesamiento de imágenes y vídeo a través de la torre de visión en BF16.
- Estado conversacional persistente gestionado por el motor R.E.V.I.S., conservado incluso al cambiar entre las dos formas de tabla n-gram.
- Soporte de tool calling y agentes multi-paso: no confirmado explícitamente en la información disponible; el modelo base pertenece a la familia Qwen4, pero la model card no detalla estas capacidades para esta build.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistentes locales en Mac para desarrollo: el pack está pensado para R.E.V.I.S. v1.3.5 o posterior en macOS 27, de modo que un equipo Apple silicon puede ejecutar un MoE multimodal de 35B con contexto de un millón de tokens sin salir a la nube.
- Análisis de documentos largos y vídeo: con 1.048.576 tokens de contexto nativo y torre de visión, resulta adecuado para resumir transcripciones, actas o grabaciones extensas en una sola pasada.
- Automatización de agentes cognitivos multi-agente: R.E.V.I.S. se describe como un sistema operativo cognitivo para IA multi-agéntica local, y este modelo actúa como motor de razonamiento dentro de ese ecosistema.
- Inferencia con latencia reducida en portátiles Apple: el drafter MTP incluido y la caché KV en 8 bits están orientados a acelerar la generación en hardware de consumo de Apple.
- Procesamiento de imagen y texto combinados: clasificación, descripción o extracción de información de capturas, documentos escaneados o fotogramas de vídeo en flujos locales.
- Investigación sobre cuantización trellis: el pack sirve como referencia práctica para estudiar la viabilidad de codificación trellis de 5 bits en expertos MoE frente a formatos afines convencionales.
- Despliegue de un asistente privado sin conexión: al ser 100 % local y con licencia Apache 2.0 sobre el modelo subyacente, encaja en entornos con requisitos estrictos de confidencialidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que las cifras de KLD y velocidad se midieron con la tabla n-gram de 8 bits (`mavis-ai/Qwen4-Small-NGram-Q8`), pero no incluye los valores numéricos en el extracto proporcionado.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 24,23 GB (22,6 GiB) para los pesos del pack, más 23,04 GB (21,5 GiB) de la tabla n-gram de 8 bits, más 1,14 GB del drafter MTP. En total, en torno a 48 GB de almacenamiento y una huella en memoria que supera los 45 GB durante la inferencia.
- GPU recomendadas: no disponible. El pack está diseñado específicamente para Apple silicon; no se documentan GPU NVIDIA ni AMD.
- Compatibilidad con GPU de consumo: no aplica en el sentido habitual; requiere Mac con macOS 27 o posterior y memoria unificada suficiente. No se especifican modelos de Mac concretos.
- Opciones de despliegue: exclusivamente R.E.V.I.S. v1.3.5 o posterior. No funciona en `mlx-lm`, `mlx-vlm`, `transformers` ni vLLM, según la propia model card.
- Latencia y throughput: no disponible; la model card indica que se midieron cifras de velocidad, pero no las reproduce en el extracto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Despliegue |
|---|---|---|---|---|
| Qwen4-Small-MoE-Q5T (esta ficha) | 35B totales / 3B activos + 20B n-gram + 2B MTP | 1.048.576 | Apache 2.0 | Solo R.E.V.I.S. v1.3.5+ en macOS 27+ |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos + 20B n-gram + 2B MTP | 1.048.576 | Apache 2.0 | Ecosistema estándar del modelo base |
| mavis-ai/Qwen4-Small-NGram-Q8 | Tabla n-gram de 20B, 8 bits afín grupo 32 | no aplica | Apache 2.0 | Requerido junto al pack |
| mavis-ai/Qwen4-Small-NGram | Tabla n-gram de 20B, BF16 | no aplica | Apache 2.0 | Alternativa de bits completos |

No se dispone de datos de rendimiento comparado entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Portabilidad nula: el pack no funciona en `mlx-lm`, `mlx-vlm`, `transformers` ni vLLM; solo se ejecuta en R.E.V.I.S. v1.3.5 o posterior sobre macOS 27 o superior.
- Dependencia externa obligatoria: sin una tabla n-gram (`Qwen4-Small-NGram-Q8` o `Qwen4-Small-NGram`) colocada junto al directorio del pack, la carga se rechaza con el código `unsupportedProfile`. Una tabla dentro del propio directorio tampoco se lee.
- Los expertos enrutados usan decodificación trellis propietaria; cualquier reimplementación requiere ingeniería inversa del formato.
- Alucinación: no se documentan mitigaciones específicas ni tasas de error en la información disponible.
- Sesgos: no disponibles.
- Idiomas: no se especifica la cobertura lingüística del modelo base en esta ficha.
- Uso comercial: la licencia Apache 2.0 del modelo subyacente lo permite, pero el motor R.E.V.I.S. y su política de uso son independientes y deben verificarse por separado.
- El pack no incluye datos de calibración, por lo que la pérdida de calidad frente al BF16 original no está cuantificada en la información disponible.
- La fecha de creación (2026-12-08) y el ecosistema Qwen4 son posteriores al conocimiento de referencia habitual; conviene verificar la vigencia de los enlaces y del motor antes de desplegar.

## Enlaces

- Hugging Face del pack: https://huggingface.co/mavis-ai/Qwen4-Small-MoE-Q5T
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Tabla n-gram de 8 bits: https://huggingface.co/mavis-ai/Qwen4-Small-NGram-Q8
- Tabla n-gram a bits completos: https://huggingface.co/mavis-ai/Qwen4-Small-NGram
- Sitio oficial de R.E.V.I.S.: https://mavis-ai.co.jp/revis/
- Actualizaciones del autor en X: https://x.com/mavis_ai_jp
