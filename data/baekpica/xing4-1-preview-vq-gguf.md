# Baekpica/Xing4.1-Preview-VQ-GGUF

## Resumen

Xing4.1-Preview-VQ-GGUF es una cuantización experimental del modelo Xing4.1-Preview, desarrollado por China Telecom (XingChen-AGI), un transformer de tipo mixture-of-experts (MoE) con 285.000 millones de parámetros totales y 17.000 millones activos, arquitectura MLA (multi-head latent attention) combinada con DSA (deep sparse attention) y una ventana de contexto nativa de 1.048.576 tokens. Esta ficha corresponde específicamente a la versión GGUF publicada por el usuario Baekpica, que comprime el checkpoint BF16 original de 534 GiB a unos 101,9 GB mediante cuantización vectorial de los expertos enrutados.

La aportación técnica central es el uso de hVQ (hybrid vector quantization): los expertos enrutados, que concentran la mayor parte del peso, se almacenan a 2,6 bits por peso, con códigos de 13 bits más una etapa residual de 8 bits en las 42 capas MoE. Los codebooks son de 8 dimensiones con formato E4M3 y se ajustan mediante Lloyd ponderado por importancia, con realimentación de error estilo GPTQ sobre el segundo momento de entrada de cada experto.

El resultado está dimensionado para ejecutarse en una única DGX Spark de 128 GB, un objetivo poco habitual en modelos de esta escala. Es importante señalar que estos ficheros no cargan en llama.cpp, Ollama ni Transformers: requieren el runtime propio ds4-dfm-rs del autor. La licencia es Apache 2.0 y los idiomas declarados son inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con MLA (multi-head latent attention) y DSA (deep sparse attention); incluye bloque MTP (multi-token prediction) para decodificación especulativa |
| Parametros totales | 285.000 millones (modelo base); el checkpoint safetensors del repo GGUF declara 8.782.311.168 |
| Parametros activos | 17.000 millones (285B-A17B) |
| Longitud de contexto | 1.048.576 tokens (1M) nativa |
| Tipos de cuantizacion | hVQ R13+8 (13 bits + residual de 8 bits) en expertos enrutados, ~2,6 bits/peso; cuerpo en Q8_0 (esta release) o Q4_K (release separada); embeddings en BF16 |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (46 partes: 42 de expertos del tronco, cuerpo Q8_0, expertos no-MoE + MTP, embedding BF16) |

## Arquitectura y entrenamiento

El modelo base es un MoE disperso de 285B parámetros con 17B activos por token, construido sobre atención MLA (que comprime las claves y valores en representaciones latentes de baja dimensión) y DSA, un mecanismo de atención dispersa que selecciona mediante un indexador qué claves participan en la atención. Esta combinación es lo que hace viable el contexto de 1M tokens: cada capa mantiene 788 bytes por token, lo que supone 34,63 GiB con la ventana completa. El bloque MTP permite decodificación especulativa con un modelo borrador integrado.

Sobre el proceso de cuantización: los expertos enrutados se codifican como vectores de 8 dimensiones con codebooks E4M3, ajustados mediante hVQ. Los codebooks provienen de un algoritmo de Lloyd ponderado por importancia; los índices y las ganancias de fila se calculan con realimentación de error estilo GPTQ a través del segundo momento de entrada de cada experto, aplicado a ambas etapas. La calibración y los conjuntos de validación se construyeron en el protocolo de chat del propio modelo. El autor reporta que el tronco cuantizado coincide con la transcripción densa en FP32 en el 99,76–100 % de las posiciones top-1 sobre filas de 72, 640 y 2.048 tokens, y que la atención DSA recogida se verificó contra atención enmascarada en capas seleccionadas a 8.192 tokens.

La gestión de memoria es parte del diseño: las claves del índice DSA permanecen en memoria (5,80 GiB) mientras que las filas latentes MLA antiguas se colocan en SSD (28,83 GiB reservados por sesión de 1M). Con las filas en SSD, el presupuesto de una Spark de 128 GB admite la etapa residual en las 42 capas, el cuerpo Q8_0 y el bloque MTP.

## Capacidades

- Generación de texto y conversación multi-turno con contexto de hasta 1M tokens.
- Razonamiento de varios pasos y cadenas largas de análisis gracias a la ventana extendida.
- Soporte de decodificación especulativa mediante el bloque MTP integrado.
- Atención dispersa (DSA) que reduce el coste computacional en contextos largos.
- Capacidades multilingües limitadas a inglés y chino.
- Etiquetas think para modos de razonamiento explícito, según la model card del modelo base.
- Tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.
- Capacidades de agente: no documentadas explícitamente en la información disponible.

## Casos de uso

- Análisis de documentos extensos: el contexto de 1M tokens permite procesar libros completos, expedientes o bases de código en una sola pasada sin recuperación externa, aprovechando que las 45 capas conservan el historial completo.
- Investigación sobre corpus largos: con 34,63 GiB de estado a 1M tokens, resulta adecuado para tareas de resumen y extracción sobre material que excede con mucho las ventanas habituales de 128K.
- Despliegue en hardware de borde para empresas: al caber en una única DGX Spark de 128 GB, permite servir un modelo de 285B en infraestructura local sin clúster, algo relevante para entornos con requisitos de soberanía de datos.
- Procesamiento de código en pipelines internos: el modelo base es de propósito general y el contexto largo facilita revisiones de repositorios completos; la integración requeriría el runtime ds4-dfm-rs, no llama.cpp.
- Escenarios de habla inglesa y china: atención al cliente o generación de contenido bilingüe en esas dos lenguas, que son las únicas declaradas.
- Experimentación en cuantización extrema: el repositorio sirve como referencia reproducible de hVQ a 2,6 bits/peso, con calibración, estadísticas y huellas de pesos publicadas, útil para investigadores que estudian compresión de MoE.
- Evaluación de decodificación especulativa: el bloque MTP y las mediciones de throughput publicadas permiten estudiar el equilibrio entre precisión y velocidad en hardware GB10.

## Benchmarks y rendimiento

El autor publica mediciones de throughput en una DGX Spark (GB10) con expertos E4M3 y MTP desactivado, mediana de dos ejecuciones por cuerpo, con trozos de prefill de 8.192 filas:

| Contexto | Prefill Q8_0 (tok/s) | Prefill Q4_K (tok/s) | Decode Q8_0 (tok/s) | Decode Q4_K (tok/s) |
|---:|---:|---:|---:|---:|
| 2K | 970,31 | 1.052,39 | 14,86 | 21,56 |
| 4K | 948,62 | 1.020,95 | 14,82 | 21,50 |
| 8K | 914,12 | 1.010,12 | 14,84 | 21,55 |
| 16K | 885,36 | 1.025,72 | 14,79 | 21,31 |
| 32K | 835,38 | 959,87 | 14,47 | 20,73 |
| 64K | 756,78 | 858,17 | 14,25 | 20,16 |

En 256 objetivos fijos de siguiente token, cambiar el cuerpo de Q8_0 a Q4_K movió la NLL media de 2,01426 a 1,94518, con el mismo token top en 228 posiciones y 151 frente a 155 predicciones correctas. El servidor Q4_K procesó 1.048.480 tokens sin caché a 133,9 tok/s de prefill con un solo banco y MTP desactivado. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM: el release completo ocupa unos 101,9 GB en disco; el despliegue objetivo es una DGX Spark de 128 GB con 5,80 GiB de claves de índice DSA en memoria y 28,83 GiB de filas latentes MLA en SSD por sesión de 1M.
- GPU recomendadas: NVIDIA DGX Spark (GB10) es el hardware validado; no hay datos de funcionamiento en A100, H100 ni RTX 4090.
- GPU de consumo: no cabe en ninguna GPU consumer convencional por el tamaño del checkpoint y la memoria requerida.
- Opciones de despliegue: exclusivamente el runtime ds4-dfm-rs del autor (familia `xing41_vq`); llama.cpp, Ollama y Transformers no cargan estos ficheros.
- Latencia y throughput: prefill de 756–1.052 tok/s y decode de 14–22 tok/s según contexto y cuerpo, medidos en GB10.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Despliegue |
|---|---|---|---|---|---|
| Xing4.1-Preview-VQ-GGUF | 285B totales / 17B activos | 1M | hVQ R13+8 (~2,6 bits) | Apache 2.0 | ds4-dfm-rs |
| Xing4.1-Preview (base) | 285B / 17B activos | 1M | BF16 (534 GiB) | Apache 2.0 | requiere clúster multi-GPU |
| Xing4.1-Preview-VQ-Q4K-GGUF | 285B / 17B activos | 1M | hVQ con cuerpo Q4_K | Apache 2.0 | ds4-dfm-rs |

No se dispone de datos de benchmarks comparativos frente a otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Los ficheros no cargan en llama.cpp, Ollama ni Transformers; dependen de un runtime propio y poco extendido, lo que limita la portabilidad.
- La cuantización a 2,6 bits/peso es experimental y agresiva; aunque el autor reporta alta coincidencia top-1, puede degradar tareas sensibles a la precisión numérica.
- Solo se declaran inglés y chino; no hay soporte documentado de español ni de otras lenguas.
- El contexto de 1M exige 28,83 GiB de SSD reservados por sesión, lo que introduce dependencia de almacenamiento y posibles cuellos de botella de E/S.
- El throughput de decode en GB10 (14–22 tok/s) es bajo para aplicaciones interactivas de alta concurrencia.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; deben evaluarse empíricamente antes de producción.
- La licencia Apache 2.0 permite uso comercial, pero la viabilidad práctica está condicionada por el hardware y el runtime requeridos.
- El repositorio declara 8.782.311.168 parámetros en safetensors, cifra que no concuerda con los 285B del modelo base y conviene verificar antes de dimensionar despliegues.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Baekpica/Xing4.1-Preview-VQ-GGUF
- Modelo base: https://huggingface.co/XingChen-AGI/Xing4.1-Preview
- Release Q4_K: https://huggingface.co/Baekpica/Xing4.1-Preview-VQ-Q4K-GGUF
- Runtime ds4-dfm-rs: https://github.com/Baekpica/ds4-dfm-rs
- Documentación de la campaña de optimización: https://github.com/Baekpica/ds4-dfm-rs/blob/2ec9a26d27870bd471c6e5fbf5e5a3db6a6a8636/docs/evidence/campaigns/2026-12/xing41-optimization.md
- Paper referenciado: arXiv:2611.22115
