# hypalogos/Qwen3.8-Flash-Next-Hypalogos-Q4-GGUF

## Resumen

Qwen3.8-Flash-Next-Hypalogos-Q4-GGUF es una cuantización de 4 bits del modelo multimodal Qwen3.8-Flash-Next de Alibaba Qwen, publicada por el usuario hypalogos y optimizada específicamente para su propio motor de inferencia (Hypalogos Inference Engine). Se trata de un modelo de arquitectura mixta de expertos (MoE) con 176.943.899.520 parámetros totales, 48 capas, 512 expertos enrutados por capa (10 activos por token) más un experto compartido, y componentes de atención, gated-delta-net (GDN) e hyper-connections. El pipeline declarado es image-text-to-text, por lo que admite entradas de imagen y texto.

La relevancia de esta ficha no reside en el modelo base, sino en la receta de cuantización: el autor reconstruye los candidatos desde los pesos BF16 y mide cada decisión por separado con divergencia KL frente al modelo original. El resultado ocupa 72,6 GB de pesos en GPU frente a los 81,9 GB de la receta UD-Q4_K_XL de Unsloth, con una penalización de calidad de aproximadamente el 8% en contexto corto y el 3% en contexto largo. Eso permite ejecutar un modelo de casi 177.000 millones de parámetros en tres GPU de 32 GB con todos los expertos residentes.

El modelo se distribuye en tres ficheros GGUF, más un fichero de visión separado (mmproj) y un drafter MTP externo que no está incluido. La licencia es qwen-community-1.0, lo que condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención, gated-delta-net (GDN), hyper-connections y experto compartido; 48 capas, 512 expertos enrutados por capa (10 activos) |
| Parametros totales | 176.943.899.520 |
| Parametros activos | no disponible (10 de 512 expertos enrutados por capa más experto compartido; el número exacto de parámetros activos no se publica) |
| Longitud de contexto | no disponible en la model card (la evaluación cubre ventanas de 2K y 16K tokens) |
| Tipos de cuantizacion | GGUF mixto: Q4_K, IQ4_NL, Q6_K, Q8_0, F32, BF16 |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | GGUF en tres partes (00001-of-00003 a 00003-of-00003), más mmproj F16 para visión |

## Arquitectura y entrenamiento

El modelo base es un MoE de 48 capas con 512 expertos enrutados por capa, de los cuales 10 se activan por token, más un experto compartido. Combina capas de atención con capas gated-delta-net (GDN) y utiliza hyper-connections para mezclar representaciones entre capas. Incluye además proyecciones de atención dispersa (indexer) y una tabla de embeddings n-grama por capa (`per_layer_token_embd`), lo que sugiere mecanismos de predicción multi-token o n-gramas integrados. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; la model card del autor de la cuantización no los detalla y no se ha proporcionado la del modelo original.

La innovación técnica de esta publicación es la receta de cuantización, derivada de mediciones empíricas. El autor parte de los pesos BF16 y de la importance matrix de Unsloth, y evalúa cada cambio de forma aislada con `llama-perplexity --kl-divergence`. Las conclusiones principales: (1) usar IQ4_NL en las proyecciones down de los expertos enrutados en lugar de Q5_1 ahorra 6,8 GB a cambio de un aumento de KL del 8% en corto y el 4% en largo; (2) la precisión extra por capa de Unsloth cuesta 2,5 GB y no produce mejora medible (la KL queda igual hasta el tercer decimal); (3) la precisión de las partes densas es lo que realmente importa: con Q4_K en densas la KL se duplica, Q6_K recupera en torno al 90% de la diferencia y Q8_0 la recupera por completo. Mantener las puertas de decaimiento GDN en F32 cuesta solo 18 MB. El resultado conserva la precisión densa de UD, aplica IQ4_NL en todas las down-projections y elimina las capas especiales.

## Capacidades

- Generación de texto conversacional y razonamiento multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text), incluyendo PDFs a través del fichero mmproj F16.
- Generación y comprensión de código, con evaluación explícita sobre transcripciones de agentes de programación, llamadas a herramientas con contenido real de ficheros y diffs.
- Capacidad de agente multi-paso: la receta se midió sobre transcripciones de agentes con tool calls, lo que indica soporte para ese flujo de trabajo.
- Contexto largo: la evaluación cubre ventanas de 16K tokens sobre transcripciones completas de agentes.
- Decodificación especulativa mediante un drafter MTP externo (no incluido en el repositorio, publicado por Unsloth en Q8_0, 2,8 GB).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Agentes de programación en producción: el modelo está calibrado y medido sobre transcripciones de agentes con tareas, tool calls, contenido de ficheros y diffs, por lo que es adecuado para pipelines que editan código y ejecutan herramientas de forma iterativa.
- Asistentes de revisión de código con contexto largo: la ventana de 16K tokens evaluada permite cargar ficheros completos, diffs y discusiones de diseño en una sola sesión, con una degradación de calidad medida y acotada (KL de 0,384 frente a BF16).
- Despliegue en infraestructura limitada: con 72,6 GB de pesos en GPU más unos 29 GB que el runtime puede mantener en RAM de host, cabe en tres GPU de 32 GB con todos los expertos residentes, lo que habilita servir un MoE de 177.000 millones en hardware de gama media profesional.
- Automatización documental multimodal: el fichero mmproj F16 permite procesar imágenes y PDFs, útil para extracción de datos de documentos escaneados o capturas.
- Análisis de repositorios y documentación técnica: los textos de evaluación se construyeron a partir de un repositorio de software (código fuente y documentos de diseño), lo que respalda tareas de resumen y búsqueda sobre bases de código.
- Sesiones concurrentes en un solo nodo: el ahorro de 9,2 GB frente a UD-Q4_K_XL deja margen para múltiples sesiones o cachés KV en máquinas de cuatro GPU de 32 GB.
- Inferencia con decodificación especulativa: combinado con el drafter MTP de Unsloth, reduce la latencia por token en despliegues interactivos, a costa de 2,8 GB adicionales.

## Benchmarks y rendimiento

El autor no publica benchmarks de tareas (MMLU, HumanEval, GSM8K), sino métricas de fidelidad de cuantización frente a BF16, medidas con `llama-perplexity --kl-divergence` sobre 65.536 tokens puntuados en cada régimen.

| Metrica | Hypalogos Q4 | Unsloth UD-Q4_K_XL |
|---|---|---|
| Pesos en GPU | 72,6 GB | 81,9 GB |
| GB leídos por token generado | 6,00 GB | 6,34 GB |
| KL vs BF16, contexto 2K (chunks sanos) | 0,107 (0,095) | 0,099 (0,086) |
| KL vs BF16, contexto 16K (chunks sanos) | 0,384 (0,355) | 0,373 (0,350) |
| Acuerdo top-1 con BF16, 2K / 16K | 88,2% / 79,9% | 88,8% / 80,6% |
| Tipos de tensor | Q4_K, IQ4_NL, Q6_K, Q8_0, F32, BF16 | añade Q5_1, Q5_K |

No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM estimada: 72,6 GB de pesos en GPU, más aproximadamente 29 GB (tabla de embeddings de tokens y tabla n-grama) que el runtime puede alojar en RAM de host.
- GPU recomendadas: tres GPU de 32 GB con todos los expertos residentes; cuatro GPU de 32 GB dejan margen para sesiones y caché KV. No se especifican modelos concretos (A100, H100, RTX 4090); la referencia del autor es "tarjetas de 32 GB".
- GPU de consumo: no cabe en una RTX 4090 de 24 GB ni en configuraciones de una sola GPU de consumo; requiere un nodo multi-GPU.
- Opciones de despliegue: el autor lo construye y mide para Hypalogos Inference Engine; los ficheros son GGUF estándar y usan solo tipos de tensor comunes, por lo que son compatibles con llama.cpp. No se confirma soporte explícito de vLLM, TGI u Ollama en la información disponible.
- Decodificación especulativa: requiere descargar aparte el drafter `mtp-Qwen3.8-Flash-Next-shared-Q8_0.gguf` (2,8 GB, SHA-256 `5ff54097406a905cf3a724c709124ceb0e3e10235ee862298969e91c96fa96e6`) y colocarlo en la misma carpeta que el modelo.
- Latencia y throughput: no disponibles. El autor solo reporta bytes leídos por token generado (6,00 GB frente a 6,34 GB de UD), un 5% menos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad de cuantizacion (KL 2K / 16K) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hypalogos Q4 (esta ficha) | 176.943.899.520 | no disponible | 0,107 / 0,384 | qwen-community-1.0 | GGUF en HF, 367 descargas |
| Unsloth UD-Q4_K_XL | mismo modelo base | no disponible | 0,099 / 0,373 | qwen-community-1.0 | GGUF en HF (repo de Unsloth) |
| llama.cpp Q4_K_M estándar sobre Flash | mismo modelo base | no disponible | duplica la KL de UD (sin cifra exacta) | qwen-community-1.0 | generable localmente |

La comparación con alternativas de otro fabricante o tamaño no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La cuantización introduce pérdida medible: acuerdo top-1 del 88,2% en contexto corto y del 79,9% en contexto largo frente a BF16. Para tareas sensibles a la fidelidad exacta conviene validar contra el modelo original.
- La licencia qwen-community-1.0 puede exigir una licencia adicional de Qwen para uso comercial; el propio autor lo advierte explícitamente.
- El repositorio no incluye el drafter MTP necesario para la decodificación especulativa; hay que descargarlo por separado desde el repositorio de Unsloth.
- El modelo se distribuye en tres ficheros GGUF que deben descargarse en la misma carpeta y apuntar el runtime al primero; un manejo incorrecto provoca fallos de carga.
- El fichero de visión (mmproj) es independiente; sin él no hay soporte de imagen ni PDF.
- La evaluación de calidad se hizo sobre un único dominio (repositorio de software y transcripciones de agentes); el comportamiento en otros dominios no está medido.
- Los chunks "no sanos" de la evaluación corresponden a casos en que la tokenización de llama.cpp puntúa los marcadores de chat como texto plano, lo que distorsiona la medición; las cifras entre paréntesis excluyen esos chunks.
- No se dispone de información sobre sesgos, idiomas soportados ni tasa de alucinación del modelo base.
- El soporte en runtimes distintos de Hypalogos y llama.cpp no está verificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hypalogos/Qwen3.8-Flash-Next-Hypalogos-Q4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Motor de inferencia del autor: https://hypalogos.ai
- Drafter MTP de Unsloth: https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF/blob/766911a6b7369840a91dbcd95f9f997acaab6cd6/MTP/mtp-Qwen3.8-Flash-Next-shared-Q8_0.gguf
- Repositorio GGUF de Unsloth (receta UD-Q4_K_XL): https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF
