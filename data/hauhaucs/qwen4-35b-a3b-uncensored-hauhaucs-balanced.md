# HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced

## Resumen

Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced es una variante "descensurada" del modelo multimodal Qwen4-35B-A3B de Qwen, publicada por el usuario HauhauCS en formato GGUF. El modelo base es un Mixture-of-Experts (MoE) de 35.000 millones de parámetros totales con unos 3.000 millones activos por token, arquitectura híbrida que combina Gated DeltaNet y Qwen Sparse Attention, y una ventana de contexto nativa de 1.048.576 tokens. Esta versión aplica el perfil de "uncensoring" Balanced de HauhauCS, que según el autor elimina los rechazos (0/465 refusals en su evaluación) manteniendo las capacidades originales de texto, razonamiento, uso de agentes y visión.

El modelo está pensado para cargas de trabajo que requieren baja tasa de rechazo en prompts difíciles, como roleplay largo, escritura creativa o tareas agénticas de programación. Incluye la cabeza MTP (multi-token prediction) nativa de Qwen para decodificación especulativa, con una mejora declarada de hasta el 13 % de velocidad frente al MTP estándar, y una tabla de embeddings n-gram de 20.000 millones de parámetros (codificada en Q8_0 en todos los GGUF de texto). El repositorio ocupa 111,5 GB y ofrece cuantizaciones desde IQ2_M hasta Q8_K_P, además de un proyector de visión F16 de 899 MB.

Su relevancia actual radica en que permite ejecutar localmente un MoE multimodal de contexto extremadamente largo con cuantizaciones agresivas (IQ3_M ocupa 37,91 GB con la tabla n-gram incluida), algo inusual para modelos de esta escala, y con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida: 40 capas, 10 × (3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)) |
| Parametros totales | 35B (MoE) + 20B tabla de embeddings n-gram + 2B cabeza MTP; pesos totales en el Hub: 56.376.690.560 |
| Parametros activos | ~3B por token |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | Q8_K_P, Q6_K_P, Q5_K_P, Q4_K_P, IQ4_XS, Q3_K_P, IQ3_M, IQ3_XS, Q2_K_P, IQ2_M; proyector de visión F16 |
| Idiomas soportados | en, zh, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con proyector mmproj F16 separado para visión) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE de 40 capas con 256 expertos (8 enrutados + 1 compartido activo por token) y tamaño intermedio de experto de 512. La disposición de capas alterna bloques de Gated DeltaNet (un mecanismo de atención lineal/SSM híbrido) con bloques de Qwen Sparse Attention, en una proporción de 3 a 1. El tamaño oculto es de 2.048 y el vocabulario está padded a 248.320 tokens. Incluye una capa MTP nativa entrenada para drafting multi-paso, lo que habilita decodificación especulativa con verificación por parte del modelo objetivo.

No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. Esta variante de HauhauCS no modifica los datasets ni las capacidades previstas del modelo base: aplica únicamente un perfil de "uncensoring" denominado Balanced, que según el autor no introduce rechazos pero puede producir algún preámbulo mínimo o una pregunta de seguimiento en prompts difíciles. La tabla de embeddings n-gram (20B) se mantiene en Q8_0 en todos los GGUF de texto y se contabiliza en el tamaño del archivo pero no en el BPW. Las cuantizaciones K_P ("Perfect") son perfiles de cuantización personalizados por modelo que, según el autor, elevan la calidad uno o dos niveles respecto a la cuantización base con solo un 5-15 % más de tamaño.

## Capacidades

- Generación de texto, razonamiento y matemáticas (capacidades heredadas de Qwen4-35B-A3B).
- Comprensión de imágenes mediante el codificador de visión y el proyector F16 separado.
- Programación y tareas de código, con soporte para flujos agénticos.
- Tool calling / function calling (etiqueta `agentic` en la model card).
- Razonamiento multi-paso y uso en agentes.
- Roleplay y conversaciones multi-turno de contexto largo.
- Multilingüe (inglés, chino y otros idiomas).
- Decodificación especulativa mediante cabeza MTP nativa (profundidad 2 recomendada para escritura creativa y roleplay; profundidad 3 para programación agéntica).
- Perfil "uncensored": sin comportamiento de rechazo según la evaluación del autor (0/465 refusals).

## Casos de uso

- Roleplay y escritura creativa de sesiones largas: la ventana de 1.048.576 tokens permite mantener personajes, tramas y contexto extenso sin truncar, y el perfil Balanced evita rechazos en contenido sensible. El autor recomienda profundidad MTP 2 en este escenario.
- Programación agéntica en local: el modelo soporta tool calling y razonamiento multi-paso, y con MTP a profundidad 3 acelera la generación de parches y llamadas a herramientas en pipelines de desarrollo.
- Asistentes con memoria de contexto masivo: análisis de repositorios completos, transcripciones largas o documentación extensa en una sola pasada gracias al millón de tokens de contexto.
- Atención al cliente automatizada multi-turno: conversaciones largas con historial extenso y baja tasa de rechazo, desplegable con llama-server en infraestructura propia.
- Análisis de imágenes con texto (image-text-to-text): descripción, extracción de información o razonamiento sobre capturas, diagramas o documentos escaneados usando el proyector F16.
- Investigación sobre alineación y "uncensoring": comparación controlada entre el modelo base y esta variante para estudiar el efecto del perfil Balanced en tasas de rechazo y calidad.
- Despliegue en hardware de consumo: las cuantizaciones IQ3_M (37,91 GB) e IQ3_XS (36,95 GB) permiten ejecutar el modelo en GPUs de 48 GB o en configuraciones multi-GPU de consumo, con la tabla n-gram incluida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento declarado por el autor es una mejora de hasta el 13 % de velocidad frente al MTP estándar y la tasa de 0/465 rechazos en su evaluación de uncensoring.

## Requisitos de hardware

- VRAM estimada según cuantización (tamaño del archivo GGUF, incluyendo la tabla n-gram Q8_0 de 21,76 GB): IQ2_M (tamaño no disponible), Q2_K_P 35,79 GB, IQ3_XS 36,95 GB, IQ3_M 37,91 GB; Q3_K_P, IQ4_XS, Q4_K_P, Q5_K_P, Q6_K_P y Q8_K_P con tamaño pendiente de publicación.
- Proyector de visión: 899 MB adicionales (solo necesario si se usa entrada de imagen).
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño de archivo, las cuantizaciones de 35-38 GB encajan en GPUs de 48 GB (A6000, L40S, RTX 6000 Ada) o en configuraciones multi-GPU.
- GPU de consumo: las cuantizaciones más pequeñas (IQ3_XS, IQ3_M, Q2_K_P) podrían caber en GPUs de 48 GB de consumo o en setups multi-GPU; no hay datos confirmados para GPUs de 24 GB.
- Opciones de despliegue: llama.cpp (llama-server con `--spec-type draft-mtp` y `--jinja`), LM Studio (los K_P pueden mostrarse como `?` en la columna de cuantización, es solo un problema de visualización). No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles; el autor declara hasta un 13 % de mejora con MTP actualizado frente al MTP estándar.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B MoE (~3B activos) | 1.048.576 | Apache 2.0 | safetensors (original) | Modelo base oficial de Qwen; sin perfil uncensored |
| Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced | 35B MoE (~3B activos) + 20B n-gram + 2B MTP | 1.048.576 | Apache 2.0 | GGUF | Variante uncensored Balanced con MTP y visión |
| Alternativas de otros autores | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- El perfil "uncensored" elimina los rechazos de seguridad, lo que implica que el modelo puede generar contenido dañino, ilegal o sensible sin filtros; no es adecuado para despliegues orientados al público sin una capa de moderación externa.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad; como todo LLM, puede inventar hechos, especialmente en contextos muy largos.
- En prompts difíciles, el perfil Balanced puede producir un preámbulo mínimo o una pregunta de seguimiento en lugar de una respuesta directa.
- Idiomas: la model card solo declara inglés, chino y "multilingual" sin detalle; el rendimiento en castellano no está verificado.
- Los tamaños de las cuantizaciones Q3_K_P, IQ4_XS, Q4_K_P, Q5_K_P, Q6_K_P, Q8_K_P e IQ2_M están pendientes de publicación, lo que dificulta planificar el hardware.
- Los cuantizaciones K_P pueden mostrarse como `?` en LM Studio (problema de visualización, no de carga).
- El widget de compatibilidad de hardware de Hugging Face puede no reconocer los cuants K_P; hay que usar "View variants" o "Files and versions".
- La tabla de embeddings n-gram de 21,76 GB se incluye en todos los GGUF de texto y consume VRAM/RAM aunque no se use; el autor indica que el tamaño "sin Engram" es mucho menor (por ejemplo, IQ3_M: 16,15 GB sin Engram frente a 37,91 GB con Engram).
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y esta variante no incluyen garantías; el contenido generado sin filtros es responsabilidad del desplegador.
- No hay datos de benchmarks que permitan comparar la calidad frente al modelo base oficial.

## Enlaces

- Hugging Face: https://huggingface.co/HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Discord del autor: https://discord.gg/SZ5vacTXYf
- Archivos GGUF (ejemplo Q4_K_P): https://huggingface.co/HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced/resolve/main/Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced-Q4_K_P.gguf
- Proyector de visión: https://huggingface.co/HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced/resolve/main/mmproj-Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced-f16.gguf
