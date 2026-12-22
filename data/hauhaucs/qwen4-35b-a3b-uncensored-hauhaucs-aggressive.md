# HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive

## Resumen

Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive es una versión sin censura (uncensored) del modelo multimodal Qwen4-35B-A3B de Qwen, publicada por el usuario HauhauCS. Se distribuye exclusivamente en formato GGUF cuantizado para su uso en runtimes locales como llama.cpp, y mantiene intactas las capacidades del modelo base: arquitectura MoE (Mixture of Experts) con 35.000 millones de parámetros totales y 3.000 millones activos, soporte de visión mediante un proyector multimodal separado (mmproj en F16) y decodificación especulativa nativa mediante la cabeza MTP (Multi-Token Prediction) de Qwen.

El autor declara "0/465 rechazos" en su conjunto de pruebas y ofrece dos variantes de desbloqueo: Aggressive (esta ficha), que elimina las negativas y va directa a la respuesta, y Balanced, orientada a fiabilidad en tareas agénticas de contexto largo. Los cuantizados son K_P ("Perfect"), perfiles personalizados por modelo que preservan calidad en el enrutado MoE, la atención híbrida y la tabla de embeddings n-grama, con ganancias declaradas de hasta un 13 % de velocidad sobre el MTP estándar.

Es relevante para desarrolladores que necesitan un modelo multimodal de razonamiento y código de gran tamaño ejecutado en local sin filtros de contenido del proveedor, aunque su licencia personalizada y su tamaño (hasta 64 GB por fichero) imponen requisitos de hardware y consideraciones legales importantes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) con atención híbrida, cabeza MTP nativa y tabla de embeddings n-grama (Engram); proyector de visión separado |
| Parámetros totales | 56.376.690.560 (metadatos del Hub); ~35B nominales según el nombre del modelo |
| Parámetros activos | ~3B (según nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8_K_P, Q6_K_P, Q5_K_P, Q4_K_P, Q3_K_P, IQ4_XS, IQ3_M, IQ3_XS, Q2_K_P, IQ2_M (todas con imatrix); proyector mmproj en F16 |
| Idiomas soportados | en, zh, multilingüe |
| Licencia | apache-2.0-with-hauhaucs-attribution (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (también existe una release BF16 Safetensors separada del mismo autor) |

## Arquitectura y entrenamiento

El modelo deriva de Qwen/Qwen4-35B-A3B, un transformer de tipo Mixture of Experts con atención híbrida, 35B parámetros totales y unos 3B activos por token. Incluye una cabeza MTP (Multi-Token Prediction) nativa con pesos actualizados de diciembre de Qwen, que habilita decodificación especulativa en stock; el autor afirma hasta un 13 % de incremento de velocidad sobre el MTP estándar. Cada GGUF conserva además la tabla de embeddings n-grama en Q8_0 (21,76 GB), que se contabiliza en el tamaño del fichero pero no en el BPW.

No se han modificado datasets ni capacidades respecto al modelo base: el autor declara que se trata de una versión "lossless" que elimina los rechazos sin alterar el comportamiento funcional. No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO más allá de lo que herede del base. Los cuantizados K_P se generaron con importance matrix y perfiles específicos para el enrutado MoE, la atención híbrida y la cabeza MTP; el autor advierte que los GGUF convertidos con cuantización estándar pierden calidad en esta arquitectura.

## Capacidades

- Generación de texto conversacional y roleplay (etiquetas "rp", "roleplay", "conversational").
- Razonamiento y resolución de problemas de varios pasos (etiqueta "agentic").
- Generación y asistencia de código (etiqueta "coding").
- Comprensión de imágenes y entrada image-text-to-text mediante el proyector mmproj F16 (899 MB).
- Soporte multilingüe, con inglés y chino como idiomas principales declarados.
- Decodificación especulativa mediante la cabeza MTP nativa, con pesos actualizados.
- Modo "uncensored" agresivo: el autor reporta 0/465 rechazos; puede añadir avisos breves heredados del entrenamiento del base, pero genera el contenido completo.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible") y con runtimes GGUF estándar.
- Tool calling / function calling: no disponible de forma explícita en la información proporcionada.

## Casos de uso

- Roleplay y narrativa interactiva sin filtros: el modelo está diseñado para mantener personajes y conversaciones largas sin rechazos, con la ventaja de que la variante Aggressive responde directamente sin negociar cumplimiento.
- Asistencia de código en local: al ser MoE con ~3B activos y soportar GGUF, puede ejecutarse en estaciones de trabajo para autocompletado, revisión y generación de código sin depender de APIs externas.
- Análisis de imágenes en pipelines internos: el proyector mmproj F16 permite pasar capturas, diagramas o documentos escaneados junto con prompts de texto, útil en flujos de extracción y descripción.
- Investigación en alineación y seguridad: la existencia de variantes Aggressive y Balanced del mismo base permite comparar comportamientos de rechazo y cumplimiento bajo condiciones controladas.
- Agentes de múltiples pasos en entornos aislados: la etiqueta "agentic" y la cabeza MTP para decodificación especulativa favorecen latencia baja en bucles de razonamiento, siempre que se acepte el riesgo de contenido sin filtrar.
- Despliegue en hardware consumer con cuantizados bajos: los ficheros IQ2_M (34,09 GB) e IQ3_XS (36,95 GB) permiten ejecutar el modelo en GPUs de 48 GB o configuraciones multi-GPU, algo inviable con pesos BF16.
- Evaluación comparativa de cuantizados K_P frente a K_M estándar: útil para equipos que quieran medir la pérdida de calidad y el ahorro de tamaño en arquitecturas MoE con atención híbrida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta métricas internas: 0/465 rechazos en su conjunto de pruebas y hasta un 13 % de incremento de velocidad sobre el MTP estándar.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~34 GB (IQ2_M) y ~64 GB (Q8_K_P) solo para los pesos de texto; el proyector de visión añade ~0,9 GB. El tamaño "sin Engram" indicado por el autor va de 12,33 GB (IQ2_M) a 42,43 GB (Q8_K_P), pero la tabla de embeddings n-grama en Q8_0 (21,76 GB) forma parte del fichero descargado.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU (2× RTX 4090 de 24 GB no alcanzan para los cuantizados más grandes; sí para IQ2_M/IQ3_XS con offload parcial).
- Cabe en GPU consumer: solo en configuraciones con 32-48 GB o superiores (RTX 5090, RTX A6000, multi-GPU); en una RTX 4090 de 24 GB requeriría cuantizados muy agresivos con descarga a RAM y pérdida de velocidad.
- Opciones de despliegue: llama.cpp y sus derivados (Ollama, LM Studio) para GGUF; vLLM, SGLang y Transformers requieren la release BF16 Safetensors separada del mismo autor.
- Latencia y throughput: no disponibles; el autor solo indica la mejora relativa del 13 % con MTP.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive | 56,4B totales / ~3B activos | no disponible | apache-2.0-with-hauhaucs-attribution | GGUF (K_P, imatrix) | Variante sin censura, multimodal, MTP nativo |
| Qwen/Qwen4-35B-A3B (base) | 56,4B totales / ~3B activos | no disponible | licencia de Qwen (no detallada aquí) | safetensors y GGUF oficiales | Modelo original con filtros de seguridad |
| Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced | 56,4B totales / ~3B activos | no disponible | apache-2.0-with-hauhaucs-attribution | GGUF | Misma base, desbloqueo más conservador para tareas agénticas |
| Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-BF16 | 56,4B totales / ~3B activos | no disponible | apache-2.0-with-hauhaucs-attribution | safetensors BF16 | Pesos completos para vLLM, SGLang y Transformers |

## Limitaciones y advertencias

- Contenido sin filtrar: la variante Aggressive está diseñada para no rechazar prompts; puede generar contenido sensible, ilegal o dañino según la jurisdicción y el uso, lo que exige controles propios en producción.
- Alucinaciones: al no haber benchmarks publicados, no se conoce la tasa de alucinación; el autor advierte que pueden aparecer avisos breves heredados del base tras la respuesta.
- Idiomas: solo se declaran inglés, chino y multilingüe genérico; el rendimiento en castellano no está verificado.
- Licencia: "apache-2.0-with-hauhaucs-attribution" es una licencia personalizada con cláusula de atribución; conviene revisar el fichero LICENSE antes de uso comercial.
- Tamaño y hardware: el repo ocupa 443 GB; incluso el cuantizado más pequeño (IQ2_M, 34,09 GB) supera la VRAM de una GPU consumer de 24 GB, y los cuantizados bajos degradan calidad.
- Cuantización: el autor advierte explícitamente de que los GGUF convertidos con cuantización estándar pierden calidad en esta arquitectura; deben usarse los K_P oficiales.
- Contexto: la longitud de contexto no está documentada en la información proporcionada, lo que impide planificar tareas de contexto largo sin verificación empírica.
- Widget de compatibilidad: el Hub no reconoce los cuantizados K_P y puede mostrar menos ficheros de los existentes; hay que revisar "Files and versions".

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante Balanced: https://huggingface.co/HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced
- Release BF16 Safetensors: https://huggingface.co/HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-BF16
- Discord del autor: https://discord.gg/SZ5vacTXYf
- Licencia: https://huggingface.co/HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive/blob/main/LICENSE
