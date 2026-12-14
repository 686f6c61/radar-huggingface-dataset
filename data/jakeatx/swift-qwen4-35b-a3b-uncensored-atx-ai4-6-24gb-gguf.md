# jakeatx/Swift-Qwen4-35B-A3B-Uncensored-ATX-AI4.6-24GB-GGUF

## Resumen

Swift-Qwen4-35B-A3B-Uncensored-ATX-AI4.6-24GB-GGUF es una cuantización GGUF del modelo Swift-Qwen4-35B-A3B-Uncensored-Heretic, publicado por el usuario jakeatx. Se trata de una variante "uncensored" (edición Heretic) del fine-tune Swift-Qwen4-35B-A3B de UkisAI, que a su vez es un ajuste de razonamiento conciso sobre Qwen4-35B-A3B de Qwen. El modelo base emplea una arquitectura MoE con 35.896.231.808 parámetros totales según los metadatos del Hub, de los cuales solo una fracción se activa por token (la nomenclatura A3B sugiere aproximadamente 3 mil millones de parámetros activos).

La particularidad de esta publicación es el formato de cuantización propietario AmpInt+ (AI4.6, 4,6 bits por peso) desarrollado por el propio autor dentro de su fork llamAmpere de llama.cpp, orientado a GPUs Ampere (RTX 30-series). El archivo pesa 20,44 GB (19,04 GiB) y está diseñado para ejecutarse íntegramente en una única RTX 3090 o 3090 Ti de 24 GB, incluyendo la cabeza MTP de drafting integrada y contexto profundo mediante caché KV de 4 bits SJ-KVaRN.

Es relevante para desarrolladores que trabajan con hardware Ampere de consumo y necesitan desplegar un modelo MoE de gran tamaño con capacidades multimodales (pipeline image-text-to-text) y sin restricciones de contenido, aunque con la advertencia crítica de que no funciona con llama.cpp estándar: requiere llamAmpere v0.8.2.2 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) derivada de Qwen4-35B-A3B, con atención lineal y cabeza MTP de drafting integrada |
| Parametros totales | 35.896.231.808 |
| Parametros activos | aproximadamente 3B (según nomenclatura A3B del modelo base; no confirmado en la información proporcionada) |
| Longitud de contexto | no disponible (la model card menciona benchmarks a 100K de profundidad de prompt y una tabla de llamAmpere cita 262.144 para otro modelo, pero no se confirma para este) |
| Tipos de cuantizacion | AmpInt+ AI4.6 (4,6 bpw) propietario; capas sensibles en AI6.5NL y AmpInt+ 4-bit; expertos MoE en 4-bit y 5-bit; shared experts, embeddings, routers y residuales en Q8_0; norms en F32; tabla N-gram externa en Q8_0, Q5_1 o IQ4_NL |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (requiere llamAmpere, no compatible con llama.cpp estándar) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de 35.896.231.808 parámetros totales, con atención lineal en parte de sus capas y una cabeza MTP (multi-token prediction) integrada que actúa como draft head para decodificación especulativa. Incluye además una tabla de embeddings N-gram por capa de aproximadamente 20B de parámetros, idéntica byte a byte a la de Qwen4-35B-A3B, que se distribuye como archivo externo y se transmite bajo demanda desde NVMe SSD sin consumir VRAM.

El linaje de entrenamiento es el siguiente: Qwen4-35B-A3B (Qwen) fue ajustado por UkisAI para producir respuestas de razonamiento concisas (Swift), y posteriormente OS-Software aplicó una edición Heretic de "uncensoring" que, según su model card, logra 0/50 negativas en modo thinking manteniendo el 91,87% de HumanEval. Esta edición incluye 44 modificaciones en proyecciones densas que se han cuantizado fielmente en el formato AI4.6. No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO en la información proporcionada.

La innovación técnica principal de esta publicación es la cuantización AmpInt+ con calibración Hessiana por experto (sin tensores de 3 bits), junto con el soporte de caché KV de 4 bits SJ-KVaRN y el streaming de la tabla N-gram desde disco.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento con modo thinking conciso (herencia del fine-tune Swift), con etiquetas think.
- Generación de código, con HumanEval del 91,87% reportado para el modelo base Heretic.
- Procesamiento de imagen y vídeo mediante torre de visión opcional (mmproj byte-idéntica a Qwen4-35B-A3B), pipeline image-text-to-text.
- Decodificación especulativa mediante cabeza MTP integrada.
- Comportamiento "uncensored": sin negativas en modo thinking según la model card del base (0/50).
- Soporte de API compatible con OpenAI a través de llama-server.
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de tool calling y function calling: no confirmado en la información disponible.

## Casos de uso

- Despliegue local en una única RTX 3090: el archivo de 20,44 GB cabe en 24 GB de VRAM junto con la caché KV de 4 bits, permitiendo servir un MoE de 35B en hardware de consumo con contexto profundo.
- Generación de código en producción: el 91,87% de HumanEval del base Heretic y su soporte de API OpenAI-compatible lo hacen apto para integrarse en pipelines internos de autocompletado o revisión de código.
- Asistentes conversacionales sin filtros editoriales: para aplicaciones de escritura creativa, roleplay o investigación que requieran respuestas sin rechazos temáticos.
- Procesamiento de documentos con imágenes: añadiendo la mmproj de Qwen4-35B-A3B se pueden analizar capturas, diagramas o fotogramas de vídeo junto con texto.
- Servicio multiusuario en 2× RTX 3090 en modo Replica: permite atender varias sesiones concurrentes repartiendo la carga entre dos GPUs.
- Inferencia con contexto largo: los benchmarks del autor miden a 100K de profundidad de prompt, lo que lo hace adecuado para analizar repositorios o expedientes extensos.
- Investigación sobre cuantización: útil para estudiar el impacto de formatos AmpInt+ frente a IQ4_XS de Unsloth en calidad y velocidad.

## Benchmarks y rendimiento

La model card incluye una comparativa de velocidad frente a Unsloth UD-IQ4_XS (20,52 GB) medida en una RTX 3090 a 300 W con 6 semillas y diseño ABBA, con respuestas de 5.120 tokens. La tabla aparece truncada en la información disponible, por lo que solo se confirma el punto de medida a 100K de profundidad de prompt, sin cifras numéricas de speedup.

| Benchmark | Resultado | Fuente |
|---|---|---|
| HumanEval | 91,87% | Model card del base (OS-Software) |
| Negativas en modo thinking | 0/50 | Model card del base (OS-Software) |
| Velocidad de decodificación y prefill | no disponible (tabla truncada) | Model card del autor |

No se han publicado resultados de MMLU, GSM8K u otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: 20,44 GB para los pesos; con caché KV de 4-bit SJ-KVaRN cabe en 24 GB con contexto profundo.
- GPU recomendadas: 1× RTX 3090 o 3090 Ti (24 GB) para uso individual; 2× RTX 3090 en modo Replica para servicio multiusuario.
- Compatibilidad: exclusivamente GPUs Ampere (RTX 30-series); no se menciona soporte para Ada, Hopper u otras arquitecturas.
- Almacenamiento adicional: tabla N-gram externa de 11,52 a 21,76 GB según cuantización (Q8_0 por defecto, 21,76 GB), transmitida desde NVMe SSD.
- Torre de visión opcional: mmproj-Qwen4-35B-A3B-BF16.gguf (tamaño no disponible).
- Motor de inferencia: llamAmpere v0.8.2.2 o superior (Linux y Windows); no funciona con llama.cpp estándar, vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada (tabla de velocidad truncada).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Uncensored-ATX-AI4.6 | 35,9B (MoE, ~3B activos) | no disponible | AI4.6 AmpInt+ (20,44 GB) | Apache 2.0 | llamAmpere únicamente |
| Swift-Qwen4-35B-A3B-Uncensored-Heretic (base) | 35,9B (MoE) | no disponible | BF16 / safetensors | Apache 2.0 | Hugging Face, ecosistema estándar |
| Qwen4-35B-A3B (original) | 35,9B (MoE) | no disponible | múltiples | no disponible | Hugging Face |
| Unsloth UD-IQ4_XS (referencia de velocidad) | 35,9B (MoE) | no disponible | IQ4_XS (20,52 GB) | no disponible | llama.cpp estándar |

El modelo se distingue por su formato propietario y su optimización para Ampere, pero pierde portabilidad frente a las alternativas en GGUF estándar.

## Limitaciones y advertencias

- Incompatibilidad con llama.cpp estándar: requiere el fork llamAmpere v0.8.2.2 o superior, lo que limita el ecosistema de herramientas disponibles.
- Restricción de hardware: solo GPUs Ampere (RTX 30-series); no hay soporte confirmado para otras arquitecturas.
- Dependencia de archivo externo: sin la tabla N-gram (11,52-21,76 GB adicionales) y, para visión, sin la mmproj, el modelo no funciona completo.
- Contenido sin censura: la edición Heretic elimina los rechazos temáticos, lo que implica riesgo de generar contenido inapropiado, ofensivo o dañino sin filtros; requiere moderación externa en producción.
- Riesgo de alucinación: no cuantificado en la información disponible; habitual en modelos de esta familia.
- Idiomas soportados no documentados: no se puede garantizar calidad multilingüe más allá del inglés sin evaluación.
- Trazabilidad limitada: 0 descargas y 0 likes en el momento de la consulta; autor individual sin validación comunitaria amplia.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base cita un license_link distinto (ukisai), lo que conviene verificar antes de desplegar en producción.
- La tabla de velocidad está truncada, por lo que no se puede confirmar la mejora real frente a IQ4_XS.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jakeatx/Swift-Qwen4-35B-A3B-Uncensored-ATX-AI4.6-24GB-GGUF
- Modelo base (Heretic): https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Fine-tune Swift original: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fork llamAmpere: https://github.com/JakeATX/llamAmpere
- Releases de llamAmpere: https://github.com/JakeATX/llamAmpere/releases
- Tabla N-gram y companions: https://huggingface.co/jakeatx/Qwen4-35B-A3B-ATX-Companions-GGUF
- Perfil del autor: https://huggingface.co/models?author=jakeatx&sort=modified
- Web de UkisAI: https://ukisai.com
